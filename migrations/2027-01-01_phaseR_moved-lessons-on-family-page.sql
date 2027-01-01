-- Phase R: the family's lesson page follows the teacher's calendar (her 1 Jan 2027 "응"; Studio M12)
-- Run ONCE in Supabase > SQL Editor > New query > paste all > Run. Safe to run again. Needs phases F, K and M.
-- Before this, lesson.html listed the lessons from the student's usual day and time only. A lesson moved on the
-- dashboard (this week only, or from a week on, as Confirm does) still showed at the old time, and a request for the
-- new time was refused as 'not_a_lesson'. Now the server works out each real lesson date:
--   * the usual day and time (the second weekly lesson too, when the student has two; fortnightly weeks counted from
--     the start date), then a one-week move or skip for that week, else the latest "from this week on" change;
--   * one-off lessons the teacher added (extra.sched.add).
-- The dashboard's weeks run Sunday to Saturday and are named by their Monday (a Sunday key counts as the next Monday).
-- pb_lesson_info sends them as 'sessions' (the next 75 days); 'lessons' stays as it was. pb_lesson_request accepts
-- exactly those lessons. Closed days are still refused ('closed'); everything else is phase M's.

create or replace function public.pb_norm_wk(d date)
returns date language sql immutable set search_path = public as $$
  select case when d is null then null when extract(dow from d) = 0 then d + 1 else d end;
$$;

create or replace function public.pb_ymd(t text)
returns date language plpgsql immutable set search_path = public as $$
begin
  if t is null or t !~ '^\s*\d{4}-\d{2}-\d{2}' then return null; end if;
  return substring(t from '\d{4}-\d{2}-\d{2}')::date;
exception when others then return null;
end;
$$;

create or replace function public.pb_hhmm(t text)
returns text language plpgsql immutable set search_path = public as $$
begin
  if t is null or t !~ '^\s*\d{1,2}:\d{2}' then return null; end if;
  return to_char(substring(t from '\d{1,2}:\d{2}')::time, 'HH24:MI');
exception when others then return null;
end;
$$;

-- the student's lessons between two Sydney dates, as [{date, time, slot}] (slot 0 = a one-off lesson)
create or replace function public.pb_sessions(p_token text, p_from date, p_to date)
returns jsonb
language plpgsql
stable
security definer
set search_path = public
as $$
declare
  v_link  public.student_links%rowtype;
  v_s     public.students%rowtype;
  v_ex    jsonb;
  v_pw    text;
  v_start date;
  v_sm    date;
  v_wk    date;
  v_slot  int;
  v_day   text;
  v_time  text;
  v_found boolean;
  v_oday  text;
  v_otime text;
  v_idx   int;
  v_date  date;
  v_out   jsonb := '[]'::jsonb;
  v_e     jsonb;
  v_days  text[] := array['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
begin
  if p_token is null or char_length(p_token) < 32 or p_from is null or p_to is null or p_to < p_from or p_to - p_from > 400 then return '[]'::jsonb; end if;
  select * into v_link from public.student_links where token = p_token and active;
  if not found then return '[]'::jsonb; end if;
  select * into v_s from public.students where id = v_link.student_id;
  if not found or public.pb_no_slot(v_s.extra::text) then return '[]'::jsonb; end if;
  begin v_ex := coalesce(nullif(btrim(v_s.extra::text), '')::jsonb, '{}'::jsonb); exception when others then v_ex := '{}'::jsonb; end;
  if jsonb_typeof(v_ex) <> 'object' then v_ex := '{}'::jsonb; end if;
  v_pw := coalesce(v_ex ->> 'lessonsPerWeek', '1');
  v_start := case when (v_ex ->> 'startDate') ~ '^\d{4}-\d{2}-\d{2}$' then (v_ex ->> 'startDate')::date end;
  v_sm := case when v_start is null then null else v_start - ((extract(dow from v_start)::int + 6) % 7) end;   -- Monday of the start week
  v_wk := p_from - extract(dow from p_from)::int + 1;   -- the Monday naming the Sunday-to-Saturday week of p_from
  while v_wk - 1 <= p_to loop
    for v_slot in 1..2 loop
      continue when v_slot = 2 and v_pw <> '2';
      v_day  := case when v_slot = 1 then v_s.lesson_day else v_s.lesson_day2 end;
      v_time := case when v_slot = 1 then v_s.lesson_time else v_s.lesson_time2 end;
      continue when coalesce(v_day, '') = '';
      continue when v_slot = 1 and v_pw = 'fortnightly' and v_sm is not null and (((v_wk - v_sm) / 7) % 2) <> 0;
      -- a move or skip for this week only, else the latest change "from this week on"
      v_found := false;
      select o.day, o.time::text into v_oday, v_otime from public.lesson_overrides o
       where o.student_id = v_s.id and o.slot_idx::text = v_slot::text and o.week_key is not null
         and public.pb_norm_wk(public.pb_ymd(o.week_key::text)) = v_wk
       order by o.id desc limit 1;
      v_found := found;
      if not v_found then
        select o.day, o.time::text into v_oday, v_otime from public.lesson_overrides o
         where o.student_id = v_s.id and o.slot_idx::text = v_slot::text and o.week_key is null and o.from_week is not null
           and public.pb_norm_wk(public.pb_ymd(o.from_week::text)) <= v_wk
         order by public.pb_norm_wk(public.pb_ymd(o.from_week::text)) desc, o.id desc limit 1;
        v_found := found;
      end if;
      if v_found then
        continue when v_oday = '__skip__';
        v_day := v_oday; v_time := v_otime;
      end if;
      v_idx := array_position(v_days, v_day);
      continue when v_idx is null or public.pb_hhmm(v_time) is null;
      v_date := v_wk - 1 + (v_idx - 1);
      if v_date between p_from and p_to then
        v_out := v_out || jsonb_build_array(jsonb_build_object('date', to_char(v_date, 'YYYY-MM-DD'), 'time', public.pb_hhmm(v_time), 'slot', v_slot));
      end if;
    end loop;
    v_wk := v_wk + 7;
  end loop;
  -- one-off lessons she added on the dashboard
  if jsonb_typeof(v_ex -> 'sched') = 'object' and jsonb_typeof(v_ex -> 'sched' -> 'add') = 'array' then
    for v_e in select e from jsonb_array_elements(v_ex -> 'sched' -> 'add') e loop
      continue when jsonb_typeof(v_e) <> 'object' or coalesce(v_e ->> 'date', '') !~ '^\d{4}-\d{2}-\d{2}$' or public.pb_hhmm(v_e ->> 'time') is null;
      continue when (v_e ->> 'date')::date < p_from or (v_e ->> 'date')::date > p_to;
      v_out := v_out || jsonb_build_array(jsonb_build_object('date', v_e ->> 'date', 'time', public.pb_hhmm(v_e ->> 'time'), 'slot', 0));
    end loop;
  end if;
  return coalesce((select jsonb_agg(x order by x ->> 'date', x ->> 'time') from jsonb_array_elements(v_out) x), '[]'::jsonb);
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
    'sessions',     public.pb_sessions(p_token, (now() at time zone 'Australia/Sydney')::date, (now() at time zone 'Australia/Sydney')::date + 75),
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
  v_time  := to_char(v_local, 'HH24:MI');
  -- Phase R: one of the student's real lessons that day (moves, changes from a week on and one-offs counted)
  if not exists (select 1 from jsonb_array_elements(public.pb_sessions(p_token, v_local::date, v_local::date)) e
                  where e ->> 'date' = to_char(v_local::date, 'YYYY-MM-DD') and e ->> 'time' = v_time) then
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

revoke all on function public.pb_norm_wk(date) from public, anon, authenticated;
revoke all on function public.pb_hhmm(text) from public, anon, authenticated;
revoke all on function public.pb_ymd(text) from public, anon, authenticated;
revoke all on function public.pb_sessions(text, date, date) from public, anon, authenticated;
revoke all on function public.pb_lesson_info(text) from public;
revoke all on function public.pb_lesson_request(text, timestamptz, text, text) from public;
grant execute on function public.pb_lesson_info(text) to anon, authenticated;
grant execute on function public.pb_lesson_request(text, timestamptz, text, text) to anon, authenticated;

notify pgrst, 'reload schema';
