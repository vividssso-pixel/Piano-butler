-- Phase H: families mark the times they can come, on their own lesson page (Studio F13, "fitting times" part B;
-- her 12 Dec 22:00: "families mark THEIR available times; her own schedule is never shown").
-- Run ONCE in Supabase > SQL Editor > New query (name it "H family times") > paste all > Run. Safe to run again.
-- Run phaseA1 and phaseF first (you already did).
--
-- Creates:
--   table student_avail          one row per student: the times the family can come, as the family last saved them
--                                { cells: ["Tuesday 16:00", ...] (30-minute cells), pref: [{ day, time }] (up to 3), note }
--   pb_avail_get(token)          the family's own saved times (or, if they never saved, the times the teacher marked
--                                for them on the dashboard), and nothing else: no timetable, no other student
--   pb_save_avail(token, avail)  saves them; the server checks every cell, keeps only what it understands, at most 20 saves a day
-- Does not change any existing table. Families never read tables; they only have the student's secret link.
-- The teacher reads student_avail on the dashboard (her own students only, row level security); only pb_save_avail writes it.
-- Kept in its own table, not in students.extra, so that saving a student on the dashboard can never overwrite what a family
-- has just sent.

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
    create table if not exists public.student_avail (
      student_id  %s primary key references public.students(id) on delete cascade,
      teacher_id  uuid not null references auth.users(id) on delete cascade,
      avail       jsonb not null,
      save_day    date not null default (now() at time zone 'Australia/Sydney')::date,
      save_n      integer not null default 0,
      updated_at  timestamptz not null default now()
    )$f$, idtype);
end $$;

create index if not exists student_avail_teacher on public.student_avail (teacher_id);

alter table public.student_avail enable row level security;
revoke all on public.student_avail from anon;

drop policy if exists student_avail_select on public.student_avail;
drop policy if exists student_avail_delete on public.student_avail;

-- The teacher sees and may delete her own students' rows. Nobody inserts or updates directly: only pb_save_avail does.
create policy student_avail_select on public.student_avail
  for select to authenticated using (teacher_id = auth.uid());
create policy student_avail_delete on public.student_avail
  for delete to authenticated using (teacher_id = auth.uid());

-- Keeps only well-formed cells and preferred times; returns null if the value is not usable at all.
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
  return jsonb_build_object('cells', v_cells, 'pref', v_pref, 'note', coalesce(v_note, ''));
end;
$$;

-- What the family's page shows: their own saved times, or the teacher's marking for them, cleaned. Nothing else.
create or replace function public.pb_avail_get(p_token text)
returns jsonb
language plpgsql
stable
security definer
set search_path = public
as $$
declare
  v_link  public.student_links%rowtype;
  v_row   public.student_avail%rowtype;
  v_extra jsonb;
begin
  if p_token is null or char_length(p_token) < 32 then return jsonb_build_object('ok', false, 'reason', 'link'); end if;
  select * into v_link from public.student_links where token = p_token and active;
  if not found then return jsonb_build_object('ok', false, 'reason', 'link'); end if;
  select * into v_row from public.student_avail where student_id = v_link.student_id;
  if found then
    return jsonb_build_object('ok', true, 'from', 'family', 'at', v_row.updated_at, 'avail', public.pb_avail_clean(v_row.avail));
  end if;
  begin
    select (s.extra::text)::jsonb -> 'avail' into v_extra from public.students s where s.id = v_link.student_id;
  exception when others then
    v_extra := null;
  end;
  return jsonb_build_object('ok', true, 'from', case when public.pb_avail_clean(v_extra) is null then 'none' else 'teacher' end,
                            'avail', public.pb_avail_clean(v_extra));
end;
$$;

-- Saves the family's times. The server cleans the value itself; at most 20 saves a day for one link.
create or replace function public.pb_save_avail(p_token text, p_avail jsonb)
returns jsonb
language plpgsql
security definer
set search_path = public
as $$
declare
  v_link  public.student_links%rowtype;
  v_clean jsonb;
  v_today date := (now() at time zone 'Australia/Sydney')::date;
  v_row   public.student_avail%rowtype;
  v_at    timestamptz;
begin
  if p_token is null or char_length(p_token) < 32 then return jsonb_build_object('ok', false, 'reason', 'link'); end if;
  select * into v_link from public.student_links where token = p_token and active;
  if not found then return jsonb_build_object('ok', false, 'reason', 'link'); end if;
  if p_avail is not null and jsonb_typeof(p_avail) = 'object' and jsonb_typeof(p_avail->'note') = 'string'
     and char_length(btrim(p_avail->>'note')) > 300 then
    return jsonb_build_object('ok', false, 'reason', 'note');
  end if;
  v_clean := public.pb_avail_clean(p_avail);
  if v_clean is null then return jsonb_build_object('ok', false, 'reason', 'value'); end if;
  select * into v_row from public.student_avail where student_id = v_link.student_id for update;
  if found and v_row.save_day = v_today and v_row.save_n >= 20 then
    return jsonb_build_object('ok', false, 'reason', 'too_many');
  end if;
  insert into public.student_avail as a (student_id, teacher_id, avail, save_day, save_n, updated_at)
  values (v_link.student_id, v_link.teacher_id, v_clean, v_today, 1, now())
  on conflict (student_id) do update
    set teacher_id = excluded.teacher_id, avail = excluded.avail, updated_at = now(),
        save_n = case when a.save_day = v_today then a.save_n + 1 else 1 end, save_day = v_today
  returning updated_at into v_at;
  return jsonb_build_object('ok', true, 'at', v_at, 'avail', v_clean);
end;
$$;

revoke all on function public.pb_avail_clean(jsonb) from public;
revoke all on function public.pb_avail_get(text) from public;
revoke all on function public.pb_save_avail(text, jsonb) from public;
grant execute on function public.pb_avail_get(text) to anon, authenticated;
grant execute on function public.pb_save_avail(text, jsonb) to anon, authenticated;

notify pgrst, 'reload schema';
