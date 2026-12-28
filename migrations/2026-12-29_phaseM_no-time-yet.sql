-- Phase M: a family whose child has no lesson time yet (her 29 Dec 2026 00:23; Studio M3)
-- Run ONCE in Supabase > SQL Editor > New query > paste all > Run. Safe to run again. Needs phase K.
-- A student with no lesson time yet ("Waiting": students.extra.noSlot = true) keeps Monday 16:00 in the table's columns.
-- Before this, their lesson page listed those Mondays. Now pb_lesson_info sends no lessons and no_slot = true (the page
-- shows only "Times that suit you" and any time she offers), and pb_lesson_request refuses with reason 'no_time'.
-- Everything else is phase K's, unchanged.

-- true when the student's extra says noSlot (extra may be text or jsonb; anything unreadable counts as false)
create or replace function public.pb_no_slot(p_extra text)
returns boolean
language plpgsql
immutable
set search_path = public
as $$
begin
  if p_extra is null or btrim(p_extra) = '' then return false; end if;
  return coalesce((p_extra::jsonb ->> 'noSlot') = 'true', false);
exception when others then return false;
end;
$$;

create or replace function public.pb_lesson_info(p_token text)
returns jsonb
language sql
stable
security definer
set search_path = public
as $$
  select jsonb_build_object(
    'name',         l.display_name,
    'lessons',      case when public.pb_no_slot(s.extra::text) then '[]'::jsonb else coalesce((
                      select jsonb_agg(jsonb_strip_nulls(x) order by n)
                      from jsonb_array_elements(jsonb_build_array(
                             jsonb_build_object('day', s.lesson_day, 'time', s.lesson_time),
                             case when coalesce(s.lesson_day2, '') <> '' and coalesce(s.lesson_time2, '') <> ''
                                  then jsonb_build_object('day', s.lesson_day2, 'time', s.lesson_time2) end))
                           with ordinality as e(x, n)
                      where jsonb_typeof(x) = 'object'), '[]'::jsonb) end,
    'no_slot',      public.pb_no_slot(s.extra::text),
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
  if public.pb_no_slot(v_s.extra::text) then return jsonb_build_object('ok', false, 'reason', 'no_time'); end if;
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

revoke all on function public.pb_no_slot(text) from public, anon, authenticated;
revoke all on function public.pb_lesson_info(text) from public;
revoke all on function public.pb_lesson_request(text, timestamptz, text, text) from public;
grant execute on function public.pb_lesson_info(text) to anon, authenticated;
grant execute on function public.pb_lesson_request(text, timestamptz, text, text) to anon, authenticated;

notify pgrst, 'reload schema';
