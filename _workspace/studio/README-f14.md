# Studio F14: money, part 1, home visits (prepared, NOT applied)

Her words 12 Dec 2026, 21:37 (Director's queue, bundle 4 "money"): a home-visit switch with a visit-fee field per student
and a per-lesson override ("칸을 넣어줘"); its own line in By month and on invoices; a house mark on the slot. The second
half of bundle 4 (family invoices) is NOT in this build: it comes next, as F15.

Prepared by the nightly rooms run of 13 Dec (evening) as a patch, because teacher-dashboard.html had 73005e3 within 24 hours.
It is a patch on F13's teacher-dashboard.html (apply_f13.sh, prepared 71bd457), so F13 goes in first.

## What she does
1. `bash _workspace/studio/apply_f13.sh` (if not done yet; the F13 migration can come before or after).
2. `bash _workspace/studio/apply_f14.sh` (stops unless teacher-dashboard.html is F13's tested file, md5 1f0d960a…, and
   clean; checks the tested md5 0ac363ba…; commits teacher-dashboard.html alone). No database change.
3. `git push`.
4. For each home-visit student: Edit student → tick **Home visits** → **Visit fee per lesson**. (Her own fees: nothing is
   filled in for her.)

## What it does (everything is kept in students.extra)
- **Edit student:** "Home visits" (you go to the student; a house on the Schedule) and, once ticked, "Visit fee per lesson ($;
  on top of the lesson rate)". Unticking keeps the fee for later but stops charging it.
- **Student page:** a "Home visit · $20.00" tag beside the lesson time.
- **Schedule:** a small house before the name on each home-visit lesson. **Today:** a "Home visit" tag on the row.
- **The lesson menu** (Schedule or Today → Change): the tag with that lesson's fee; "At the studio this week" (no visit fee
  for this lesson) or "Home visit this week" (for a student who usually comes to the studio); "Visit fee for this lesson…"
  (blank = the usual). Going back to the student's usual stores nothing. One-offs and make-ups: "Home visit" / "At the
  studio".
- **Invoices (month and term):** the visit fee is its own line, "Home visits: 2 x $20.00", one line per fee, before any line
  she added by hand, inside the subtotal, so the student's GST setting applies to it too. It is on the printed invoice, the
  text / email message, Copy text and the CSV export (Extras column). On the fee card it shows with the dates and "from the
  Schedule; the fee is in Edit student", without a remove button (it follows the Schedule).
- **By month:** the student's row says "· ⌂ 3 home visits $70.00"; the amount and all the totals include it.

### Which lessons carry the visit fee (as built; see the Director questions)
- Every lesson on the month's invoice that is a home visit: weekly lessons and one-offs.
- A **can't-come** week has NO visit fee (her 13 Dec 19:3x "결석때는 방문비 빼야지"); the lesson itself stays on the invoice (F11). In that week the menu shows no visit buttons and the Schedule no house.
- Never a **make-up** (not on the invoice) or a **closed day** (unless Lesson anyway, which is on the invoice).
- **By term:** the term's lesson dates as the term invoice counts them, each week's at-the-studio / fee setting read.
- A lesson count set by hand on the fee card does not change the visit count (it follows the Schedule).

## Checked
- `f13-tests/t-f14.js new.html 1280` (Chromium, fake database, made-up students): **ALL OK**. Sums against hand sums:
  Mia R ($40, Mondays 1, 8, 15, 22 Mar; visit $20; 8 Mar at the studio, 15 Mar $30, 22 Mar can't come, a make-up on
  24 Mar) = 4 x $40 + 1 x $20 + 1 x $30 = $210; Leo ($45 + GST added, 5 Tuesdays, visit $15) = $300 + GST $30 = $330;
  Ava ($80, 5 Wednesdays + a one-off at home on 5 Mar, visit $25) = $480 + $25 = $505; Mia T (no visits) $240 unchanged;
  term 1 for Mia R: 6 x $20 + 1 x $30 (8 Mar and 22 Mar out). Invoice message, printed invoice, By month row and totals
  ($1585.00 = 505 + 120 + 330 + 210 + 240 + 180), fee card (no remove on a visit line; her own line adds $12 and removes cleanly). The can't-come week: no house, no visit tag or buttons in its menu.
  Schedule house on Mia R and Leo, none on Mia T; menu: at the studio this week (stored "no", house gone), back (nothing
  stored), a $25 fee for this lesson (stored, $215 after); Mia T a home visit this week with no fee set (adds nothing, the
  button says where to set the fee); Today tag; Edit student box and fee (stored visit true, visitFee 18), page tag,
  untick. No page errors.
- `t-f14.js` at 390 and 320: the same, except "no sideways scroll", which fails by 10 px at 390 and 80 px at 320 on F13's file
  too (`t-side.js`: Today, Schedule, Students, Fees all 10 / 80 before and after: the header in the test's Tailwind build,
  noted since F11; not changed here).
- Regressions on the F14 file: F11 `t-same.js` **144 sums IDENTICAL** (no visit data → every month and term sum as F13);
  `t-f11.js` 1280 ALL OK (390: the same single 10 px as F13's file); `t-f12.js` 1280 and 390 ALL OK; `t-f13-dash.js`
  1280 and 390 ALL OK; JSX compiles.
- The Mac's patch of F13's file gives the tested md5 0ac363ba… (first version 82adbb8a… charged a can't-come week; changed on her word).
- Pictures: `Claude outputs/_nightly-1213j/for-her/` (01 fee card, 02 printed invoice, 03 Schedule 1280, 04 lesson menu 390,
  05 Today 390, 06 Edit student 390, 07 By month 390, 08 student page).

## For the Director
1. ~~Can't come~~: settled by her 13 Dec, no visit fee in a can't-come week (built).
2. Make-up at home: no visit fee (a make-up is not on the invoice). Rec. keep.
3. The visit line sits before her own extra lines and has no remove button (change it per lesson in the menu). Rec. keep.
4. Family invoices (the other half of bundle 4) next, as F15, on top of F14.
