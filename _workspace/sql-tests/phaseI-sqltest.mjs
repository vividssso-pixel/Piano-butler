// Phase I test (21 Dec 2026): pb_lesson_info for a student with ONE lesson a week.
// First shows the phaseF function's fault ([obj, null], the blank lesson.html found live), then that phaseI sends [obj].
// Run: cd _workspace/sql-tests && node phaseI-sqltest.mjs   (needs @electric-sql/pglite)
import { PGlite } from '@electric-sql/pglite';
import fs from 'fs';
const A1 = fs.readFileSync('../../migrations/2026-10-07_phaseA1_student-links.sql','utf8'),
      F  = fs.readFileSync('../../migrations/2026-12-04_phaseF_lesson-requests.sql','utf8'),
      I  = fs.readFileSync('../../migrations/2026-12-21_phaseI_lesson-info-one-lesson.sql','utf8');
const A='11111111-1111-1111-1111-111111111111', B='22222222-2222-2222-2222-222222222222';
const T1='a'.repeat(40), T2='b'.repeat(40), T3='c'.repeat(40), T4='d'.repeat(40);
let pass=0, fail=0; const ok=(c,m)=>{ if(c){pass++;console.log('PASS',m)}else{fail++;console.log('FAIL',m)} };
for (const idType of ['uuid','bigint']) {
  console.log('\n=== id '+idType);
  const db = new PGlite();
  await db.exec(`create role anon nologin; create role authenticated nologin; create schema auth; create table auth.users(id uuid primary key);
    create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true),'')::uuid $$;
    grant usage on schema public, auth to anon, authenticated; grant execute on function auth.uid() to anon, authenticated;
    alter default privileges in schema public grant all on tables to anon, authenticated;
    insert into auth.users values ('${A}'),('${B}');
    create table public.students(id ${idType} primary key ${idType==='uuid'?'default gen_random_uuid()':'generated always as identity'}, user_id uuid references auth.users(id), name text,
      lesson_day text default 'Monday', lesson_time text default '16:00', lesson_dur int default 45, lesson_day2 text default '', lesson_time2 text default '');
    grant all on public.students to anon, authenticated; alter table public.students enable row level security;
    create policy own on public.students for all to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());`);
  const ins=async(q)=>(await db.query(q)).rows[0].id;
  const s2=await ins(`insert into public.students(user_id,name,lesson_day,lesson_time,lesson_day2,lesson_time2) values ('${A}','Mia Kim','Monday','16:00','Thursday','17:30') returning id`);
  const s1=await ins(`insert into public.students(user_id,name) values ('${A}','Leo Park') returning id`);
  const sHalf=await ins(`insert into public.students(user_id,name,lesson_day,lesson_time,lesson_day2,lesson_time2) values ('${A}','Ava Lee','Tuesday','15:00','Friday','') returning id`);
  const sNone=await ins(`insert into public.students(user_id,name,lesson_day,lesson_time) values ('${B}','Noa Cho',null,null) returning id`);
  await db.exec(A1);
  const lit=v=>idType==='uuid'?`'${v}'`:v;
  await db.query(`insert into public.student_links(student_id,teacher_id,display_name,token) values
    (${lit(s2)},'${A}','Mia','${T1}'),(${lit(s1)},'${A}','Leo','${T2}'),(${lit(sHalf)},'${A}','Ava','${T3}'),(${lit(sNone)},'${B}','Noa','${T4}')`);
  await db.exec(F);
  const as=async(role,q)=>{ await db.exec(`reset role; set role ${role}`); try{return await db.query(q)} finally{ await db.exec('reset role') } };
  const info=async t=>(await as('anon',`select public.pb_lesson_info('${t}') v`)).rows[0].v;
  let v=await info(T2);
  ok(Array.isArray(v.lessons) && v.lessons.length===2 && v.lessons[1]===null, 'phaseF (before): one lesson a week gives [obj, null] (the live fault)');
  await db.exec(I); ok(true,'I runs'); await db.exec(I); ok(true,'I runs twice');
  v=await info(T2);
  ok(v.lessons.length===1 && v.lessons[0].day==='Monday' && v.lessons[0].time==='16:00', 'one lesson a week -> [ {Monday 16:00} ], no null');
  v=await info(T1);
  ok(v.lessons.length===2 && v.lessons[0].day==='Monday' && v.lessons[1].day==='Thursday' && v.lessons[1].time==='17:30', 'two lessons -> both, in order');
  ok(v.name==='Mia' && v.notice_hours===48 && v.minutes===45 && v.time_zone==='Australia/Sydney' && !!v.server_time && !JSON.stringify(v).includes('Kim'), 'other fields unchanged, no surname');
  v=await info(T3);
  ok(v.lessons.length===1 && v.lessons[0].day==='Tuesday', 'second day without a time -> one lesson');
  v=await info(T4);
  ok(v.lessons.length===1 && JSON.stringify(v.lessons[0])==='{}', 'no usual time -> [ {} ] as before (lesson.html says no time is set)');
  ok(!JSON.stringify(v.lessons).includes('null'), 'no null anywhere in lessons');
  v=await info('z'.repeat(40)); ok(v===null, 'wrong token -> null');
  const fn=(await db.query(`select prosecdef, proconfig from pg_proc where proname='pb_lesson_info'`)).rows[0];
  ok(fn.prosecdef===true && String(fn.proconfig).includes('search_path=public'), 'still security definer, search_path public');
  const g=(await db.query(`select has_function_privilege('anon','public.pb_lesson_info(text)','execute') a, has_function_privilege('authenticated','public.pb_lesson_info(text)','execute') b`)).rows[0];
  ok(g.a && g.b, 'anon and authenticated may still call it');
  await db.close();
}
console.log(`\n${pass} passed, ${fail} failed`); process.exit(fail?1:0);
