// Phase P (piece/*) on PGlite, on J and N:  node phaseP-sqltest.mjs
import { PGlite } from '@electric-sql/pglite';
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)), M = f => fs.readFileSync(path.join(process.env.REPO || path.join(here, '../..'), 'migrations', f), 'utf8');
let pass = 0, fail = 0; const ok = (c, m) => { c ? pass++ : fail++; if (!c) console.log('FAIL', m); };
const db = new PGlite(), T = 'k'.repeat(40), B = '22222222-1111-1111-1111-111111111111';
await db.exec(`create role anon nologin; create role authenticated nologin; create role service_role nologin bypassrls; create schema auth; create table auth.users(id uuid primary key, email text, email_confirmed_at timestamptz);
 create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true),'')::uuid $$; insert into auth.users values ('${B}','b@x.test',now());
 create table public.student_links(token text, active boolean); insert into public.student_links values ('${T}',true),('${'x'.repeat(40)}',false);`);
await db.exec(M('2026-12-21_phaseJ_payments.sql')); await db.exec(M('2026-12-29_phaseN_who-opens-what.sql'));
const can = async (t, u) => { await db.exec(`select set_config('request.jwt.claim.sub','${u || ''}',false)`); return (await db.query(`select public.pb_can_open('piece/mozart-k485',${t ? `'${t}'` : 'null'}) v`)).rows[0].v; };
ok(await can(T) === false, 'before Phase P: closed'); await db.exec(M('2026-12-31_phaseP_piece-pages.sql')); await db.exec(M('2026-12-31_phaseP_piece-pages.sql'));
ok(await can(null) === false, 'visitor closed'); ok(await can(T) === true, 'her student open'); ok(await can('x'.repeat(40)) === false, 'a link switched off: closed'); ok(await can(null, B) === false, 'signed in, not bought: closed');
await db.exec(`insert into public.products (id,title,licence,price_cents,active) values ('piece-k485','Mozart K. 485','personal',1500,true); insert into public.pb_opens values ('piece-k485','piece/*'); insert into public.purchases (product_id,kind,source,buyer_email,token,expires_at) values ('piece-k485','free','grant','b@x.test',public.pb_new_token(),now())`);
ok(await can(null, B) === true, 'bought: open');
await db.exec(`update public.pb_content set level='held' where id='piece/*'`); await db.exec(M('2026-12-31_phaseP_piece-pages.sql')); ok(await can(T) === false, 'a level she changed stays');
console.log(pass, 'passed,', fail, 'failed'); process.exit(fail ? 1 : 0);
