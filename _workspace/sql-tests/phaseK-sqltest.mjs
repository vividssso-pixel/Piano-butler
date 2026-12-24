// Phase K test (24 Dec 2026): pb_lesson_info sends the days with no lesson; pb_lesson_request refuses them.
// Runs A1 + F, then K (twice), with a teacher whose settings hold terms, Settings days and a closed range around today.
// Run: cd _workspace/sql-tests && node phaseK-sqltest.mjs   (needs @electric-sql/pglite)
import { PGlite } from '@electric-sql/pglite';
import fs from 'fs';
const dir = process.env.MIG || '../../migrations/';
const A1 = fs.readFileSync(dir + '2026-10-07_phaseA1_student-links.sql','utf8'),
      F  = fs.readFileSync(dir + '2026-12-04_phaseF_lesson-requests.sql','utf8'),
      K  = fs.readFileSync(process.env.KFILE || dir + '2026-12-24_phaseK_lesson-info-closed-days.sql','utf8');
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
for (const idType of ['uuid','bigint']) {
  console.log('\n=== id '+idType);
  const db = new PGlite();
  await db.exec(`create role anon nologin; create role authenticated nologin; create schema auth;
    create table auth.users(id uuid primary key, raw_user_meta_data jsonb);
    create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true),'')::uuid $$;
    grant usage on schema public, auth to anon, authenticated; grant execute on function auth.uid() to anon, authenticated;
    alter default privileges in schema public grant all on tables to anon, authenticated;
    insert into auth.users values ('${A}', '${JSON.stringify({studio: studioA}).replace(/'/g,"''")}'::jsonb), ('${B}', '{}'::jsonb), ('${C}', null);
    create table public.students(id ${idType} primary key ${idType==='uuid'?'default gen_random_uuid()':'generated always as identity'}, user_id uuid references auth.users(id), name text,
      lesson_day text default 'Monday', lesson_time text default '16:00', lesson_dur int default 45, lesson_day2 text default '', lesson_time2 text default '');
    grant all on public.students to anon, authenticated; alter table public.students enable row level security;
    create policy own on public.students for all to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());`);
  const ins=async(q)=>(await db.query(q)).rows[0].id;
  const sA=await ins(`insert into public.students(user_id,name,lesson_day,lesson_time) values ('${A}','Mia Kim','${lessonDay}','16:00') returning id`);
  const sB=await ins(`insert into public.students(user_id,name,lesson_day,lesson_time) values ('${B}','Leo Park','${lessonDay}','16:00') returning id`);
  const sC=await ins(`insert into public.students(user_id,name,lesson_day,lesson_time) values ('${C}','Ava Lee','${lessonDay}','16:00') returning id`);
  await db.exec(A1);
  const lit=v=>idType==='uuid'?`'${v}'`:v;
  await db.query(`insert into public.student_links(student_id,teacher_id,display_name,token) values
    (${lit(sA)},'${A}','Mia','${T1}'),(${lit(sB)},'${B}','Leo','${T2}'),(${lit(sC)},'${C}','Ava','${T3}')`);
  await db.exec(F);
  const as=async(role,q)=>{ await db.exec(`reset role; set role ${role}`); try{return await db.query(q)} finally{ await db.exec('reset role') } };
  const info=async t=>(await as('anon',`select public.pb_lesson_info('${t}') v`)).rows[0].v;
  const req=async(t,ymd)=>(await as('anon',`select public.pb_lesson_request('${t}', ${at(ymd)}, 'miss', null) v`)).rows[0].v;
  // before K: phase F books a lesson inside the closed range
  let r = await req(T1, d7); ok(r.ok === true, 'phaseF (before): a lesson inside the closed range is accepted');
  await db.exec(K); ok(true,'K runs'); await db.exec(K); ok(true,'K runs twice');
  let v = await info(T1);
  ok(v.name==='Mia' && v.lessons.length===1 && v.lessons[0].day===lessonDay && v.minutes===45 && v.notice_hours===48, 'name, one lesson [obj] (phase I carried), minutes, notice');
  ok(v.off && Array.isArray(v.off.terms) && Array.isArray(v.off.days) && Array.isArray(v.off.closed), 'off has terms, days, closed');
  ok(v.off.closed.length===1 && v.off.closed[0].from===sydDay(6) && v.off.closed[0].to===sydDay(15) && v.off.closed[0].label==='Christmas break', 'closed range sent with its label; a bad range dropped');
  ok(v.off.days.includes(sydDay(21)) && v.off.days.length===1, 'her Settings days replace the default public holidays');
  ok(v.off.terms.some(t=>t.start===sydDay(20)) && v.off.terms.some(t=>t.start==='2027-01-28'), 'her terms merged over the default 2027 terms');
  const s = JSON.stringify(v);
  ok(!/Secret|12 345|062-000|1234 5678|Kim|gst|abn|bsb|account|"id"/i.test(s), 'no business name, ABN, bank, GST, surname or range id leaves the account');
  // requests
  r = await req(T1, d7); ok(r.ok===false && r.reason==='closed', 'lesson inside the closed range -> closed');
  r = await req(T1, sydDay(14)); ok(r.ok===false && r.reason==='closed', 'second week inside the range -> closed');
  const d21wd = wdOf(sydDay(21)), d22 = sydDay(22), d26 = sydDay(26);
  const setDay = async (ymd)=>db.query(`update public.students set lesson_day='${wdOf(ymd)}' where id=${lit(sA)}`);
  await setDay(d22); r = await req(T1, d22); ok(r.ok===true && r.in_time===true, 'lesson inside her term -> accepted, in time');
  await setDay(d26); r = await req(T1, d26); ok(r.ok===false && r.reason==='closed', 'after her term (holidays) -> closed');
  // a Settings day: give Mia that weekday for one check
  await db.query(`update public.students set lesson_day='${d21wd}' where id=${lit(sA)}`);
  r = await req(T1, sydDay(21)); ok(r.ok===false && r.reason==='closed', 'a Settings day -> closed');
  await db.query(`update public.students set lesson_day='${lessonDay}' where id=${lit(sA)}`);
  // teachers with no settings: defaults (2027 terms) -> before 28 Jan 2027 nothing judged
  v = await info(T2);
  ok(v.off.terms.length===4 && v.off.terms[0].start==='2027-01-28' && v.off.days.length===6 && v.off.closed.length===0, 'empty settings -> the dashboard defaults (4 terms, 6 holidays, no ranges)');
  r = await req(T2, d7); ok(d7 < '2027-01-28' ? r.ok===true : true, 'empty settings: before the first default term nothing is judged');
  v = await info(T3); ok(v.off.terms.length===4 && v.off.closed.length===0, 'null metadata -> defaults, no error');
  // pb_day_off by itself
  const off = (await db.query(`select public.pb_studio_off('${A}') o`)).rows[0].o;
  const day = async (ymd)=>(await db.query(`select public.pb_day_off($1::jsonb, $2::date) w`, [JSON.stringify(off), ymd])).rows[0].w;
  ok(await day(sydDay(6))==='Christmas break' && await day(sydDay(15))==='Christmas break', 'range ends both closed, with the label');
  ok(await day(sydDay(5))==='' , 'the day before the range (before any term) has a lesson');
  ok(await day(sydDay(21))==='No lesson' && await day(sydDay(22))==='' && await day(sydDay(26))==='Holidays', 'Settings day, term day, after the last term');
  ok(await day('2027-02-01')==='', '2027 Term 1 day has a lesson');
  ok(await day('2027-04-20')==='Holidays', 'between Term 1 and Term 2 2027 -> Holidays');
  ok(await day('2027-03-26')==='', 'default public holiday replaced by her own list (not off for teacher A)');
  // privileges
  const g=(await db.query(`select has_function_privilege('anon','public.pb_lesson_info(text)','execute') a,
    has_function_privilege('anon','public.pb_lesson_request(text,timestamptz,text,text)','execute') b,
    has_function_privilege('anon','public.pb_studio_off(uuid)','execute') c,
    has_function_privilege('authenticated','public.pb_studio_off(uuid)','execute') d,
    has_function_privilege('anon','public.pb_day_off(jsonb,date)','execute') e`)).rows[0];
  ok(g.a && g.b, 'families may call pb_lesson_info and pb_lesson_request');
  ok(!g.c && !g.d && !g.e, 'nobody outside may call pb_studio_off or pb_day_off');
  const fn=(await db.query(`select proname, prosecdef, proconfig from pg_proc where proname in ('pb_lesson_info','pb_lesson_request','pb_studio_off')`)).rows;
  ok(fn.length===3 && fn.every(f=>f.prosecdef && String(f.proconfig).includes('search_path=public')), 'all three security definer, search_path public');
  v = await info('z'.repeat(40)); ok(v===null, 'wrong token -> null');
  await db.close();
}
console.log(`\n${pass} passed, ${fail} failed`); process.exit(fail?1:0);
