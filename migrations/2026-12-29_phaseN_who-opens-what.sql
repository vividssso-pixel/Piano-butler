-- Phase N: who can open what (Director room, 29 Dec 2026; her three calls the same day: buy once and keep it; sold one by one; a free account keeps the
-- record and opens a little more). Run AFTER Phase J, once, in Supabase > SQL Editor > New query > paste all > Run. Safe to run again: a level she has changed stays.
--
-- One table decides. Each part of the site has a line in pb_content with a level:
--   everyone   anybody, no account        account    anybody signed in (free)
--   bought     whoever bought a product that opens it        held    nobody yet, only the shop admin
-- A line may stand for a whole area: 'ear/*' is the rule for everything in ear/ that has no line of its own; the longest line that fits wins.
-- No line at all = held. pb_opens says which product opens which content (the same names, 'ear/*' too).
-- A purchase belongs to an EMAIL: whoever signs in with the email they paid with has it, for good, on any device, unless it is refunded.
-- Her own students (an active student link) open everything but 'held'.
-- Functions:
--   pb_my_access(token)        anyone: who am I here, and the rules with what is open to me (never anyone else's purchase)
--   pb_can_open(content, token)  anyone: true / false for one part; the server asks the same thing before it hands out paid content
--   pb_admin_set_level(content, level, title)    admin only: change a level, or add a line
--   pb_admin_set_opens(product, content, on)     admin only: which product opens what
-- Honest limit: this answers "may I?". Content that already lies in the public site's files can still be found by its address. Anything really sold must be kept
-- in private storage and handed out by an Edge Function that asks pb_can_open first (the next step, not in this file).

create table if not exists public.pb_content (
  id         text primary key check (id ~ '^[a-z0-9-]+(/[a-z0-9.-]+)*(/\*)?$' and char_length(id) <= 120),
  title      text not null check (char_length(title) between 1 and 160),
  level      text not null default 'held' check (level in ('everyone','account','bought','held')),
  updated_at timestamptz not null default now()
);
create table if not exists public.pb_opens (
  product_id text not null references public.products(id) on delete cascade,
  content_id text not null references public.pb_content(id) on delete cascade,
  primary key (product_id, content_id)
);
create table if not exists public.pb_shop_settings (
  only_row   boolean primary key default true check (only_row),
  test_opens boolean not null default true      -- a TEST purchase opens things too; set to false on the day real sales start
);
insert into public.pb_shop_settings (only_row) values (true) on conflict do nothing;

-- A product may open something online instead of being a file: then it has no PDF (Phase J asked for one).
alter table public.products alter column file_path drop not null;
alter table public.products alter column download_name drop not null;
create index if not exists purchases_email on public.purchases (buyer_email) where refunded_at is null;

alter table public.pb_content enable row level security;
alter table public.pb_opens enable row level security;
alter table public.pb_shop_settings enable row level security;
revoke all on public.pb_content, public.pb_opens, public.pb_shop_settings from anon, authenticated;
grant select on public.pb_content, public.pb_opens, public.pb_shop_settings to authenticated;
drop policy if exists pb_content_admin on public.pb_content;
drop policy if exists pb_opens_admin on public.pb_opens;
drop policy if exists pb_shop_settings_admin on public.pb_shop_settings;
create policy pb_content_admin on public.pb_content for select to authenticated using (public.pb_is_admin());
create policy pb_opens_admin on public.pb_opens for select to authenticated using (public.pb_is_admin());
create policy pb_shop_settings_admin on public.pb_shop_settings for select to authenticated using (public.pb_is_admin());

-- First lines. Ear training as the page already works for a visitor (step 1 of every skill, the first test of every grade, the ear check); a free account opens
-- steps 2 and 3; the rest is 'bought', and as no product opens it yet, that means her students only, as today. Learn is held whole: she picks the chapters herself (her 27 Dec 18:21).
insert into public.pb_content (id, title, level) values
  ('ear/*',            'Ear training: everything else',              'bought'),
  ('ear/check',        'Ear training: the ear check',                'everyone'),
  ('ear/step-1',       'Ear training: step 1 of every skill',        'everyone'),
  ('ear/first-test',   'Ear training: the first test of every grade','everyone'),
  ('ear/step-2',       'Ear training: step 2 of every skill',        'account'),
  ('ear/step-3',       'Ear training: step 3 of every skill',        'account'),
  ('learn/*',          'Learn: every chapter without its own line',  'held'),
  ('sight-reading/*',  'Sight-reading',                              'everyone')
on conflict (id) do nothing;

-- 'ear/step-2' fits 'ear/step-2' and 'ear/*'
create or replace function public.pb_fits(p_rule text, p_id text)
returns boolean language sql immutable set search_path = public as $$
  select p_rule = p_id or (right(p_rule, 2) = '/*' and left(p_id, char_length(p_rule) - 1) = left(p_rule, char_length(p_rule) - 1));
$$;

-- The email of the signed-in account, only if it is confirmed (an email link confirms it). Nobody can claim another person's purchase by typing their address.
create or replace function public.pb_my_email()
returns text language sql stable security definer set search_path = public as $$
  select lower(u.email) from auth.users u where u.id = auth.uid() and u.email_confirmed_at is not null;
$$;

create or replace function public.pb_who(p_token text)
returns text language sql stable security definer set search_path = public as $$
  select case when public.pb_is_admin() then 'admin'
              when char_length(coalesce(p_token, '')) >= 32 and exists (select 1 from public.student_links l where l.token = p_token and l.active) then 'student'
              when public.pb_my_email() is not null then 'account'
              else 'visitor' end;
$$;

create or replace function public.pb_bought(p_id text)
returns boolean language sql stable security definer set search_path = public as $$
  select exists (
    select 1 from public.purchases b join public.pb_opens o on o.product_id = b.product_id
    where b.buyer_email = public.pb_my_email() and b.refunded_at is null and public.pb_fits(o.content_id, p_id)
      and (b.livemode or b.kind = 'free' or (select test_opens from public.pb_shop_settings)));
$$;

create or replace function public.pb_can_open(p_id text, p_token text default null)
returns boolean language sql stable security definer set search_path = public as $$
  with r as (select coalesce((select c.level from public.pb_content c where public.pb_fits(c.id, p_id) order by char_length(c.id) desc, c.id limit 1), 'held') as level,
                    public.pb_who(p_token) as who)
  select coalesce(p_id, '') <> '' and (who = 'admin' or level = 'everyone' or (level <> 'held' and who = 'student')
         or (level = 'account' and who = 'account') or (level = 'bought' and who = 'account' and public.pb_bought(p_id))) from r;
$$;

create or replace function public.pb_my_access(p_token text default null)
returns jsonb language sql stable security definer set search_path = public as $$
  select jsonb_build_object('who', public.pb_who(p_token),
    'rules', coalesce((select jsonb_agg(jsonb_build_object('id', c.id, 'level', c.level, 'open', public.pb_can_open(c.id, p_token)) order by c.id) from public.pb_content c), '[]'::jsonb),
    'mine', coalesce((select jsonb_agg(distinct o.content_id) from public.purchases b join public.pb_opens o on o.product_id = b.product_id
                      where b.buyer_email = public.pb_my_email() and public.pb_bought(o.content_id)), '[]'::jsonb));
$$;

create or replace function public.pb_admin_set_level(p_id text, p_level text, p_title text default null)
returns jsonb language plpgsql security definer set search_path = public as $$
begin
  if not public.pb_is_admin() then return jsonb_build_object('ok', false, 'reason', 'admin'); end if;
  if p_level is null or p_level not in ('everyone','account','bought','held') then return jsonb_build_object('ok', false, 'reason', 'level'); end if;
  update public.pb_content set level = p_level, title = coalesce(nullif(trim(p_title), ''), title), updated_at = now() where id = p_id;
  if not found then
    if coalesce(trim(p_title), '') = '' then return jsonb_build_object('ok', false, 'reason', 'not_found'); end if;
    insert into public.pb_content (id, title, level) values (p_id, trim(p_title), p_level);
  end if;
  return jsonb_build_object('ok', true, 'id', p_id, 'level', p_level);
end $$;

create or replace function public.pb_admin_set_opens(p_product text, p_content text, p_on boolean)
returns jsonb language plpgsql security definer set search_path = public as $$
begin
  if not public.pb_is_admin() then return jsonb_build_object('ok', false, 'reason', 'admin'); end if;
  if p_on then
    if not exists (select 1 from public.products where id = p_product) or not exists (select 1 from public.pb_content where id = p_content) then
      return jsonb_build_object('ok', false, 'reason', 'not_found'); end if;
    insert into public.pb_opens values (p_product, p_content) on conflict do nothing;
  else delete from public.pb_opens where product_id = p_product and content_id = p_content; end if;
  return jsonb_build_object('ok', true);
end $$;

revoke all on function public.pb_fits(text, text), public.pb_my_email(), public.pb_who(text), public.pb_bought(text) from public, anon, authenticated;
revoke all on function public.pb_can_open(text, text), public.pb_my_access(text) from public;
grant execute on function public.pb_can_open(text, text), public.pb_my_access(text) to anon, authenticated;
revoke all on function public.pb_admin_set_level(text, text, text), public.pb_admin_set_opens(text, text, boolean) from public, anon;
grant execute on function public.pb_admin_set_level(text, text, text), public.pb_admin_set_opens(text, text, boolean) to authenticated;
