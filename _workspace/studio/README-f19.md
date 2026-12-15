# Studio F19: Fees & notices in three parts; holidays at once

Her words (15 Dec 2026 13:56): "이거 세개 다 스크롤 해서 봐야 하니 불편한데 3개 버튼 나눠서 들어갈 수 있게 하면?" and
"홀리데이에 쉬는 거 혹시 한 번에 적용하는 게 있을까? 하나씩 다 누르고 지우지 않아도 되게?" Director's note 14:00 (her "응").
**Prepared and checked, NOT applied.** No database change.

## What changes
**(A) Fees & notices, one part at a time.** By month / By term stays at the top. Under it are three buttons:
- **This month** (**This term** in By term). This is the first part shown. It has the month buttons and month box, the
  month summary (total, paid, sent, GST, CSV), By day / A-Z / Cards, the status filters and the table or cards. In By
  term it shows the term buttons and the cards, as before.
- **Lessons by student**: the By month list (each student's lessons, rate, amount and how they pay), with its own
  month box.
- **Settings**: Studio details (business name, ABN, bank, the GST default for new students, terms, days with no lesson),
  the list of closed ranges, and the notice to all families. Studio details opens already unfolded here.
- The part last opened is kept on this device (`pb_fees_tab_v1`). This is layout only: every sum, invoice and message
  is unchanged (checked below). One line changed: "Add your bank details in Settings (Studio details) before sending."

**(B) Holidays at once.**
- **Close days** is a button above the Schedule, beside Fitting times. You pick a first day and a last day (leave the
  last blank for one day) and an optional label; there are quick labels: Christmas break, Public holiday, Studio closed.
  The button reads "Close N days". Every lesson in the range is then off: greyed "Holiday" on the Schedule and on Today,
  and not on any month or term invoice.
- **Lesson anyway** on one lesson keeps that lesson, on the invoice, the same as on a closed day today.
- A week that touches a range shows a band, for example "Closed: Christmas break · Mon 21 Dec to Fri 1 Jan · lessons
  off, not on the invoice", with **Undo**. Undo takes the whole range out at once.
- Settings lists every range, each with Undo.
- **A week outside every term** shows a "Holidays" band, and every lesson in it is greyed and off. The lesson menu says
  "Outside your terms: not on the invoice." Lesson anyway keeps one lesson, and that lesson goes on the month's invoice.
  In a term's first or last week, the band names only the days outside the term that have a lesson.
- **Add a term** in Settings: pick the term number and year, and set its first and last day. Any year works, Term 4 2026
  included. A term added this way can be removed again. Then press Save studio details.
- The lesson menu says why a lesson is off: "Closed: <label>", "A closed day (Settings)" or "Outside your terms".

## How it is kept (no database change)
- Closed ranges are kept in the teacher's account settings (`studio.closed`: id, from, to, label), beside terms and
  holidays. Each day of a range counts exactly like a day typed into "Days with no lesson", so the invoices skip it with
  the rule they already use. Undo deletes only the range: a public holiday typed in the list stays.
- Ranges are saved as soon as they are made or undone (read, change, save), and every open view updates. When Studio
  details is saved, it keeps the newest ranges.
- **Before the first term's first day, nothing is judged** (otherwise a missing older term would grey lessons being
  taught now). Her saved terms start with Term 1 2027 (unless she added others), so December 2026 shows no Holidays band
  until she adds Term 4 2026. Once she adds it (for example 13 Oct to 18 Dec), the weeks from 19 Dec show as Holidays.

## To apply (hers)
1. `bash _workspace/studio/apply_f19.sh`. It stops unless teacher-dashboard.html is F18's tested file `86e54476…`
   (applied 15 Dec, 50cc9bc) with no uncommitted change, checks that the result is the tested `99672c43…`, and commits
   that file alone.
2. `git push`.
3. Settings → Add a term → Term 4, 2026 with her real first and last day → Save studio details. Then use Close days for
   the Christmas break if she wants it named.

## Checked (made-up students only: `f13-tests/data.js`)
- `f13-tests/t-f19.js` at 1280 and 412 px: ALL OK. Sums by hand (the Lessons-by-student total and the This-month total
  agree each time):
  - June 2027 before: Mon 7, 21, 28 (14 Jun is King's Birthday), 5 Tuesdays, 5 Wednesdays, 4 Fridays = **$1242.50**.
  - Close 21-25 Jun "Mid-term break": that week's 6 lessons are greyed, and the band and menu say why. With Lesson
    anyway on Ava's Wed 23 Jun: 1242.50 − 314.50 + 80 = **$1008.00**.
  - Week of 5 Jul (Term 2 ends 2 Jul, Term 3 starts 20 Jul): Holidays band, 6 lessons greyed. July = **$524**; with
    Lesson anyway on Mia T's Mon 5 Jul, **$584.00**.
  - Undo from the band: the band is gone, nothing is greyed, June is back to **$1242.50**, and Settings lists no range.
  - Clock 15 Dec 2026: before Term 4 2026 exists, nothing is greyed and December is $0. After Add a term → Term 4, 2026
    (13 Oct to 18 Dec) → Save, December = **$798.50** (Mon 7, 14; Tue 1, 8, 15; Wed 2, 9, 16; Fri 4, 11, 18), and there
    is a "Term 4, 2026" button in By term. 13-19 Dec has no band; 20-26 Dec has the Holidays band, 6 lessons greyed.
  - The parts: three buttons, This month first, By month / By term on top of each, each part shows only its own
    content, the last part opened is kept after a reload, and By term labels the button "This term".
  - (Run once while other browser tests were running in parallel, t-f19 showed 3 timing failures at both widths. Run
    alone it passed ALL OK at both widths, twice at 1280.)
  - No page errors. No sideways scroll at 1280 / 412. At 320 the old 80 px header scroll is still there; F18's file has
    it too.
- **Layout only, proved:** `t-f15-same.js` compares F18 and F19 on the Fees totals Jan-Jun 2027 and Terms 1-4:
  IDENTICAL. `t-f15-inv.js` compares 70 invoices and messages: IDENTICAL. F11 `t-same.js` (144 sums): IDENTICAL.
- The older tests were each run on F18's file and on F19's with the same settings (`F19_AUTOTAB=1`). In that mode the
  test harness presses the part's button that holds what a test asks for; the page itself is not changed. Results were
  the same on both files: t-f16, t-f16-split, t-f14-on18, t-f15-on18 (Cards view), t-f13-dash, t-f17 (1280 / 412 / 320),
  t-f18 (1280 / 412), t-f12, and t-f11 (Cards view; ALL OK on both). JSX compiles (all three blocks).
- The main text/babel block was at Babel's 500 000-character note (499 189). The Fees view, By month, Studio details and
  useStudioSettings therefore moved, changed only as listed, into F19's own block before it. The main block is now
  466 607.
- apply_f19.sh was run on a scratch git copy: it commits once and gives the tested md5, and a second run says it is
  already applied.
- Pictures (made-up data): `Claude outputs/_nightly-1215u/for-her/`.

## For the Director
1. Closed ranges are kept in the studio settings as closed days, not as lesson_overrides rows. One row per lesson would
   be needed for every student in every week. Lesson anyway works on closed days but not on skips. Undo would delete
   rows the slot menu made. The note asked for "Holiday overrides, the same kind the slot menu makes"; the slot menu's
   "Holiday" is exactly this closed-day state. Rec. keep.
2. Before the first term's first day nothing is judged. Rec. keep, so applying F19 now cannot grey her December lessons.
3. Lesson anyway in a week outside the terms goes on the **month** invoice. Term invoices count only term dates, as
   before. Rec. keep.
4. The partial band in a term's first or last week names only the days with a lesson. Rec. keep.
