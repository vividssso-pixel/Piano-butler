// Phase G test: run with  node phaseG-sqltest.mjs  from _workspace/sql-tests (needs @electric-sql/pglite)
// Builds the database from phaseA1, B1, B2, B3, C, D (and E, F), then checks phaseG: the 'learn_done' store.
import { PGlite } from '@electric-sql/pglite';
import fs from 'fs';
const M = (f) => fs.readFileSync('../../migrations/' + f, 'utf8');
const BEFORE = ['2026-10-07_phaseA1_student-links.sql', '2026-10-07_phaseB1_student-today.sql', '2026-10-07_phaseB2_student-today-pieces.sql',
  '2026-10-07_phaseB3_progress-sync.sql', '2026-10-12_phaseC_this-week.sql', '2026-10-28_phaseD_checks-and-plan.sql'];
const AFTER_OPT = ['2026-11-01_phaseE_lesson-sessions.sql', '2026-12-04_phaseF_lesson-requests.sql'];
const G = M('2026-12-05_phaseG_learn-done.sql');
const A = '11111111-1111-1111-1111-111111111111', B = '22222222-2222-2222-2222-222222222222', T1 = 'a'.repeat(40), T2 = 'b'.repeat(40);
let pass = 0, fail = 0; const ok = (c, m) => { if (c) { pass++; console.log('PASS', m) } else { fail++; console.log('FAIL', m) } };
for (const idType of ['uuid', 'bigint']) {
  for (const withEF of [false, true]) {
    console.log(`\n=== id ${idType}, ${withEF ? 'with' : 'without'} phases E and F`);
    const db = new PGlite();
    await db.exec(`create role anon nologin; create role authenticated nologin; create schema auth; create table auth.users(id uuid primary key);
      create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true),'')::uuid $$;
      grant usage on schema public, auth to anon, authenticated; grant execute on function auth.uid() to anon, authenticated;
      alter default privileges in schema public grant all on tables to anon, authenticated;
      insert into auth.users values ('${A}'),('${B}');
      create table public.students(id ${idType} primary key ${idType === 'uuid' ? 'default gen_random_uuid()' : 'generated always as identity'}, user_id uuid references auth.users(id), name text,
        lesson_day text default 'Monday', lesson_time text default '16:00', lesson_dur int default 45, lesson_day2 text default '', lesson_time2 text default '');
      grant all on public.students to anon, authenticated; alter table public.students enable row level security;
      create policy own on public.students for all to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());
      create table public.lesson_logs(id bigint generated always as identity primary key, student_id ${idType} references public.students(id), user_id uuid,
        date date default current_date, extra text, repertoire text, homework text, notes text, created_at timestamptz default now());`);
    const sA = (await db.query(`insert into public.students(user_id,name) values ('${A}','Mia Kim') returning id`)).rows[0].id;
    const sB = (await db.query(`insert into public.students(user_id,name) values ('${B}','Leo Park') returning id`)).rows[0].id;
    const lit = v => idType === 'uuid' ? `'${v}'` : v;
    let stage = '';
    try {
      for (const f of BEFORE) {
        stage = f; await db.exec(M(f));
        if (f.includes('A1')) await db.query(`insert into public.student_links(student_id,teacher_id,display_name,token) values (${lit(sA)},'${A}','Mia','${T1}'),(${lit(sB)},'${B}','Leo','${T2}')`);
      }
      if (withEF) for (const f of AFTER_OPT) { stage = f; await db.exec(M(f)); }
    } catch (e) { ok(false, 'earlier migrations run (' + stage + '): ' + e.message); continue; }
    const as = async (role, uid, q) => { await db.exec(`reset role; select set_config('request.jwt.claim.sub','${uid || ''}',false); set role ${role}`); try { return { r: await db.query(q) } } catch (e) { return { e: e.message } } finally { await db.exec('reset role') } };
    const save = async (tok, store, val, base) => (await as('anon', null, `select public.pb_save('${tok}','${store}',$$${JSON.stringify(val)}$$::jsonb,${base}) v`)).r.rows[0].v;
    const get = async (tok) => (await as('anon', null, `select public.pb_get('${tok}') v`)).r.rows[0].v;

    // before G: the drills are told 'store' and stay quiet
    let a = await save(T1, 'learn_done', { P1: 1 }, 0); ok(a.ok === false && a.reason === 'store', 'before G: learn_done refused with reason "store"');
    await db.exec(G); ok(true, 'G runs'); await db.exec(G); ok(true, 'G runs twice');

    a = await save(T1, 'learn_done', { P1: 1764900000000, T3: 1764900100000 }, 0); ok(a.ok === true && a.rev === 1, 'learn_done first save -> rev 1');
    let d = await get(T1); ok(d.stores.learn_done && d.stores.learn_done.rev === 1 && d.stores.learn_done.value.T3 === 1764900100000, 'pb_get returns learn_done with its rev');
    a = await save(T1, 'learn_done', { P1: 1764900000000, T3: 1764900100000, B2: 1764900200000 }, 1); ok(a.ok === true && a.rev === 2, 'save on rev 1 -> rev 2');
    a = await save(T1, 'learn_done', { P2: 5 }, 1); ok(a.ok === false && a.reason === 'conflict' && a.rev === 2 && a.value.B2 === 1764900200000, 'stale base -> conflict with the saved copy');
    a = await save(T1, 'learn_done', { P2: 5 }, 0); ok(a.ok === false && a.reason === 'conflict', 'base 0 when one exists -> conflict, nothing overwritten');
    a = await as('anon', null, `select public.pb_save('${T1}','learn_done','"P1"'::jsonb,2) v`); ok(a.r.rows[0].v.reason === 'value', 'learn_done must be an object');
    const big = {}; for (let i = 0; i < 1200; i++) big['X' + i] = 1764900000000 + i;
    a = await save(T1, 'learn_done', big, 2); ok(a.ok === false && a.reason === 'size', 'over 20 kB -> refused (size)');
    a = await save(T2, 'learn_done', { P9: 7 }, 0); ok(a.ok === true, "another student's link saves their own copy");
    d = await get(T1); ok(!('P9' in d.stores.learn_done.value), "one student's ticks never reach another");
    a = await save('z'.repeat(40), 'learn_done', { P1: 1 }, 0); ok(a.reason === 'link', 'wrong token -> link');
    a = await save(T1, 'nonsense', { a: 1 }, 0); ok(a.reason === 'store', 'unknown store still refused');
    for (const s of ['records', 'stamps', 'lesson_steps', 'steps_total', 'posture', 'arm_ex', 'checks', 'place']) {
      a = await save(T1, s, { k: 1 }, 0); ok(a.ok === true, `old store ${s} still saves`);
    }
    a = await as('anon', null, `select public.pb_save('${T1}','last_chapter','"p-intervals"'::jsonb,0) v`); ok(a.r.rows[0].v.ok === true, 'last_chapter still saves');
    a = await as('anon', null, `select * from public.progress_store`); ok(!!a.e || a.r.rows.length === 0, 'anon cannot read progress_store directly');
    a = await as('authenticated', A, `select store from public.progress_store where store='learn_done'`); ok(a.r && a.r.rows.length === 1, 'teacher A sees her student\'s learn_done (1 row)');
    a = await as('authenticated', B, `select store from public.progress_store where student_id = ${lit(sA)}`); ok(a.r && a.r.rows.length === 0, "teacher B sees nothing of A's student");
  }
}
console.log(`\n${pass} passed, ${fail} failed`);
