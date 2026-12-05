-- Phase F: lesson change requests from parents (her studio, 4 Dec 2026)
-- Run ONCE in Supabase > SQL Editor > New query > paste all > Run. Safe to run again.
-- Creates: table lesson_requests, its row level security, and two functions for the parents' page:
--   pb_lesson_info(token)                       the student's first name and usual lesson times, and the policy
--   pb_lesson_request(token, lesson_at, kind, note)   records a request; the server decides "in time" itself
-- Does not change any existing table. Parents never read tables directly; they only have the student's secret link.
-- Studio policy (her words, 4 Dec): changes and cancellations need 2 days' notice. With less, the full fee applies and
-- there is no make-up; the lesson can still be online at the usual time.

do $$
declare idtype text;
begin
  select format_type(a.atttypid, a.atttypmod) into idtype
  from pg_attribute a
  where a.attrelid = 'public.students'::regclass and a.attname = 'id' and not a.attisdropped;
  if idtype is null then
    raise exception 'public.students.id was not found';
  end if;
  execute format($f$
    create table if not exists public.lesson_requests (
      id            bigint generated always as identity primary key,
      student_id    %s not null references public.students(id) on delete cascade,
      teacher_id    uuid not null references auth.users(id) on delete cascade,
      lesson_at     timestamptz not null,
      kind          text not null check (kind in ('online','move','miss')),
      hours_before  numeric(6,1) not null,
      in_time       boolean not null,
      note          text check (note is null or char_length(note) <= 500),
      status        text not null default 'new' check (status in ('new','done')),
      teacher_note  text check (teacher_note is null or char_length(teacher_note) <= 500),
      created_at    timestamptz not null default now()
    )$f$, idtype);
end $$;

create index if not exists lesson_requests_teacher on public.lesson_requests (teacher_id, created_at desc);

alter table public.lesson_requests enable row level security;
revoke all on public.lesson_requests from anon;

drop policy if exists lesson_requests_select on public.lesson_requests;
drop policy if exists lesson_requests_update on public.lesson_requests;
drop policy if exists lesson_requests_delete on public.lesson_requests;

-- The teacher sees, marks done and deletes her own requests. Nobody inserts directly: only pb_lesson_request does.
create policy lesson_requests_select on public.lesson_requests
  for select to authenticated using (teacher_id = auth.uid());
create policy lesson_requests_update on public.lesson_requests
  for update to authenticated using (teacher_id = auth.uid()) with check (teacher_id = auth.uid());
create policy lesson_requests_delete on public.lesson_requests
  for delete to authenticated using (teacher_id = auth.uid());

-- What the parents' page asks first: the first name on the link, the usual lesson times, and the policy.
create or replace function public.pb_lesson_info(p_token text)
returns jsonb
language sql
stable
security definer
set search_path = public
as $$
  select jsonb_build_object(
    'name',         l.display_name,
    'lessons',      jsonb_strip_nulls(jsonb_build_array(
                      jsonb_build_object('day', s.lesson_day, 'time', s.lesson_time),
                      case when coalesce(s.lesson_day2, '') <> '' and coalesce(s.lesson_time2, '') <> ''
                           then jsonb_build_object('day', s.lesson_day2, 'time', s.lesson_time2) end)),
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

-- Records one request. The server works out the hours before the lesson and whether that is in time,
-- and checks the lesson really is one of the student's usual lesson times.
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
  select count(*) into v_n from public.lesson_requests
   where student_id = v_link.student_id and created_at > now() - interval '1 day';
  if v_n >= 10 then return jsonb_build_object('ok', false, 'reason', 'too_many'); end if;
  v_hours := round(extract(epoch from (p_lesson_at - now())) / 3600.0, 1);
  insert into public.lesson_requests (student_id, teacher_id, lesson_at, kind, hours_before, in_time, note)
  values (v_link.student_id, v_link.teacher_id, p_lesson_at, p_kind, v_hours, v_hours >= 48, nullif(btrim(p_note), ''));
  return jsonb_build_object('ok', true, 'in_time', v_hours >= 48, 'hours_before', v_hours);
end;
$$;

revoke all on function public.pb_lesson_info(text) from public;
revoke all on function public.pb_lesson_request(text, timestamptz, text, text) from public;
grant execute on function public.pb_lesson_info(text) to anon, authenticated;
grant execute on function public.pb_lesson_request(text, timestamptz, text, text) to anon, authenticated;

notify pgrst, 'reload schema';
