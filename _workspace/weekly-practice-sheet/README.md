# Weekly practice sheet as a single page (Library, nightly run 10-11 Dec 2026)

Part B item 3 of claude/printables-marketing-2026-12-10.md. HELD: the page is noindex, has no card on printables.html and is not in the sitemap.

Source: the Practice Diary line's one-week page, `_workspace/book-v3/diary-line.py` (7f445fb), used unchanged; only its last line (the copyright line) becomes a foot with the page address (`?from=pdf`) and a QR. The shelf copy `Claude outputs/Books - latest/7 Practice diary/Practice diary - one week (A4).pdf` is not touched.

Build (cloud workspace: Playwright, python qrcode; fonts at /tmp/fonts as diary-line.py expects, or the @fontsource woff2 files with FONT_EXT=woff2):
1. `python3 make-sheet.py <repo> out` writes out/week.html.
2. `node print.js out/week.html <repo>/printables/pdf/sheets/weekly-practice.pdf`
3. Pictures as `_workspace/printables-doors/make-pictures.sh`: `pdftoppm -r 110 ... weekly-practice-page-1.jpg`, `-r 73.3 ... weekly-practice.jpg`.
4. `python3 make-page.py <repo>` writes printables/weekly-practice-sheet.html (single-page template of printables/scale-fingering-chart.html).

Checked 10 Dec: A4, one page, fonts embedded; above the foot the page is pixel-identical to the same source printed without the change (100 dpi, 0 rows differ); QR decodes to the page with ?from=pdf; page at 390 and 1280 px: no errors, no sideways scroll, no broken picture, one `download` {item: sheet-weekly-practice} per click.

To open (her yes): a card on printables.html (Single pages shelf), remove noindex, sitemap. Open together with the Practice Diary page, which it links (`practice-diary.html?from=sheet-weekly-practice`, also held).

11 Dec 2026: the "© 2026" overlap was Atkinson Hyperlegible's slashed zero ("2Ø26"), in this sheet and the shelf's one-week page alike. `diary-line.py` now takes U+0030 from Figtree, as the 12-week diary does: copy `_workspace/book-v3/fonts-zero/zero-r.woff2` and `zero-b.woff2` to /tmp/fonts before building. Rebuilt: pixel diff against the 10 Dec PDF = the copyright line only (the zero, and the line's text after it by a fraction of a point); the unchanged script reproduced the 10 Dec PDF exactly first.
