# The shop: what is ready, and the day real sales start (Director room, 31 Dec 2026; her 22:26 "판매셋업 다 끝내놓자 최대한")

## Ready, in test mode
Shop front `buy/index.html` (lists only what is switched on), book page `buy/note-writer-1.html`, Buy on the eight piece pages, sets and pairs, the thank-you page, `account.html`, `admin-shop.html`, Stripe's own coupons.
All held: noindex, not linked. Decided: buy once and keep; books are downloaded on the site; repertoire lists, single sheets and the Scale finder stay free; students get things by link or coupon.

## To switch the new parts on (test mode; hers)
1. SQL Editor: all of `migrations/2026-12-31_phaseQ_shop-all.sql` > Run.
2. Straight after it, Terminal: the three `supabase functions deploy ... --no-verify-jwt` lines (DESIGN.md, step 6). Between 1 and 2 downloads do not work.
3. Push.
4. Test: in admin-shop.html switch "Mozart: Rondo in D, K. 485" on; buy it with a test card or a code; open it; switch it OFF again.

## The day real sales start (after her return), in this order
1. Stripe: activate the account (her personal ABN, bank, identity). Check the ABN's GST line on ABN Lookup first; if it is registered, the price includes GST.
2. Overseas: her 25 Dec decision is Australia only until Stripe Managed Payments is approved. The checkout does NOT block other countries yet: decide on the day (apply for Managed Payments, or a Radar rule on the card's country).
3. Files: the checked PDFs into the private bucket `pb-products`: `note-writer/book-1.pdf` ... (replace the one-page test file!), `rhythm-writer/`, `scales/`, `practice-diary/`. The paths are in the products table. The set needs all eight.
4. Stripe, live mode: copy the live secret key; Developers > Webhooks > the same endpoint and two events again in live mode, copy its signing secret. Settings > Customer emails > Successful payments: on (the receipt).
5. Terminal: `read -s K && supabase secrets set STRIPE_SECRET_KEY="$K" PB_ALLOW_LIVE=yes; unset K` and `read -s W && supabase secrets set STRIPE_WEBHOOK_SECRET="$W"; unset W`.
6. SQL: `update public.pb_shop_settings set test_opens = false;` (test purchases stop opening things; "Test mode" leaves the pages).
7. Coupons again in live mode (test and live are separate): A$12 off, not 100 %.
8. admin-shop.html: switch on only what she has checked.
9. One real purchase with her own card, the download, the refund in Stripe, "Mark refunded" in the admin.
10. Old free PDFs of Scales and the Diary off the public site the same day the paid ones go on sale (plan-payments, "Scales").
11. Open: robots, sitemap, a "Shop" and a "Sign in" link in the header (a patch over the pages), the National Library deposit. The mail service (Resend) must be connected before "Sign in" is linked.

## Known limits
- The piece pages' files are public (site and repository): the lock keeps out a visitor, not somebody who reads the code. Private storage for them is not built.
- "My lists" are not saved to the account yet; ear training does not ask the access table yet.
- Tests: `phaseQ-sqltest.mjs` 26, `t-functions.mjs` 61, `t-shop.py` 54, `t-lock.py` 46; Stripe and the database mocked. Not tested: the real pages after the migration, a real coupon.
