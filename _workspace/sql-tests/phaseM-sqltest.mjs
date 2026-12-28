// Phase M test (29 Dec 2026): no lesson time yet -> no lessons, no_slot, requests refused. Setup from the phase K test.
// (was: Phase K test (24 Dec 2026): pb_lesson_info sends the days with no lesson; pb_lesson_request refuses them.
// Runs A1 + F, then K (twice), with a teacher whose settings hold terms, Settings days and a closed range around today.
// Run: cd _workspace/sql-tests && node phaseK-sqltest.mjs   (needs @electric-sql/pglite)
import { PGlite } from '@electric-sql/pglite';
import fs from 'fs';
const dir = process.env.MIG || '../../migrations/';
const A1 = fs.readFileSync(dir + '2026-10-07_phaseA1_student-links.sql','utf8'),
      F  = fs.readFileSync(dir + '2026-12-04_phaseF_lesson-requests.sql','utf8'),
      K  = fs.readFileSync(dir + '2026-12-24_phaseK_lesson-info-closed-days.sql','utf8'), M = fs.readFileSync(dir + '2026-12-29_phaseM_no-time-yet.sql','utf8');
const A='11111111-1111-1111-1111-111111111111', B='22222222-2222-2222-2222-222222222222', C='33333333-3333-3333-3333-333333333333';
const T1='a'.repeat(40), T2='b'.repeat(40), T3='c'.repeat(40);
let pass=0, fail=0; const ok=(c,m)=>{ if(c){pass++;console.log('PASS',m)}else{fail++;console.log('FAIL',m)} };
// Sydney calendar dates from today
const sydDay = (k) => { const t = new Date(Date.now() + k*864e5); return new Intl.DateTimeFormat('en-CA',{timeZone:'Australia/Sydney'}).format(t); };
const DAYN = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
const wdOf = (ymd) => DAYN[new Date(ymd+'T12:00:00Z').getUTCDay()];
// the lesson weekday = the weekday 7 days from now; closed range = days 6..15 (holds the lessons on day 7 and 14);
// a Settings day = day 21; a term from day 20 to day 24, so day 26 is after it (holidays; before the default 2027 Term 1) and day 22 inside it.
const d7 = sydDay(7), lessonDay = wdOf(d7);
const studioA = { business: 'Secret Biz', abn: '12 345', bsb: '062-000', account: '1234 5678', gst: true,
  terms: { 'X-T1': { start: sydDay(20), end: sydDay(24) } }, holidays: [sydDay(21)],
  closed: [{ id: 'r1', from: sydDay(6), to: sydDay(15), label: 'Christmas break' }, { id: 'bad', from: 'nope' }] };
const at = (ymd) => `('${ymd} 16:00'::timestamp at time zone 'Australia/Sydney')`;
for (const [idType, extraType] of [['uuid','text'],['bigint','jsonb']]) {
  console.log('\n=== id '+idType+', extra '+extraType);
  const db = new PGlite();
  await db.exec(`create role anon nologin; create role authenticated nologin; create schema auth;
    create table auth.users(id uuid primary key, raw_user_meta_data jsonb);
    create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true),'')::uuid $$;
    grant usage on schema public, auth to anon, authenticated; grant execute on function auth.uid() to anon, authenticated;
    alter default privileges in schema public grant all on tables to anon, authenticated;
    insert into auth.users values ('${A}', '${JSON.stringify({studio: studioA}).replace(/'/g,"''")}'::jsonb), ('${B}', '{}'::jsonb);
    create table public.students(id ${idType} primary key ${idType==='uuid'?'default gen_random_uuid()':'generated always as identity'}, user_id uuid references auth.users(id), name text,
      lesson_day text default 'Monday', lesson_time text default '16:00', lesson_dur int default 45, lesson_day2 text default '', lesson_time2 text default '', extra ${extraType});
    grant all on public.students to anon, authenticated; alter table public.students enable row level security;`);
  const ins=async(q,p)=>(await db.query(q,p)).rows[0].id;
  const day26 = sydDay(22), wd26 = wdOf(day26);   // day 22: inside the test's term, not a closed day
  const sA=await ins(`insert into public.students(user_id,name,lesson_day,lesson_time,extra) values ('${A}','Mia Kim','${wd26}','16:00',$1) returning id`, ['{"fee":40}']);
  const sB=await ins(`insert into public.students(user_id,name,lesson_day,lesson_time,extra) values ('${A}','Zoe Lee','${wd26}','16:00',$1) returning id`, ['{"noSlot":true,"fee":40}']);
  const sC=await ins(`insert into public.students(user_id,name,lesson_day,lesson_time,extra) values ('${A}','Ava Lee','${wd26}','16:00',${extraType==='text' ? "'not json'" : 'null'}) returning id`);
  await db.exec(A1);
  const lit=v=>idType==='uuid'?`'${v}'`:v;
  await db.query(`insert into public.student_links(student_id,teacher_id,display_name,token) values
    (${lit(sA)},'${A}','Mia','${T1}'),(${lit(sB)},'${A}','Zoe','${T2}'),(${lit(sC)},'${A}','Ava','${T3}')`);
  await db.exec(F); await db.exec(K); await db.exec(M); ok(true,'M runs'); await db.exec(M); ok(true,'M runs twice');
  const as=async(q,params)=>{ await db.exec(`reset role; set role anon`); try{return {r:await db.query(q,params)}}catch(e){return {e:e.message}} finally{ await db.exec('reset role') } };
  const info=(tok)=>as(`select public.pb_lesson_info($1) v`,[tok]).then(x=>x.r?x.r.rows[0].v:{err:x.e});
  const req=(tok,when)=>as(`select public.pb_lesson_request($1, ${at(when)}, 'move', null) v`,[tok]).then(x=>x.r?x.r.rows[0].v:{err:x.e});
  let i=await info(T1); ok(i && i.lessons.length===1 && i.no_slot===false && i.off && i.name==='Mia','a student with a time: lessons, no_slot false, off still sent');
  i=await info(T2); ok(i && Array.isArray(i.lessons) && i.lessons.length===0 && i.no_slot===true && i.name==='Zoe' && i.off,'no time yet: no lessons, no_slot true');
  i=await info(T3); ok(i && i.lessons.length===1 && i.no_slot===false,'unreadable or empty extra counts as having a time (as before)');
  let r=await req(T2, day26); ok(r.ok===false && r.reason==='no_time','no time yet: a request is refused (no_time)');
  r=await req(T1, day26); ok(r.ok===true,'a student with a time can still ask (' + JSON.stringify(r) + ')');
  r=await as(`select public.pb_no_slot('{}')`); ok(!!r.e,'anon cannot call pb_no_slot');
}
console.log(`\n${pass} passed, ${fail} failed`);
