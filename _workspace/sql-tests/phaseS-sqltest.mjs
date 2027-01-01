// Phase S (private piece pages) on PGlite, on J, N, O, P and Q:  node phaseS-sqltest.mjs   (needs @electric-sql/pglite)
import { PGlite } from '@electric-sql/pglite';
import { pgcrypto } from '@electric-sql/pglite/contrib/pgcrypto';
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url'; import crypto from 'crypto';
const here = path.dirname(fileURLToPath(import.meta.url)), M = f => fs.readFileSync(path.join(process.env.REPO || path.join(here, '../..'), 'migrations', f), 'utf8');
const U = n => `${n}`.repeat(8) + '-1111-1111-1111-111111111111', BUYER = U(2), OTHER = U(3), STU = 'k'.repeat(40), SECRET = 'ab'.repeat(32);
let pass = 0, fail = 0; const ok = (c, m) => { c ? pass++ : fail++; console.log((c ? 'ok   ' : 'FAIL ') + m); };
const db = new PGlite({ extensions: { pgcrypto } });
await db.exec(`create role anon nologin; create role authenticated nologin; create role service_role nologin bypassrls; create schema extensions;
 create schema auth; create table auth.users(id uuid primary key, email text, email_confirmed_at timestamptz);
 create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true),'')::uuid $$;
 grant usage on schema public, auth, extensions to anon, authenticated, service_role; grant execute on function auth.uid() to anon, authenticated, service_role;
 alter default privileges in schema public grant all on tables to anon, authenticated, service_role; alter default privileges in schema public grant all on functions to anon, authenticated, service_role;
 insert into auth.users values ('${BUYER}','buyer@x.test',now()),('${OTHER}','other@x.test',now()); create table public.student_links(token text, active boolean); insert into public.student_links values ('${STU}', true);`);
for (const f of ['2026-12-21_phaseJ_payments.sql', '2026-12-29_phaseN_who-opens-what.sql', '2026-12-31_phaseO_my-books.sql', '2026-12-31_phaseP_piece-pages.sql', '2026-12-31_phaseQ_shop-all.sql']) await db.exec(M(f));
const S = M('2027-01-01_phaseS_private-piece-pages.sql'); await db.exec(S); await db.exec(S); ok(true, 'runs twice');
const as = async (role, uid, s) => { await db.exec(`reset role; select set_config('request.jwt.claim.sub','${uid || ''}',false); set role ${role}`); try { return (await db.query(s)).rows; } catch (e) { return { e: e.message }; } finally { await db.exec('reset role'); } };
await db.exec('grant all on all tables in schema public to service_role');
const key = async (id, v, t, u) => { const r = await as(u ? 'authenticated' : 'anon', u, `select public.pb_page_key('${id}','${v}',${t ? `'${t}'` : 'null'}) v`); return r.e ? 'ERR ' + r.e : r[0].v; };
const V = '0123456789abcdef', want = crypto.createHmac('sha256', SECRET).update('piece/mozart-k485|' + V).digest('hex');
ok(await key('piece/mozart-k485', V, STU) === null, 'no secret set yet: no key, even for her student');
await db.exec(`insert into pb_private.page_secret(id, secret) values (1, '${SECRET}') on conflict (id) do update set secret = excluded.secret, set_at = now()`);
ok(await key('piece/mozart-k485', V, STU) === want, 'her student: the key, equal to the one the deploy makes (Node HMAC)');
ok(await key('piece/mozart-k485', V, null) === null, 'a visitor: no key');
ok(await key('piece/mozart-k485', V, 'f'.repeat(64)) === null, 'a made-up link: no key');
ok(await key('piece/mozart-k485', 'ABCDEF0123456789', STU) === null && await key('piece/mozart-k485', 'abc', STU) === null && await key('piece/mozart-k485', '0123456789abcdef0', STU) === null, 'a bad version: no key');
ok(await key('ear/grade-4', V, STU) === null && await key('../etc', V, STU) === null, 'only piece/ ids');
ok(await key('piece/mozart-k485', 'fedcba9876543210', STU) !== want, 'another version, another key');
ok(await key('piece/bach-bwv799', V, STU) === crypto.createHmac('sha256', SECRET).update('piece/bach-bwv799|' + V).digest('hex'), 'each piece its own key');
let k = 0; const buy = async (id, mail = 'buyer@x.test') => (await as('service_role', null, `select public.pb_record_purchase('cs_test_${String(++k).padStart(12, 'q')}','${id}','${mail}',100,'aud',false,null,'checkout') v`))[0].v;
const bp = await buy('piece-mozart-k485');
ok(await key('piece/mozart-k485', V, bp.token) === want, 'the buyer’s link: the key');
ok(await key('piece/bach-bwv799', V, bp.token) === null, 'but not for another piece');
ok(await key('piece/mozart-k485', V, null, BUYER) === want && await key('piece/mozart-k485', V, null, OTHER) === null, 'signed in: the buyer yes, another account no');
await db.exec(`update public.purchases set refunded_at = now() where token = '${bp.token}'`);
ok(await key('piece/mozart-k485', V, bp.token) === null, 'refunded: no key');
for (const role of ['anon', 'authenticated']) {
  const r = await as(role, role === 'authenticated' ? OTHER : null, `select secret from pb_private.page_secret`);
  ok(!!r.e, `${role} cannot read the secret (${(r.e || '').slice(0, 40)})`);
}
const r2 = await as('authenticated', OTHER, `insert into pb_private.page_secret(id, secret) values (1, '${'cd'.repeat(32)}') on conflict (id) do update set secret = excluded.secret`);
ok(!!r2.e, 'nobody but the owner can change it');
ok(!!(await db.query(`select 1`)).rows && (await db.query(`select secret from pb_private.page_secret`)).rows[0].secret === SECRET, 'the secret is unchanged');
let bad = false; try { await db.exec(`insert into pb_private.page_secret(id, secret) values (1, 'short') on conflict (id) do update set secret = excluded.secret`); } catch (e) { bad = true; }
ok(bad, 'a secret that is not 64 hex is refused');
console.log(pass, 'passed,', fail, 'failed'); process.exit(fail ? 1 : 0);
