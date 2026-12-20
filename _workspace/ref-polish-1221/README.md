# Reference shelf polish: ONE kit she runs (Library, 21 Dec 2026)

The Director's note of 21 Dec 10:20 (her 10:16). PREPARED, NOT applied: the sheets are open, so she runs it.
Her step: `cd ~/Desktop/Piano\ Butler && bash _workspace/ref-polish-1221/apply.sh && git push`

## What it changes (72 files, `list.txt`; tested copies in `out/`)
1. **Time signatures** (`time-signatures.pdf`): the title and the bottom numbers 2, 4, 8, 16 were in a fallback serif (Liberation Serif)
   from the app's print; now Playfair Display, as the app asks (LB_SERIF, 900; lining figures, the sheets' body rule).
   The line under the table was "The top number: how many in a bar." It now reads: "The top number: how many counts in a bar. 6, 9 or 12 on top
   means compound: divide it by 3 to find the beats." From the Handbook: p. 49 "the top number says how many seats (counts)", and
   p. 51 "a top number of 6, 9 or 12 means compound. Divide it by 3 to find the beats". The table's head says "EACH COUNT IS A", so "counts"
   matches it. The page's "On the page" line (printables/time-signatures-chart.html) and the two inventories (`_workspace/printables-doors/extras.json`,
   `inventory.json`) say "how many counts in a bar". Note: the Handbook's own REMEMBER box on p. 49 still says "Top number: how many beats",
   which is not true for 6/8 (p. 51). The Handbook is the January plan's book, so it is not changed here.
2. **The staff and the clefs** (`staff-and-notes.pdf`): the ledger lines on the big grand staff were 17 units long with notes 15 apart, so
   neighbouring ledger lines joined (C2 D2 E2, A5 B5 C6). They are now 13 long, each its own line, still wider than the head.
   The source is `_workspace/ref-one-page-1219/build.py` (committed with this kit, it asserts the 10 lines). Its unchanged run first reproduced the open
   PDF pixel for pixel at 100 dpi. After the fix, only the grand staff differs and the text is the same.
3. **21 single sheets from sheet-frame-1215** (`list-titles.txt`: manuscript papers, grand staff papers, big grand staff, circle of fifths, one key a day,
   fingering chart, the three planners, the nine technical work sheets): the title was in a fallback serif. It is now Playfair Display ExtraBold
   14.25 pt with 0.02em spacing and kerning, as every template title (baseline and x as on rhythm.pdf), lining figures ("GRADE 3"). It is patched
   in the PDF (`patch_fonts.py`): the title's text is taken out, and the white box under it gets its new width in the content stream. So no band
   line is drawn again, and nothing else on the page moves. Papers stay at scale 1.0 (untouched).
- Pictures: `<page>-page-1.jpg` (110 dpi) and `<name>.jpg` (73.3 dpi), made from the new PDFs with pdftoppm, as `printables-doors/make-pictures.sh`.

## Checked
- 23 PDFs: one page each, every font embedded (pdffonts), QR decodes to the same address.
- Text: the 21 title sheets have the same words (sorted extraction). Time signatures differs only by the new words of the line. Staff and clefs has the same text.
- Pixels at 200-300 dpi: on the 21, changes only in the title band from x 54 to the old gap's end. To the right of that, every pixel is the same as before.
  On Time signatures, changes only in the title, the four numbers and the line. On Staff and clefs, only the grand staff.
- All changed regions looked at, at 200-600 dpi.
- Fresh reviewer (three rounds): no wrong fact. Its round-1 finding (a step and seam at the old gap end) and round-2 finding (band lines darker when drawn again) led to the content-stream method. Round 3: OK on all 22.
- apply.sh on a scratch git copy (sparse clone): a changed file stops it and nothing is copied; then one commit of 72 files; a second run says "Already applied".
- The applied page (time-signatures-chart.html) in Chromium at 390 and 1280 px: no sideways scroll, no page error, the new line shows and the picture loads.
- Not checked: a real print, Safari, the site's viewer (pdf.js) on the new PDFs.

## Rebuild
Fonts in `fonts/` (SIL OFL): @fontsource/playfair-display 5.3.1 (800, 900) and @fontsource/inter 5.3.2 (400), turned into TTF. In the two
Playfair files, the cmap points the digits to the lining figures (`.lf`).
`python3 patch_fonts.py title <old.pdf> <new.pdf>` for each sheet in list-titles.txt; `python3 patch_fonts.py time <old> <new>` for Time signatures
(needs pymupdf, uharfbuzz, fontTools). Staff and clefs: `ref-one-page-1219/build.py <root> <out>` and `print.js` as in its README5.md.
