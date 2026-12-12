# Studio F9: the term invoice with two rates (board item after F8; prepared 12 Dec 2026, 21:00-21:40 Sydney nightly run)

Why: F8 (eda614d) gave each weekly lesson its own rate and the By month card prices each slot at its rate, but the term
invoice (feeCalc) multiplied every lesson by the 1st lesson's rate. A student with two weekly lessons at $75 / $50 would
have been invoiced $1650 instead of $1347.50 for Term 1 2027 (made-up student, GST on).

- `patch_f9.py`: the change. Only when a student has a 2nd weekly lesson AND its rate differs from the 1st ("split"):
  one invoice line per slot (day, minutes of that slot, lessons, rate, amount); the message lists both lines then
  Subtotal + GST (or Total without GST); the Fees row shows a lesson count per slot (hand-set as lessonsSet1 / lessonsSet2
  in invoices[term]); the CSV writes "9 + 11" and "75.00 / 50.00". Teacher-cancelled lessons of last term come off the
  slot whose weekday the cancelled lesson fell on (any other day: the 1st lesson). Everyone else: unchanged.
- `apply_f9.sh`: stops unless teacher-dashboard.html is still eda614d's (md5 611771a9…); applies; commits the one file.
- `tests/`: the made-up-data checks (fake Supabase; React UMD and Tailwind browser build from npm).

Checks (made-up students, Chromium): Babel compiles; Term 1 2027 two-rate student 9 Mon x $75 + 11 Thu x $50 = $1225
(+ GST $1347.50), equal to the By month months inside the term (Jan 50 + Feb 500 + Mar 500 + Apr 175); Term 2 with three
cancelled lessons (Thu, Mon, Thu) 7 x $75 + 8 x $50; the same-rate two-lesson student and the one-lesson student
byte-equal messages, totals and CSV rows before and after; hand-set counts saved per slot; 390 and 1280 px no sideways
scroll, no page errors; invoice looked at. Pictures: `Claude outputs/_nightly-1212n/for-her/`.

Open (hers): an invoice already SENT under the old rule keeps its stored total; check any two-rate family by hand.
