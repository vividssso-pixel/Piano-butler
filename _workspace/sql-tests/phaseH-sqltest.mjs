// Phase H (family times, Studio F13): PGlite test with made-up data. Run from _workspace/sql-tests with @electric-sql/pglite installed:
//   node phaseH-sqltest.mjs
import { PGlite } from '@electric-sql/pglite';
import fs from 'fs';
const A1 = fs.readFileSync('../../migrations/2026-10-07_phaseA1_student-links.sql','utf8'), F = fs.readFileSync('../../migrations/2026-12-04_phaseF_lesson-requests.sql','utf8'),
      H = fs.readFileSync('../../migrations/2026-12-13_phaseH_family-times.sql','utf8');
const A='11111111-1111-1111-1111-111111111111', B='22222222-2222-2222-2222-222222222222', T1='a'.repeat(40), T2='b'.repeat(40), T3='c'.repeat(40);
let pass=0, fail=0; const ok=(c,m)=>{ if(c){pass++;console.log('PASS',m)}else{fail++;console.log('FAIL',m)} };
for (const [idType, extraType] of [['uuid','text'],['bigint','text'],['uuid','jsonb']]) {
  console.log('\n=== id '+idType+', extra '+extraType);
  const db = new PGlite();
  await db.exec(`create role anon nologin; create role authenticated nologin; create schema auth; create table auth.users(id uuid primary key);
    create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true),'')::uuid $$;
    grant usage on schema public, auth to anon, authenticated; grant execute on function auth.uid() to anon, authenticated;
    alter default privileges in schema public grant all on tables to anon, authenticated;
    insert into auth.users values ('${A}'),('${B}');
    create table public.students(id ${idType} primary key ${idType==='uuid'?'default gen_random_uuid()':'generated always as identity'}, user_id uuid references auth.users(id), name text,
      lesson_day text default 'Monday', lesson_time text default '16:00', lesson_dur int default 45, lesson_day2 text default '', lesson_time2 text default '', extra ${extraType});
    grant all on public.students to anon, authenticated; alter table public.students enable row level security;
    create policy own on public.students for all to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());`);
  const teacherAvail = JSON.stringify({ fee: 50, avail: { cells: ['Tuesday 16:00','Tuesday 16:30','Bogus 99:99'], pref: [{ day: 'Tuesday', time: '16:00' }], note: 'from the enquiry', at: '2026-12-13' } });
  const sA=(await db.query(`insert into public.students(user_id,name,extra) values ('${A}','Mia Kim','{"fee":40,"mobile":"0400 000 000"}') returning id`)).rows[0].id;
  const sB=(await db.query(`insert into public.students(user_id,name) values ('${B}','Leo Park') returning id`)).rows[0].id;
  const sC=(await db.query(`insert into public.students(user_id,name,extra) values ('${A}','Zoe Lee',$1) returning id`, [teacherAvail])).rows[0].id;
  await db.exec(A1);
  const lit=v=>idType==='uuid'?`'${v}'`:v;
  await db.query(`insert into public.student_links(student_id,teacher_id,display_name,token) values (${lit(sA)},'${A}','Mia','${T1}'),(${lit(sB)},'${B}','Leo','${T2}'),(${lit(sC)},'${A}','Zoe','${T3}')`);
  await db.exec(F);
  await db.exec(H); ok(true,'H runs'); await db.exec(H); ok(true,'H runs twice');
  const as=async(role,uid,q,params)=>{ await db.exec(`reset role; select set_config('request.jwt.claim.sub','${uid||''}',false); set role ${role}`); try{return {r:await db.query(q,params)}}catch(e){return {e:e.message}} finally{ await db.exec('reset role') } };
  const save=(tok,v)=>as('anon',null,`select public.pb_save_avail($1,$2::jsonb) v`,[tok, v===null?null:JSON.stringify(v)]).then(x=>x.r?x.r.rows[0].v:{err:x.e});
  const get=(tok)=>as('anon',null,`select public.pb_avail_get($1) v`,[tok]).then(x=>x.r?x.r.rows[0].v:{err:x.e});

  let g=await get(T1); ok(g.ok===true && g.from==='none' && g.avail===null,'get: nothing saved, nothing marked -> from none');
  ok(!JSON.stringify(g).includes('0400') && !JSON.stringify(g).includes('Kim') && !JSON.stringify(g).includes('fee'),'get: no other field of the student (mobile, surname, fee)');
  g=await get(T3); ok(g.ok && g.from==='teacher' && g.avail.cells.length===2 && g.avail.pref.length===1 && g.avail.note==='from the enquiry','get: the teacher\'s marking, cleaned (bogus cell dropped)');
  ok(!JSON.stringify(g).includes('fee'),'get (teacher marking): no fee');
  g=await get('z'.repeat(40)); ok(g.ok===false && g.reason==='link','get: wrong token -> link');
  g=await get('short'); ok(g.ok===false && g.reason==='link','get: short token -> link');

  let s=await save(T1,{ cells:['Wednesday 16:00','Monday 15:30','Monday 15:30','Friday 7:00','Sunday 23:30','<script>'], pref:[{day:'Monday',time:'15:30'},{day:'Funday',time:'10:00'},{day:'Friday',time:'17:15'}], note:'  Not during swimming  ', extra:'ignored', fee: 1 });
  ok(s.ok===true && JSON.stringify(s.avail.cells)===JSON.stringify(['Monday 15:30','Sunday 23:30','Wednesday 16:00']),'save: cells cleaned, de-duplicated, sorted');
  ok(s.avail.pref.length===2 && s.avail.pref[1].time==='17:15' && s.avail.note==='Not during swimming' && !('fee' in s.avail) && !('extra' in s.avail),'save: bad preferred time dropped, note trimmed, unknown keys dropped');
  g=await get(T1); ok(g.from==='family' && g.avail.cells.length===3 && !!g.at,'get after save: the family\'s times, with when');
  s=await save(T3,{ cells:['Thursday 17:00'], pref:[], note:'' }); g=await get(T3); ok(s.ok && g.from==='family' && g.avail.cells[0]==='Thursday 17:00','family save wins over the teacher marking');
  s=await save(T1,{ cells:[], pref:[], note:'' }); ok(s.ok && s.avail.cells.length===0,'save: clearing is allowed');
  s=await save(T1,{ cells:'Monday 15:30' }); ok(s.ok===false && s.reason==='value','save: cells not a list -> value');
  s=await save(T1,{ cells: Array.from({length:337},(_, i)=>'Monday 15:30') }); ok(s.ok===false && s.reason==='value','save: more than 336 cells -> value');
  s=await save(T1,{ pref:[{day:'Monday',time:'15:30'},{day:'Monday',time:'15:30'},{day:'Monday',time:'15:30'},{day:'Monday',time:'15:30'}] }); ok(s.ok===false && s.reason==='value','save: four preferred times -> value');
  s=await save(T1,{ note:'x'.repeat(301) }); ok(s.ok===false && s.reason==='note','save: note over 300 -> note');
  s=await save(T1,[1,2]); ok(s.ok===false && s.reason==='value','save: not an object -> value');
  s=await save(T1,null); ok(s.ok===false && s.reason==='value','save: null -> value');
  s=await save('z'.repeat(40),{cells:[]}); ok(s.ok===false && s.reason==='link','save: wrong token -> link');
  await db.query(`update public.student_links set active=false where token='${T2}'`);
  s=await save(T2,{cells:['Monday 16:00']}); ok(s.ok===false && s.reason==='link','save: inactive link -> link');

  let x=await as('anon',null,`select * from public.student_avail`); ok(!!x.e,'anon cannot read student_avail');
  x=await as('anon',null,`insert into public.student_avail(student_id,teacher_id,avail) values (${lit(sB)},'${B}','{}')`); ok(!!x.e,'anon cannot insert directly');
  x=await as('authenticated',A,`select student_id from public.student_avail`); ok(x.r && x.r.rows.length===2,'teacher A sees her 2 rows');
  x=await as('authenticated',B,`select * from public.student_avail`); ok(x.r && x.r.rows.length===0,'teacher B sees none of A\'s');
  x=await as('authenticated',A,`update public.student_avail set avail='{}' returning student_id`); ok((x.r && x.r.rows.length===0) || !!x.e,'teacher cannot rewrite a family\'s times (no update policy)');
  x=await as('authenticated',A,`insert into public.student_avail(student_id,teacher_id,avail) values (${lit(sB)},'${A}','{}')`); ok(!!x.e,'teacher cannot insert either');
  x=await as('anon',null,`select public.pb_avail_clean('{}'::jsonb)`); ok(!!x.e,'anon cannot call the helper pb_avail_clean');
  x=await as('authenticated',B,`delete from public.student_avail returning student_id`); ok(x.r && x.r.rows.length===0,'teacher B cannot delete A\'s rows');
  x=await as('authenticated',A,`delete from public.student_avail where student_id=${lit(sC)} returning student_id`); ok(x.r && x.r.rows.length===1,'teacher A may delete her own row');

  // 20 saves a day for one link (T1 has saved twice successfully above: 2 so far)
  let last; for (let i=0;i<18;i++) last=await save(T1,{cells:['Monday 16:00']}); ok(last.ok===true,'saves 3..20 go through');
  s=await save(T1,{cells:['Monday 16:00']}); ok(s.ok===false && s.reason==='too_many','save 21 the same day -> too_many');
  await db.query(`update public.student_avail set save_day = save_day - 1`);
  s=await save(T1,{cells:['Monday 16:30']}); ok(s.ok===true,'the next day: saves again');
  // a student deleted -> the row goes with it
  await db.query(`delete from public.students where id=${lit(sA)}`);
  x=await db.query(`select count(*)::int n from public.student_avail where student_id=${lit(sA)}`); ok(x.rows[0].n===0,'deleting a student deletes the family\'s times');
}
console.log(`\n${pass} passed, ${fail} failed`);
