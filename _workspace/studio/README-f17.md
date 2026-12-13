# Studio F17: the month's invoices as one compact table, by lesson day

Her words (13 Dec 2026 23:58): "이게 쭉 나열되어있는데 한꺼번에 보기 좋게 하는 방법은? 월화수목금토 이렇게 일별로 보여도 좋고"
(these are listed one after another; how can I see them all at a glance? by day, Mon Tue Wed Thu Fri Sat, would be good).
Director's note 14 Dec 00:42. **Prepared and checked, NOT applied.** No database change.

## What changes (Fees & notices, By month only)
- The invoices are one table instead of a long list of cards. **By day** (the default): Monday, Tuesday, … Sunday, then
  "No lesson day yet". Inside a day, by lesson time.
- One row per invoice: name, lessons this month, extras (home visits and her own items, discounts as minus), total,
  pays by (Bank / Cash), status (Not sent / Sent / Overdue / Paid; a family can also be Partly sent / Partly paid).
- A student with two weekly lessons is under both days: the first row says "also Saturday"; the second is grey,
  "2nd lesson · counted under Wednesday", its total in brackets and not in that day's subtotal.
- A family (F15) is one row under its first child's day, with the children's first names under it.
- A subtotal line under each day. The month total line on top is unchanged; the day subtotals add up to it.
- A tap (or Enter) on a row opens that student's or family's own card right under it: the same card as before, with
  the date chips, + Add an item, invoice, text, Mark sent, Paid. A tap again closes it.
- Filters: All · Not sent · Sent, not paid · Paid, each with its count.
- A switch: **By day | A-Z | Cards**. A-Z is one list by name (each invoice once, no subtotals). Cards is the old list.
  The choice is kept on this device only (localStorage `pb_fees_view_v1`, in try/catch).
- On a phone (under 600 px): Student, Total and Status show; lessons, extras and pays by are in the opened card.
- By term is unchanged (its cards).

Every number in the table is the card's own (feeCalcMonth for a student, feeFamCalc for a family).

## To apply (hers)
1. `bash _workspace/studio/apply_f13.sh` if not done yet (it also changes lesson.html; migration H as README-f13.md says).
2. `bash _workspace/studio/apply_f17.sh`: ONE script for F14 + F15 + F16 + F17. It starts from F13's, F14's, F15's or
   F16's tested teacher-dashboard.html, checks the md5 after every step (tested F17 md5 `67b629b4…`) and commits
   teacher-dashboard.html alone, once. On today's committed file (F12, 73005e3, `64fc80e5…`) it stops and says to run
   apply_f13.sh first. apply_f14/15/16.sh are then not needed.
3. `git push`.

## Checked (made-up students only, May 2027)
- `f13-tests/t-f17.js` at 1280, 390 and 320 px: ALL OK. Groups Monday, Tuesday, Wednesday, Saturday, No lesson day yet;
  Monday = Lee family (Mia R + Ivy) $460, Mia T $300, Noah $225 = $985; Tuesday Leo $198 (GST added, paid cash);
  Wednesday Ava $600 (4 x $80 + 5 Saturdays x $50 + Books $30, GST included); Saturday Ava again, grey, subtotal $0;
  Zoe (no lesson day) last, "—". Month total $1783.00 = the subtotals. Every row's total equals its card's in the Cards
  view, before and after a date left off (Mia T 17 May → $240, month $1723). Filters 4 / 1 / 1; A-Z order; the choice
  kept after a reload; By term shows the cards; the family row opens the family card and Mark sent there turns the row's
  chip to Sent; Ava's Saturday row opens her card under Saturday. At 390 / 320 only Student, Total, Status show; the
  table ends inside the screen; no cell cut off; no page errors.
- The older tests on the F17 file in the Cards view (`FEES_VIEW=cards`, harness.js): t-f16 (1280, 390), t-f16-split,
  t-f15-on16, t-f14, t-f13-dash ALL OK; t-f15-same totals Jan-Jun 2027 and Terms 1-4 IDENTICAL F16 vs F17 (Cards and
  table views); t-f15-inv all 70 invoices and messages IDENTICAL. JSX compiles.
- apply_f17.sh on scratch git copies: from F13's file one commit (F14-F17) with the tested md5; from F16's one commit;
  a second run says already applied; from F12's file it stops (apply_f13.sh first).
- Pictures (made-up data): `Claude outputs/_nightly-1214q/for-her/01-06*-390, -1280`.

## For the Director
1. **"Cards" kept as a third choice** beside By day and A-Z (the note asked for By day | A-Z): the old list stays one tap
   away, and the older tests use it. Rec. keep.
2. **A day that holds only a second lesson shows "subtotal $0.00"** (Ava's Saturday). Rec. keep (it says where the
   money is counted); or hide the subtotal for such a day.
3. **The status chip is short** ("Sent", "Paid"); the dates are in the opened card. Rec. keep.
4. **Days run Monday to Sunday** (her Schedule starts on Sunday). Rec. keep, as her words list 월화수목금토.
