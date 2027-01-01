-- Phase T (1 Jan 2027, her 19:43-19:48): terms follow the NSW public school terms, and the school holidays are
-- teaching weeks.
--   * Term 1 2027 starts on Wed 3 Feb, the students' first day (was Thu 28 Jan, the first staff day), in the defaults
--     used where her settings hold no terms (the dashboard's STUDIO_DEFAULT says the same).
--   * A day between two terms is no longer a day with no lesson: she teaches in the school holidays, and a student who is
--     away is taken off for those weeks on the dashboard (a skip for each week, which pb_sessions already leaves out).
--     pb_day_off now says why only for a closed range ("Christmas break") or a Settings day (public holidays).
-- Nothing else changes. Run after phase R (already run). (Named T: phase S is the Director's private piece pages.). Supabase > SQL Editor > New query > paste all > Run. Safe to run again.
-- Test: _workspace/sql-tests/phaseT-sqltest.mjs.

-- The teacher's terms, Settings days and closed ranges, merged with the defaults. Not callable by families.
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
    select '{"2027-T1":{"start":"2027-02-03","end":"2027-04-09"},"2027-T2":{"start":"2027-04-29","end":"2027-07-02"},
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

-- Why a day has no lesson ('' when it has one): a closed range or a Settings day. Days between terms are lessons (phase T).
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
    '');
$$;

revoke all on function public.pb_studio_off(uuid) from public, anon, authenticated;
revoke all on function public.pb_day_off(jsonb, date) from public, anon, authenticated;

notify pgrst, 'reload schema';
