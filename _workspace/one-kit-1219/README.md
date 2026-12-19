# ONE kit: no page number, three sheets open, the Scales cards (her 19 Dec 16:43, 17:03-17:07)

PREPARED, NOT applied. Her step, once: `bash _workspace/one-kit-1219/apply.sh`, then push.

- A. **No page number on one-page sheets.** 53 one-page PDFs in printables/pdf/sheets (open and held): the plaque and its "1" are taken out
  (no-number.py); the chequered band was drawn whole underneath and now runs unbroken. 106 pictures in printables/img/sheets: only the plaque's place is repainted.
  scales-seven-white-keys.pdf (4 pages), the diaries and the books keep their numbers. Run no-number.py last after any sheet generator.
- B. **Open**: The staff and the clefs; Notes, rests and rhythm; Time signatures (`../open-sheets-1219/open.py`). Later sheets: `bash _workspace/open-sheets-1219/apply.sh <page>`.
- C. **The Scales cards on two lines** (`../scales-cards-1219/patch.py`). If she has run that kit already, this one carries on.

Checks: check.py, 53 of 53: at 144 dpi every changed pixel lies in the plaque's place, the only word gone is "1", links the same, one page.
t-open.js (320 / 390 / 1280) and t-pages.js (27 pages and the viewer, 390 / 1280) on the applied copy: ALL OK; the old addresses still move on.
apply.sh on scratch git copies: one commit; second run "Already applied."; after the Scales cards' own kit the same result. A sheet rebuilt by another run in the meantime is left as it is, and named.
Not checked: a real print, Safari, a real phone. No fresh reviewer.
