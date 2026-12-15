# Studio F18: extra charges, linked families, GST on the student's page

Her words (15 Dec 2026 11:01): "방문레슨 따로 만들 필요없이 추가란에 방문레슨비가 있거나 책값이 있거나 추가할 수 있는 칸만 넣어줘
뭔지는 커스텀으로 적게 그걸 고정비로 넣거나 하는 기능도 있으면 좋겠어 원오프나. 형제의 패밀리칸은 따로 적는 게 아니라 따로 있는
학생을 가족으로 묶는 기능이 있으면 좋겠어. 학생별 gst는 다 다르게 적용이라 선택할 수 있게."
(No separate home-visit feature: just a place to add charges like a home-visit fee or books, with her own name for each,
as a fixed charge or a one-off. Families: link students who already exist, not a typed name. GST chosen per student.)
Director's note 15 Dec 12:58. **Prepared and checked, NOT applied.** No database change: everything is in students.extra.

## What changes
- **A Fees card on the student's page**, right under the top card (above This week / Last lesson):
  - **GST**: the student's own choice (No GST · GST included in the fee · GST added on top), changed right there.
  - **Extra charges**: one line each, with her own name, the amount, how it repeats and a GST tick. "Edit charges"
    opens them in place (Save / Cancel). Kinds:
    - **Every lesson**: once for each lesson on the invoice (one-off lessons too; never a make-up; not in a can't-come
      week; not on a date she left off the invoice), from a date (blank = always).
    - **Every month**: once on each month's invoice that has a lesson; on a term invoice once for each month its
      lessons fall in; from a date.
    - **One-off**: on the invoice that holds its date.
    - A minus amount is a discount. GST unticked = no GST on that line (the rest is taxed the student's way); a new
      line starts unticked, as F16's "+ Add an item" does.
    - **Home visit** tick (every-lesson lines only, one line at most): that line is the home visit F14 built: the
      house on the Schedule and "at the studio / home visit this week / visit fee for this lesson" keep working.
  - **Family**: "Link family" searches her students by name; a tap links them (anyone already linked to that student
    comes along). The page then shows "Sample family: Leo Sample, Ivy Sample". "Unlink <name>" takes one out; if
    only one is left, that one is unlinked too. The family's one invoice (F15, F17's table) uses the linked group.
- **Edit student**: the Home visits box, the visit fee and the typed Family field are gone; the same Extra charges list
  is there instead, and a line says families are linked on the student's page. GST stays where it was (F10).
- **Invoices** (month and term, cards, F17's table, family invoice, message, printed invoice, CSV) carry the charge
  lines like her own lines: "Home visits: 4 x $20.00", "Books", "Exam fee (12 May)", "Discount: 4 x -$5.00". On a fee
  card they show without a remove button ("an extra charge on the student's page"). F16's "+ Add an item" stays for a
  one-time addition on one invoice.

## Old data stays as it was
- A student with F14's `visit` / `visitFee` and no `charges` list shows (and is charged) one every-lesson line,
  "Home visit", GST ticked, exactly as before. The first Save of her charges writes `charges`; the home visit line's
  amount is also written to `visitFee`, and an old `visitFee` is kept when no line is the home visit.
- An old typed `family` shared by two or more students still makes one family (name as typed). Linking writes a group
  id (`famId`) and clears the typed name on the students linked.
- Checked: with the old data every total and every invoice is the same as F17's (below).

## To apply (hers)
1. `bash _workspace/studio/apply_f18.sh` (stops unless teacher-dashboard.html is F17's tested file `67b629b4…`, the one
   applied 14 Dec, with no uncommitted change; checks the result is the tested `86e54476…`; commits that file alone).
2. `git push`.

## Checked (made-up students only)
- `f13-tests/t-f18.js` at 1280 and 412 px: ALL OK. Sums by hand, May 2027:
  - Mia T ($60, Mondays 3-31 May, 17 May can't come, no GST): 5 x $60 = $300 (a can't-come week is still charged,
    F11) + Home visit every lesson 4 x $20 = $80 + Books every month $15 + Exam fee one-off 12 May $85 + Discount every
    lesson 4 x -$5 = -$20 = **$460**.
  - Leo ($45, Tuesdays, GST added): $180 + Travel 4 x $10 + Books $20 (no GST) = $240; GST 10% of $220 = $22; **$262**.
  - Ava ($80, Wednesdays, GST included): $320 + Materials 19 May $33 + Library $11 (no GST) = $364, includes GST
    $32.09 (of $353).
  - Ivy ($40, Fridays): $160 + Snacks $2 every lesson from 15 May (21, 28 May) = **$164**; with GST added: $16, $180.
  - Family Leo + Ivy, linked on Leo's page: $262 + $164 = **$426.00** on the family card.
  - Term 2: Mia T 8 lessons (14 Jun closed) $480 + visits 7 x $20 + Books 2 months $30 + $85 - 7 x $5 = **$700**;
    Leo 9 x $45 + 9 x $10 + 2 x $20 = $535 + GST on $495 = $49.50 = **$584.50**.
  - Old data: Mia R's F14 keys read as "Home visit $20.00 every lesson", $300; an old typed "Lee" / " lee " is one family.
  - The page: GST select at the top, four lines, the Fees card above Last lesson; Edit has four charge rows and no
    Home visits box or Family field; Save from Edit leaves the sums; Unlink leaves no family; no page errors; no
    sideways scroll.
- The older tests: `t-f15-same.js` (Fees totals Jan-Jun 2027 and Terms 1-4, with old visit and family data) and
  `t-f15-inv.js` (70 invoices and messages): **IDENTICAL** F17 vs F18. F11 `t-same.js` 144 sums IDENTICAL. t-f12,
  t-f13-dash, t-f16, t-f16-split (Cards view), t-f17 at 1280 / 412 / 320: ALL OK. The two tests whose form steps used
  the removed Home visits box and Family field run as `t-f14-on18.js` and `t-f15-on18.js` (the same sums; the steps
  now use Extra charges and Link family): ALL OK at 1280 and 412. F11's `t-f11.js` has one failure ("invoice cards")
  that F17's file has too (unchanged). JSX compiles (`jsx-check.js` now checks every text/babel block).
- The F18 code sits in its own `<script type="text/babel">` before the main one: the main block would otherwise pass
  Babel's 500 KB note (a console message on every load).
- apply_f18.sh on a scratch git copy: one commit, the tested md5; a second run says already applied.
- Pictures (made-up data): `Claude outputs/_nightly-1215r/for-her/` at 412 and 1280.

## For the Director
1. **Every month** is charged only in a month that has a lesson (so January before Term 1 has none). Rec. keep.
2. A **new line's GST tick starts off** (as F16's items). Rec. keep; she ticks it for a GST student.
3. **"From"** on every-lesson / every-month lines (filled with today when added), so a new charge does not change
   months already invoiced. Rec. keep.
4. An untaxed **discount** on a GST student still lowers the taxed part (F16's rule, unchanged). Rec. keep for now.
5. The family's name is the shared surname ("Sample family"), else the first names. Rec. keep.
