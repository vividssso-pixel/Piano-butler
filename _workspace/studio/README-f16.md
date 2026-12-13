# Studio F16: extra items and dates left off a month invoice (prepared, NOT applied)

Her words 13 Dec 2026, 23:55, about the month cards in Fees & notices (Director's note 23:57): "여기에 출장비라던지
책값이라던지 시험비라던지 더할거. 딱 정해지지 않아도 되니 커스텀으로 넣어주고 날짜 언제 빠지는지 선택할 수 있게 하는 것도 있으면 좋겠다."

The nightly rooms run of 14 Dec (just after midnight) prepared this as a patch. teacher-dashboard.html had 73005e3 within
the last 24 hours, so the run did not change the file itself. F16 is a patch on F15's file (F15 sits on F14, F14 on F13).

## What she does
1. `bash _workspace/studio/apply_f13.sh`, if it has not been run yet. Migration H comes with it (see README-f13.md).
2. `bash _workspace/studio/apply_f16.sh`. This one script applies **F14, then F15, then F16** in order, starting from
   F13's, F14's or F15's tested file.
   - Before each step it checks the md5. F16's tested md5 is fa432692….
   - It commits teacher-dashboard.html alone, as one commit.
   - It stops, and commits nothing, if the file is anything else or has uncommitted changes.
   - On F12's file (64fc80e5…) it asks for apply_f13.sh first.
   - If F14 and F15 are already applied, it does F16 only.
3. `git push`.

There is no database change. Everything is kept in `students.extra.invoices["YYYY-MM"]`:
- `extras: [{ label, unit, qty, amount, gst }]`
- `off: ["YYYY-MM-DD", …]`

## What it does (By month only; By term is unchanged)
- **"+ Add an item"** on each student's month card and on each family's card. On the family card she first picks the
  child: the item goes on that child's invoice, and the family total follows.
  - Quick picks: **Travel fee · Books · Exam fee · Other**. "Other" empties the box for any label.
  - Then an amount each and a quantity (1 unless changed). A minus amount is a discount.
  - The button shows the line's total before she adds it ("Add +$30.00").
  - She can add several lines. Each shows on the card with its own "remove".
  - A line shows as "Books: 2 x $15.00" for a quantity above 1.
  - Every line also appears on the invoice (print / PDF), in the text or email message, in Copy text, in the month
    totals, in By month ("items $X") and in the CSV, each on its own line.
- **GST on an item (Director's choice):** lessons and home visits follow the student's GST as before. Each item has its
  own **GST** tick, off unless ticked; the tick shows only for a student who has GST.
  - A ticked item is taxed the student's way: 10 % on top, or included (÷ 11).
  - An unticked item carries no GST. On the student's invoices it reads "Books (no GST)".
  - For a student with no GST, nothing is taxed.
  - Lines saved before F16 have no tick. They keep counting exactly as before, taxed with the student.
- **"Travel fee" is a one-off item.** The regular home-visit fee stays F14's (Edit student, then the Schedule).
- **Date chips:** the month's lesson dates on the card are buttons.
  - A tap leaves a date off this month's invoice. The chip is struck through and says "not charged", and the lesson
    count and total update.
  - A tap again charges it.
  - This is a billing choice only: the Schedule, can't-come and the overrides do not change.
  - A home visit on a date left off is not charged either (no lesson charged, no visit charged).
  - The printed invoice lists the charged dates and then "not charged: 17 May".
  - The message reads "Not charged: 17 May" under the lesson line.
  - By month shows the new count and "1 not charged".
  - The CSV has a new last column, "Not charged".
  - A student with two weekly lessons gets one row of chips per day.
  - If she set the lesson count by hand, the hand count wins and the card says so.
- **Families:** a child's chips are on the child's own card ("Each child's card"). The family card's line for that child
  shows "Not charged: 10 May" and its items, and the family invoice and message carry both.

## Checked (made-up students only; `f13-tests/t-f16.js`, `t-f16-split.js`)
All sums below were worked out by hand. The month is May 2027: five Mondays (3, 10, 17, 24, 31), all in Term 2, no holiday.

**Mia T (Monday, $60, no GST):**
- 5 × $60 = $300.
- 17 May left off: 4 lessons, $240.
- Then Books 2 × $15 and an Exam fee of $85: **$355.00**.
- Message: "4 lessons x $60.00 = $240.00 / Not charged: 17 May / Books: 2 x $15.00: $30.00 / Exam fee: $85.00 /
  Total $355.00".
- Printed invoice: "3 May, 10 May, 24 May, 31 May · not charged: 17 May", both lines, $355.00.
- By month: 4 lessons, "1 not charged", $355.00.
- CSV: the lines, 4, 355.00, Not charged "2027-05-17".
- The Schedule's data did not change.
- Undo, one step at a time: 17 May charged again → $415. Exam fee removed → $330. Books removed → $300.
- A Discount of −$20 → $280.

**GST added (Leo, Tuesday, $45):**
- 4 lessons: $180 + GST $18 = $198.
- Books $20 without the tick: subtotal $200, GST still $18, total $218.
- Exam fee $50 with the tick: subtotal $250, GST $23, **$273**. This is the tax invoice, with "Books (no GST)".
- Both removed → $198.

**GST included (Ava, Wednesday, $80):**
- 4 lessons: $320, which includes GST $29.09.
- Books $22 without the tick: $342, GST still $29.09.
- $11 with the tick: **$353**, GST $30.09 ($331 ÷ 11).

**No GST, with a ticked $50 line:** $350, GST $0.

**A family ("Lee"): Mia R (Monday, $40 + home visit $20) and Ivy (Friday, $40):**
- Family total: $300 + $160 = $460.
- Books $12 for Ivy from the family card: $472.
- Mia R's 10 May left off (lesson and visit): **$412.00**.
- The family message shows "Not charged: 10 May" and Ivy's Books.
- The family invoice shows the same.
- Undo both → $460.

**Two weekly lessons at two rates (Ivy, Friday $40 + Thursday $30):**
- $280.
- Thursday 13 May left off: 3 Thursdays, $250.
- Tapped again → $280.

**By term:** no chips, no "+ Add an item", and the old extra-line form in Contact as before.

**Nothing else changed:**
- `t-f15-same.js`: the Fees totals of Jan–Jun 2027 and Terms 1–4, F15 against F16, **IDENTICAL**.
- `t-f15-inv.js`: all 70 single invoices and messages **IDENTICAL**, including a month line saved before F16.
- F11 `t-same.js`: 144 sums **IDENTICAL**.
- `t-f11.js` (1280): ALL OK.
- `t-f12.js` (1280, 390): ALL OK.
- `t-f13-dash.js` (1280, 390): ALL OK.
- `t-f14.js` (1280): ALL OK. Its old month extra-line step is skipped, because that form moved; t-f16 covers it.
- `t-f15-on16.js` (t-f15 with the add step on F16's form) at 1280: ALL OK.
- At 390, t-f14 and t-f15 fail only on "no sideways scroll", the old 10 px header scroll. F15's own file fails the
  same way.
- The JSX compiles.

**Screens:** Chromium at 390 and 1280 px, no page errors, every card and form ending inside the page.

**The apply script:** apply_f16.sh was run on scratch git copies.
- From F13's file: one commit, F16's md5.
- From F14's file and from F15's file: one commit each.
- A second run says "already applied".
- On F12's file it stops.

Pictures (made-up data): `Claude outputs/_nightly-1213p/for-her/`
- 01: a card with a date left off, Books and an Exam fee
- 02: the add form
- 03: the printed invoice
- 04: GST added with an untaxed and a taxed item
- 05: the family card
- 06: the family invoice
- 07: a child's card with a date left off
- 08: the page
- 09: two rates

Each picture is at 390 and at 1280 px.

## For the Director
1. **GST per item, off unless ticked** (the note's own choice). A ticked item follows the student's GST way. Items
   saved before F16 stay taxed as before. Rec. keep.
2. **A home visit on a date left off is not charged.** Rec. keep (the same as a can't-come week).
3. **A child's date chips are on the child's own card, not on the family card.** Rec. keep; the family card lists
   "Not charged" per child.
4. **The month's old "Extra line" form in Contact is gone** ("+ Add an item" replaces it). The term's stays. Rec. keep.
5. **A count set by hand wins over the chips**, and the card says so. Rec. keep.
