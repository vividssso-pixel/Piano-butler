# Studio F10: invoices by month, GST per student, Sent by hand (prepared 12 Dec 2026, 22:05-22:50 Sydney)

Her words: 21:36 "그리고 지금은 월별로 보여줘", 21:53 "텀 말고 월별로 해달라니깐 4주 5주씩 보이게"; GST differs by person (21:35, 21:37).
Director's note 21:55. Built on F9 (patch_f9.py, the two-rate term invoice).

## What changes (teacher-dashboard.html, Fees & notices)
1. **Invoices by month (the default).** The cards under By month follow the month picked there: "$ rate a lesson x N lessons",
   N = feeMonthRow's count (the By month card's own): only days inside her terms, public holidays and closed days out
   (Studio details), weeks skipped on the Schedule out, two slots at two rates one line each. Card total, invoice
   (print / PDF), text / email, Copy text, number and Sent / Paid are per student per month:
   `student.extra.invoices["YYYY-MM"]` beside the term keys `"YYYY-Tn"`. Numbers `YY-MM-NN` (27-02-01); term numbers
   27T1-01 unchanged. A count can still be set by hand per month. The month invoice lists the lesson dates; its policy
   line reads "paid once a month … before the month's first lesson" and "A lesson the teacher cancels is not charged"
   (it is skipped on the Schedule, so the month leaves it out).
2. **By month | By term** switch; the term view (Term 1-4, term total, CSV) is unchanged behind it. A month total line
   (total, paid, sent not paid, not sent yet, ex GST and GST) and the month's CSV (with a "GST type" column).
   The By month card now shows each student's total with GST and extra lines, and Ex GST · GST · Total.
3. **GST per student** (Edit student → GST): No GST (default) / GST included in the fee (GST = amount / 11) / GST added on
   top (10%). Students with no choice get none, so nothing is added silently. Studio details' box now reads
   "New students: GST added on top (10%)" and only sets a new student's default; its default is off.
4. **Sent by hand.** Opening Invoice, Text invoice, Email invoice or Copy text only fixes the invoice number; "Mark sent"
   sets Sent; "Undo sent", "Undo paid" and "Undo paid and sent" clear the dates. Works in the term view too
   (the student marked Sent by trying the buttons: Fees → By term → Term 1 → Undo sent).

No database change, no migration, nothing sent.

## Apply
`bash _workspace/studio/apply_f10.sh` — stops unless teacher-dashboard.html is eda614d's (then puts F9 in first) or
eda614d + F9; checks the result's md5 equals the tested file (0350b8b7…); commits teacher-dashboard.html alone. Then push.

## Checks (made-up students only; f10-tests/)
Hand-worked sums (2027 terms and holidays of STUDIO_DEFAULT):
| Sample | Jan 2027 (term starts Thu 28) | Feb 2027 | Mar 2027 (5 Tue/Wed; Mon 29 and Fri 26 holidays) |
|---|---|---|---|
| A: Mon $75 + Thu $50, no GST | Thu 28: 1 x 50 = $50 | 4 x 75 + 4 x 50 = $500 | Mon 4 (29 out) x 75 + Thu 4 x 50 = $500 |
| B: Tue $60, GST on top | 0 | 4 x 60 = 240 + 24 = $264 | 5 x 60 = 300 + 30 = $330 |
| C: Wed $70, GST included, Feb 17 skipped | 0 | 3 x 70 = $210 (GST 19.09) | 5 x 70 = $350 (GST 31.82) |
| D: Fri $80 from 10 Mar | 0 | 0 | 12, 19 (26 out) = $160 |
Feb total $974.00 = ex GST $930.91 + GST $43.09. All equal in the code, on the cards, in the By month card and the totals.
Term view with no GST anywhere: F9 and F10 give the same lessons, totals and messages (16 cases, f10-term.js).
Chromium 390 and 1280: no page errors, no sideways scroll; Copy and Invoice leave Sent empty; Mark sent / Undo sent /
Paid / Undo paid and sent; numbers 27-02-01, 27-02-02; an old term Sent undone; Edit student shows No GST for an
existing student, saves "included", a new student takes "added" when the studio box is on. Invoices looked at.
Pictures: `Claude outputs/_nightly-1212r/for-her/`.

## For her / the Director
- Students marked GST in term invoices before: now none until she sets each one (her 21:37); an invoice already SENT
  keeps its stored total, but its card shows the new figure.
- The Studio office box on Today still counts TERM invoices to send; with month invoices it may nag. Next Studio run.
- Policy line "To stop lessons, tell the teacher at least 2 weeks before the next term" kept as it is.
