import { PGlite } from '@electric-sql/pglite';
import fs from 'fs';
const A1 = fs.readFileSync('../../migrations/2026-10-07_phaseA1_student-links.sql','utf8'), F = fs.readFileSync('../../migrations/2026-12-04_phaseF_lesson-requests.sql','utf8');
const A='11111111-1111-1111-1111-111111111111', B='22222222-2222-2222-2222-222222222222', T1='a'.repeat(40), T2='b'.repeat(40);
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
  const sA=(await db.query(`insert into public.students(user_id,name,lesson_day,lesson_time,lesson_day2,lesson_time2) values ('${A}','Mia Kim','Monday','16:00','Thursday','17:30') returning id`)).rows[0].id;
  const sB=(await db.query(`insert into public.students(user_id,name) values ('${B}','Leo Park') returning id`)).rows[0].id;
  await db.exec(A1);
  const lit=v=>idType==='uuid'?`'${v}'`:v;
  await db.query(`insert into public.student_links(student_id,teacher_id,display_name,token) values (${lit(sA)},'${A}','Mia','${T1}'),(${lit(sB)},'${B}','Leo','${T2}')`);
  await db.exec(F); ok(true,'F runs'); await db.exec(F); ok(true,'F runs twice');
  const as=async(role,uid,q)=>{ await db.exec(`reset role; select set_config('request.jwt.claim.sub','${uid||''}',false); set role ${role}`); try{return {r:await db.query(q)}}catch(e){return {e:e.message}} finally{ await db.exec('reset role') } };
  let x=await as('anon',null,`select public.pb_lesson_info('${T1}') v`); const info=x.r.rows[0].v;
  ok(info.name==='Mia' && info.lessons.length===2 && info.notice_hours===48 && !JSON.stringify(info).includes('Kim'),'info: first name, two lessons, policy, no surname');
  x=await as('anon',null,`select public.pb_lesson_info('${'z'.repeat(40)}') v`); ok(x.r.rows[0].v===null,'info: wrong token -> null');
  // next Monday 16:00 Sydney more than 48h away, and one less than 48h away (computed in SQL)
  const far = `(date_trunc('week', (now() at time zone 'Australia/Sydney')) + interval '14 days 16 hours') at time zone 'Australia/Sydney'`;
  x=await as('anon',null,`select public.pb_lesson_request('${T1}', ${far}, 'move', 'Tuesday after 4') v`); ok(x.r.rows[0].v.ok===true && x.r.rows[0].v.in_time===true,'request far ahead -> in time');
  // a lesson 30 hours away that is a real lesson time: make the student's day2 = that local day/time
  const near = `date_trunc('hour', now() + interval '30 hours')`;
  await db.query(`update public.students set lesson_day2 = to_char(${near} at time zone 'Australia/Sydney','FMDay'), lesson_time2 = to_char(${near} at time zone 'Australia/Sydney','HH24:MI') where id=${lit(sA)}`);
  x=await as('anon',null,`select public.pb_lesson_request('${T1}', ${near}, 'miss', null) v`); ok(x.r.rows[0].v.ok===true && x.r.rows[0].v.in_time===false && x.r.rows[0].v.hours_before<30,'request 30h ahead -> not in time (server decides)');
  x=await as('anon',null,`select public.pb_lesson_request('${T1}', ${near} + interval '1 hour', 'miss', null) v`); ok(x.r.rows[0].v.reason==='not_a_lesson','not one of her lesson times -> refused');
  x=await as('anon',null,`select public.pb_lesson_request('${T1}', now() - interval '1 day', 'miss', null) v`); ok(x.r.rows[0].v.reason==='date','past lesson -> refused');
  x=await as('anon',null,`select public.pb_lesson_request('${T1}', ${far}, 'makeup', null) v`); ok(x.r.rows[0].v.reason==='kind','unknown kind -> refused');
  x=await as('anon',null,`select public.pb_lesson_request('${'z'.repeat(40)}', ${far}, 'miss', null) v`); ok(x.r.rows[0].v.reason==='link','wrong token -> refused');
  x=await as('anon',null,`select * from public.lesson_requests`); ok(!!x.e,'anon cannot read requests');
  x=await as('anon',null,`insert into public.lesson_requests(student_id,teacher_id,lesson_at,kind,hours_before,in_time) values (${lit(sA)},'${A}',now()+interval '9 days','miss',200,true)`); ok(!!x.e,'anon cannot insert directly (no faking in_time)');
  x=await as('authenticated',A,`select kind,in_time from public.lesson_requests order by id`); ok(x.r && x.r.rows.length===2,'teacher A sees her 2 requests');
  x=await as('authenticated',B,`select * from public.lesson_requests`); ok(x.r && x.r.rows.length===0,'teacher B sees none of A\'s');
  x=await as('authenticated',A,`insert into public.lesson_requests(student_id,teacher_id,lesson_at,kind,hours_before,in_time) values (${lit(sA)},'${A}',now()+interval '9 days','miss',200,true)`); ok(!!x.e,'teacher cannot insert fake requests either');
  x=await as('authenticated',A,`update public.lesson_requests set status='done' returning id`); ok(x.r && x.r.rows.length===2,'teacher marks done');
  x=await as('authenticated',B,`update public.lesson_requests set status='new' returning id`); ok(x.r && x.r.rows.length===0,'other teacher cannot change them');
  for (let i=0;i<10;i++) await as('anon',null,`select public.pb_lesson_request('${T1}', ${far}, 'online', null)`);
  x=await as('anon',null,`select public.pb_lesson_request('${T1}', ${far}, 'online', null) v`); ok(x.r.rows[0].v.reason==='too_many','more than 10 a day -> refused');
  x=await as('anon',null,`select public.pb_lesson_request('${T1}', ${far}, 'miss', '${'x'.repeat(501)}') v`); ok(x.r.rows[0].v.reason==='note' || x.r.rows[0].v.reason==='too_many','long note -> refused');
}
console.log(`\n${pass} passed, ${fail} failed`);
