// Phase T test (1 Jan 2027): days between terms are lessons (requests accepted), a skip in such a week is left out,
// closed ranges and Settings days still have no lesson, the default Term 1 2027 starts 3 Feb.
// Runs A1 + F + K + M + R, checks the old rule, then T (twice). Two id types.
// Run: cd _workspace/sql-tests && node phaseT-sqltest.mjs   (needs @electric-sql/pglite)
import { PGlite } from '@electric-sql/pglite';
import fs from 'fs';
const dir = process.env.MIG || '../../migrations/';
const rd = (f) => fs.readFileSync(dir + f, 'utf8');
const [A1, F, K, M, R, S] = ['2026-10-07_phaseA1_student-links.sql', '2026-12-04_phaseF_lesson-requests.sql', '2026-12-24_phaseK_lesson-info-closed-days.sql',
  '2026-12-29_phaseM_no-time-yet.sql', '2027-01-01_phaseR_moved-lessons-on-family-page.sql', '2027-01-01_phaseT_terms-nsw-holidays-taught.sql'].map(rd);
const A = '11111111-1111-1111-1111-111111111111', B = '22222222-2222-2222-2222-222222222222';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) { pass++; console.log('PASS', m) } else { fail++; console.log('FAIL', m) } };
const sydDay = (k) => new Intl.DateTimeFormat('en-CA', { timeZone: 'Australia/Sydney' }).format(new Date(Date.now() + k * 864e5));
const addD = (ymd, n) => { const d = new Date(ymd + 'T12:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); };
const dow = (ymd) => new Date(ymd + 'T12:00:00Z').getUTCDay();
const DAYN = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
const today = sydDay(0), monOf = (ymd) => addD(ymd, 1 - dow(ymd));
// term 1 ends in 8 days; the gap is the next three weeks; term 2 after it
const gapMon = monOf(addD(today, 14)), gap2 = addD(gapMon, 7);
const t1end = addD(gapMon, -2), t2start = addD(gapMon, 13);   // the gap: Sunday before gapMon .. the Saturday after gap2
const studioA = { terms: { 'X-T1': { start: sydDay(-60), end: t1end }, 'X-T2': { start: t2start, end: sydDay(200) } },
  holidays: [addD(gap2, 1)], closed: [{ from: addD(t2start, 7), to: addD(t2start, 13), label: 'Away' }] };
const dateIn = (wk, day) => addD(wk, -1 + DAYN.indexOf(day));
const at = (ymd, hm) => `('${ymd} ${hm}'::timestamp at time zone 'Australia/Sydney')`;
for (const idType of ['uuid', 'bigint']) {
  console.log('\n=== id ' + idType);
  const db = new PGlite();
  await db.exec(`create role anon nologin; create role authenticated nologin; create schema auth;
    create table auth.users(id uuid primary key, raw_user_meta_data jsonb);
    create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true),'')::uuid $$;
    grant usage on schema public, auth to anon, authenticated; grant execute on function auth.uid() to anon, authenticated;
    insert into auth.users values ('${A}', '${JSON.stringify({ studio: studioA })}'::jsonb), ('${B}', '{}'::jsonb);
    create table public.students(id ${idType} primary key ${idType === 'uuid' ? 'default gen_random_uuid()' : 'generated always as identity'}, user_id uuid, name text,
      lesson_day text default 'Monday', lesson_time text default '16:00', lesson_dur int default 45, lesson_day2 text default '', lesson_time2 text default '', extra text);
    create table public.lesson_overrides(id bigserial primary key, user_id uuid, student_id ${idType}, week_key date, from_week date, slot_idx int, day text, time text);
    alter table public.students enable row level security; alter table public.lesson_overrides enable row level security;`);
  const ins = async (q) => (await db.query(q)).rows[0].id;
  const S1 = { here: await ins(`insert into public.students(user_id,name,lesson_day,lesson_time,extra) values ('${A}','Here','Wednesday','16:00','{}') returning id`),
               away: await ins(`insert into public.students(user_id,name,lesson_day,lesson_time,extra) values ('${A}','Away','Tuesday','17:00','{}') returning id`) };
  await db.exec(A1);
  const lit = v => idType === 'uuid' ? `'${v}'` : v, tok = { here: 'a'.repeat(40), away: 'b'.repeat(40) };
  await db.query(`insert into public.student_links(student_id,teacher_id,display_name,token) values (${lit(S1.here)},'${A}','Here','${tok.here}'),(${lit(S1.away)},'${A}','Away','${tok.away}')`);
  // Away is off for both weeks of the gap (the dashboard's "Who is away?")
  await db.query(`insert into public.lesson_overrides(user_id,student_id,week_key,from_week,slot_idx,day,time) values
    ('${A}',${lit(S1.away)},'${gapMon}',null,1,'__skip__',null), ('${A}',${lit(S1.away)},'${gap2}',null,1,'__skip__',null)`);
  await db.exec(F); await db.exec(K); await db.exec(M); await db.exec(R);
  const as = async (q, params) => { await db.exec(`reset role; set role anon`); try { return { r: await db.query(q, params) } } catch (e) { return { e: e.message } } finally { await db.exec('reset role') } };
  const info = (k) => as(`select public.pb_lesson_info($1) v`, [tok[k]]).then(x => x.r ? x.r.rows[0].v : { err: x.e });
  const req = (k, d, hm) => as(`select public.pb_lesson_request($1, ${at(d, hm)}, 'move', null) v`, [tok[k]]).then(x => x.r ? x.r.rows[0].v : { err: x.e });
  const off = async (d) => (await db.query(`select public.pb_day_off(public.pb_studio_off('${A}'), '${d}'::date) v`)).rows[0].v;
  const gapWed = dateIn(gapMon, 'Wednesday');
  ok(await off(gapWed) === 'Holidays', 'before T: a day between terms is "Holidays"');
  let r = await req('here', gapWed, '16:00'); ok(r.ok === false && r.reason === 'closed', 'before T: a lesson between terms is refused');
  await db.exec(S); ok(true, 'T runs'); await db.exec(S); ok(true, 'T runs twice');
  ok(await off(gapWed) === '', 'after T: a day between terms has a lesson');
  ok(await off(addD(t2start, 8)) === 'Away', 'a closed range keeps its label');
  ok(await off(addD(gap2, 1)) === 'No lesson', 'a Settings day is still no lesson');
  ok(await off(addD(today, 400)) === '', 'after the last term: a lesson');
  r = await req('here', gapWed, '16:00'); ok(r.ok === true, 'Here can ask about a lesson between terms ' + JSON.stringify(r));
  r = await req('here', dateIn(gap2, 'Wednesday'), '16:00'); ok(r.ok === true, '… and the second week');
  r = await req('here', addD(t2start, 7 + ((3 - dow(addD(t2start, 7)) + 7) % 7)), '16:00'); ok(r.ok === false && r.reason === 'closed', 'a lesson in a closed range is still refused');
  const ia = await info('away');
  ok(!ia.sessions.some(s => s.date >= addD(gapMon, -1) && s.date <= addD(gap2, 5)), 'Away: no lessons listed in the weeks marked away');
  ok(ia.sessions.some(s => s.date === dateIn(addD(gap2, 7), 'Tuesday')), 'Away: lessons again after the holidays');
  r = await req('away', dateIn(gapMon, 'Tuesday'), '17:00'); ok(r.ok === false && r.reason === 'not_a_lesson', 'Away cannot ask about a lesson they are away for');
  const ih = await info('here');
  ok(ih.sessions.some(s => s.date === gapWed), 'Here: the lesson between terms is listed');
  ok(Array.isArray(ih.off.terms) && ih.off.terms.length === 6, 'Here: off.terms = her two terms and the four defaults (' + (ih.off.terms || []).length + ')');
  const dB = (await db.query(`select public.pb_studio_off('${B}') v`)).rows[0].v;
  ok(dB.terms[0].start === '2027-02-03' && dB.terms.length === 4, 'default Term 1 2027 starts Wed 3 Feb');
  ok(dB.terms.map(t => t.start).join() === '2027-02-03,2027-04-29,2027-07-20,2027-10-11', 'default term starts');
  let x = await as(`select public.pb_day_off('{}'::jsonb, current_date) v`); ok(!!x.e, 'anon cannot call pb_day_off');
  x = await as(`select public.pb_studio_off('${A}') v`); ok(!!x.e, 'anon cannot call pb_studio_off');
}
console.log(`\n${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
