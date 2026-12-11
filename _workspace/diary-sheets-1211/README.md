# The Practice Diary as single sheets first (her 11 Dec 20:07-20:09)

Four one-page A4 sheets, each with its own page and card: This week (`weekly-practice-sheet`), Staff and keyboard paper, **One key a day** (new) and **My circle of fifths** (the 12-week diary's p. 7, head and foot only). The diary book follows later.

1. `python3 make-sheets.py ../book-v3/practice-diary-src-1211.html <out>` writes `one-key-a-day.html` and `circle-of-fifths-to-colour.html`; print each with `node r.js <html> <pdf>` (Chromium, A4); pictures as make-pictures.sh (`-r 110` page-1, `-r 73.3` card).
2. `python3 diary-sheet-pages.py <repo>` writes the two new pages from the staff and keyboard paper's page, makes "More from the diary" link the four sheets on all four pages, takes out every link to a held page (the diary book is plain text), and adds two hidden cards on printables.html.
3. Opening (her yes): `bash apply.sh` = `open-diary-sheets.py . --go` (robots index, follow; the Single pages shelf visible with only these four cards, every other card hidden + data-held; four sitemap addresses) and one commit. Not in inventory.json, so the list bands do not change.

Checked 11 Dec: both PDFs one page, A4, fonts embedded, QR decoded, looked at; fresh reviewer: no problems (keys 10.6 x 27.6 mm; every circle-of-fifths fact right). Chromium 390/1280 on the four pages and printables.html, held and opened (on a copy): no errors, no sideways scroll, no broken pictures, one `download` per click; opened public shelf = 2 Scales books + exactly these 4 sheets; sitemap valid XML.

Note: weekly-practice-sheet/make-page.py and blank-paper-sheets/make-page.py still write the old diary link and minis; after either, re-run diary-sheet-pages.py.
