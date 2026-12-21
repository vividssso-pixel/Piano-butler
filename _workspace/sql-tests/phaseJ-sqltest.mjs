// Phase J (payments v1) tests on PGlite. Run from _workspace/sql-tests with @electric-sql/pglite installed:
//   node phaseJ-sqltest.mjs
// Roles as in Supabase: anon (a stranger / a buyer's browser), authenticated (a signed-in user), service_role (Edge Functions).
import { PGlite } from '@electric-sql/pglite';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url));
const J = fs.readFileSync(path.join(here, '../../migrations/2026-12-21_phaseJ_payments.sql'), 'utf8');
const ADMIN = '11111111-1111-1111-1111-111111111111', OTHER = '22222222-2222-2222-2222-222222222222';
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) { pass++; console.log('PASS', m); } else { fail++; console.log('FAIL', m); } };

const db = new PGlite();
await db.exec(`create role anon nologin; create role authenticated nologin; create role service_role nologin bypassrls;
  create schema auth; create table auth.users(id uuid primary key, email text);
  create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true),'')::uuid $$;
  grant usage on schema public, auth to anon, authenticated, service_role;
  grant execute on function auth.uid() to anon, authenticated, service_role;
  alter default privileges in schema public grant all on tables to anon, authenticated, service_role;
  alter default privileges in schema public grant all on functions to anon, authenticated, service_role;
  insert into auth.users values ('${ADMIN}', 'admin@example.test'), ('${OTHER}', 'other@example.test');`);
await db.exec(J); ok(true, 'J runs');
await db.exec(J); ok(true, 'J runs twice');
await db.exec(`insert into public.pb_admins(user_id) select id from auth.users where email = 'admin@example.test' on conflict do nothing`);
await db.exec(`grant all on all tables in schema public to service_role`);

const as = async (role, uid, q) => {
  await db.exec(`reset role; select set_config('request.jwt.claim.sub','${uid || ''}',false); set role ${role}`);
  try { return { r: await db.query(q) }; } catch (e) { return { e: e.message }; } finally { await db.exec('reset role'); }
};
const v = x => x.r && x.r.rows[0] && x.r.rows[0].v;
const S1 = 'cs_test_' + 'a1B2c3D4e5'.repeat(3), S2 = 'cs_test_' + 'Zz9Yy8Xx7W'.repeat(3);

// products: the public list shows prices, never the file path
let x = await as('anon', null, `select public.pb_products_public() v`);
ok(Array.isArray(v(x)) && v(x).length === 2 && v(x)[0].price_cents === 499 && v(x)[0].list_price_cents === 999 && v(x)[1].price_cents === 1999, 'public list: two products, A$4.99 (list 9.99) and A$19.99');
ok(!JSON.stringify(v(x)).includes('pdf'), 'public list never shows a file path');
x = await as('anon', null, `select * from public.products`); ok(!!x.e, 'stranger cannot read the products table');
x = await as('authenticated', OTHER, `select * from public.products`); ok(x.r && x.r.rows.length === 0, 'a signed-in non-admin sees no product rows');
x = await as('authenticated', ADMIN, `select id, file_path from public.products order by sort`); ok(x.r && x.r.rows.length === 2, 'admin sees the products');
x = await as('authenticated', OTHER, `update public.products set price_cents = 50 returning id`); ok(x.r && x.r.rows.length === 0, 'non-admin cannot change a price');

// recording: only the Edge Functions (service role)
x = await as('anon', null, `select public.pb_record_purchase('${S1}','note-writer-1','b@x.test',499,'aud',false,'pi_1','checkout') v`);
ok(!!x.e, 'stranger cannot record a purchase');
x = await as('authenticated', ADMIN, `select public.pb_record_purchase('${S1}','note-writer-1','b@x.test',499,'aud',false,'pi_1','checkout') v`);
ok(!!x.e, 'even the admin cannot call the record function from the browser');
x = await as('service_role', null, `select public.pb_record_purchase('${S1}','note-writer-1','Buyer@X.test',499,'aud',false,'pi_1','checkout') v`);
const first = v(x); ok(first && first.ok && first.created === true && first.token.length === 64, 'service records a paid session (token 64 hex)');
x = await as('service_role', null, `select public.pb_record_purchase('${S1}','note-writer-1','buyer@x.test',499,'aud',false,'pi_1','webhook') v`);
ok(v(x).ok && v(x).created === false && v(x).id === first.id && v(x).token === first.token, 'webhook for the same session (and a replay) gets the same row, idempotent');
x = await as('service_role', null, `select public.pb_record_purchase('${S1}','note-writer-1','buyer@x.test',499,'aud',false,'pi_1','webhook') v`);
ok(v(x).created === false, 'a third replay: still one row');
x = await as('service_role', null, `select count(*)::int v from public.purchases where stripe_session_id = '${S1}'`); ok(v(x) === 1, 'exactly one purchase row for the session');
x = await as('service_role', null, `select public.pb_record_purchase('not-a-session','note-writer-1',null,499,'aud',false,null,'checkout') v`); ok(v(x).reason === 'session', 'malformed session id refused');
x = await as('service_role', null, `select public.pb_record_purchase('${S2}','no-such-book',null,499,'aud',false,null,'checkout') v`); ok(v(x).reason === 'product', 'unknown product refused');
x = await as('service_role', null, `select public.pb_record_purchase('${S1}','note-writer-1-studio',null,1999,'aud',false,null,'checkout') v`); ok(v(x).ok === false && v(x).reason === 'product', 'same session with another product refused');
x = await as('service_role', null, `select buyer_email, amount_cents, livemode, source from public.purchases where id = ${first.id}`);
ok(x.r.rows[0].buyer_email === 'buyer@x.test' && x.r.rows[0].amount_cents === 499 && x.r.rows[0].livemode === false && x.r.rows[0].source === 'checkout', 'row: email lower-cased, amount, test mode, first source kept');

// strangers and buyers read nothing directly
x = await as('anon', null, `select * from public.purchases`); ok(!!x.e, 'stranger cannot read purchases');
x = await as('anon', null, `select * from public.downloads`); ok(!!x.e, 'stranger cannot read downloads');
x = await as('authenticated', OTHER, `select * from public.purchases`); ok(x.r && x.r.rows.length === 0, 'a signed-in non-admin sees no purchases');
x = await as('authenticated', OTHER, `insert into public.purchases(product_id,kind,source,token,expires_at) values ('note-writer-1','free','grant','${'f'.repeat(64)}',now()+interval '1 year')`); ok(!!x.e, 'nobody can insert a purchase directly');
x = await as('anon', null, `insert into public.purchases(product_id,kind,source,token,expires_at) values ('note-writer-1','free','grant','${'f'.repeat(64)}',now()+interval '1 year')`); ok(!!x.e, 'stranger cannot insert a purchase');
x = await as('authenticated', ADMIN, `select id, buyer_email from public.purchases`); ok(x.r && x.r.rows.length === 1, 'admin sees the purchase');

// downloads: only through the Edge Functions; the buyer gets only their own file
x = await as('anon', null, `select public.pb_claim_download('${first.token}', null) v`); ok(!!x.e, 'browser cannot claim a download directly (no file path ever reaches it)');
x = await as('service_role', null, `select public.pb_claim_download('${first.token}', null) v`);
ok(v(x).ok && v(x).file_path === 'note-writer/book-1.pdf' && v(x).downloads === 1 && v(x).max_downloads === 10, 'token: download 1 of 10');
x = await as('service_role', null, `select public.pb_claim_download(null, '${S1}') v`); ok(v(x).ok && v(x).downloads === 2, 'session id (success page reopened): download 2 of 10');
x = await as('service_role', null, `select public.pb_claim_download('${'0'.repeat(64)}', null) v`); ok(v(x).ok === false && v(x).reason === 'not_found', 'wrong token: nothing');
x = await as('service_role', null, `select public.pb_claim_download(null, '${S2}') v`); ok(v(x).ok === false && v(x).reason === 'not_found', 'an unknown (e.g. unpaid) session: nothing');
x = await as('service_role', null, `select public.pb_claim_download('short', null) v`); ok(v(x).reason === 'not_found', 'short token: nothing');
for (let i = 0; i < 8; i++) await as('service_role', null, `select public.pb_claim_download('${first.token}', null)`);
x = await as('service_role', null, `select public.pb_claim_download('${first.token}', null) v`); ok(v(x).ok === false && v(x).reason === 'limit' && v(x).downloads === 10, '11th download: limit');
x = await as('service_role', null, `select count(*)::int v from public.downloads where purchase_id = ${first.id}`); ok(v(x) === 11, 'every try is logged (10 ok + 1 refused)');

// expiry
await db.exec(`update public.purchases set downloads = 0, expires_at = now() - interval '1 minute' where id = ${first.id}`);
x = await as('service_role', null, `select public.pb_claim_download('${first.token}', null) v`); ok(v(x).ok === false && v(x).reason === 'expired', 'expired link: refused');

// admin actions, and nobody else
x = await as('authenticated', OTHER, `select public.pb_admin_fresh_link(${first.id}) v`); ok(v(x).ok === false && v(x).reason === 'admin', 'non-admin: no fresh link');
x = await as('anon', null, `select public.pb_admin_fresh_link(${first.id}) v`); ok(!!x.e, 'stranger cannot call admin functions');
x = await as('authenticated', ADMIN, `select public.pb_admin_fresh_link(${first.id}) v`);
const fresh = v(x); ok(fresh.ok && fresh.token !== first.token, 'admin: fresh link, new token');
x = await as('service_role', null, `select public.pb_claim_download('${first.token}', null) v`); ok(v(x).reason === 'not_found', 'the old token stops working');
x = await as('service_role', null, `select public.pb_claim_download('${fresh.token}', null) v`); ok(v(x).ok && v(x).downloads === 1, 'the fresh token works: 1 of 10, 30 more days');
x = await as('authenticated', OTHER, `select public.pb_admin_set_refunded(${first.id}, true) v`); ok(v(x).reason === 'admin', 'non-admin cannot mark refunded');
x = await as('authenticated', ADMIN, `select public.pb_admin_set_refunded(${first.id}, true) v`); ok(v(x).ok && v(x).refunded_at, 'admin marks refunded');
x = await as('service_role', null, `select public.pb_claim_download('${fresh.token}', null) v`); ok(v(x).reason === 'refunded', 'refunded: download refused');
x = await as('authenticated', ADMIN, `select public.pb_admin_fresh_link(${first.id}) v`); ok(v(x).ok === false, 'refunded: no fresh link');
x = await as('authenticated', ADMIN, `select public.pb_admin_set_refunded(${first.id}, false) v`); ok(v(x).ok && v(x).refunded_at === null, 'admin can undo refunded');
x = await as('authenticated', OTHER, `select public.pb_admin_grant('note-writer-1', 'kid@x.test', 'her student') v`); ok(v(x).reason === 'admin', 'non-admin cannot grant');
x = await as('authenticated', ADMIN, `select public.pb_admin_grant('note-writer-1', ' Kid@X.test ', 'her student') v`);
const grant = v(x); ok(grant.ok && grant.token.length === 64, 'admin grants a free copy');
x = await as('service_role', null, `select kind, source, amount_cents, buyer_email, stripe_session_id from public.purchases where id = ${grant.id}`);
ok(x.r.rows[0].kind === 'free' && x.r.rows[0].source === 'grant' && x.r.rows[0].amount_cents === 0 && x.r.rows[0].buyer_email === 'kid@x.test' && x.r.rows[0].stripe_session_id === null, 'grant row: free, A$0, email trimmed');
x = await as('service_role', null, `select public.pb_claim_download('${grant.token}', null) v`); ok(v(x).ok, 'the free copy downloads');
x = await as('authenticated', ADMIN, `select public.pb_admin_grant('nope', null, null) v`); ok(v(x).reason === 'product', 'grant: unknown product refused');
x = await as('authenticated', OTHER, `select public.pb_admin_set_product('note-writer-1-studio', false) v`); ok(v(x).reason === 'admin', 'non-admin cannot switch a product off');
x = await as('authenticated', ADMIN, `select public.pb_admin_set_product('note-writer-1-studio', false) v`); ok(v(x).ok, 'admin switches the studio licence off');
x = await as('anon', null, `select public.pb_products_public() v`); ok(v(x).length === 1 && v(x)[0].id === 'note-writer-1', 'public list now shows one product');
await as('authenticated', ADMIN, `select public.pb_admin_set_product('note-writer-1-studio', true)`);

// admin check itself
x = await as('authenticated', ADMIN, `select public.pb_is_admin() v`); ok(v(x) === true, 'pb_is_admin: her account true');
x = await as('authenticated', OTHER, `select public.pb_is_admin() v`); ok(v(x) === false, 'pb_is_admin: another account false');
x = await as('anon', null, `select public.pb_is_admin() v`); ok(!!x.e || v(x) === false, 'pb_is_admin: stranger not admin');
x = await as('authenticated', OTHER, `insert into public.pb_admins(user_id) values ('${OTHER}')`); ok(!!x.e, 'nobody can make themselves admin');
x = await as('authenticated', OTHER, `select * from public.pb_admins`); ok(x.r && x.r.rows.length === 0, 'another account cannot see the admin list');
// a second run keeps her edits
await db.exec(`update public.products set price_cents = 599 where id = 'note-writer-1'`);
await db.exec(J);
x = await as('service_role', null, `select price_cents v from public.products where id = 'note-writer-1'`); ok(v(x) === 599, 'a second run does not overwrite her price');
x = await as('service_role', null, `select count(*)::int v from public.purchases`); ok(v(x) === 2, 'a second run keeps every purchase');

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
