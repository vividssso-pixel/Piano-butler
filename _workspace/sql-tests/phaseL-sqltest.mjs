// Phase L (time change from a date + the teacher's offers, Studio L2); setup copied from phaseH-sqltest: PGlite test with made-up data. Run from _workspace/sql-tests with @electric-sql/pglite installed:
//   node phaseH-sqltest.mjs
import { PGlite } from '@electric-sql/pglite';
import fs from 'fs';
const A1 = fs.readFileSync('../../migrations/2026-10-07_phaseA1_student-links.sql','utf8'), F = fs.readFileSync('../../migrations/2026-12-04_phaseF_lesson-requests.sql','utf8'),
      H = fs.readFileSync('../../migrations/2026-12-13_phaseH_family-times.sql','utf8'), L = fs.readFileSync('../../migrations/2026-12-28_phaseL_time-change-offers.sql','utf8');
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
  await db.exec(H); await db.exec(L); ok(true,'L runs'); await db.exec(L); ok(true,'L runs twice');
  const as=async(role,uid,q,params)=>{ await db.exec(`reset role; select set_config('request.jwt.claim.sub','${uid||''}',false); set role ${role}`); try{return {r:await db.query(q,params)}}catch(e){return {e:e.message}} finally{ await db.exec('reset role') } };
  const save=(tok,v)=>as('anon',null,`select public.pb_save_avail($1,$2::jsonb) v`,[tok, v===null?null:JSON.stringify(v)]).then(x=>x.r?x.r.rows[0].v:{err:x.e});
  const get=(tok)=>as('anon',null,`select public.pb_avail_get($1) v`,[tok]).then(x=>x.r?x.r.rows[0].v:{err:x.e});


  // 1. from when
  let s=await save(T1,{ cells:['Tuesday 16:00'], pref:[], note:'', from:'2027-04-27' });
  ok(s.ok && s.avail.from==='2027-04-27' && s.avail.cells.length===1,'save keeps from (a real date)');
  let g=await get(T1); ok(g.avail.from==='2027-04-27','get returns from');
  s=await save(T1,{ cells:[], from:'2027-02-30' }); ok(s.ok && s.avail.from==='','impossible date dropped');
  s=await save(T1,{ cells:[], from:'next term' }); ok(s.ok && s.avail.from==='','not a date dropped');
  s=await save(T1,{ cells:[] }); ok(s.ok && s.avail.from==='','no from: empty');
  s=await save(T1,{ cells:[], fee:1, from:'2027-07-01' }); ok(s.ok && !('fee' in s.avail) && Object.keys(s.avail).sort().join()==='cells,from,note,pref','still nothing else kept');
  g=await get(T3); ok(g.ok && g.from==='teacher' && g.avail.cells.length===2,'teacher marking still read (phase H behaviour)');
  // 2. offers
  const offer=(uid,sid,extra='')=>as('authenticated',uid,`insert into public.time_offers(student_id,day,time,minutes,from_date,note${extra?','+extra.split('=')[0]:''}) values (${lit(sid)},'Tuesday','16:00',30,'2027-04-27','Term 2'${extra?','+extra.split('=')[1]:''}) returning id`);
  let x=await offer(A,sA); ok(x.r && x.r.rows.length===1,'teacher A offers Mia a time'); const o1=x.r.rows[0].id;
  x=await offer(A,sB); ok(!!x.e,'teacher A cannot offer to B\'s student');
  x=await offer(B,sA); ok(!!x.e,'teacher B cannot offer to A\'s student');
  x=await offer(A,sA,"status='yes'"); ok(!!x.e,'teacher cannot insert an answered offer');
  x=await as('anon',null,`insert into public.time_offers(student_id,teacher_id,day,time,from_date) values (${lit(sA)},'${A}','Monday','16:00','2027-04-27')`); ok(!!x.e,'anon cannot insert');
  x=await as('anon',null,`select * from public.time_offers`); ok(!!x.e,'anon cannot read time_offers');
  x=await as('authenticated',B,`select * from public.time_offers`); ok(x.r && x.r.rows.length===0,'teacher B sees none of A\'s offers');
  const og=(tok)=>as('anon',null,`select public.pb_offer_get($1) v`,[tok]).then(x=>x.r?x.r.rows[0].v:{err:x.e});
  const oa=(tok,id,yes)=>as('anon',null,`select public.pb_offer_answer($1,$2,$3) v`,[tok,id,yes]).then(x=>x.r?x.r.rows[0].v:{err:x.e});
  g=await og(T1); ok(g.ok && g.offers.length===1 && g.offers[0].day==='Tuesday' && g.offers[0].from==='2027-04-27' && g.offers[0].status==='sent' && g.offers[0].minutes===30,'family sees the offer');
  ok(Object.keys(g.offers[0]).sort().join()==='answered_at,day,from,id,minutes,note,status,time','family sees only the offer fields');
  g=await og(T3); ok(g.ok && g.offers.length===0,'another family sees nothing');
  g=await og('z'.repeat(40)); ok(g.ok===false && g.reason==='link','wrong token -> link');
  let a=await oa(T3,o1,true); ok(a.ok===false && a.reason==='offer','another family cannot answer it');
  a=await oa(T1,o1,null); ok(a.ok===false && a.reason==='value','no answer -> value');
  a=await oa(T1,o1,true); ok(a.ok && a.status==='yes','family answers Yes');
  a=await oa(T1,o1,false); ok(a.ok===false && a.reason==='answered' && a.status==='yes','a second answer is refused');
  x=await as('authenticated',A,`select status, answered_at is not null ans, done from public.time_offers where id=${o1}`); ok(x.r.rows[0].status==='yes' && x.r.rows[0].ans && x.r.rows[0].done===false,'teacher sees Yes, not done yet');
  x=await as('authenticated',A,`update public.time_offers set done=true where id=${o1} returning id`); ok(x.r && x.r.rows.length===1,'teacher marks it done');
  x=await as('authenticated',B,`update public.time_offers set status='withdrawn' returning id`); ok(x.r && x.r.rows.length===0,'teacher B cannot change A\'s offers');
  x=await offer(A,sA); const o2=x.r.rows[0].id;
  x=await as('authenticated',A,`update public.time_offers set status='withdrawn' where id=${o2} returning id`); ok(x.r && x.r.rows.length===1,'teacher withdraws an offer');
  g=await og(T1); ok(g.offers.length===1 && g.offers[0].status==='yes','withdrawn offer not shown; the answered one still is');
  a=await oa(T1,o2,true); ok(a.ok===false && a.reason==='answered','a withdrawn offer cannot be answered');
  await db.query(`update public.time_offers set answered_at = now() - interval '31 days' where id=${o1}`);
  g=await og(T1); ok(g.offers.length===0,'answers older than 30 days drop off the family page');
  x=await as('anon',null,`select public.pb_avail_clean('{}'::jsonb)`); ok(!!x.e,'anon still cannot call pb_avail_clean');
  await db.query(`delete from public.students where id=${lit(sA)}`);
  x=await db.query(`select count(*)::int n from public.time_offers where student_id=${lit(sA)}`); ok(x.rows[0].n===0,'deleting a student deletes the offers');
}
console.log(`\n${pass} passed, ${fail} failed`);
