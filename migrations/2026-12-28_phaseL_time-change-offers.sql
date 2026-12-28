-- Phase L: long-term lesson time changes (her studio, 28 Dec 2026, her 21:20-21:23)
-- Run ONCE in Supabase > SQL Editor > New query > paste all > Run. Safe to run again. Needs phases A1, F and H.
-- 1. "Times that suit you" can say FROM WHEN the family wants the new time (avail.from, a date). It is a request,
--    not a booking: no time is guaranteed.
-- 2. The teacher can OFFER a time (day, time, from a date) when one is free. The family sees it on their lesson page and
--    answers Yes or No; the teacher sees the answer on her Today tab.
-- Creates: table time_offers (+ row level security), pb_offer_get(token), pb_offer_answer(token, id, yes).
-- Replaces: pb_avail_clean (keeps 'from' as well; everything else exactly as phase H).
-- Parents never read tables directly; they only have the student's secret link.

-- 1. the family's times: also keep 'from' (a real date 'YYYY-MM-DD', or none)
create or replace function public.pb_avail_clean(p jsonb)
returns jsonb
language plpgsql
immutable
set search_path = public
as $$
declare
  v_cells jsonb;
  v_pref  jsonb := '[]'::jsonb;
  v_note  text;
  v_from  text := '';
  v_e     jsonb;
  re_day  constant text := '^(Sunday|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday)$';
  re_hm   constant text := '^([01][0-9]|2[0-3]):[0-5][0-9]$';
begin
  if p is null or jsonb_typeof(p) <> 'object' then return null; end if;
  if p ? 'cells' and jsonb_typeof(p->'cells') <> 'array' then return null; end if;
  if p ? 'pref' and jsonb_typeof(p->'pref') <> 'array' then return null; end if;
  if jsonb_array_length(coalesce(p->'cells', '[]'::jsonb)) > 336 or jsonb_array_length(coalesce(p->'pref', '[]'::jsonb)) > 3 then
    return null;
  end if;
  select coalesce(jsonb_agg(c order by c), '[]'::jsonb) into v_cells
  from (select distinct e #>> '{}' as c
        from jsonb_array_elements(coalesce(p->'cells', '[]'::jsonb)) e
        where jsonb_typeof(e) = 'string'
          and (e #>> '{}') ~ '^(Sunday|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday) ([01][0-9]|2[0-3]):(00|30)$') x;
  for v_e in select * from jsonb_array_elements(coalesce(p->'pref', '[]'::jsonb)) loop
    if jsonb_typeof(v_e) = 'object' and jsonb_typeof(v_e->'day') = 'string' and jsonb_typeof(v_e->'time') = 'string'
       and (v_e->>'day') ~ re_day and (v_e->>'time') ~ re_hm then
      v_pref := v_pref || jsonb_build_array(jsonb_build_object('day', v_e->>'day', 'time', v_e->>'time'));
    end if;
  end loop;
  if p ? 'note' and jsonb_typeof(p->'note') = 'string' then v_note := btrim(p->>'note'); end if;
  if v_note is not null and char_length(v_note) > 300 then return null; end if;
  -- phase L: from when (a real calendar date; anything else is dropped)
  if jsonb_typeof(p->'from') = 'string' and (p->>'from') ~ '^\d{4}-\d{2}-\d{2}$' then
    begin v_from := to_char((p->>'from')::date, 'YYYY-MM-DD'); exception when others then v_from := ''; end;
    if v_from <> (p->>'from') then v_from := ''; end if;
  end if;
  return jsonb_build_object('cells', v_cells, 'pref', v_pref, 'note', coalesce(v_note, ''), 'from', v_from);
end;
$$;

-- 2. the teacher's offers
do $$
declare idtype text;
begin
  select format_type(a.atttypid, a.atttypmod) into idtype
  from pg_attribute a
  where a.attrelid = 'public.students'::regclass and a.attname = 'id' and not a.attisdropped;
  if idtype is null then raise exception 'public.students.id was not found'; end if;
  execute format($f$
    create table if not exists public.time_offers (
      id           bigint generated always as identity primary key,
      student_id   %s not null references public.students(id) on delete cascade,
      teacher_id   uuid not null default auth.uid() references auth.users(id) on delete cascade,
      day          text not null check (day in ('Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday')),
      time         text not null check (time ~ '^([01][0-9]|2[0-3]):[0-5][0-9]$'),
      minutes      int check (minutes is null or minutes between 10 and 180),
      from_date    date not null,
      note         text check (note is null or char_length(note) <= 300),
      status       text not null default 'sent' check (status in ('sent','yes','no','withdrawn')),
      answered_at  timestamptz,
      done         boolean not null default false,
      created_at   timestamptz not null default now()
    )$f$, idtype);
end $$;

create index if not exists time_offers_teacher on public.time_offers (teacher_id, created_at desc);
create index if not exists time_offers_student on public.time_offers (student_id, created_at desc);

alter table public.time_offers enable row level security;
revoke all on public.time_offers from anon;

drop policy if exists time_offers_select on public.time_offers;
drop policy if exists time_offers_insert on public.time_offers;
drop policy if exists time_offers_update on public.time_offers;
drop policy if exists time_offers_delete on public.time_offers;

-- The teacher offers times to her own students only, and sees, updates (withdraw, done) and deletes her own offers.
-- Only pb_offer_answer (the family) writes Yes or No.
create policy time_offers_select on public.time_offers
  for select to authenticated using (teacher_id = auth.uid());
create policy time_offers_insert on public.time_offers
  for insert to authenticated with check (teacher_id = auth.uid() and status = 'sent' and answered_at is null
    and exists (select 1 from public.students s where s.id = student_id and s.user_id = auth.uid()));
create policy time_offers_update on public.time_offers
  for update to authenticated using (teacher_id = auth.uid())
  with check (teacher_id = auth.uid() and exists (select 1 from public.students s where s.id = student_id and s.user_id = auth.uid()));
create policy time_offers_delete on public.time_offers
  for delete to authenticated using (teacher_id = auth.uid());

-- What the family's page shows: the open offer(s) and the answers of the last 30 days. Nothing else.
create or replace function public.pb_offer_get(p_token text)
returns jsonb
language plpgsql
stable
security definer
set search_path = public
as $$
declare v_link public.student_links%rowtype; v_out jsonb;
begin
  if p_token is null or char_length(p_token) < 32 then return jsonb_build_object('ok', false, 'reason', 'link'); end if;
  select * into v_link from public.student_links where token = p_token and active;
  if not found then return jsonb_build_object('ok', false, 'reason', 'link'); end if;
  select coalesce(jsonb_agg(jsonb_build_object('id', o.id, 'day', o.day, 'time', o.time, 'minutes', o.minutes,
           'from', to_char(o.from_date, 'YYYY-MM-DD'), 'note', coalesce(o.note, ''), 'status', o.status, 'answered_at', o.answered_at)
           order by o.created_at desc), '[]'::jsonb)
    into v_out
  from public.time_offers o
  where o.student_id = v_link.student_id and o.teacher_id = v_link.teacher_id
    and (o.status = 'sent' or (o.status in ('yes','no') and o.answered_at > now() - interval '30 days'));
  return jsonb_build_object('ok', true, 'offers', v_out);
end;
$$;

-- The family answers an open offer once: Yes or No.
create or replace function public.pb_offer_answer(p_token text, p_id bigint, p_yes boolean)
returns jsonb
language plpgsql
security definer
set search_path = public
as $$
declare v_link public.student_links%rowtype; v_o public.time_offers%rowtype;
begin
  if p_token is null or char_length(p_token) < 32 then return jsonb_build_object('ok', false, 'reason', 'link'); end if;
  select * into v_link from public.student_links where token = p_token and active;
  if not found then return jsonb_build_object('ok', false, 'reason', 'link'); end if;
  if p_yes is null then return jsonb_build_object('ok', false, 'reason', 'value'); end if;
  select * into v_o from public.time_offers where id = p_id and student_id = v_link.student_id and teacher_id = v_link.teacher_id for update;
  if not found then return jsonb_build_object('ok', false, 'reason', 'offer'); end if;
  if v_o.status <> 'sent' then return jsonb_build_object('ok', false, 'reason', 'answered', 'status', v_o.status); end if;
  update public.time_offers set status = case when p_yes then 'yes' else 'no' end, answered_at = now(), done = false where id = v_o.id;
  return jsonb_build_object('ok', true, 'status', case when p_yes then 'yes' else 'no' end);
end;
$$;

revoke all on function public.pb_avail_clean(jsonb) from public;
revoke all on function public.pb_offer_get(text) from public;
revoke all on function public.pb_offer_answer(text, bigint, boolean) from public;
grant execute on function public.pb_offer_get(text) to anon, authenticated;
grant execute on function public.pb_offer_answer(text, bigint, boolean) to anon, authenticated;

notify pgrst, 'reload schema';
