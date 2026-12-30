# Payments v1: Stripe TEST MODE + the shop admin (Studio room, 21 Dec 2026)

Her words 22:39-22:43 and the plan: claude/plan-payments-2026-12-21.md. Access model: claude/decision-access-model-2026-12-21.md.
Nothing here is live. No real money. The Edge Functions refuse a live Stripe key and ignore live events unless the secret
`PB_ALLOW_LIVE=yes` is set (not in v1).

## How it fits together
```
buy/note-writer-1.html (held: noindex, not linked, not in sitemap)
   │ prices: rpc pb_products_public (anon; no file path)
   │ Buy → POST functions/v1/create-checkout {product_id}
   │        price and title read from the products row (never from the browser) → Stripe Checkout Session
   ▼
Stripe's own page (test cards) ── payment ──► Stripe ──► POST functions/v1/stripe-webhook (signature checked)
   │                                                        └► pb_record_purchase(session …, 'webhook')  ┐ same row,
   ▼ success_url                                                                                         │ idempotent
buy/success.html?session_id=cs_test_…                                                                    │ (unique
   │ POST functions/v1/verify-session {session_id}                                                       │ session id)
   │   GET Stripe session: complete + paid? → pb_record_purchase(…, 'checkout') ───────────────────────────┘
   │   pb_claim_download: refunded? expired? 10 used? → count 1 → file path
   │   sign a 5-minute link to pb-products/<path> (PRIVATE bucket) → {url, token, downloads, expires_at}
   ▼
"Download the PDF" + the saved link buy/success.html?t=<token> (the address bar is switched to it).
Reopening either link = a fresh 5-minute file link, while 30 days / 10 downloads allow.

admin-shop.html ── her dashboard sign-in (same browser) ── REST with her JWT ── RLS + pb_is_admin() on every row and action
```

## Tables (migrations/2026-12-21_phaseJ_payments.sql), RLS on each
| Table | What | Who can read / change |
|---|---|---|
| pb_admins | her user id only | she sees her own row; nobody can insert through the API (she adds herself in the SQL Editor) |
| products | id, title, licence (personal / studio), price, list price, file path, download name, on / off | admin reads and switches on / off; anyone gets title + price of active ones through pb_products_public (no file path) |
| purchases | one per Stripe session or free copy: buyer email, amount, test / live, token (64 hex), downloads used / 10, expires (30 days), refunded_at, note | admin reads; NOBODY inserts or updates directly; only the functions below |
| downloads | every download try, ok or why not | admin reads |
| storage bucket `pb-products` | the sold PDFs | PRIVATE, no storage policy: only the Edge Functions (service role) sign a 5-minute link |

## Functions
| Function | Called by | Does |
|---|---|---|
| pb_products_public() | anyone | active products' id, title, licence, price, list price |
| pb_is_admin() | signed in | is this account in pb_admins |
| pb_record_purchase(...) | Edge Functions only (service role) | insert once per Stripe session (`on conflict do nothing`), return its token |
| pb_claim_download(token, session) | Edge Functions only | refunded / expired / limit checks, +1 download, log, file path |
| pb_admin_fresh_link(id) | admin | new token, 0 used, 30 more days (old link dies); not for refunded |
| pb_admin_grant(product, email, note) | admin | a free copy (kind free, A$0) with its own link |
| pb_admin_set_refunded(id, bool) | admin | mark / unmark refunded (the money is refunded in Stripe) |
| pb_admin_set_product(id, bool) | admin | product on / off |

## Edge Functions (supabase/functions/; logic in _shared/shop.ts, tested with mocks)
- create-checkout, verify-session, stripe-webhook. No user JWT needed (config.toml verify_jwt = false; deploy with --no-verify-jwt).
- Secrets (hers, set in Supabase, never in a file): STRIPE_SECRET_KEY (sk_test_…), STRIPE_WEBHOOK_SECRET (whsec_…), SITE_URL.
  SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are given by Supabase.
- CORS: only https://thepianobutler.com (and www).
- Webhook: HMAC-SHA256 over `t.payload`, any v1 matches, 5-minute window; events checkout.session.completed and
  checkout.session.async_payment_succeeded; unpaid sessions and other types answered 200 and ignored.

## Admin check (why it is safe)
admin-shop.html only shows what the database returns for her signed-in token. pb_is_admin() looks her user id up in
pb_admins on the server; every purchases / products / downloads row has an RLS policy `using (pb_is_admin())`; every admin
function starts with the same check. A stranger, or another signed-in teacher, gets nothing (tested: phaseJ-sqltest.mjs).
Her email is never written in a file: she adds herself with one line in the SQL Editor.

Why a separate page, not a dashboard tab: the shop is the business, not her studio; teacher-dashboard.html is her daily
tool (550 KB, its main Babel block at the size note) and its 20 test suites stay untouched.

## Tests (all without her keys)
- `_workspace/sql-tests/phaseJ-sqltest.mjs`: 58 / 58 (PGlite; anon / signed-in / admin / service role). Stranger reads
  nothing; nobody inserts a purchase; only the service role records and claims; idempotent record (3 deliveries, 1 row);
  wrong / short token; unknown session; 10-download limit; expiry; refunded; fresh link kills the old one; grant; product
  off hides it; nobody can make themselves admin; a second run keeps her edited price and every purchase.
- `t-functions.mjs`: 52 / 52 (the three handlers, a fake Stripe, the real SQL on PGlite). Price from the database, not
  the browser; live key refused; not-set-up message; paid (4242), declined (0002), 3-D Secure pending then confirmed (3184);
  wrong / junk / live session ids; reopened success page; saved token; expired; limit; file missing; webhook signed /
  replayed ×3 / wrong secret / forged / no header / 10-minute-old replay / changed body / unpaid / async success / other
  type / live event / unknown product.
- `t-pages.py`: 60 / 60, Chromium 390 and 1280, database and Stripe mocked: buy page (prices, list price, Test mode, sends
  only the product id, cancelled, not-open-yet), success page (download, 9 of 10, address bar switched to the saved link,
  reopen, expired, unpaid after 3 tries, no id), admin (signed out, another account, her account: purchases, tiles,
  fresh link, refunded with confirm, free copy, totals by day / month / product, test / live filter, product off).
  0 console errors, no sideways scroll.
- Run: `cd _workspace/sql-tests && node phaseJ-sqltest.mjs`; `cd _workspace/payments-1221 && node t-functions.mjs`
  (both need `npm i @electric-sql/pglite esbuild`); t-pages.py needs Playwright and the supabase-js UMD file.

## Waits on her (cannot be tested without her keys)
- The real Stripe Checkout page with the three test cards; Stripe's receipt email; the real webhook delivery; the real
  signed link from the bucket; Deno type-check at deploy (the code was compiled with esbuild, not Deno).
- Decisions: prices (placeholders), seller (ABN or Pty Ltd), a shop contact email for "email us" (none on the pages yet),
  whether the buy page should show the book's real cover picture (not put in git: rec. a cover JPG is fine, it is marketing).

## Her steps, in order (test mode)
1. Stripe: create the account at stripe.com; stay in **Test mode** (toggle top right). Developers > API keys: copy the
   **Secret key** that starts `sk_test_`.
2. Supabase > SQL Editor > New query: paste all of `migrations/2026-12-21_phaseJ_payments.sql` > Run.
   New query: `insert into public.pb_admins(user_id) select id from auth.users where email = 'YOUR-SIGN-IN-EMAIL' on conflict do nothing;` > Run.
3. Supabase > Storage: bucket `pb-products` is there and Private. Upload the Note Writer Book 1 PDF into a folder
   `note-writer`, named `book-1.pdf`.
4. Terminal, once: `brew install supabase/tap/supabase`, then `supabase login`, then
   `cd ~/Desktop/Piano\ Butler && supabase link --project-ref icefqxaccclwasnfzgnp`.
5. Terminal, the key without leaving it in the history (paste, Enter; nothing shows):
   `read -s K && supabase secrets set STRIPE_SECRET_KEY="$K" SITE_URL=https://thepianobutler.com; unset K`
6. Terminal: `supabase functions deploy create-checkout --no-verify-jwt && supabase functions deploy verify-session --no-verify-jwt && supabase functions deploy stripe-webhook --no-verify-jwt`
7. Stripe (Test mode) > Developers > Webhooks > Add endpoint:
   `https://icefqxaccclwasnfzgnp.supabase.co/functions/v1/stripe-webhook`, events `checkout.session.completed` and
   `checkout.session.async_payment_succeeded`. Copy its **Signing secret** (`whsec_`), then in Terminal:
   `read -s W && supabase secrets set STRIPE_WEBHOOK_SECRET="$W"; unset W`
8. Push (the held pages go up). Then the room tests in her Chrome: thepianobutler.com/buy/note-writer-1.html with
   4242 4242 4242 4242 (paid), 4000 0000 0000 0002 (declined), 4000 0027 6000 3184 (3-D Secure), any future date, any CVC;
   then thepianobutler.com/admin-shop.html.

## Who can open what (Phase N, 29 Dec 2026; Director room)
Her calls, 29 Dec: buy once and keep it (no subscription); sold one by one; a free account keeps the record and opens a little more. One system for PDFs and online parts.
- `migrations/2026-12-29_phaseN_who-opens-what.sql`, run after Phase J. Tests: `_workspace/sql-tests/phaseN-sqltest.mjs`, 71 / 71. NOT run in Supabase yet; no page asks it yet.
- `pb_content`: a line a part, level everyone / account / bought / held; `ear/*` is the rule for the rest of an area. `pb_opens`: which product opens it. Changing a level needs no deploy.
- A purchase belongs to the email paid with; signing in by email link proves the email. Her students' links open all but `held`.
- `pb_shop_settings.test_opens`: set to false on the day real sales start. Also then: the test card is public knowledge, so switch the product OFF in admin-shop.html between tests.
- Still to build: (1) a "Who can open what" list in admin-shop.html; (2) ear-training asks `pb_my_access` (Dollhouse; its own `earWho` stays as the fallback offline); (3) join.html opens to visitors
  (check Supabase's email sending first: its built-in sender is for testing; privacy.html; parents sign up for children); (4) paid online content in a private bucket behind an Edge Function that asks
  `pb_can_open`; (5) Learn, with the chapters she picks. Learn is NOT opened whole (her 27 Dec 18:21).

## Coupons: Stripe's own (30 Dec 2026, her "그냥 사이트 다운로드로 가자", after "복잡하게 하지말자"; Director room)
- create-checkout asks for `allow_promotion_codes`; a session that a code takes to A$0 counts as paid (`no_payment_required`, mode payment, total 0; Stripe's no-cost orders, API 2023-08-16 or later, ours is 2024-06-20). No table and no admin page of our own. t-functions.mjs 58 / 58.
- **Make the coupon an amount, A$12 off, not 100% off.** Our checkout names each product on the fly, so Stripe cannot tie a coupon to one book: a 100% code would also open the A$79 set.
- Each code: used once (max redemptions 1) and with an end date. Test mode and live mode have separate coupons.
- Books are downloaded on the site only; no email with the file or a link.
- To take effect she deploys again: `supabase functions deploy create-checkout --no-verify-jwt && supabase functions deploy verify-session --no-verify-jwt && supabase functions deploy stripe-webhook --no-verify-jwt`
- Not tested: a real code on Stripe's test page.
