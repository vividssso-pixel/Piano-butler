// Studio F8: the import SQL against a local Postgres (PGlite), made-up data only.
// node import-sqltest.mjs <import-students-2027.sql> <anchor name> <expected people> [expected two-slot people]
import { PGlite } from '@electric-sql/pglite';
import fs from 'fs';
const [sqlPath, anchor, people] = process.argv.slice(2), SQL = fs.readFileSync(sqlPath, 'utf8');
const A = '11111111-1111-1111-1111-111111111111', B = '22222222-2222-2222-2222-222222222222';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) { pass++; console.log('PASS', m) } else { fail++; console.log('FAIL', m) } };
const lit = (s) => "'" + s.replace(/'/g, "''") + "'";
async function fresh(extraCol = 'text') {
  const db = new PGlite();
  await db.exec(`create schema auth; create table auth.users(id uuid primary key); insert into auth.users values ('${A}'),('${B}');
    create table public.students(id uuid primary key default gen_random_uuid(), user_id uuid references auth.users(id), name text not null, grade text, track text,
      exam_date date, plan_months int, start_phase text, lesson_day text not null default 'Monday', lesson_time text default '16:00', lesson_dur int default 45,
      lesson_day2 text, lesson_time2 text, extra ${extraCol}, created_at timestamptz default now());`);
  return db;
}
const notices = (db) => { const n = []; db.onNotice?.((m) => n.push(m.message)); return n; };
// 1. one teacher owns the anchor; she has one more student with an untouched name; teacher B owns a student with an imported-looking name
let db = await fresh();
await db.query(`insert into public.students(user_id,name,lesson_day,lesson_time,lesson_dur,extra) values ('${A}',${lit(anchor)},'Friday','15:00',45,'{"startDate":"2026-03-01","fee":70,"grade":"Grade 3","mobile":"0400 000 000"}'),('${A}','Someone Else','Monday','10:00',30,null)`);
await db.exec(SQL);
let r = (await db.query(`select count(*)::int n from public.students where user_id='${A}'`)).rows[0].n;
ok(r === +people + 1, `first run: ${people} people in the sheet + 1 untouched = ${r}`);
r = (await db.query(`select count(*)::int n from public.students where name=${lit(anchor)}`)).rows[0].n; ok(r === 1, 'anchor updated, not doubled');
const an = (await db.query(`select * from public.students where name=${lit(anchor)}`)).rows[0], ax = JSON.parse(an.extra);
ok(ax.startDate === '2026-03-01' && ax.grade === 'Grade 3' && ax.mobile === '0400 000 000', 'anchor keeps its own start date, grade and mobile');
ok(an.lesson_day !== 'Friday' || an.lesson_time !== '15:00', 'anchor takes the sheet\'s lesson time');
const snap1 = JSON.stringify((await db.query(`select name,lesson_day,lesson_time,lesson_dur,lesson_day2,lesson_time2,extra from public.students order by name`)).rows);
await db.exec(SQL);
const snap2 = JSON.stringify((await db.query(`select name,lesson_day,lesson_time,lesson_dur,lesson_day2,lesson_time2,extra from public.students order by name`)).rows);
ok(snap1 === snap2, 'second run: no change, no duplicates');
const all = (await db.query(`select name,lesson_day,lesson_time,lesson_day2,lesson_time2,extra from public.students where user_id='${A}' and name<>'Someone Else'`)).rows.map(x => ({ ...x, x: JSON.parse(x.extra) }));
ok(all.every(x => /^\d\d:\d\d$/.test(x.lesson_time)), 'every time is 24-hour HH:MM');
ok(all.every(x => typeof x.x.fee === 'number' && x.x.fee > 0), 'every student has a rate');
ok(all.every(x => [undefined, 'transfer', 'cash'].includes(x.x.payBy)), 'payBy transfer / cash / not set');
const two = all.filter(x => x.lesson_day2); ok(two.every(x => x.x.lessonsPerWeek === 2 && x.x.fee2 > 0 && x.x.lessonDuration2), `two-slot students carry lessonsPerWeek 2, fee2, duration (${two.length})`);
const nos = all.filter(x => x.x.noSlot); ok(nos.every(x => !x.lesson_day2), `no-time students flagged noSlot (${nos.length})`);
console.log('COUNTS', JSON.stringify({ people: all.length, twoSlot: two.length, noSlot: nos.length, bank: all.filter(x => x.x.payBy === 'transfer').length, cash: all.filter(x => x.x.payBy === 'cash').length, payNotSet: all.filter(x => !x.x.payBy).length }));
// 2. no owner of the anchor -> stops, nothing changed
db = await fresh(); await db.query(`insert into public.students(user_id,name) values ('${A}','Someone Else')`);
let e = null; try { await db.exec(SQL) } catch (x) { e = x.message }
ok(e && /Expected one teacher/.test(e) && (await db.query('select count(*)::int n from public.students')).rows[0].n === 1, 'no anchor -> stops, nothing changed');
// 3. two teachers own the anchor name -> stops
db = await fresh(); await db.query(`insert into public.students(user_id,name) values ('${A}',${lit(anchor)}),('${B}',${lit(anchor)})`);
e = null; try { await db.exec(SQL) } catch (x) { e = x.message } ok(e && /found 2/.test(e), 'anchor owned by two accounts -> stops');
// 4. a name already twice for her -> stops, nothing changed
db = await fresh(); await db.query(`insert into public.students(user_id,name) values ('${A}',${lit(anchor)}),('${A}',${lit(anchor)})`);
e = null; try { await db.exec(SQL) } catch (x) { e = x.message } ok(e && /more than once/.test(e) && (await db.query('select count(*)::int n from public.students')).rows[0].n === 2, 'duplicate existing name -> stops, nothing changed');
// 5. extra as jsonb -> stops
db = await fresh('jsonb'); await db.query(`insert into public.students(user_id,name) values ('${A}',${lit(anchor)})`);
e = null; try { await db.exec(SQL) } catch (x) { e = x.message } ok(e && /not a text column/.test(e), 'extra not text -> stops');
// 6. teacher B's students untouched
db = await fresh(); await db.query(`insert into public.students(user_id,name,lesson_day) values ('${A}',${lit(anchor)},'Friday'),('${B}',${lit(anchor + 'x')},'Sunday')`);
await db.exec(SQL); ok((await db.query(`select count(*)::int n from public.students where user_id='${B}'`)).rows[0].n === 1, 'other teacher untouched');
console.log(`\n${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
