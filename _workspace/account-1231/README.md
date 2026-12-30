# One sign-in for the whole site: account.html (Director room, 31 Dec 2026)

Her words, 30 Dec: 23:47 "이어트레이닝 뿐만 아니라 로그인이 되면 좋겠는데 전체가 다"; 23:49 "로그인 하면 혜택을 주는걸로 하고 기본 로그인을 만드는게 좋을 듯"; 23:51 yes to a 6-digit code by email, no password.
Plan: project doc `claude/plan-login-and-access-2026-12-30.md`.

- `account.html` (HELD: noindex, not linked, not in the sitemap): email, code, My books with Download, Sign out. Her own account also sees the dashboard and the shop.
- `migrations/2026-12-31_phaseO_my-books.sql`: `pb_my_books()`, `pb_my_book_link(id)`. Run after J and N.
- What is asked: the email, nothing else. The buyer's country is Stripe's to ask at payment; visitors by country are in Google Analytics.
- New accounts get role `learner`: without it drills.html takes a signed-in person for a teacher.
- join.html (Learn's sign-up) is not changed. One of the two goes when this opens.

## Tests
- `node _workspace/sql-tests/phaseO-sqltest.mjs` (PGlite, on J and N).
- `python3 _workspace/account-1231/t-account.py .` (Chromium 320 / 390 / 1280, Supabase mocked).
- NOT tested: the real email, the real code, the real database, Safari, a real phone.

## Her steps
1. Supabase > SQL Editor > New query: paste `migrations/2026-12-31_phaseO_my-books.sql` > Run.
2. Supabase > Authentication > Emails > Templates: put this in BOTH "Magic link or OTP" and "Confirm sign up" (a new address gets the second one):
   - Subject: `Your Piano Butler code`
   - Body: `<h2>Your code: {{ .Token }}</h2><p>Type it on the page where you asked for it. It works for one hour.</p><p>Or open this link on the same device: <a href="{{ .ConfirmationURL }}">Sign in</a></p><p>If you did not ask for it, you can ignore this email.</p>`
   The link stays in: login.html ("Email me a sign-in link") and join.html need it.
3. Supabase > Authentication > URL Configuration > Redirect URLs: add `https://thepianobutler.com/account.html`.
4. Push. Then she signs in at thepianobutler.com/account.html with the email of her Supabase account: the built-in sender reaches only the project's own team, 2 emails an hour, which is enough for this test.
5. Before anyone else can sign in: a mail service (rec. Resend) under Authentication > Emails > SMTP Settings. The account and key are hers; no room sees the key.

## To open (after 1 to 5 and her word)
- "Sign in" in the shared header: `lib/pb-header.css` is on 263 pages but they share no script, so a patch over the pages (`_workspace/site-header-1223/patch_site.py`).
- privacy.html, words for her yes. Under "Information we collect": "Accounts: if you sign in, we keep your email address, the books you have bought and what you save to your account. We do not ask for your name or address. To have your account deleted, use the Contact us form." Under "Third-party services": Supabase (accounts), Stripe (payments), and the mail service.
- Next parts: the email with the download link after a purchase, Stripe coupons (a A$0 order must count as paid in `_shared/shop.ts`), My Lists saved to the account, ear training asking `pb_my_access`.
