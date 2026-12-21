-- Phase I (optional, prepared 21 Dec 2026): pb_lesson_info no longer sends a null for a student with ONE lesson a week.
-- Found live 21 Dec: phaseF built 'lessons' as jsonb_strip_nulls(jsonb_build_array(first, CASE ... END)); jsonb_strip_nulls
-- does not remove null ARRAY elements, so a one-lesson student got [ {...}, null ] and lesson.html drew a blank page.
-- lesson.html now skips nulls itself (Studio commit of 21 Dec), so this is NOT needed for the page to work; it makes the
-- data clean for any other reader. Test first: _workspace/sql-tests/phaseI-sqltest.mjs.
-- Run in Supabase > SQL Editor > New query (name it "I lesson info one lesson") > paste all > Run. Safe to run again.
-- Run phaseA1 and phaseF first (you already did).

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
    'server_time',  now()
  )
  from public.student_links l
  join public.students s on s.id = l.student_id
  where char_length(p_token) >= 32 and l.token = p_token and l.active
  limit 1;
$$;

revoke all on function public.pb_lesson_info(text) from public;
grant execute on function public.pb_lesson_info(text) to anon, authenticated;
