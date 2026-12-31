-- Phase Q: the whole shop (Director room, 31 Dec 2026; her 22:26 "판매셋업 다 끝내놓자 최대한"). Run AFTER Phases J, N, O and P, once. Safe to run again:
-- a price, title or on/off she has changed stays. EVERY new product is OFF: she switches it on in admin-shop.html after her own check of the book.
-- New: sets (one product, several files), pieces (a product that opens a page instead of a file), and a purchase link opens the piece on the buyer's device
-- without signing in; on another device they sign in with the email they paid with.

-- ── 1. several files in one product ───────────────────────────────────────────────────────────────────────────────
create table if not exists public.product_files (
  product_id    text not null references public.products(id) on delete cascade,
  sort          integer not null,
  title         text not null check (char_length(title) between 1 and 160),
  file_path     text not null check (file_path ~ '^[A-Za-z0-9_-]+(/[A-Za-z0-9_.-]+)*\.pdf$' and position('..' in file_path) = 0),
  download_name text not null check (download_name ~ '^[A-Za-z0-9 ()_.,-]{1,120}\.pdf$'),
  primary key (product_id, sort)
);
alter table public.product_files enable row level security;
revoke all on public.product_files from anon, authenticated;
grant select on public.product_files to authenticated;
drop policy if exists product_files_admin on public.product_files;
create policy product_files_admin on public.product_files for select to authenticated using (public.pb_is_admin());

-- where a part of the site is, so that a buyer can be sent there
alter table public.pb_content add column if not exists url text check (url is null or url ~ '^/[a-z0-9/._-]{1,200}$');

-- ── 2. the products, all OFF ──────────────────────────────────────────────────────────────────────────────────────
-- Prices: Note Writer 12 and 79, Rhythm Writer 12 and 20 for two (decided); Scales 8, 8, 12, Chords 12, Diary 6 (her 29 Dec yes); a piece by its number of small pieces: up to 8 = 8, 9 to 18 = 12, 19 or more = 15 (her 1 Jan 2027 yes).
-- Books 5 to 8 carry no subtitle yet: their contents are still being put in the new order.
insert into public.products (id, title, licence, price_cents, file_path, download_name, active, sort) values
  ('note-writer-2', 'Note Writer Book 2: The whole staff',                    'personal', 1200, 'note-writer/book-2.pdf', 'Note Writer Book 2.pdf', false, 20),
  ('note-writer-3', 'Note Writer Book 3: Accidentals and ledger lines',       'personal', 1200, 'note-writer/book-3.pdf', 'Note Writer Book 3.pdf', false, 30),
  ('note-writer-4', 'Note Writer Book 4: Scales and key signatures',          'personal', 1200, 'note-writer/book-4.pdf', 'Note Writer Book 4.pdf', false, 40),
  ('note-writer-5', 'Note Writer Book 5',                                     'personal', 1200, 'note-writer/book-5.pdf', 'Note Writer Book 5.pdf', false, 50),
  ('note-writer-6', 'Note Writer Book 6',                                     'personal', 1200, 'note-writer/book-6.pdf', 'Note Writer Book 6.pdf', false, 60),
  ('note-writer-7', 'Note Writer Book 7',                                     'personal', 1200, 'note-writer/book-7.pdf', 'Note Writer Book 7.pdf', false, 70),
  ('note-writer-8', 'Note Writer Book 8',                                     'personal', 1200, 'note-writer/book-8.pdf', 'Note Writer Book 8.pdf', false, 80),
  ('note-writer-set', 'Note Writer, the set: Books 1 to 8',                   'personal', 7900, null, null, false, 90),
  ('rhythm-writer-1', 'Rhythm Writer Book 1: Simple time',                    'personal', 1200, 'rhythm-writer/book-1.pdf', 'Rhythm Writer Book 1.pdf', false, 110),
  ('rhythm-writer-2', 'Rhythm Writer Book 2: Simple and compound time',       'personal', 1200, 'rhythm-writer/book-2.pdf', 'Rhythm Writer Book 2.pdf', false, 120),
  ('rhythm-writer-3', 'Rhythm Writer Book 3: More time signatures, two hands','personal', 1200, 'rhythm-writer/book-3.pdf', 'Rhythm Writer Book 3.pdf', false, 130),
  ('rhythm-writer-pair', 'Rhythm Writer, Books 1 and 2',                      'personal', 2000, null, null, false, 140),
  ('scales-major',  'Scales: Major',                                          'personal',  800, 'scales/scales-major.pdf', 'Scales Major.pdf', false, 210),
  ('scales-minor',  'Scales: Minor',                                          'personal',  800, 'scales/scales-minor.pdf', 'Scales Minor.pdf', false, 220),
  ('scales-both',   'Scales: Major and Minor',                                'personal', 1200, null, null, false, 230),
  ('chords',        'Chords',                                                 'personal', 1200, 'scales/chords.pdf', 'Chords.pdf', false, 240),
  ('practice-diary','Practice Diary: 12 weeks',                               'personal',  600, 'practice-diary/practice-diary.pdf', 'Practice Diary.pdf', false, 250),
  ('piece-mozart-k485',          'Mozart: Rondo in D, K. 485 (analysis and practice)',                   'personal', 1500, null, null, false, 310),
  ('piece-mozart-k545-1',        'Mozart: Sonata in C, K. 545, first movement (analysis and practice)',  'personal', 1200, null, null, false, 320),
  ('piece-bach-bwv799',          'Bach: Sinfonia 13 in A minor, BWV 799 (analysis and practice)',        'personal', 1200, null, null, false, 330),
  ('piece-debussy-flaxen-hair',  'Debussy: The girl with the flaxen hair (analysis and practice)',       'personal', 1200, null, null, false, 340),
  ('piece-beethoven-fur-elise',  'Beethoven: Für Elise (analysis and practice)',                         'personal', 1200, null, null, false, 350),
  ('piece-satie-gymnopedie-1',   'Satie: Gymnopédie No. 1 (analysis and practice)',                      'personal', 1200, null, null, false, 360),
  ('piece-burgmuller-arabesque', 'Burgmüller: L’arabesque (analysis and practice)',                      'personal',  800, null, null, false, 370),
  ('piece-mozart-k2',            'Mozart: Minuet in F, K. 2 (analysis and practice)',                    'personal',  800, null, null, false, 380)
on conflict (id) do nothing;

insert into public.product_files (product_id, sort, title, file_path, download_name)
  select 'note-writer-set', n, 'Book ' || n, 'note-writer/book-' || n || '.pdf', 'Note Writer Book ' || n || '.pdf' from generate_series(1, 8) n
  union all select 'rhythm-writer-pair', n, 'Book ' || n, 'rhythm-writer/book-' || n || '.pdf', 'Rhythm Writer Book ' || n || '.pdf' from generate_series(1, 2) n
  union all values ('scales-both', 1, 'Major', 'scales/scales-major.pdf', 'Scales Major.pdf'), ('scales-both', 2, 'Minor', 'scales/scales-minor.pdf', 'Scales Minor.pdf')
on conflict do nothing;

insert into public.pb_content (id, title, level, url) values
  ('piece/mozart-k485',          'Rondo in D, K. 485',            'bought', '/analysis/mozart-rondo-d-major-k485.html'),
  ('piece/mozart-k545-1',        'Sonata in C, first movement',   'bought', '/analysis/mozart-sonata-c-major-k545-first-movement.html'),
  ('piece/bach-bwv799',          'Sinfonia 13 in A minor',        'bought', '/analysis/bach-sinfonia-13-a-minor-bwv-799.html'),
  ('piece/debussy-flaxen-hair',  'The girl with the flaxen hair', 'bought', '/analysis/debussy-la-fille-aux-cheveux-de-lin.html'),
  ('piece/beethoven-fur-elise',  'Für Elise',                     'bought', '/analysis/beethoven-fur-elise.html'),
  ('piece/satie-gymnopedie-1',   'Gymnopédie No. 1',              'bought', '/analysis/satie-gymnopedie-1.html'),
  ('piece/burgmuller-arabesque', 'L’arabesque',                   'bought', '/analysis/burgmuller-arabesque-op100-2.html'),
  ('piece/mozart-k2',            'Minuet in F, K. 2',             'bought', '/analysis/mozart-minuet-f-major-k2.html')
on conflict (id) do nothing;
insert into public.pb_opens (product_id, content_id) select 'piece-' || substr(id, 7), id from public.pb_content where id like 'piece/%' and id <> 'piece/*' on conflict do nothing;

-- ── 3. is the shop in test mode? (the pages show "Test mode" until she sets test_opens to false on the day real sales start) ──────────
create or replace function public.pb_shop_test()
returns boolean language sql stable security definer set search_path = public as $$ select coalesce((select test_opens from public.pb_shop_settings), true); $$;
revoke all on function public.pb_shop_test() from public;
grant execute on function public.pb_shop_test() to anon, authenticated;

-- ── 4. what a purchase gives: files, or pages it opens ─────────────────────────────────────────────────────────────
create or replace function public.pb_product_gives(p_id text)
returns jsonb language sql stable security definer set search_path = public as $$
  select jsonb_build_object(
    'files', case when exists (select 1 from public.product_files where product_id = p_id)
      then (select jsonb_agg(jsonb_build_object('title', title, 'path', file_path, 'name', download_name) order by sort) from public.product_files where product_id = p_id)
      else coalesce((select jsonb_build_array(jsonb_build_object('title', title, 'path', file_path, 'name', download_name)) from public.products where id = p_id and file_path is not null), '[]'::jsonb) end,
    'opens', coalesce((select jsonb_agg(jsonb_build_object('title', c.title, 'url', c.url) order by c.title) from public.pb_opens o join public.pb_content c on c.id = o.content_id where o.product_id = p_id and c.url is not null), '[]'::jsonb));
$$;
revoke all on function public.pb_product_gives(text) from public, anon, authenticated;

-- As in Phase J, and: gives files and opens. A page that was bought does not run out, so nothing is counted for a product without files.
create or replace function public.pb_claim_download(p_token text, p_session_id text)
returns jsonb language plpgsql security definer set search_path = public as $$
declare r public.purchases; p public.products; v_reason text; g jsonb;
begin
  if p_token is not null and char_length(p_token) >= 48 then
    select * into r from public.purchases where token = p_token for update;
  elsif p_session_id is not null and p_session_id ~ '^cs_(test|live)_[A-Za-z0-9]{8,200}$' then
    select * into r from public.purchases where stripe_session_id = p_session_id for update;
  end if;
  if r.id is null then return jsonb_build_object('ok', false, 'reason', 'not_found'); end if;
  select * into p from public.products where id = r.product_id;
  g := public.pb_product_gives(r.product_id);
  v_reason := case when r.refunded_at is not null then 'refunded'
                   when jsonb_array_length(g->'files') = 0 then 'ok'
                   when r.expires_at <= now() then 'expired'
                   when r.downloads >= r.max_downloads then 'limit'
                   else 'ok' end;
  if v_reason <> 'ok' or jsonb_array_length(g->'files') > 0 then
    insert into public.downloads (purchase_id, ok, reason) values (r.id, v_reason = 'ok', v_reason);
  end if;
  if v_reason <> 'ok' then
    return jsonb_build_object('ok', false, 'reason', v_reason, 'title', p.title, 'expires_at', r.expires_at,
                              'downloads', r.downloads, 'max_downloads', r.max_downloads);
  end if;
  if jsonb_array_length(g->'files') > 0 then
    update public.purchases set downloads = downloads + 1, updated_at = now() where id = r.id returning * into r;
  end if;
  return jsonb_build_object('ok', true, 'files', g->'files', 'opens', g->'opens', 'title', p.title, 'test', r.kind = 'paid' and not r.livemode,
                            'token', r.token, 'downloads', r.downloads, 'max_downloads', r.max_downloads, 'expires_at', r.expires_at);
end $$;
revoke all on function public.pb_claim_download(text, text) from public, anon, authenticated;
do $$ begin if exists (select 1 from pg_roles where rolname = 'service_role') then execute 'grant execute on function public.pb_claim_download(text, text) to service_role'; end if; end $$;

-- ── 5. the purchase's own link opens the piece on this device (page.html#k=<token>), without signing in ──────────────────────────────
create or replace function public.pb_token_bought(p_id text, p_token text)
returns boolean language sql stable security definer set search_path = public as $$
  select char_length(coalesce(p_token, '')) >= 48 and exists (
    select 1 from public.purchases b join public.pb_opens o on o.product_id = b.product_id
    where b.token = p_token and b.refunded_at is null and public.pb_fits(o.content_id, p_id) and (b.livemode or b.kind = 'free' or public.pb_shop_test()));
$$;
revoke all on function public.pb_token_bought(text, text) from public, anon, authenticated;
create or replace function public.pb_can_open(p_id text, p_token text default null)
returns boolean language sql stable security definer set search_path = public as $$
  with r as (select coalesce((select c.level from public.pb_content c where public.pb_fits(c.id, p_id) order by char_length(c.id) desc, c.id limit 1), 'held') as level,
                    public.pb_who(p_token) as who)
  select coalesce(p_id, '') <> '' and (who = 'admin' or level = 'everyone' or (level <> 'held' and who = 'student')
         or (level = 'account' and who = 'account') or (level = 'bought' and ((who = 'account' and public.pb_bought(p_id)) or public.pb_token_bought(p_id, p_token)))) from r;
$$;
revoke all on function public.pb_can_open(text, text) from public;
grant execute on function public.pb_can_open(text, text) to anon, authenticated;

-- ── 6. the account page: files to download again, pages to open ────────────────────────────────────────────────────
create or replace function public.pb_my_books()
returns jsonb language sql stable security definer set search_path = public as $$
  select case when public.pb_my_email() is null then jsonb_build_object('ok', false, 'reason', 'sign_in')
    else jsonb_build_object('ok', true, 'books', coalesce((
      select jsonb_agg(jsonb_build_object('id', b.id, 'title', p.title, 'bought', b.created_at, 'free', b.kind = 'free',
               'test', b.kind = 'paid' and not b.livemode, 'refunded', b.refunded_at is not null,
               'file', jsonb_array_length(public.pb_product_gives(p.id)->'files') > 0, 'open', public.pb_product_gives(p.id)->'opens'->0->>'url')
             order by b.created_at desc, b.id desc)
      from public.purchases b join public.products p on p.id = b.product_id
      where b.buyer_email = public.pb_my_email()), '[]'::jsonb)) end;
$$;
create or replace function public.pb_my_book_link(p_id bigint)
returns jsonb language plpgsql security definer set search_path = public as $$
declare r public.purchases; v_email text := public.pb_my_email(); v_day integer;
begin
  if v_email is null then return jsonb_build_object('ok', false, 'reason', 'sign_in'); end if;
  select * into r from public.purchases where id = p_id and buyer_email = v_email for update;
  if r.id is null then return jsonb_build_object('ok', false, 'reason', 'not_found'); end if;
  if r.refunded_at is not null then return jsonb_build_object('ok', false, 'reason', 'refunded'); end if;
  if jsonb_array_length(public.pb_product_gives(r.product_id)->'files') = 0 then return jsonb_build_object('ok', false, 'reason', 'no_file'); end if;
  select count(*) into v_day from public.downloads where purchase_id = r.id and ok and created_at > now() - interval '24 hours';
  if v_day >= 10 then return jsonb_build_object('ok', false, 'reason', 'too_many'); end if;
  if r.expires_at <= now() + interval '1 hour' or r.downloads >= r.max_downloads then
    update public.purchases set downloads = 0, expires_at = now() + interval '30 days', updated_at = now() where id = r.id;
  end if;
  return jsonb_build_object('ok', true, 'token', r.token);
end $$;
revoke all on function public.pb_my_books(), public.pb_my_book_link(bigint) from public, anon;
grant execute on function public.pb_my_books(), public.pb_my_book_link(bigint) to authenticated;
