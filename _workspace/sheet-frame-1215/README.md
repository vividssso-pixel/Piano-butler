# The old-style one-page sheets on the shared sheet template (Library, nightly run 15 Dec 2026)

Director's note 15 Dec 20:06 (her 17:27 on 'All 24 scales: the fingers': "여기에도 같게 적용해야 하는 거 아녀?"; her yes 20:06).
PREPARED, NOT APPLIED (with the 16 Dec copyright line, §6). Her one step: `bash _workspace/sheet-frame-1215/apply.sh`, then push.

## 1. Inventory (printables/pdf/sheets, 44 PDFs)
See `inventory.md`. **22 one-page sheets were in the OLD style** ("THE PIANO BUTLER" head with a thin double rule, a
"FREE TO PRINT" kicker and a big title, a plain foot); 21 already use the shared template's head and foot; 1 is not a
one-page sheet (scales-seven-white-keys.pdf, 4 pages, the No. 3 post) and was left.

## 2. What the kit does
Only the top band, the title and the foot change. The content of every sheet is the old PDF's own drawing, not rebuilt:
- `analyze.py`: finds each old sheet's head, kicker + title and foot, reads the foot's words and decodes its QR, and writes a
  copy with those three parts REMOVED (PyMuPDF redaction: the words and lines are taken out, not covered), so the new PDF
  carries no hidden old text. The diary-shell sheets' hidden cream page fill is painted white (it bled as a hairline at a clip edge).
- `specs.py` + `frame.js`: one frame per sheet on the shared template, taken from the app's print of the reference sheets
  (`_workspace/reference-sheets-1214/src/keys.html`, as 8a81dd5 and later): running head "PIANO BUTLER · FREE PRINTABLE ·
  THEPIANOBUTLER.COM" with the sheet's name on the right, double rule with the dotted band, the title inside staff lines,
  the chequered foot with the page plaque, the QR at 11 mm (same address as the old QR, checked by decoding both). The foot's
  left text is the OLD foot's own words (the © line, "Free to print again" / "Free at …", the technical sheets' Scales line, the
  planners' repertoire-lists line). Big grand staff: A4 landscape frame.
- `compose.py`: places the content in the frame's body box, centred, at its own size; scaled DOWN only where it was wider
  than the template's 180 mm body (planners 0.9745, technical 0.9856, fingering chart 0.9864, weekly 0.9969); never up.
  **The papers (manuscript large / medium / small, grand staff paper, staff and keyboard, big grand staff) are at 1.0000**,
  so 5 / 4 / 3.5 / 10 mm between the lines stay exact. Big grand staff: its lead stood beside the old title, so it is now the
  first line of the body and the braced staff is centred under it (each part placed from its own copy).
- `textcheck.py`: the proof (below).

| sheet | scale | space above / below (pt) | content words | content text | foot words |
|---|---|---|---|---|---|
| big-grand-staff | 1.0000 | 8 / 8 | 48 | same | same |
| circle-of-fifths-to-colour | 1.0000 | 66 / 66 | 74 | same | same |
| diploma-programme-planner-abrsm | 0.9745 | 14 / 14 | 425 | same | same |
| diploma-programme-planner-ameb | 0.9745 | 14 / 14 | 458 | same | same |
| diploma-programme-planner-trinity | 0.9745 | 14 / 14 | 475 | same | same |
| grand-staff-paper | 1.0000 | 21 / 21 | 15 | same | same |
| manuscript-paper-large | 1.0000 | 24 / 24 | 19 | same | same |
| manuscript-paper-medium | 1.0000 | 27 / 27 | 16 | same | same |
| manuscript-paper-small | 1.0000 | 22 / 22 | 16 | same | same |
| one-key-a-day | 1.0000 | 15 / 15 | 124 | same | same |
| scale-fingering-chart | 0.9864 | 7 / 7 | 691 | same | same |
| staff-and-keyboard-paper | 1.0000 | 25 / 25 | 16 | same | same |
| technical-work-grade-1 | 0.9856 | 16 / 16 | 189 | same | same |
| technical-work-grade-2 | 0.9856 | 16 / 16 | 190 | same | same |
| technical-work-grade-3 | 0.9856 | 16 / 16 | 185 | same | same |
| technical-work-grade-4 | 0.9856 | 16 / 16 | 238 | same | same |
| technical-work-grade-5 | 0.9856 | 16 / 16 | 231 | same | same |
| technical-work-grade-6 | 0.9856 | 16 / 16 | 258 | same | same |
| technical-work-grade-7 | 0.9856 | 16 / 16 | 255 | same | same |
| technical-work-grade-8 | 0.9856 | 16 / 16 | 289 | same | same |
| technical-work-preliminary | 0.9856 | 16 / 16 | 164 | same | same |
| weekly-practice | 0.9969 | 22 / 22 | 117 | same | same |

## 3. Content unchanged: the extracted text
For every sheet the words of the old PDF with head, title and foot removed are IDENTICAL, in order, to the words in the new
PDF's body box; the old foot's words are identical to the new foot's (the page plaque "1" aside). 22 / 22, 0 differences
(`textcheck.json`). The only differences in the whole page's text (pdftotext, old vs new) are the head and title:
- left head "THE PIANO BUTLER" → "PIANO BUTLER · FREE PRINTABLE · THEPIANOBUTLER.COM" (the template's words);
- right head (e.g. "SCALES · ONE PAGE", "TECHNICAL WORK · GRADE 1", "PROGRAMME PLANNER · ABRSM LRSM · FRSM") → the sheet's title, as on the template;
- the title in capitals inside the staff (e.g. "All 24 scales: the fingers" → "ALL 24 SCALES: THE FINGERS");
- the kickers "FREE TO PRINT" (11 sheets) and "SET AT THE LESSON" (weekly practice) are gone (the head now says FREE PRINTABLE);
- the page plaque "1".

## 4. Checked
- 22 PDFs: 1 page each, A4 (big grand staff A4 landscape), all fonts embedded; poppler renders them without a warning.
- QR: decoded on all 22 new PDFs = the old QR's address (`…/printables/<page>.html?from=pdf`).
- Looked at: all 22 (contact sheet), and the fingering chart, Grade 1 technical work, manuscript paper large, big grand
  staff, weekly practice, circle of fifths, AMEB planner at 60-80 dpi.
- Pictures: `<name>-page-1.jpg` (110 dpi, 909 x 1287; landscape 1287 x 909) and the card `<name>.jpg` (73.3 dpi, 606 x 858),
  as `_workspace/printables-doors/make-pictures.sh`, the same sizes as now. The card is the one every "More single pages" row
  and the shelf use, so those rows change with it; no HTML changes. Chromium on printables/scale-fingering-chart.html at
  412 / 1280 with the new pictures: no sideways scroll, no broken picture, no page errors.
- apply.sh on a scratch git copy of the same 66 files: commits once (66 files), a second run says "Already applied", a
  changed file stops it before anything is copied. md5sum or macOS md5.
- Not changed: any page, title, robots line, sitemap, which pages are held or open.
- Sizes: the new PDFs are 114-255 KB (were about 50-160 KB): each now carries the frame's fonts beside the old ones.

## 5. Calls for the Director
1. The template's head says "PIANO BUTLER", while the old sheets said "THE PIANO BUTLER" (her 16:10 "keep THE PIANO BUTLER",
   board item still open). Rec. the template's words, as on the three reference sheets she approved; if not, one line in specs/frame.js.
2. The kicker "SET AT THE LESSON" on the weekly practice sheet goes with the old title. Rec. keep it out (the template has no kicker).
3. The 18 app-printed reference sheets (aural, rhythm, technique, …) already have the template's head and foot but not 8a81dd5's
   fill, so several are top-heavy (all held). Rec. a later run moves them onto make-ref-sheets.py's fit, one at a time with
   Reading music first (her 14:02).
4. The circle of fifths sits with about 66 pt above and below (content centred; the old sheet left that space at the bottom). Rec. keep.

## Rebuild
Cloud workspace (PyMuPDF, pyzbar, qrcode, Playwright, @fontsource Inter + Playfair Display served at :8766/fs):
`python3 analyze.py` → `python3 specs.py` → `node frame.js <keys.html> work/specs.json <fonts.css> work/frames` →
`python3 compose.py` → `python3 textcheck.py`; pictures with pdftoppm as above. Paths are relative to a work folder holding
`repo/` (the old PDFs and src/keys.html) and `work/`.

## 6. The copyright line (nightly run 16 Dec 2026; her call 16 Dec 00:10, claude/decision-copyright-line-2026-12-16.md)
The decision: the foot of every printable carries two lines only, "Free to print again: thepianobutler.com/printables/<page>.html"
and "© 2026 Piano Butler. All rights reserved.", applied together with this kit. So the kit now carries it:
- `specs.py`: OLD_C ("© 2026 Piano Butler. Free to print as many copies as you like … Please share the link, not the file.") → NEW_C
  ("© 2026 Piano Butler. All rights reserved."); it asserts no foot line still says "not the file". `textcheck.py` compares the
  old foot with the same replacement.
- 10 sheets had the old line and changed: big-grand-staff, circle-of-fifths-to-colour, grand-staff-paper, manuscript-paper-large /
  medium / small, one-key-a-day, scale-fingering-chart, staff-and-keyboard-paper, weekly-practice (PDF + 2 pictures each: 30 of the
  66 files; md5-after.txt updated). The other 12 (planners, technical work) never had a © line: their out/ files are the 15 Dec ones,
  untouched (a rebuild of them was pixel-identical).
- The foot is one line shorter, so the body box is 2 pt taller and the content sits 1 pt lower (centred); scales unchanged
  (papers 1.0000; compose.json).
Checked (cloud, rebuilt from the Mac's files: the unchanged rebuild first reproduced the 15 Dec pictures pixel for pixel):
textcheck 22/22 content SAME, foot SAME (with the new line), problems 0; pdftotext: no "not the file" in any of the 22, the new
line on the 10; QR decoded = before on all 22; 1 page each, fonts embedded; looked at: the 10 as a contact sheet and the feet of the
fingering chart, manuscript large and weekly practice, before / after. Pictures `Claude outputs/_nightly-1216a/for-her/`.
Not in this kit (still the old line; listed for later runs): the diary PDFs (printables/pdf/practice-diary.pdf, -booklet,
my-practice-diary-mini, -booklet; books/practice-diary.pdf), books/pitch-games.pdf, books/rhythm-activities-games.pdf, and the
generators under _workspace that still write the old line (git grep "share the link, not the file").

## 7. The title lines in the site's viewer (19 Dec 2026)
The five lines behind the title were a CSS repeating gradient, printed by Chromium as a ShadingType 1 shading. The site's viewer (lib/pdfjs) cannot draw that and
painted a solid pink band on all 22. `_workspace/weekly-sheet-1219/fix-viewer-band.py` put the same five lines in as plain rectangles (out/pdf/, md5-after.txt).
Checked: all 22 open in printables/view.html with no pink pixel and no console error; text identical; at 200 dpi nothing differs outside the title band. Pictures unchanged.
A rebuild must run the same script after compose.py. Seen, not changed: these 22 titles print in a fallback serif (Liberation Serif), not Playfair Display.
