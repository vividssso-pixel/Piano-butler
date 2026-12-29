// Phase N (who can open what) on PGlite, on top of Phase J:  node phaseN-sqltest.mjs
import { PGlite } from '@electric-sql/pglite';
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)), M = f => fs.readFileSync(path.join(process.env.REPO || path.join(here, '../..'), 'migrations', f), 'utf8');
const J = M('2026-12-21_phaseJ_payments.sql'), N = M('2026-12-29_phaseN_who-opens-what.sql');
const U = n => `${n}`.repeat(8) + '-1111-1111-1111-111111111111', ADMIN = U(1), BUYER = U(2), OTHER = U(3), UNCONF = U(4), TOK = 'k'.repeat(40), OFF = 'x'.repeat(40);
let pass = 0, fail = 0; const ok = (c, m) => { c ? pass++ : fail++; if (!c) console.log('FAIL', m); };
const db = new PGlite();
await db.exec(`create role anon nologin; create role authenticated nologin; create role service_role nologin bypassrls;
 create schema auth; create table auth.users(id uuid primary key, email text, email_confirmed_at timestamptz);
 create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true),'')::uuid $$;
 grant usage on schema public, auth to anon, authenticated, service_role; grant execute on function auth.uid() to anon, authenticated, service_role;
 alter default privileges in schema public grant all on tables to anon, authenticated, service_role; alter default privileges in schema public grant all on functions to anon, authenticated, service_role;
 insert into auth.users values ('${ADMIN}','admin@x.test',now()),('${BUYER}','Buyer@X.test',now()),('${OTHER}','other@x.test',now()),('${UNCONF}','late@x.test',null);
 create table public.student_links(token text, active boolean); insert into public.student_links values ('${TOK}',true),('${OFF}',false);`);
await db.exec(J); await db.exec(N); await db.exec(N); ok(true, 'runs twice');
await db.exec(`insert into public.pb_admins(user_id) values ('${ADMIN}')`);
const as = async (role, uid, q) => { await db.exec(`reset role; select set_config('request.jwt.claim.sub','${uid || ''}',false); set role ${role}`);
  try { return (await db.query(q)).rows; } catch (e) { return { e: e.message }; } finally { await db.exec('reset role'); } };
const can = async (uid, id, t) => (await as(uid ? 'authenticated' : 'anon', uid, `select public.pb_can_open('${id}'${t ? `,'${t}'` : ''}) v`))[0].v;
const acc = async (uid, t) => (await as(uid ? 'authenticated' : 'anon', uid, `select public.pb_my_access(${t ? `'${t}'` : 'null'}) v`))[0].v;
// visitor / account / student / admin on the first lines
for (const [id, vis, ac, st] of [['ear/step-1', 1, 1, 1], ['ear/step-2', 0, 1, 1], ['ear/step-4', 0, 0, 1], ['ear/check', 1, 1, 1], ['learn/p1', 0, 0, 0], ['sight-reading/a', 1, 1, 1], ['nothing/here', 0, 0, 0]]) {
  ok(await can(null, id) === !!vis, 'visitor ' + id); ok(await can(OTHER, id) === !!ac, 'account ' + id); ok(await can(null, id, TOK) === !!st, 'student ' + id); ok(await can(ADMIN, id) === true, 'admin ' + id); }
ok(await can(null, 'ear/step-2', OFF) === false, 'a link switched off is a visitor'); ok(await can(UNCONF, 'ear/step-2') === false, 'an unconfirmed email is a visitor');
ok(await can(null, '') === false, 'empty name'); ok((await acc(null)).who === 'visitor' && (await acc(OTHER)).who === 'account' && (await acc(null, TOK)).who === 'student' && (await acc(ADMIN)).who === 'admin', 'who');
// only the admin changes the table
for (const u of [null, OTHER]) { const r = await as(u ? 'authenticated' : 'anon', u, `select public.pb_admin_set_level('learn/*','everyone') v`); ok(r.e || r[0].v.ok === false, 'not the admin: no change'); }
for (const t of ['pb_content', 'pb_opens', 'pb_shop_settings', 'purchases']) { let r = await as('anon', null, `select * from public.${t}`); ok(!!r.e, 'anon cannot read ' + t); r = await as('authenticated', OTHER, `select * from public.${t}`); ok(!r.e && r.length === 0, 'a stranger sees no rows of ' + t); }
ok(!!(await as('authenticated', OTHER, `update public.pb_content set level='everyone'`)).e, 'no direct update'); ok(!!(await as('authenticated', ADMIN, `insert into public.pb_opens values ('note-writer-1','ear/*')`)).e, 'not even the admin writes past the functions');
const adm = q => as('authenticated', ADMIN, `select ${q} v`).then(r => r[0].v);
ok((await adm(`public.pb_admin_set_level('learn/h1','bought','Learn: Chords and triads')`)).ok, 'add a line'); ok((await adm(`public.pb_admin_set_level('learn/h2','bought')`)).reason === 'not_found', 'a new line needs a title'); ok((await adm(`public.pb_admin_set_level('learn/h1','free')`)).reason === 'level', 'unknown level');
await adm(`public.pb_admin_set_level('learn/h2','bought','Learn: Four kinds of triad')`);
await db.exec(`insert into public.products (id,title,licence,price_cents,active) values ('learn-chords','Chords online','personal',900,true)`);
ok((await adm(`public.pb_admin_set_opens('learn-chords','learn/h1',true)`)).ok, 'a product opens it'); ok((await adm(`public.pb_admin_set_opens('learn-chords','learn/zz',true)`)).reason === 'not_found', 'not an unknown part');
// buying
const buy = (s, live) => as('service_role', null, `select public.pb_record_purchase('cs_${live ? 'live' : 'test'}_${s.repeat(12)}','learn-chords','BUYER@x.test',900,'aud',${!!live},null,'webhook') v`);
await db.exec('grant all on all tables in schema public to service_role');
ok(await can(BUYER, 'learn/h1') === false, 'before paying: closed'); const b = (await buy('a'))[0].v; ok(b.ok, 'paid');
ok(await can(BUYER, 'learn/h1') === true, 'after paying: open, the email in another case'); ok(await can(BUYER, 'learn/h2') === false, 'only what was bought'); ok(await can(OTHER, 'learn/h1') === false, 'nobody else'); ok(await can(null, 'learn/h1') === false, 'signed out: closed'); ok(await can(null, 'learn/h1', TOK) === true, 'her student: open');
ok(JSON.stringify((await acc(BUYER)).mine) === '["learn/h1"]' && (await acc(OTHER)).mine.length === 0, 'mine lists my own only'); ok(!JSON.stringify(await acc(BUYER)).includes('x.test'), 'no email in the answer');
await db.exec(`update public.purchases set expires_at = now() - interval '400 days', downloads = 10`); ok(await can(BUYER, 'learn/h1') === true, 'kept for good: the PDF link running out does not close it');
await adm(`public.pb_admin_set_refunded(${b.id}, true)`); ok(await can(BUYER, 'learn/h1') === false, 'refunded: closed'); await adm(`public.pb_admin_set_refunded(${b.id}, false)`);
await db.exec(`update public.pb_shop_settings set test_opens=false`); ok(await can(BUYER, 'learn/h1') === false, 'real sales on: a test purchase opens nothing'); await buy('b', true); ok(await can(BUYER, 'learn/h1') === true, 'a real one does');
await adm(`public.pb_admin_grant('learn-chords','other@x.test','gift')`); ok(await can(OTHER, 'learn/h1') === true, 'a free copy opens it');
await adm(`public.pb_admin_set_level('learn/h1','held')`); ok(await can(BUYER, 'learn/h1') === false, 'held closes it for everyone but the admin'); await adm(`public.pb_admin_set_level('learn/h1','bought')`);
await adm(`public.pb_admin_set_level('ear/*','bought')`); await adm(`public.pb_admin_set_opens('learn-chords','ear/*',true)`); ok(await can(BUYER, 'ear/step-9') === true && await can(BUYER, 'earx/step-9') === false, 'a whole area');
await adm(`public.pb_admin_set_level('ear/step-1','account')`); await db.exec(N); ok(await can(null, 'ear/step-1') === false, 'a second run keeps her level');
for (const f of [`pb_my_email()`, `pb_bought('a')`, `pb_who(null)`]) ok(!!(await as('anon', null, `select public.${f}`)).e, 'inner function closed: ' + f);
ok((await as('anon', null, `select public.pb_products_public() v`))[0].v.length === 3, 'Phase J still answers');
console.log(pass, 'passed,', fail, 'failed'); process.exit(fail ? 1 : 0);
