// Phase R test (1 Jan 2027): the family's lesson page follows the teacher's calendar (moves, from-a-week changes,
// skips, the second weekly lesson, fortnightly weeks, one-offs), and pb_lesson_request accepts exactly those lessons.
// Runs A1 + F + K + M, then R (twice). Two id types; week keys as date and as text (with a Sunday key).
// Run: cd _workspace/sql-tests && node phaseR-sqltest.mjs   (needs @electric-sql/pglite)
import { PGlite } from '@electric-sql/pglite';
import fs from 'fs';
const dir = process.env.MIG || '../../migrations/';
const rd = (f) => fs.readFileSync(dir + f, 'utf8');
const A1 = rd('2026-10-07_phaseA1_student-links.sql'), F = rd('2026-12-04_phaseF_lesson-requests.sql'),
      K = rd('2026-12-24_phaseK_lesson-info-closed-days.sql'), M = rd('2026-12-29_phaseM_no-time-yet.sql'),
      R = rd('2027-01-01_phaseR_moved-lessons-on-family-page.sql');
const A = '11111111-1111-1111-1111-111111111111';
const T = (c) => c.repeat(40);
let pass = 0, fail = 0; const ok = (c, m) => { if (c) { pass++; console.log('PASS', m) } else { fail++; console.log('FAIL', m) } };
const sydDay = (k) => new Intl.DateTimeFormat('en-CA', { timeZone: 'Australia/Sydney' }).format(new Date(Date.now() + k * 864e5));
const addD = (ymd, n) => { const d = new Date(ymd + 'T12:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); };
const dow = (ymd) => new Date(ymd + 'T12:00:00Z').getUTCDay();
const DAYN = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
const today = sydDay(0);
const monOf = (ymd) => addD(ymd, 1 - dow(ymd));      // the Monday naming ymd's Sunday-to-Saturday week
const wk1 = monOf(addD(today, 7)), wk2 = addD(wk1, 7), wk3 = addD(wk1, 14);   // three coming weeks (none this week)
const dateIn = (wk, day) => addD(wk, -1 + DAYN.indexOf(day));
const studioA = { terms: { 'X-T1': { start: sydDay(-30), end: sydDay(120) } }, holidays: [], closed: [] };
const at = (ymd, hm) => `('${ymd} ${hm}'::timestamp at time zone 'Australia/Sydney')`;
for (const [idType, extraType, wkType] of [['uuid', 'text', 'date'], ['bigint', 'jsonb', 'text']]) {
  console.log('\n=== id ' + idType + ', extra ' + extraType + ', week keys ' + wkType);
  const db = new PGlite();
  await db.exec(`create role anon nologin; create role authenticated nologin; create schema auth;
    create table auth.users(id uuid primary key, raw_user_meta_data jsonb);
    create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true),'')::uuid $$;
    grant usage on schema public, auth to anon, authenticated; grant execute on function auth.uid() to anon, authenticated;
    insert into auth.users values ('${A}', '${JSON.stringify({ studio: studioA })}'::jsonb);
    create table public.students(id ${idType} primary key ${idType === 'uuid' ? 'default gen_random_uuid()' : 'generated always as identity'}, user_id uuid, name text,
      lesson_day text default 'Monday', lesson_time text default '16:00', lesson_dur int default 45, lesson_day2 text default '', lesson_time2 text default '', extra ${extraType});
    create table public.lesson_overrides(id bigserial primary key, user_id uuid, student_id ${idType}, week_key ${wkType}, from_week ${wkType}, slot_idx int, day text, time text);
    alter table public.students enable row level security; alter table public.lesson_overrides enable row level security;`);
  const ins = async (q, p) => (await db.query(q, p)).rows[0].id;
  const add1 = dateIn(wk2, 'Friday');
  const S = {
    isla: await ins(`insert into public.students(user_id,name,lesson_day,lesson_time,extra) values ('${A}','Isla','Wednesday','09:30',$1) returning id`, ['{}']),
    two: await ins(`insert into public.students(user_id,name,lesson_day,lesson_time,lesson_day2,lesson_time2,extra) values ('${A}','Two','Monday','16:00','Thursday','17:00',$1) returning id`, ['{"lessonsPerWeek":"2"}']),
    fort: await ins(`insert into public.students(user_id,name,lesson_day,lesson_time,extra) values ('${A}','Fort','Tuesday','15:00',$1) returning id`, [JSON.stringify({ lessonsPerWeek: 'fortnightly', startDate: wk1 })]),
    one: await ins(`insert into public.students(user_id,name,lesson_day,lesson_time,extra) values ('${A}','One','Monday','9:05',$1) returning id`, [JSON.stringify({ sched: { add: [{ date: add1, time: '18:10', kind: 'makeup' }, { date: 'bad' }] } })]),
    wait: await ins(`insert into public.students(user_id,name,extra) values ('${A}','Wait',$1) returning id`, ['{"noSlot":true}']),
  };
  await db.exec(A1);
  const lit = v => idType === 'uuid' ? `'${v}'` : v;
  const tok = { isla: T('a'), two: T('b'), fort: T('c'), one: T('d'), wait: T('e') };
  await db.query(`insert into public.student_links(student_id,teacher_id,display_name,token) values ` + Object.keys(S).map(k => `(${lit(S[k])},'${A}','${k}','${tok[k]}')`).join(','));
  // Isla: from wk2 on, Saturdays 8:30 (stored under the Sunday key, as old rows may be); wk3 skipped just that week
  // Two: second lesson moved to Friday 17:30 in wk1 only
  await db.query(`insert into public.lesson_overrides(user_id,student_id,week_key,from_week,slot_idx,day,time) values
    ('${A}',${lit(S.isla)},null,'${addD(wk2, -1)}',1,'Saturday','08:30'),
    ('${A}',${lit(S.isla)},'${wk3}',null,1,'__skip__',null),
    ('${A}',${lit(S.two)},'${wk1}',null,2,'Friday','17:30')`);
  if (wkType === 'text') await db.query(`insert into public.lesson_overrides(user_id,student_id,week_key,from_week,slot_idx,day,time) values ('${A}',${lit(S.isla)},'not a date',null,1,'Monday','10:00')`);   // a broken old row is ignored
  await db.exec(F); await db.exec(K); await db.exec(M); await db.exec(R); ok(true, 'R runs'); await db.exec(R); ok(true, 'R runs twice');
  const as = async (q, params) => { await db.exec(`reset role; set role anon`); try { return { r: await db.query(q, params) } } catch (e) { return { e: e.message } } finally { await db.exec('reset role') } };
  const info = (k) => as(`select public.pb_lesson_info($1) v`, [tok[k]]).then(x => x.r ? x.r.rows[0].v : { err: x.e });
  const req = (k, d, hm) => as(`select public.pb_lesson_request($1, ${at(d, hm)}, 'move', null) v`, [tok[k]]).then(x => x.r ? x.r.rows[0].v : { err: x.e });
  const has = (i, d, hm) => (i.sessions || []).some(s => s.date === d && s.time === hm);
  let i = await info('isla');
  ok(has(i, dateIn(wk1, 'Wednesday'), '09:30') && !has(i, dateIn(wk1, 'Saturday'), '08:30'), 'Isla wk1: the usual Wednesday 9:30');
  ok(has(i, dateIn(wk2, 'Saturday'), '08:30') && !has(i, dateIn(wk2, 'Wednesday'), '09:30'), 'Isla wk2: moved from this week on to Saturday 8:30 (a Sunday week key counts as the next Monday)');
  ok(!(i.sessions || []).some(s => s.date >= addD(wk3, -1) && s.date <= addD(wk3, 5)), 'Isla wk3: skipped that week only');
  ok(has(i, dateIn(addD(wk3, 7), 'Saturday'), '08:30'), 'Isla the week after: Saturday again');
  ok(Array.isArray(i.lessons) && i.lessons[0].day === 'Wednesday', "'lessons' (the usual time) unchanged");
  i = await info('two');
  ok(has(i, dateIn(wk1, 'Friday'), '17:30') && !has(i, dateIn(wk1, 'Thursday'), '17:00') && has(i, dateIn(wk1, 'Monday'), '16:00'), 'Two wk1: the second lesson moved to Friday, the first stays Monday');
  ok(has(i, dateIn(wk2, 'Thursday'), '17:00'), 'Two wk2: second lesson back on Thursday');
  i = await info('fort');
  ok(has(i, dateIn(wk1, 'Tuesday'), '15:00') && !has(i, dateIn(wk2, 'Tuesday'), '15:00') && has(i, dateIn(wk3, 'Tuesday'), '15:00'), 'Fort: every second week from the start week');
  i = await info('one');
  ok(has(i, add1, '18:10') && has(i, dateIn(wk1, 'Monday'), '09:05'), 'One: a one-off lesson listed; "9:05" read as 09:05');
  i = await info('wait');
  ok(Array.isArray(i.sessions) && i.sessions.length === 0 && i.no_slot === true, 'no time yet: no sessions');
  ok((await info('isla')).sessions.every((s, k, a) => !k || (a[k - 1].date + a[k - 1].time) <= (s.date + s.time)), 'sessions in date order');
  // requests
  let r = await req('isla', dateIn(wk2, 'Saturday'), '08:30'); ok(r.ok === true, 'Isla can ask about her new Saturday lesson ' + JSON.stringify(r));
  r = await req('isla', dateIn(wk2, 'Wednesday'), '09:30'); ok(r.ok === false && r.reason === 'not_a_lesson', 'the old Wednesday is no lesson any more');
  r = await req('isla', dateIn(wk1, 'Wednesday'), '09:30'); ok(r.ok === true, 'before the change: Wednesday as usual');
  r = await req('two', dateIn(wk1, 'Friday'), '17:30'); ok(r.ok === true, 'a one-week move can be asked about');
  r = await req('one', add1, '18:10'); ok(r.ok === true, 'a one-off lesson can be asked about');
  r = await req('fort', dateIn(wk2, 'Tuesday'), '15:00'); ok(r.ok === false && r.reason === 'not_a_lesson', 'a fortnightly off-week is no lesson');
  r = await req('wait', dateIn(wk1, 'Monday'), '16:00'); ok(r.ok === false && r.reason === 'no_time', 'no time yet still refused (no_time)');
  r = await as(`select public.pb_sessions($1, current_date, current_date + 10)`, [tok.isla]); ok(!!r.e, 'anon cannot call pb_sessions');
  r = await as(`select * from public.lesson_overrides`); ok(!!r.e || r.r.rows.length === 0, 'anon reads no overrides');
}
console.log(`\n${pass} passed, ${fail} failed`);
