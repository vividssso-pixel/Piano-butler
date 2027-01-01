-- Phase S (1 Jan 2027, her "비공개 저장소 작업을 지금 하고"): the paid piece pages are no longer public whole.
-- The site carries a shell of each page (piece 1 only) and the full page encrypted (.github/build-site.py, .github/pb_private.py).
-- pb_page_key gives the page's key only to someone pb_can_open lets in (her student's link, the buyer, her own account).
-- The key is HMAC-SHA256(secret, '<id>|<v>'); the secret is in pb_private.page_secret (no role but the owner can read it)
-- and, the same value, in the deploy's GitHub secret PB_PAGE_SECRET. Safe to run again.
-- After running this file, set the secret once (the same value as the GitHub secret), in the SQL Editor:
--   insert into pb_private.page_secret(id, secret) values (1, '<64 hex from: openssl rand -hex 32>')
--     on conflict (id) do update set secret = excluded.secret, set_at = now();
create extension if not exists pgcrypto with schema extensions;
create schema if not exists pb_private;
revoke all on schema pb_private from public;
revoke all on schema pb_private from anon, authenticated;
create table if not exists pb_private.page_secret (
  id int primary key default 1 check (id = 1),
  secret text not null check (secret ~ '^[a-f0-9]{64}$'),
  set_at timestamptz not null default now());
revoke all on pb_private.page_secret from public;
revoke all on pb_private.page_secret from anon, authenticated;

create or replace function public.pb_page_key(p_id text, p_v text, p_token text default null)
returns text language plpgsql stable security definer set search_path = public, extensions as $$
declare s text;
begin
  if p_id is null or p_id !~ '^piece/[a-z0-9-]{1,60}$' or p_v is null or p_v !~ '^[a-f0-9]{16}$' then return null; end if;
  if not coalesce(public.pb_can_open(p_id, p_token), false) then return null; end if;
  select secret into s from pb_private.page_secret where id = 1;
  if s is null then return null; end if;
  return encode(extensions.hmac(convert_to(p_id || '|' || p_v, 'UTF8'), convert_to(s, 'UTF8'), 'sha256'), 'hex');
end $$;
revoke all on function public.pb_page_key(text, text, text) from public;
grant execute on function public.pb_page_key(text, text, text) to anon, authenticated;
