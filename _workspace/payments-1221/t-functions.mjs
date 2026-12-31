// Tests the shop's Edge Function logic (supabase/functions/_shared/shop.ts) with a FAKE Stripe and the REAL SQL of phase J
// on PGlite (the Edge Functions' service role). No key, no network. Run from this folder:
//   npm i @electric-sql/pglite esbuild && node t-functions.mjs
import { PGlite } from '@electric-sql/pglite';
import * as esbuild from 'esbuild';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.join(here, '../..');
const out = path.join(here, '.shop-test.mjs');
await esbuild.build({ entryPoints: [path.join(root, 'supabase/functions/_shared/shop.ts')], outfile: out, format: 'esm', platform: 'neutral', logLevel: 'error' });
const shop = await import(out + '?' + Date.now());
fs.unlinkSync(out);

let pass = 0, fail = 0;
const ok = (c, m) => { if (c) { pass++; console.log('PASS', m); } else { fail++; console.log('FAIL', m); } };

// ── the database: phase J as Supabase would have it ──
const db = new PGlite();
await db.exec(`create role anon nologin; create role authenticated nologin; create role service_role nologin bypassrls;
  create schema auth; create table auth.users(id uuid primary key, email text);
  create function auth.uid() returns uuid language sql stable as $$ select nullif(current_setting('request.jwt.claim.sub', true),'')::uuid $$;
  grant usage on schema public, auth to anon, authenticated, service_role;
  grant execute on function auth.uid() to anon, authenticated, service_role;
  alter default privileges in schema public grant all on tables to anon, authenticated, service_role;
  alter default privileges in schema public grant all on functions to anon, authenticated, service_role;`);
await db.exec(`alter table auth.users add column email_confirmed_at timestamptz; create table public.student_links(token text, active boolean)`);
for (const m of ['2026-12-21_phaseJ_payments', '2026-12-29_phaseN_who-opens-what', '2026-12-31_phaseO_my-books', '2026-12-31_phaseP_piece-pages', '2026-12-31_phaseQ_shop-all']) await db.exec(fs.readFileSync(path.join(root, `migrations/${m}.sql`), 'utf8'));
await db.exec(`grant all on all tables in schema public to service_role`);
const rpc = async (fn, args) => {
  const names = Object.keys(args);
  const sql = `select public.${fn}(${names.map((n, i) => `${n} => $${i + 1}`).join(', ')}) v`;
  await db.exec('set role service_role');
  try { return (await db.query(sql, names.map(n => args[n]))).rows[0].v; } finally { await db.exec('reset role'); }
};
const q = async (sql) => (await db.query(sql)).rows;

// ── a fake Stripe ──
const sessions = new Map(); let nextId = 1; const stripeCalls = [];
let stripeDown = false;
const fakeFetch = async (url, init) => {
  stripeCalls.push({ url, init });
  if (stripeDown) return new Response(JSON.stringify({ error: { type: 'api_error' } }), { status: 500 });
  const u = new URL(url);
  if (init.method === 'POST' && u.pathname === '/v1/checkout/sessions') {
    const f = new URLSearchParams(init.body);
    const id = 'cs_test_' + String(nextId++).padStart(4, '0') + 'AbCdEfGhIjKlMnOp';
    const s = { id, object: 'checkout.session', mode: f.get('mode'), status: 'open', payment_status: 'unpaid', livemode: false,
      amount_total: Number(f.get('line_items[0][price_data][unit_amount]')), currency: f.get('line_items[0][price_data][currency]'),
      metadata: { product_id: f.get('metadata[product_id]') }, customer_details: null, payment_intent: null,
      url: 'https://checkout.stripe.com/c/pay/' + id, _form: f };
    sessions.set(id, s);
    return new Response(JSON.stringify(s), { status: 200 });
  }
  const m = u.pathname.match(/^\/v1\/checkout\/sessions\/(.+)$/);
  if (init.method === 'GET' && m) {
    const s = sessions.get(decodeURIComponent(m[1]));
    return s ? new Response(JSON.stringify(s), { status: 200 }) : new Response(JSON.stringify({ error: { type: 'invalid_request_error' } }), { status: 404 });
  }
  return new Response('{}', { status: 400 });
};
// what the buyer does on Stripe's page (test cards)
const pay = (id, email = 'Buyer@Example.test') => Object.assign(sessions.get(id), { status: 'complete', payment_status: 'paid', customer_details: { email }, payment_intent: 'pi_' + id.slice(-6) });
const declined = (id) => Object.assign(sessions.get(id), { status: 'open', payment_status: 'unpaid' });            // 4000 0000 0000 0002
const threeDsPending = (id) => Object.assign(sessions.get(id), { status: 'open', payment_status: 'unpaid' });      // 4000 0027 6000 3184, not yet confirmed

let clock = Date.parse('2026-12-21T12:00:00Z');
const signed = [];
const deps = (env = {}) => ({
  env: { STRIPE_SECRET_KEY: 'sk_test_FAKE', STRIPE_WEBHOOK_SECRET: 'whsec_FAKE', SITE_URL: 'https://thepianobutler.com', ...env },
  fetch: fakeFetch, rpc,
  signUrl: async (p, name) => { signed.push(p); return `https://sb.example/storage/v1/object/sign/pb-products/${p}?token=x&download=${encodeURIComponent(name)}`; },
  now: () => clock, log: () => {},
});
const req = (body, extra = {}) => new Request('https://fn.example/x', { method: 'POST', headers: { 'content-type': 'application/json', origin: 'https://thepianobutler.com', ...extra }, body: JSON.stringify(body) });
const call = async (h, r, d = deps()) => { const res = await h(r, d); let b = null; try { b = JSON.parse(await res.text()); } catch {} return { s: res.status, b, res }; };

// ── create-checkout ──
let x = await call(shop.handleCreateCheckout, new Request('https://fn.example/x', { method: 'OPTIONS', headers: { origin: 'https://thepianobutler.com' } }));
ok(x.s === 200 && x.res.headers.get('access-control-allow-origin') === 'https://thepianobutler.com', 'CORS preflight answers for the site');
x = await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1' }));
ok(x.s === 200 && x.b.ok && x.b.url.startsWith('https://checkout.stripe.com/'), 'create-checkout: Stripe page URL for Note Writer Book 1');
const f1 = stripeCalls.at(-1); const form1 = new URLSearchParams(f1.init.body);
ok(form1.get('line_items[0][price_data][unit_amount]') === '499' && form1.get('line_items[0][price_data][currency]') === 'aud', 'price from the database: A$4.99 (not from the browser)');
ok(form1.get('success_url') === 'https://thepianobutler.com/buy/success.html?session_id={CHECKOUT_SESSION_ID}' && form1.get('metadata[product_id]') === 'note-writer-1' && form1.get('mode') === 'payment', 'success URL, metadata and mode right');
ok(f1.init.headers.authorization === 'Bearer sk_test_FAKE' && !JSON.stringify(x.b).includes('sk_test'), 'the key goes to Stripe only, never back to the page');
x = await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1', price_cents: 1 }));
ok(new URLSearchParams(stripeCalls.at(-1).init.body).get('line_items[0][price_data][unit_amount]') === '499', 'a price sent by the browser is ignored');
x = await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1-studio', back: 'note-writer-1.html' }));
ok(x.b.ok && new URLSearchParams(stripeCalls.at(-1).init.body).get('line_items[0][price_data][unit_amount]') === '1999', 'studio licence: A$19.99');
x = await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1', back: '../../evil.html' }));
ok(new URLSearchParams(stripeCalls.at(-1).init.body).get('cancel_url') === 'https://thepianobutler.com/buy/index.html?cancelled=1', 'a strange back page is ignored');
x = await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1', back: 'analysis/satie-gymnopedie-1.html' }));
ok(new URLSearchParams(stripeCalls.at(-1).init.body).get('cancel_url') === 'https://thepianobutler.com/analysis/satie-gymnopedie-1.html?cancelled=1', 'cancelled on a piece page: back to it');
x = await call(shop.handleCreateCheckout, req({ product_id: 'no-such-book' })); ok(x.s === 404 && x.b.reason === 'product', 'unknown product: 404');
await db.exec(`update public.products set active = false where id = 'note-writer-1-studio'`);
x = await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1-studio' })); ok(x.s === 404, 'a product switched off cannot be bought');
await db.exec(`update public.products set active = true where id = 'note-writer-1-studio'`);
x = await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1' }), deps({ STRIPE_SECRET_KEY: '' })); ok(x.s === 503 && x.b.reason === 'not_set_up', 'no key set yet: says not set up');
x = await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1' }), deps({ STRIPE_SECRET_KEY: 'sk_live_REAL' })); ok(x.s === 503 && x.b.reason === 'live_blocked', 'a LIVE key is refused (v1 is test mode only)');
x = await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1' }), deps({ STRIPE_SECRET_KEY: 'rk_live_REAL' })); ok(x.b.reason === 'live_blocked', 'a live restricted key is refused too');
stripeDown = true; x = await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1' })); stripeDown = false;
ok(x.s === 502 && x.b.reason === 'stripe', 'Stripe down: a clear error');
x = await call(shop.handleCreateCheckout, new Request('https://fn.example/x', { method: 'POST', body: 'not json' })); ok(x.s === 404, 'junk body: refused');

// ── verify-session (success page) ──
const A = (await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1' }))).b.url.split('/').pop();
x = await call(shop.handleVerifySession, req({ session_id: A }));
ok(x.s === 402 && x.b.reason === 'unpaid', 'not paid yet: no file, no purchase');
ok((await q(`select count(*)::int n from purchases where stripe_session_id='${A}'`))[0].n === 0, 'unpaid: nothing recorded');
pay(A);
x = await call(shop.handleVerifySession, req({ session_id: A }));
ok(x.s === 200 && x.b.ok && x.b.url.includes('note-writer/book-1.pdf') && x.b.downloads === 1 && x.b.max_downloads === 10, 'paid (card 4242): purchase recorded, file link, 1 of 10');
const tokA = x.b.token; ok(/^[a-f0-9]{64}$/.test(tokA), 'the page gets its own saved-link token');
let row = (await q(`select * from purchases where stripe_session_id='${A}'`))[0];
ok(row.buyer_email === 'buyer@example.test' && row.amount_cents === 499 && row.livemode === false && row.source === 'checkout', 'row: buyer email, A$4.99, test mode');
const exp = new Date(row.expires_at) - new Date(row.created_at); ok(Math.abs(exp - 30 * 864e5) < 6e4, 'link window 30 days');
x = await call(shop.handleVerifySession, req({ session_id: A }));
ok(x.b.ok && x.b.downloads === 2 && (await q(`select count(*)::int n from purchases where stripe_session_id='${A}'`))[0].n === 1, 'reopening the success page: a fresh link, still one purchase');
x = await call(shop.handleVerifySession, req({ token: tokA })); ok(x.b.ok && x.b.downloads === 3, 'the saved link (token) works');
x = await call(shop.handleVerifySession, req({ token: 'f'.repeat(64) })); ok(x.s === 403 && x.b.reason === 'not_found', 'a made-up token: nothing');
x = await call(shop.handleVerifySession, req({ token: '<script>' })); ok(x.s === 404, 'junk token refused before the database');
x = await call(shop.handleVerifySession, req({ session_id: 'cs_test_doesNotExist123' })); ok(x.s === 404 && x.b.reason === 'session', 'a wrong session id: Stripe says no, nothing recorded');
x = await call(shop.handleVerifySession, req({ session_id: "x'; drop table purchases;--" })); ok(x.s === 400 && x.b.reason === 'session', 'junk session id refused before Stripe');
x = await call(shop.handleVerifySession, req({ session_id: 'cs_live_' + 'a'.repeat(20) })); ok(x.s === 503 && x.b.reason === 'live_blocked', 'a live session id refused in v1');
const D = (await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1' }))).b.url.split('/').pop(); declined(D);
x = await call(shop.handleVerifySession, req({ session_id: D })); ok(x.s === 402 && x.b.reason === 'unpaid', 'declined card (4000 0000 0000 0002): no file');
const T = (await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1-studio' }))).b.url.split('/').pop(); threeDsPending(T);
x = await call(shop.handleVerifySession, req({ session_id: T })); ok(x.b.reason === 'unpaid', '3-D Secure not yet confirmed: no file');
pay(T, 'teacher@example.test');
x = await call(shop.handleVerifySession, req({ session_id: T })); ok(x.b.ok && x.b.title.includes('studio licence'), '3-D Secure confirmed (card 4000 0027 6000 3184): studio licence file');
// Stripe's own coupons
ok(form1.get('allow_promotion_codes') === 'true', 'the payment page has a place for a promotion code');
ok(form1.get('payment_method_types[0]') === 'card' && ![...form1.keys()].some(k => k.startsWith('payment_method_types') && k !== 'payment_method_types[0]'), 'cards only on the payment page');
const gift = (id, o = {}) => Object.assign(sessions.get(id), { status: 'complete', payment_status: 'no_payment_required', amount_total: 0, customer_details: { email: 'student@example.test' }, payment_intent: null }, o);
const mk = async () => (await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1' }))).b.url.split('/').pop();
const G = await mk(); gift(G);
x = await call(shop.handleVerifySession, req({ session_id: G })); ok(x.b.ok && x.b.url.includes('book-1.pdf'), 'a coupon to A$0: the file, with no card');
row = (await q(`select * from purchases where stripe_session_id='${G}'`))[0]; ok(row.amount_cents === 0 && row.payment_intent === null && row.buyer_email === 'student@example.test', 'row: A$0, the email, no payment');
const G2 = await mk(); gift(G2, { status: 'open' }); x = await call(shop.handleVerifySession, req({ session_id: G2 })); ok(x.b.reason === 'unpaid', 'A$0 but not finished: no file');
const G3 = await mk(); gift(G3, { amount_total: 499 }); x = await call(shop.handleVerifySession, req({ session_id: G3 })); ok(x.b.reason === 'unpaid', 'nothing taken yet but money is owed: no file');
const G4 = await mk(); pay(G4); sessions.get(G4).amount_total = 249; x = await call(shop.handleVerifySession, req({ session_id: G4 })); ok(x.b.ok && (await q(`select amount_cents c from purchases where stripe_session_id='${G4}'`))[0].c === 249, 'half price: the file, and what was really paid');
await db.exec(`delete from purchases where stripe_session_id in ('${G}','${G4}')`);
// expired and limit
await db.exec(`update purchases set expires_at = now() - interval '1 minute' where stripe_session_id='${A}'`);
x = await call(shop.handleVerifySession, req({ session_id: A })); ok(x.s === 403 && x.b.reason === 'expired' && !x.b.url, 'expired link: no file');
await db.exec(`update purchases set expires_at = now() + interval '1 day', downloads = 10 where stripe_session_id='${A}'`);
x = await call(shop.handleVerifySession, req({ token: tokA })); ok(x.b.reason === 'limit' && x.b.downloads === 10, '10 downloads used: no more');
// signing failure
const failSign = { ...deps(), signUrl: async () => null };
await db.exec(`update purchases set downloads = 0 where stripe_session_id='${A}'`);
x = await call(shop.handleVerifySession, req({ token: tokA }), failSign); ok(x.b.ok === false && x.b.reason === 'file', 'file missing in the bucket: a clear error');
ok(signed.every(p => p === 'note-writer/book-1.pdf'), 'only the product file is ever signed');
// a set and a piece
await db.exec(`update public.products set active = true where id in ('note-writer-set','piece-mozart-k485')`);
const mk2 = async id => (await call(shop.handleCreateCheckout, req({ product_id: id }))).b.url.split('/').pop();
const S = await mk2('note-writer-set'); pay(S); x = await call(shop.handleVerifySession, req({ session_id: S })); ok(x.b.ok && x.b.files.length === 8 && x.b.files[1].url.includes('book-2.pdf') && x.b.test === true, 'the set: eight links');
const K = await mk2('piece-mozart-k485'); pay(K); x = await call(shop.handleVerifySession, req({ session_id: K })); ok(x.b.ok && x.b.files.length === 0 && x.b.url === null && x.b.opens[0].url === '/analysis/mozart-rondo-d-major-k485.html', 'a piece: the page it opens');
await db.exec(`delete from purchases where stripe_session_id in ('${S}','${K}')`);

// ── stripe-webhook ──
const ev = (s, type = 'checkout.session.completed', live = false) => JSON.stringify({ id: 'evt_' + s.id.slice(-8), type, livemode: live, data: { object: s } });
const hook = async (payload, { secret = 'whsec_FAKE', at = clock, header } = {}) => {
  const t = String(Math.floor(at / 1000));
  const sig = header ?? `t=${t},v1=${await shop.stripeSignature(secret, t, payload)}`;
  return call(shop.handleWebhook, new Request('https://fn.example/hook', { method: 'POST', headers: { 'stripe-signature': sig }, body: payload }));
};
const W = (await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1' }))).b.url.split('/').pop(); pay(W, 'hook@example.test');
const pW = ev(sessions.get(W));
x = await hook(pW); ok(x.s === 200 && x.b.ok && x.b.created === true, 'webhook (signed): purchase recorded');
x = await hook(pW); ok(x.s === 200 && x.b.ok && x.b.created === false, 'the same webhook replayed: same row (idempotent)');
x = await hook(pW, { at: clock + 60e3 }); ok(x.b.created === false, 'replayed a minute later: same row');
ok((await q(`select count(*)::int n from purchases where stripe_session_id='${W}'`))[0].n === 1, 'one purchase row after three deliveries');
x = await call(shop.handleVerifySession, req({ session_id: W })); ok(x.b.ok && x.b.downloads === 1, 'webhook first, then the success page: the same purchase, file link');
x = await hook(pW, { secret: 'whsec_WRONG' }); ok(x.s === 400 && x.b.reason === 'signature', 'wrong signing secret: refused');
x = await hook(pW, { header: 't=123,v1=deadbeef' }); ok(x.s === 400, 'forged signature: refused');
x = await hook(pW, { header: '' }); ok(x.s === 400, 'no signature: refused');
x = await hook(pW, { at: clock - 10 * 60e3 }); ok(x.s === 400, 'an old captured event (10 min) replayed: refused by the time check');
const tampered = pW.replace('"amount_total":499', '"amount_total":1');
const t0 = String(Math.floor(clock / 1000)); const goodSig = await shop.stripeSignature('whsec_FAKE', t0, pW);
x = await hook(tampered, { header: `t=${t0},v1=${goodSig}` }); ok(x.s === 400, 'a changed body with an old signature: refused');
const U = (await call(shop.handleCreateCheckout, req({ product_id: 'note-writer-1' }))).b.url.split('/').pop();
x = await hook(ev(sessions.get(U))); ok(x.b.ignored === 'unpaid', 'completed but unpaid (delayed method): not recorded');
pay(U); x = await hook(ev(sessions.get(U), 'checkout.session.async_payment_succeeded')); ok(x.b.created === true, 'then async_payment_succeeded: recorded');
x = await hook(ev(sessions.get(U), 'payment_intent.created')); ok(x.b.ignored === 'type', 'other event types: ignored with 200');
x = await hook(ev({ ...sessions.get(U), id: 'cs_live_' + 'b'.repeat(20) }, 'checkout.session.completed', true)); ok(x.b.ignored === 'live', 'a LIVE event is ignored in v1');
x = await hook(ev({ ...sessions.get(U), id: 'cs_test_' + 'c'.repeat(20), metadata: { product_id: 'ghost' } })); ok(x.s === 200 && x.b.ok === false, 'unknown product: not recorded, not retried');
x = await call(shop.handleWebhook, new Request('https://fn.example/hook', { method: 'GET' })); ok(x.s === 405, 'GET refused');

// ── totals the admin page will show ──
const tot = await q(`select count(*)::int n, sum(amount_cents)::int c from purchases where kind='paid'`);
ok(tot[0].n === 4 && tot[0].c === 499 + 1999 + 499 + 499, 'four paid test purchases, A$34.96 in all');

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
