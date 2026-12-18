# The weekly practice sheet = the diary's "This week" page (Library, 19 Dec 2026). PREPARED, NOT APPLIED

Director's note 19 Dec 01:47 (her words 00:59-01:00: "우리가 말했던 그 장이 아니었던 거 같아", "응 고쳐줘").
Steps: `bash _workspace/copyright-line-1218/apply.sh` (this kit is built on its result), then `bash _workspace/weekly-sheet-1219/apply.sh`, then push.

- **Sheet** (`make-sheet.py`): page 8 of printables/pdf/practice-diary.pdf itself, not redrawn, at scale 1.0000: the Date / Next lesson line, the list
  with its boxes, How I felt, Notes. Only the diary's head, "My week", title and page number are taken out (not covered). Around it the shared
  sheet template (sheet-frame-1215/frame.js): head, title THIS WEEK, "Free to print again: …", "© 2026 Piano Butler. All rights reserved.", the old QR address.
- **Page** (`patch-pages.py`, exact-once): description, alt text, lead, "On the page", both tips. URL, title, robots, events and layout unchanged. On printables.html only the card's one line changes.
- Pictures: pdftoppm at 110 and 73.3 dpi, the old sizes.
- The old sheet's Name line, Minutes row, four boxes and Grown-up's check are gone, as the diary page has none.
- After this, the two older kits' apply.sh say "differs" on a re-run and change nothing.
- **The pink band** (found by the fresh reviewer, 19 Dec): the template's title lines are a CSS repeating gradient, which Chromium prints as a ShadingType 1 shading;
  the site's viewer (lib/pdfjs) cannot draw it and paints a solid pink band. `fix-viewer-band.py` puts the five lines in as plain rectangles. Run on this sheet AND on the
  22 PDFs waiting in `_workspace/sheet-frame-1215/out/pdf/` (its md5-after.txt updated): all 22 + this one open in view.html with no pink pixel and no console error. Not fixed here: 20 older
  template sheets in printables/pdf/sheets/ (held; keys, signs and how-to-play among them). Run the same script before any of them opens.
- The template's chequered foot ends 4.6 mm from the page edge and the page plaque 3.3 mm: some home printers may clip them at 100 %. Same on every template sheet; Director's call.
- Left: printables-groups-preview.html (noindex preview) keeps the old card line; the shelf's "Practice diary - one week (A4).pdf" keeps the old layout.

Rebuild (cloud): repo/ with these files, work/, @fontsource served at localhost:8766/fs; `make-sheet.py spec`; `frame.js <keys.html> work/specs.json <fonts-fontsource.css> work/frames`; `make-sheet.py compose`; `fix-viewer-band.py work/weekly-practice.pdf`.
Checks: `t-page.js` ALL OK at 390 and 1280 (page, viewer, shelf card); words and line count of the body equal the diary's; QR decoded; fonts embedded; one A4 page.
