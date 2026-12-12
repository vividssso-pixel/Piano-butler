# Diploma recital programme planners (Library, nightly run 10-11 Dec 2026)

Part B item 1 of claude/printables-marketing-2026-12-10.md. Three one-page A4 sheets, one per board family (their rules differ: Trinity times exclude breaks between works and need approval for own choice; ABRSM needs 50% from the list; AMEB has Lists A-D). All HELD: pages noindex, no card, not in the sitemap.

Sources (each rule cited in make-planner.py's header): Trinity *Classical Music Performance Diplomas Syllabus* (online edition, March 2026) pp. 11-21; ABRSM *Performance LRSM and FRSM Qualification Specification* (from 2024) pp. 4, 7, 11-12; AMEB *Piano Syllabus 2026* pp. viii-x, 50-51, 77, 79, 81.

Build (cloud workspace: Playwright, Inter installed, python qrcode):
1. `python3 make-planner.py <repo>/_workspace <out>` (fonts from scale-fingering-chart-src-1209.html)
2. `node print.js <out> <repo>/printables/pdf/sheets` (fails if a page overflows)
3. pictures: `pdftoppm -r 110 -jpeg -jpegopt quality=82 -singlefile X.pdf X-page-1` and `-r 73.3 ... quality=85 X` into printables/img/sheets/
4. `python3 make-pages.py <repo> <out>/made.json` -> printables/diploma-programme-planner-<board>.html
5. `node check.js made.json` against the site on :8767 (390 and 1280 px)

Checked 10 Dec: a fresh reviewer compared every statement with the three PDFs: 57 statements, 51 supported as first written, 11 problems (wording, omissions such as Trinity score copies and AMEB AMusA/LMusA repeats, citations); all 11 fixed and re-read against the sources. pdffonts all embedded, A4, one page each, QR decoded. Pages: no errors, no sideways scroll, no broken picture, one `download` per click with item `sheet-diploma-programme-planner-<board>`.

To open (her yes): a card on printables.html (Single pages shelf), remove noindex, sitemap; then the bands on the diploma lists (Part A step 6).

12 Dec 2026 (nightly run): the seven rewordings proposed by the syllabus check `_workspace/director/planner-syllabus-check-2026-12-12.md` (0 contradictions; A21, A22, B18, B20, B25, T14, T22) put on the sheets, and B25 on the ABRSM page's "For exams" line (page patched by hand with the same string as make-pages.py, since make-pages.py takes its CSS from the current scale-fingering-chart.html and would change more than this line). The unchanged script first reprinted the three PDFs pixel for pixel. The Trinity rows go 9.4 -> 8.6 mm so the sheet stays one A4 page (print.js: all fit, at least 6 px above the source line). Text diff of each PDF = the rewordings only; one A4 page, fonts embedded, QR decoded; pictures re-cut. The ABRSM source title now matches the specification's cover: "Music Performance Diplomas from 2024: LRSM and FRSM Qualification Specification (Version 1, November 2023)".
