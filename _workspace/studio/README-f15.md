# Studio F15: money, part 2, family invoices (prepared, NOT applied)

Her words 12 Dec 2026, 21:37 (Director's queue, bundle 4 "money"): a Family field groups students into one invoice, a line
per child and a family total, one paid mark per family; no sibling discount.

Prepared by the nightly rooms run of 13 Dec (night) as a patch, because teacher-dashboard.html had 73005e3 within 24 hours.
It is a patch on F14's teacher-dashboard.html, so F13 and F14 go in first.

## What she does
1. `bash _workspace/studio/apply_f13.sh` and `bash _workspace/studio/apply_f14.sh` (if not done yet).
2. `bash _workspace/studio/apply_f15.sh` (stops unless teacher-dashboard.html is F14's tested file, md5 0ac363ba…, and
   clean; checks the tested md5 fa2cbc4e…; commits teacher-dashboard.html alone). No database change.
3. `git push`.
4. For each brother and sister: Edit student → **Family** → the same family name (e.g. "Park"). Case and extra spaces do
   not matter. Nothing is filled in for her.

## What it does (kept in students.extra.family)
- **Edit student:** a "Family" box under Home visits.
- **Fees tab (By month and By term):** two or more children (not paused, not test) with the same family name get ONE card,
  above the single cards: "Park family · 2 children · one invoice", the status, the family total; a line per child (its
  lessons, home visits and her own lines, its GST note, its own total); "Family total · no sibling discount".
- **One invoice:** Text invoice / Email invoice / Invoice (print / PDF) / Copy text go to the family: "Hi Dana, here is the
  piano lesson invoice for Mia and Leo for March 2027." then each child's lines, then the total (with GST as each child's
  setting: "Subtotal $510.00 + GST $30.00 = $540.00"). The printed invoice is addressed to the parent "for Mia R and Leo
  Sample", each child's lines with the child's name under them, then Subtotal / GST / Total. Cash: "in an envelope with
  Mia and Leo's names". The parent's name, mobile, email and "pays by" are the first child's that has each.
- **One number, one set of marks:** opening or copying fixes one invoice number for all the children; Mark sent, Paid, Paid
  (cash), Undo sent, Undo paid, Undo paid and sent, Text reminder / lessons pause / receipt act on the whole family. They
  are written to each child's own invoice record (the same number, each child's own total), so the Month / Term totals,
  "Sent, not paid", the CSV, By month and the Today office keep counting per child exactly as before.
- **Each child's card** opens from the family card ("Each child's card: lesson count, extra lines, contact"): her lesson
  count by hand, extra lines and contact are changed there as before; it has no send or paid buttons of its own, and says
  "In the Park family's invoice: send it and mark it paid on the family card."
- **CSV:** a "Family" column at the end of each row.
- A child with no lessons that month, or no fee, shows on the family card but is not on the invoice.
- The family's message has no lesson link (each child has their own; the single invoice adds it at the end).

## Checked (made-up students; `f13-tests/t-f15.js`, `t-f15-same.js`, `t-f15-inv.js`)
- Sums by hand: Mia R (F14's sample: 4 x $40 + home visits $30 + $20 = $210) and Leo ($45 x 5 + 5 visits x $15 = $300,
  GST added $30 = $330) as the family "Sample" / " sample ": **$210 + $330 = $540.00** (subtotal $510, GST $30). Term 1:
  family $1170 = $510 + $660 (the two term invoices). Leo + a $10 book line on his own card → $551.00 (GST $1), removed →
  $540.00. Ava, alone in family "Other", keeps her own card until Ivy joins "other" in Edit student → a second family.
- Mark sent: both children sent on 1 Mar, totals 210 and 330, one number; "Sent, not paid $540.00"; Paid (cash): both,
  status "Paid · cash", Text receipt; Undo paid and sent: both Not sent. Opening the invoice fixes one number, not Sent.
- `t-f15.js` 1280 **ALL OK**; 390 and 320 the same except "no sideways scroll", which is the old header scroll (10 / 80 px)
  that F13's and F14's files have too (`t-side.js`: equal before and after); the family and child cards end inside the page
  (right edge 374 at 390, 304 at 320).
- No change to any money: `t-f15-same.js`, with families set, F14 against F15: the Fees totals of Jan-Jun 2027 and Terms
  1-4 **IDENTICAL**; `t-f15-inv.js`: all 70 single invoices and messages (month and term, cash, GST included and added, a
  two-rate student with a hand line) **IDENTICAL** byte for byte.
- Regressions on the F15 file: F11 `t-same.js` 144 sums IDENTICAL; `t-f11.js` 1280 ALL OK; `t-f12.js` 1280 and 390
  ALL OK; `t-f13-dash.js` 1280 and 390 ALL OK; `t-f14.js` 1280 ALL OK; JSX compiles.
- `apply_f15.sh` on a scratch git copy of F14's file: commits once (teacher-dashboard.html only, md5 fa2cbc4e…), a second
  run stops. The Mac's patch of its own F13 → F14 → F15 chain gives the tested md5.
- Pictures: `Claude outputs/_nightly-1213l/for-her/` (01 family card 390, 02 printed invoice, 03 paid, 04 each child's
  card, 05 Edit student, and the same at 1280).

## For the Director
1. The family card sits above the single cards (not at the first child's place). Rec. keep.
2. Contact, parent's name and "pays by" are the first child's that has each (no family-level contact). Rec. keep; she fills
   them on one child.
3. A family invoice has no "can't come: online at the usual time" lesson link line (each child has its own link). Rec. keep.
4. Not in F15: By term counting Lesson anyway and one-offs (F11 call 3); By month's table shows no family subtotal. Rec.
   the By term change as its own small patch after her first month with F14/F15.
