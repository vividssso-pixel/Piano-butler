-- Phase O: "My books" on the account page (Director room, 31 Dec 2026; her 30 Dec 23:47-23:51: one sign-in for the whole site, email only, no password).
-- Run AFTER Phase N, once, in Supabase > SQL Editor > New query > paste all > Run. Safe to run again. Changes no table.
--
-- A purchase belongs to the EMAIL it was paid with (Phase N). Whoever is signed in with that confirmed email sees it here and can download it again, for good.
--   pb_my_books()        signed in: my purchases (title, date, test or not, refunded or not). Never anybody else's, never a token or a file path.
--   pb_my_book_link(id)  signed in: the download token of ONE of my purchases, for buy/success.html?t=...
--                        If its 30 days or 10 downloads have run out, they start again; at most 10 downloads in any 24 hours.

create or replace function public.pb_my_books()
returns jsonb language sql stable security definer set search_path = public as $$
  select case when public.pb_my_email() is null then jsonb_build_object('ok', false, 'reason', 'sign_in')
    else jsonb_build_object('ok', true, 'books', coalesce((
      select jsonb_agg(jsonb_build_object('id', b.id, 'title', p.title, 'bought', b.created_at, 'free', b.kind = 'free',
               'test', b.kind = 'paid' and not b.livemode, 'refunded', b.refunded_at is not null, 'file', p.file_path is not null)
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
  if not exists (select 1 from public.products where id = r.product_id and file_path is not null) then
    return jsonb_build_object('ok', false, 'reason', 'no_file'); end if;
  select count(*) into v_day from public.downloads where purchase_id = r.id and ok and created_at > now() - interval '24 hours';
  if v_day >= 10 then return jsonb_build_object('ok', false, 'reason', 'too_many'); end if;
  if r.expires_at <= now() + interval '1 hour' or r.downloads >= r.max_downloads then
    update public.purchases set downloads = 0, expires_at = now() + interval '30 days', updated_at = now() where id = r.id;
  end if;
  return jsonb_build_object('ok', true, 'token', r.token);
end $$;

revoke all on function public.pb_my_books(), public.pb_my_book_link(bigint) from public, anon;
grant execute on function public.pb_my_books(), public.pb_my_book_link(bigint) to authenticated;
