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

## 21 Dec 2026 rebuild: no titles from the AMEB book, plus a blank sheet (Library room window; her 22:04-22:06)
Her 11 Dec 21:40 kept the nine closed because they printed exercise codes, titles and purpose lines from the AMEB publication
"Piano Technical Work" (2018); her condition to reopen: a rebuild without them. All ten stay HELD (noindex, no card, not in the sitemap).
- **Nine graded sheets**: each technical exercise row is a blank write-in line with its three circles, as many lines as the grade has
  exercises (Prelim 2, Grades 1-8 3). No code, no title, no purpose line; heading "Technical exercises (write them in)", no count.
  Every numbered scale / arpeggio / chord row (154), the section headings, the circles, the source line and the disclaimer are unchanged.
  Intro: "The scales [and arpeggios [and chord progressions]] for AMEB Piano <grade> in the 2026 syllabus, numbered x.1-x.n, and lines to write
  in your technical exercises." The old "Exercise music: the AMEB book named below" line is now: "This lists the Comprehensive syllabus.
  Piano for Leisure candidates prepare a smaller selection: use the blank sheet, Technical work checklist: write your own."
- **Pages**: description / og / JSON-LD, lead (+ a Leisure line linking the blank page), "On the page" no longer name or count the exercises.
  "More single pages": the neighbours, the blank sheet, All books (the fingering chart only where a page has one neighbour).
- **New: the blank sheet**, `printables/technical-work-checklist-blank.html` + `pdf/sheets/technical-work-blank.pdf` ("Technical work
  checklist: write your own"): a line for the grade or exam, Technical exercises (4 lines), Scales (18), Arpeggios (9), Other (8), three circles
  a line, every line 9 mm; it fills the A4 body (book rule 6). No exam content on it (check-rows.py part 3).
- **How the PDFs are made now** (`build.sh`): the sheets have been on the shared sheet template since 15 Dec (sheet-frame-1215), so print.js
  alone no longer gives the live look. The chain is make-sheets -> print.js -> sheet-frame-1215/frame.js (frame) -> compose.py (content
  block placed, scale 0.9856, as on 15 Dec) -> fix-viewer-band (weekly-sheet-1219) -> no-number (one-kit-1219) -> patch_fonts title
  (ref-polish-1221) -> pdf-titles-1221/set_titles.py (blank added there) -> pictures -> make-pages.py -> check-rows.py; then check.js.
  Proof the chain matches the live look: grade 5's frame rebuilt this way is pixel-identical (100 dpi) to the 21 Dec live PDF outside the
  body box. On Prelim, G4, G6, G8 the QR's pixels differ (qrcode 8.3 picks another mask); it decodes to the same address on all nine.
- Checks 21 Dec: check-rows.py ALL OK (0 hits for 109 exercise titles / purpose texts and 26 codes in 10 PDFs + 10 pages; the same script
  finds 139 in the old files; 154 numbered rows equal the data, 0 differ, counts unchanged; write-in lines = exercises; blank: no exam content).
  check.js 390 / 1280 on all ten pages: 0 errors, no sideways scroll, 0 broken pictures, Download opens view.html with the PDF there, noindex.
  10 PDFs: one A4 page each, fonts embedded, own Title + Author. Before / after pictures: `Claude outputs/_tw-1221/for-her/`.
