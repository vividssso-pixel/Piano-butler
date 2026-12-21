-- Phase J: payments v1 (Stripe TEST MODE), products, purchases, downloads, the shop admin (Studio room, 21 Dec 2026;
-- her 22:39-22:43; plan: claude/plan-payments-2026-12-21.md).
-- Run ONCE in Supabase > SQL Editor > New query > paste all > Run. Safe to run again.
-- Then, in a SECOND query, make yourself the shop admin (your own email, typed only there; never in a file):
--     insert into public.pb_admins(user_id) select id from auth.users where email = 'YOUR-SIGN-IN-EMAIL'
--     on conflict do nothing;
--
-- Creates:
--   pb_admins        who may open the shop admin (her account only; nobody can add themselves)
--   products         what is sold: title, licence, price, the file's path in the PRIVATE bucket pb-products, on / off
--   purchases        one row per Stripe Checkout Session (or a free copy she grants): buyer email, amount, test / live,
--                    a secret download token, downloads used, link expiry, refunded
--   downloads        a log of every download try (ok or why not)
--   storage bucket   pb-products, PRIVATE (only the Edge Functions' short-lived signed links can read a file)
-- Functions:
--   pb_products_public()              anyone: the active products' title, licence and price (no file path)
--   pb_is_admin()                     signed in: am I the shop admin?
--   pb_record_purchase(...)           Edge Functions only (service role): records a paid Checkout Session ONCE
--   pb_claim_download(token, session) Edge Functions only: checks refund / expiry / limit, counts one download
--   pb_admin_fresh_link(id)           admin only: a new token, 0 downloads used, 30 more days
--   pb_admin_grant(product, email, note)  admin only: a free copy with its own link
--   pb_admin_set_refunded(id, bool)   admin only: mark refunded (the money itself is refunded in Stripe)
--   pb_admin_set_product(id, bool)    admin only: a product on or off
-- Buyers never read a table. Strangers read nothing. Changes no existing table.

-- ── 1. the admin list ─────────────────────────────────────────────────────────────────────────────────────────────
create table if not exists public.pb_admins (
  user_id    uuid primary key references auth.users(id) on delete cascade,
  created_at timestamptz not null default now()
);
alter table public.pb_admins enable row level security;
revoke all on public.pb_admins from anon, authenticated;
grant select on public.pb_admins to authenticated;
drop policy if exists pb_admins_self on public.pb_admins;
create policy pb_admins_self on public.pb_admins for select to authenticated using (user_id = auth.uid());

create or replace function public.pb_is_admin()
returns boolean language sql stable security definer set search_path = public as $$
  select auth.uid() is not null and exists (select 1 from public.pb_admins where user_id = auth.uid());
$$;
revoke all on function public.pb_is_admin() from public, anon;
grant execute on function public.pb_is_admin() to authenticated;

-- ── 2. products ───────────────────────────────────────────────────────────────────────────────────────────────────
create table if not exists public.products (
  id               text primary key check (id ~ '^[a-z0-9-]{2,60}$'),
  title            text not null check (char_length(title) between 2 and 160),
  licence          text not null check (licence in ('personal','studio')),
  price_cents      integer not null check (price_cents between 50 and 100000),
  list_price_cents integer check (list_price_cents is null or list_price_cents >= price_cents),
  currency         text not null default 'aud' check (currency = 'aud'),
  file_path        text not null check (file_path ~ '^[A-Za-z0-9_-]+(/[A-Za-z0-9_.-]+)*\.pdf$' and position('..' in file_path) = 0),
  download_name    text not null check (download_name ~ '^[A-Za-z0-9 ()_.,-]{1,120}\.pdf$'),
  active           boolean not null default false,
  sort             integer not null default 0,
  created_at       timestamptz not null default now(),
  updated_at       timestamptz not null default now()
);
alter table public.products enable row level security;
revoke all on public.products from anon, authenticated;
grant select, update on public.products to authenticated;
drop policy if exists products_admin_select on public.products;
drop policy if exists products_admin_update on public.products;
create policy products_admin_select on public.products for select to authenticated using (public.pb_is_admin());
create policy products_admin_update on public.products for update to authenticated
  using (public.pb_is_admin()) with check (public.pb_is_admin());

-- First products (prices are PLACEHOLDERS until her yes; the Director's rec. of 21 Dec). The file is uploaded by her into
-- the private bucket pb-products at this path; a second run never changes a row she has edited.
insert into public.products (id, title, licence, price_cents, list_price_cents, file_path, download_name, active, sort) values
  ('note-writer-1',        'Note Writer Book 1: Around middle C',                  'personal',  499,  999, 'note-writer/book-1.pdf', 'Note Writer Book 1.pdf',  true, 10),
  ('note-writer-1-studio', 'Note Writer Book 1: Around middle C (studio licence)', 'studio',   1999, null, 'note-writer/book-1.pdf', 'Note Writer Book 1 (studio licence).pdf', true, 11)
on conflict (id) do nothing;

-- ── 3. purchases and the download log ─────────────────────────────────────────────────────────────────────────────
create table if not exists public.purchases (
  id                bigint generated always as identity primary key,
  product_id        text not null references public.products(id),
  kind              text not null check (kind in ('paid','free')),
  source            text not null check (source in ('checkout','webhook','grant')),
  stripe_session_id text unique check (stripe_session_id is null or stripe_session_id ~ '^cs_(test|live)_[A-Za-z0-9]{8,200}$'),
  payment_intent    text check (payment_intent is null or char_length(payment_intent) <= 200),
  buyer_email       text check (buyer_email is null or char_length(buyer_email) <= 320),
  amount_cents      integer not null default 0 check (amount_cents >= 0),
  currency          text not null default 'aud',
  livemode          boolean not null default false,
  token             text not null unique check (char_length(token) >= 48),
  downloads         integer not null default 0 check (downloads >= 0),
  max_downloads     integer not null default 10 check (max_downloads between 1 and 100),
  expires_at        timestamptz not null,
  refunded_at       timestamptz,
  note              text check (note is null or char_length(note) <= 500),
  created_at        timestamptz not null default now(),
  updated_at        timestamptz not null default now(),
  check ((kind = 'paid') = (stripe_session_id is not null))
);
create index if not exists purchases_created on public.purchases (created_at desc);
alter table public.purchases enable row level security;
revoke all on public.purchases from anon, authenticated;
grant select on public.purchases to authenticated;
drop policy if exists purchases_admin_select on public.purchases;
create policy purchases_admin_select on public.purchases for select to authenticated using (public.pb_is_admin());

create table if not exists public.downloads (
  id          bigint generated always as identity primary key,
  purchase_id bigint not null references public.purchases(id) on delete cascade,
  ok          boolean not null,
  reason      text not null,
  created_at  timestamptz not null default now()
);
create index if not exists downloads_purchase on public.downloads (purchase_id, created_at desc);
alter table public.downloads enable row level security;
revoke all on public.downloads from anon, authenticated;
grant select on public.downloads to authenticated;
drop policy if exists downloads_admin_select on public.downloads;
create policy downloads_admin_select on public.downloads for select to authenticated using (public.pb_is_admin());

-- A secret, unguessable token: two random UUIDs without dashes (64 hex characters, 244 random bits).
create or replace function public.pb_new_token()
returns text language sql volatile set search_path = public as $$
  select replace(gen_random_uuid()::text, '-', '') || replace(gen_random_uuid()::text, '-', '');
$$;
revoke all on function public.pb_new_token() from public, anon, authenticated;

-- ── 4. the buy page's product list (anyone) ──────────────────────────────────────────────────────────────────────
create or replace function public.pb_products_public()
returns jsonb language sql stable security definer set search_path = public as $$
  select coalesce(jsonb_agg(jsonb_build_object('id', id, 'title', title, 'licence', licence, 'price_cents', price_cents,
           'list_price_cents', list_price_cents, 'currency', currency) order by sort, id), '[]'::jsonb)
  from public.products where active;
$$;
revoke all on function public.pb_products_public() from public;
grant execute on function public.pb_products_public() to anon, authenticated;

-- ── 5. Edge Functions only (service role) ───────────────────────────────────────────────────────────────────────
-- Records a PAID Checkout Session once. verify-session and the webhook both call it; whichever comes second gets the same row.
create or replace function public.pb_record_purchase(p_session_id text, p_product_id text, p_email text, p_amount_cents integer,
  p_currency text, p_livemode boolean, p_payment_intent text, p_source text)
returns jsonb language plpgsql security definer set search_path = public as $$
declare r public.purchases; v_new boolean := false;
begin
  if p_session_id is null or p_session_id !~ '^cs_(test|live)_[A-Za-z0-9]{8,200}$' then
    return jsonb_build_object('ok', false, 'reason', 'session');
  end if;
  if p_source not in ('checkout','webhook') then return jsonb_build_object('ok', false, 'reason', 'source'); end if;
  if not exists (select 1 from public.products where id = p_product_id) then
    return jsonb_build_object('ok', false, 'reason', 'product');
  end if;
  insert into public.purchases (product_id, kind, source, stripe_session_id, payment_intent, buyer_email, amount_cents, currency,
                                livemode, token, expires_at)
  values (p_product_id, 'paid', p_source, p_session_id, left(p_payment_intent, 200), left(lower(p_email), 320),
          greatest(coalesce(p_amount_cents, 0), 0), coalesce(lower(p_currency), 'aud'), coalesce(p_livemode, false),
          public.pb_new_token(), now() + interval '30 days')
  on conflict (stripe_session_id) do nothing
  returning * into r;
  if found then v_new := true; else select * into r from public.purchases where stripe_session_id = p_session_id; end if;
  if r.product_id <> p_product_id then return jsonb_build_object('ok', false, 'reason', 'product'); end if;
  return jsonb_build_object('ok', true, 'created', v_new, 'id', r.id, 'token', r.token);
end $$;
revoke all on function public.pb_record_purchase(text, text, text, integer, text, boolean, text, text) from public, anon, authenticated;

-- Counts one download if the purchase is not refunded, not expired and under its limit. By the secret token, or by the
-- Stripe session id (the success page). Returns the file path for the Edge Function to sign; never to a browser directly.
create or replace function public.pb_claim_download(p_token text, p_session_id text)
returns jsonb language plpgsql security definer set search_path = public as $$
declare r public.purchases; p public.products; v_reason text;
begin
  if p_token is not null and char_length(p_token) >= 48 then
    select * into r from public.purchases where token = p_token for update;
  elsif p_session_id is not null and p_session_id ~ '^cs_(test|live)_[A-Za-z0-9]{8,200}$' then
    select * into r from public.purchases where stripe_session_id = p_session_id for update;
  end if;
  if r.id is null then return jsonb_build_object('ok', false, 'reason', 'not_found'); end if;
  select * into p from public.products where id = r.product_id;
  v_reason := case when r.refunded_at is not null then 'refunded'
                   when r.expires_at <= now() then 'expired'
                   when r.downloads >= r.max_downloads then 'limit'
                   else 'ok' end;
  insert into public.downloads (purchase_id, ok, reason) values (r.id, v_reason = 'ok', v_reason);
  if v_reason <> 'ok' then
    return jsonb_build_object('ok', false, 'reason', v_reason, 'title', p.title, 'expires_at', r.expires_at,
                              'downloads', r.downloads, 'max_downloads', r.max_downloads);
  end if;
  update public.purchases set downloads = downloads + 1, updated_at = now() where id = r.id returning * into r;
  return jsonb_build_object('ok', true, 'file_path', p.file_path, 'download_name', p.download_name, 'title', p.title,
                            'token', r.token, 'downloads', r.downloads, 'max_downloads', r.max_downloads, 'expires_at', r.expires_at);
end $$;
revoke all on function public.pb_claim_download(text, text) from public, anon, authenticated;

do $$ begin
  if exists (select 1 from pg_roles where rolname = 'service_role') then
    execute 'grant execute on function public.pb_record_purchase(text, text, text, integer, text, boolean, text, text) to service_role';
    execute 'grant execute on function public.pb_claim_download(text, text) to service_role';
    execute 'grant execute on function public.pb_products_public() to service_role';
  end if;
end $$;

-- ── 6. admin actions (her signed-in account only; checked here, on the server) ───────────────────────────────────
create or replace function public.pb_admin_fresh_link(p_id bigint)
returns jsonb language plpgsql security definer set search_path = public as $$
declare r public.purchases;
begin
  if not public.pb_is_admin() then return jsonb_build_object('ok', false, 'reason', 'admin'); end if;
  update public.purchases set token = public.pb_new_token(), downloads = 0, expires_at = now() + interval '30 days',
         updated_at = now()
   where id = p_id and refunded_at is null returning * into r;
  if r.id is null then return jsonb_build_object('ok', false, 'reason', 'not_found_or_refunded'); end if;
  return jsonb_build_object('ok', true, 'id', r.id, 'token', r.token, 'expires_at', r.expires_at);
end $$;

create or replace function public.pb_admin_grant(p_product_id text, p_email text, p_note text)
returns jsonb language plpgsql security definer set search_path = public as $$
declare r public.purchases;
begin
  if not public.pb_is_admin() then return jsonb_build_object('ok', false, 'reason', 'admin'); end if;
  if not exists (select 1 from public.products where id = p_product_id) then
    return jsonb_build_object('ok', false, 'reason', 'product');
  end if;
  if p_note is not null and char_length(p_note) > 500 then return jsonb_build_object('ok', false, 'reason', 'note'); end if;
  insert into public.purchases (product_id, kind, source, buyer_email, amount_cents, token, expires_at, note)
  values (p_product_id, 'free', 'grant', nullif(left(lower(trim(p_email)), 320), ''), 0, public.pb_new_token(),
          now() + interval '30 days', nullif(trim(p_note), ''))
  returning * into r;
  return jsonb_build_object('ok', true, 'id', r.id, 'token', r.token, 'expires_at', r.expires_at);
end $$;

create or replace function public.pb_admin_set_refunded(p_id bigint, p_refunded boolean)
returns jsonb language plpgsql security definer set search_path = public as $$
declare r public.purchases;
begin
  if not public.pb_is_admin() then return jsonb_build_object('ok', false, 'reason', 'admin'); end if;
  update public.purchases set refunded_at = case when p_refunded then coalesce(refunded_at, now()) else null end,
         updated_at = now() where id = p_id returning * into r;
  if r.id is null then return jsonb_build_object('ok', false, 'reason', 'not_found'); end if;
  return jsonb_build_object('ok', true, 'id', r.id, 'refunded_at', r.refunded_at);
end $$;

create or replace function public.pb_admin_set_product(p_id text, p_active boolean)
returns jsonb language plpgsql security definer set search_path = public as $$
declare v_id text;
begin
  if not public.pb_is_admin() then return jsonb_build_object('ok', false, 'reason', 'admin'); end if;
  update public.products set active = coalesce(p_active, active), updated_at = now() where id = p_id returning id into v_id;
  if v_id is null then return jsonb_build_object('ok', false, 'reason', 'not_found'); end if;
  return jsonb_build_object('ok', true, 'id', v_id, 'active', p_active);
end $$;

revoke all on function public.pb_admin_fresh_link(bigint) from public, anon;
revoke all on function public.pb_admin_grant(text, text, text) from public, anon;
revoke all on function public.pb_admin_set_refunded(bigint, boolean) from public, anon;
revoke all on function public.pb_admin_set_product(text, boolean) from public, anon;
grant execute on function public.pb_admin_fresh_link(bigint) to authenticated;
grant execute on function public.pb_admin_grant(text, text, text) to authenticated;
grant execute on function public.pb_admin_set_refunded(bigint, boolean) to authenticated;
grant execute on function public.pb_admin_set_product(text, boolean) to authenticated;

-- ── 7. the PRIVATE storage bucket (Supabase only; skipped where there is no storage schema) ──────────────────────
do $$ begin
  if to_regclass('storage.buckets') is not null then
    insert into storage.buckets (id, name, public) values ('pb-products', 'pb-products', false)
    on conflict (id) do update set public = false;
  end if;
end $$;
-- No storage policy is created for pb-products: anon and signed-in users can neither list nor read it. Only the Edge
-- Functions (service role) sign a 5-minute link for one file after pb_claim_download says yes.
