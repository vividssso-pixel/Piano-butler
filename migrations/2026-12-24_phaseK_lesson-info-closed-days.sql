-- Phase K (24 Dec 2026): the parents' lesson page knows the studio's terms and closed days.
-- Before: lesson.html listed the usual weekday for the next weeks and never looked at terms, public holidays or the
-- Close days on the Schedule, so a family was offered lessons in the holidays (found 22 Dec; Close days 6-27 Jan 2027
-- set 23 Dec). Now:
--   pb_lesson_info(token)   also sends `off`: the terms (start, end), the days with no lesson (Settings) and the closed
--                           ranges (from, to, label), read from the teacher's own settings. Only these dates and labels
--                           leave the account: no business name, ABN, bank details or fees.
--   pb_lesson_request(...)  refuses a lesson on a day with no lesson (reason 'closed').
-- The same rule as the dashboard's Schedule (teacher-dashboard.html stOffWhy): a day in a closed range, a day in the
-- Settings list, or a day on or after the first term's first day that is in no term. The dashboard's defaults are used
-- where the settings hold none (its STUDIO_DEFAULT: the 2027 terms and public holidays).
-- Also carries phase I (one lesson a week sends [obj], not [obj, null]); phase I need not be run first.
-- Run in Supabase > SQL Editor > New query (name it "K closed days") > paste all > Run. Safe to run again.
-- Run phaseA1 and phaseF first (you already did). Test first: _workspace/sql-tests/phaseK-sqltest.mjs.

-- The teacher's terms, Settings days and closed ranges, merged with the dashboard's defaults. Not callable by families.
create or replace function public.pb_studio_off(p_teacher uuid)
returns jsonb
language sql
stable
security definer
set search_path = public
as $$
  with m as (
    select coalesce(u.raw_user_meta_data -> 'studio', '{}'::jsonb) as st
    from auth.users u where u.id = p_teacher
  ), d as (
    select '{"2027-T1":{"start":"2027-01-28","end":"2027-04-09"},"2027-T2":{"start":"2027-04-29","end":"2027-07-02"},
             "2027-T3":{"start":"2027-07-20","end":"2027-09-24"},"2027-T4":{"start":"2027-10-11","end":"2027-12-17"}}'::jsonb as terms,
           '["2027-03-26","2027-03-27","2027-03-29","2027-04-26","2027-06-14","2027-10-04"]'::jsonb as holidays
  ), s as (
    select d.terms || case when jsonb_typeof(m.st -> 'terms') = 'object' then m.st -> 'terms' else '{}'::jsonb end as terms,
           case when jsonb_typeof(m.st -> 'holidays') = 'array' then m.st -> 'holidays' else d.holidays end as holidays,
           case when jsonb_typeof(m.st -> 'closed') = 'array' then m.st -> 'closed' else '[]'::jsonb end as closed
    from d left join m on true
  )
  select jsonb_build_object(
    'terms', coalesce((select jsonb_agg(jsonb_build_object('start', t.value ->> 'start', 'end', t.value ->> 'end') order by t.value ->> 'start')
                       from s, jsonb_each(s.terms) t
                       where jsonb_typeof(t.value) = 'object'
                         and (t.value ->> 'start') ~ '^\d{4}-\d{2}-\d{2}$' and (t.value ->> 'end') ~ '^\d{4}-\d{2}-\d{2}$'
                         and t.value ->> 'end' >= t.value ->> 'start'), '[]'::jsonb),
    'days',  coalesce((select jsonb_agg(h.value order by h.value)
                       from s, jsonb_array_elements_text(s.holidays) h
                       where h.value ~ '^\d{4}-\d{2}-\d{2}$'), '[]'::jsonb),
    'closed', coalesce((select jsonb_agg(jsonb_build_object(
                          'from', c.value ->> 'from',
                          'to', case when (c.value ->> 'to') ~ '^\d{4}-\d{2}-\d{2}$' and c.value ->> 'to' >= c.value ->> 'from'
                                     then c.value ->> 'to' else c.value ->> 'from' end,
                          'label', left(coalesce(c.value ->> 'label', ''), 60)) order by c.value ->> 'from')
                       from s, jsonb_array_elements(s.closed) c
                       where jsonb_typeof(c.value) = 'object' and (c.value ->> 'from') ~ '^\d{4}-\d{2}-\d{2}$'), '[]'::jsonb)
  )
  from s;
$$;

-- Why a day has no lesson ('' when it has one): the dashboard's rule.
create or replace function public.pb_day_off(p_off jsonb, p_day date)
returns text
language sql
immutable
set search_path = public
as $$
  select coalesce(
    (select case when c ->> 'label' <> '' then c ->> 'label' else 'Closed' end
       from jsonb_array_elements(p_off -> 'closed') c
      where p_day between (c ->> 'from')::date and (c ->> 'to')::date limit 1),
    (select 'No lesson' from jsonb_array_elements_text(p_off -> 'days') h where h::date = p_day limit 1),
    (select 'Holidays'
       where jsonb_array_length(p_off -> 'terms') > 0
         and p_day >= (select min((t ->> 'start')::date) from jsonb_array_elements(p_off -> 'terms') t)
         and not exists (select 1 from jsonb_array_elements(p_off -> 'terms') t
                          where p_day between (t ->> 'start')::date and (t ->> 'end')::date)),
    '');
$$;

-- What the parents' page asks first: the first name, the usual lesson times, the days with no lesson, and the policy.
create or replace function public.pb_lesson_info(p_token text)
returns jsonb
language sql
stable
security definer
set search_path = public
as $$
  select jsonb_build_object(
    'name',         l.display_name,
    'lessons',      coalesce((
                      select jsonb_agg(jsonb_strip_nulls(x) order by n)
                      from jsonb_array_elements(jsonb_build_array(
                             jsonb_build_object('day', s.lesson_day, 'time', s.lesson_time),
                             case when coalesce(s.lesson_day2, '') <> '' and coalesce(s.lesson_time2, '') <> ''
                                  then jsonb_build_object('day', s.lesson_day2, 'time', s.lesson_time2) end))
                           with ordinality as e(x, n)
                      where jsonb_typeof(x) = 'object'), '[]'::jsonb),
    'minutes',      coalesce(s.lesson_dur, 45),
    'notice_hours', 48,
    'time_zone',    'Australia/Sydney',
    'server_time',  now(),
    'off',          public.pb_studio_off(l.teacher_id)
  )
  from public.student_links l
  join public.students s on s.id = l.student_id
  where char_length(p_token) >= 32 and l.token = p_token and l.active
  limit 1;
$$;

-- Records one request (phase F) and now refuses a day with no lesson.
create or replace function public.pb_lesson_request(p_token text, p_lesson_at timestamptz, p_kind text, p_note text)
returns jsonb
language plpgsql
security definer
set search_path = public
as $$
declare
  v_link  public.student_links%rowtype;
  v_s     public.students%rowtype;
  v_local timestamp;
  v_day   text;
  v_time  text;
  v_hours numeric;
  v_n     integer;
begin
  if p_token is null or char_length(p_token) < 32 then return jsonb_build_object('ok', false, 'reason', 'link'); end if;
  select * into v_link from public.student_links where token = p_token and active;
  if not found then return jsonb_build_object('ok', false, 'reason', 'link'); end if;
  select * into v_s from public.students where id = v_link.student_id;
  if p_kind is null or p_kind not in ('online','move','miss') then return jsonb_build_object('ok', false, 'reason', 'kind'); end if;
  if p_note is not null and char_length(p_note) > 500 then return jsonb_build_object('ok', false, 'reason', 'note'); end if;
  if p_lesson_at is null or p_lesson_at <= now() or p_lesson_at > now() + interval '60 days' then
    return jsonb_build_object('ok', false, 'reason', 'date');
  end if;
  v_local := p_lesson_at at time zone 'Australia/Sydney';
  v_day   := to_char(v_local, 'FMDay');
  v_time  := to_char(v_local, 'HH24:MI');
  if not ((v_day = v_s.lesson_day and v_time = v_s.lesson_time)
          or (coalesce(v_s.lesson_day2, '') <> '' and v_day = v_s.lesson_day2 and v_time = v_s.lesson_time2)) then
    return jsonb_build_object('ok', false, 'reason', 'not_a_lesson');
  end if;
  if public.pb_day_off(public.pb_studio_off(v_link.teacher_id), v_local::date) <> '' then
    return jsonb_build_object('ok', false, 'reason', 'closed');
  end if;
  select count(*) into v_n from public.lesson_requests
   where student_id = v_link.student_id and created_at > now() - interval '1 day';
  if v_n >= 10 then return jsonb_build_object('ok', false, 'reason', 'too_many'); end if;
  v_hours := round(extract(epoch from (p_lesson_at - now())) / 3600.0, 1);
  insert into public.lesson_requests (student_id, teacher_id, lesson_at, kind, hours_before, in_time, note)
  values (v_link.student_id, v_link.teacher_id, p_lesson_at, p_kind, v_hours, v_hours >= 48, nullif(btrim(p_note), ''));
  return jsonb_build_object('ok', true, 'in_time', v_hours >= 48, 'hours_before', v_hours);
end;
$$;

revoke all on function public.pb_studio_off(uuid) from public, anon, authenticated;
revoke all on function public.pb_day_off(jsonb, date) from public, anon, authenticated;
revoke all on function public.pb_lesson_info(text) from public;
revoke all on function public.pb_lesson_request(text, timestamptz, text, text) from public;
grant execute on function public.pb_lesson_info(text) to anon, authenticated;
grant execute on function public.pb_lesson_request(text, timestamptz, text, text) to anon, authenticated;

notify pgrst, 'reload schema';
