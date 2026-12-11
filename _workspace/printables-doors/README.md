# Printables as doors: the scripts (Library, 10 Dec 2026)

Brief: claude/printables-marketing-2026-12-10.md. Everything is generated from one list, `inventory.json`.

1. `python3 build-inventory.py` writes `inventory.json` (edit the list in this file, never the JSON).
2. Sheet PDFs with their foot line and QR (needs Playwright and the site served locally):
   `node make-sheet-pdfs.js http://localhost:8766 <repo>/printables/pdf/sheets`
   (the app prints them: `drills.html?print=1&book=reference&sheet=<pages>&item=<page name>`).
3. `bash make-pictures.sh <repo>/printables/pdf/sheets <repo>/printables/img/sheets` makes the page pictures.
4. `python3 make-pages.py <repo>` writes `printables/<page>.html` for all 22 (noindex).
5. `python3 update-shelf.py <repo>` points the shelf cards at those pages and adds the Chords one-page line.
6. `node check-pages.js http://localhost:8766` checks 390 and 1280 px and the download event.
7. `python3 make-inventory-md.py <repo> _workspace/director/printables-inventory-<date>.md`.

Not done here: the scale fingering chart's foot line (its own build), the books' foot lines, the bands on the lists.

11 Dec 2026 (nightly run): the scale fingering chart's circles are labelled R · L · BOTH (her 11 Dec 00:06: right hand first, then left, then together) and the subtitle says "both hands going up". Source now `_workspace/scale-fingering-chart-src-1211.html` (the 1210 file kept; it reprints the 10 Dec PDF pixel for pixel): `node print-chart.js <repo>/_workspace/scale-fingering-chart-src-1211.html <repo>/printables/pdf/sheets/scale-fingering-chart.pdf` with Inter installed, then the two pictures as make-pictures.sh. The page's "On the page" line changed in extras.json and, by hand, in printables/scale-fingering-chart.html (do not re-run make-pages.py over the 22 pages: it lacks 567cd54's closing-note CSS).
