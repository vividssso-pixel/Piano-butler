# Technical work checklists, Preliminary to Grade 8 (Library, nightly run 10 Dec 2026)

Part B item 2 of claude/printables-marketing-2026-12-10.md. Nine one-page sheets, all HELD (pages noindex, no card, not in the sitemap).

Source: `data_technical_ameb.js`, checked row by row before the build (0ee9da7, `_workspace/director/technical-work-check-2026-12-10.md`: 219 rows, 0 differ).
Look and fonts: `_workspace/scale-fingering-chart-src-1209.html` (same head, type, colours as the scale fingering chart).

Build (in the cloud workspace: needs Playwright, Inter installed, python qrcode):
1. `python3 make-sheets.py <repo> <out>`: one A4 source page per level, QR to the item page with `?from=pdf`.
2. `node print.js <out> <repo>/printables/pdf/sheets`: fits each to one page (row spacing and type step down until the list fits).
3. Pictures: `pdftoppm -r 110 ... <name>-page-1.jpg` and `-r 73.3 ... <name>.jpg` (as make-pictures.sh).
4. `python3 make-pages.py <repo> <out>/made.json`: `printables/technical-work-checklist-<level>.html` (template of printables/scale-fingering-chart.html).
5. `node check.js <made.json>` against the site served on :8767: 390 and 1280 px.

Checked 10 Dec: a fresh reviewer compared every line of the nine PDFs with the AMEB requirement pages (`AMEB Syllabus/technical pre-4 list.pdf`, `technical 5-8 list.pdf`) and the source line with `Piano Syllabus 2026.pdf`: 154 rows, 26 exercises, 9 subtitles, 9 source lines, 0 differences. pdffonts: all embedded; A4, one page each. Pages: no errors, no sideways scroll, no broken picture, one `download` per click with item `sheet-technical-work-<level>`.

To open (her yes): a card on printables.html (Single pages shelf), remove noindex on the nine pages, sitemap; then the bands on the grade lists (Part A step 6).
