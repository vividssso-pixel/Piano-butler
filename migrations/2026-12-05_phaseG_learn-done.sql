-- Phase G: Learn's chapter ticks follow a linked student from device to device
-- Run ONCE in Supabase > SQL Editor > New query (name it "G learn done") > paste all > Run. Safe to run again.
-- Run phaseA1, B1, B2, B3, C and D first (you already did). Does not need E or F.
--
-- Changes:
--   progress_store, pb_save   one more kind of progress a student's link saves:
--                               'learn_done' = the Learn chapters this student finished ("I've read it"),
--                               { "P1": <time it was first finished, ms>, "T3": ..., ... }
--                             The drills send it from the browser's pb_learn_done_v1.
--   pb_save                    otherwise exactly as in phaseD.
-- pb_get needs no change: it already returns every store the student has.
-- No name, email or age is stored here.

-- 1. one more store in progress_store
do $$
declare c record;
begin
  for c in
    select conname from pg_constraint
    where conrelid = 'public.progress_store'::regclass and contype = 'c' and pg_get_constraintdef(oid) like '%last_chapter%'
  loop
    execute format('alter table public.progress_store drop constraint %I', c.conname);
  end loop;
end $$;
alter table public.progress_store add constraint progress_store_store_check
  check (store in ('records','stamps','lesson_steps','steps_total','posture','arm_ex','last_chapter','checks','place','learn_done'));

-- 2. pb_save: as in phaseD, with 'learn_done'
create or replace function public.pb_save(p_token text, p_store text, p_value jsonb, p_base_rev integer)
returns jsonb
language plpgsql
security definer
set search_path = public
as $$
declare
  v_sid public.student_links.student_id%type;
  v_rev integer;
  v_cur jsonb;
  v_n   integer;
  v_max integer;
begin
  if p_token is null or char_length(p_token) < 32 then
    return jsonb_build_object('ok', false, 'reason', 'link');
  end if;
  select l.student_id into v_sid from public.student_links l where l.token = p_token and l.active;
  if not found then return jsonb_build_object('ok', false, 'reason', 'link'); end if;

  if p_store is null or p_store not in ('records','stamps','lesson_steps','steps_total','posture','arm_ex','last_chapter','checks','place','learn_done') then
    return jsonb_build_object('ok', false, 'reason', 'store');
  end if;
  if p_value is null or p_base_rev is null or p_base_rev < 0 then
    return jsonb_build_object('ok', false, 'reason', 'value');
  end if;
  -- last_chapter is a short piece of text; every other store is a json object
  if p_store = 'last_chapter' then
    if jsonb_typeof(p_value) <> 'string' or char_length(p_value #>> '{}') > 60 then
      return jsonb_build_object('ok', false, 'reason', 'value');
    end if;
  elsif jsonb_typeof(p_value) <> 'object' then
    return jsonb_build_object('ok', false, 'reason', 'value');
  end if;
  v_max := case when p_store = 'records' then 300000 when p_store = 'learn_done' then 20000 else 60000 end;
  if octet_length(p_value::text) > v_max then
    return jsonb_build_object('ok', false, 'reason', 'size');
  end if;

  if p_base_rev = 0 then
    insert into public.progress_store (student_id, store, value, rev)
    values (v_sid, p_store, p_value, 1)
    on conflict (student_id, store) do nothing;
    get diagnostics v_n = row_count;
    if v_n = 1 then return jsonb_build_object('ok', true, 'rev', 1); end if;
  end if;

  select s.rev, s.value into v_rev, v_cur
  from public.progress_store s
  where s.student_id = v_sid and s.store = p_store
  for update;
  if not found or v_rev <> p_base_rev then
    return jsonb_build_object('ok', false, 'reason', 'conflict', 'rev', coalesce(v_rev, 0), 'value', v_cur);
  end if;

  update public.progress_store
     set value = p_value, rev = v_rev + 1, updated_at = now()
   where student_id = v_sid and store = p_store;
  return jsonb_build_object('ok', true, 'rev', v_rev + 1);
end;
$$;

revoke all on function public.pb_save(text, text, jsonb, integer) from public;
grant execute on function public.pb_save(text, text, jsonb, integer) to anon, authenticated;

notify pgrst, 'reload schema';
