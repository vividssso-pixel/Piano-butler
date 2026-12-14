# Reference single sheets on one shared template (Library, 14 Dec 2026)

Director's note 14 Dec 00:39 (her 00:07 "응"; her 12 Dec 14:02 "전체적으로 너무 위에 쏠려 있는데"). All three sheets stay HELD:
their pages are noindex and their cards on printables.html stay hidden.

## What changed
- **Shared template** (`make-ref-sheets.py`: TEMPLATE_CSS + FIT_JS). Each page's content is scaled up (type, rows,
  pictures) as far as the page allows, measured in Chromium, then the blocks are spread from under the title to 14 px
  above the foot line, so no page is top-heavy and no bottom is blank. The title keeps its size. Sign pictures are drawn
  25 % larger (50 px column, was 42). Pages of one sheet share one scale (Signs: page 2 may be up to 8 % larger).
- **Keys and key signatures** (1 page): content as before, two sentences in the Handbook's words (p. 79 "Last sharp,
  then the next key up."; p. 33 "Enharmonic, one key with two names"). Every key name carries `data-key` with its key
  page (`printables/scale-<key>-major|minor.html`) and becomes a link ONLY if that page's robots meta is open when the
  sheet is built. Today all 28 key pages are held (388d4ea), so every name is plain text; C♭ major and A♭ minor have no
  key page. Rebuild the sheet after the key pages open to get the links.
- **Signs** (2 pages): the basic set in `content.py` SIGNS: lines and bars, sharps and flats, loud and soft (ppp-fff,
  cresc., dim., sfz, sfp, fp, rfz, subito p), touch, ornaments, finding your way (D.C., D.S., segno, Fine, To Coda,
  coda, 8va, 8vb, 15ma, loco, breath mark, caesura), speed (rit., rall., accel., a tempo, fermata, metronome mark),
  pedals (Ped. ✱, pedal line, con Ped., senza Ped., Ped. simile, una corda, tre corde, sostenuto). Meanings in the
  Handbook's words; ref42's where the Handbook has none (double sharp / flat, 8va, 8vb, 15ma, breath mark, caesura).
  Drawings are the app's, except staccatissimo (wedge now points to the note) and mezzo-staccato (two notes, dots, one
  slur, as Handbook p. 61), the breath mark moved down, "gliss." clear of its line.
- **Words for how to play** (3 → 2 pages): only the Italian words the Handbook explains (125), meanings in its words
  (pp. 59-67 tables and glossary pp. 141-145); pronunciation guides kept from the 10 Dec sheet (55). Out: the French and
  German words, and the words the Handbook does not explain (e.g. Tempo commodo, Ad libitum, Animando, Con forza,
  Piacevole, the "For other players" group).

## Rebuild
1. Serve the fonts (or any folder with `@fontsource` under `/fs`) at http://localhost:8766 (fonts-fontsource.css points there).
2. `python3 make-ref-sheets.py <repo> <out>` (needs bs4; reads src/ snapshots and the key pages' robots).
3. `node print-ref-sheets.js <out> <pdf dir> fonts-fontsource.css` (Playwright) → keys.pdf, signs.pdf, how-to-play.pdf
   and a check line per page (scale, gap to the foot, anything cut or wider than the body; exit 1 on a failure).
4. Pictures as `_workspace/printables-doors/make-pictures.sh` does (110 dpi pages, 73.3 dpi card).
`src/` holds the app's print of the three sheets (drills.html md5 170bea93, 14 Dec) for the head, foot, QR and drawings;
drills.src.html is not changed (Dollhouse's file). The app's own print (`drills.html?print=1&book=reference`) still
gives the old layout; `make-sheet-pdfs.js` would overwrite these PDFs with it: use this kit for these three sheets.

## Checked
- print-ref-sheets.js: every page content inside the body, nothing cut, nothing wider, 14-49 px above the foot line;
  no page errors. Keys scale 1.13; Signs 1.08 / 1.17; Words 1.19.
- Fresh reviewer (`review-1214.md`): 2 blockers (the two drawings above) and 16 points; fixed: 1-12, 14-16 (13 caesura
  strokes and 17 C major count left as the app draws them). Keys: 7 + 7 big-staff signs, 14 small signatures, 15 pairs,
  counts all right (Handbook pp. 79-83; the Scales book's key names). Signs 71 items, Words 125 entries traced.
- pdffonts: all fonts embedded (Inter; serif symbols in FreeSerif / Liberation, as the 10 Dec print). A4. Every page
  looked at as a picture.

## Keys: the two boxes end level (her 14 Dec 12:00 "맞춰줘"; Director's note 12:01)
The flats box (7 rows) ended shorter than the sharps box (8 rows). `build_keys()` now stretches both boxes to the taller
one and gives the shorter box `grid-template-rows: auto repeat(7, 1fr)`: its seven rows share the height evenly (each
about 14 % taller, nothing touching); header row, sharps box and the line under the boxes unchanged. The scale (1.13)
and the 14 px above the foot are as before. Checked: the kit first reproduced 8a81dd5's keys.pdf pixel for pixel (110 dpi);
after the change only the flats box's area differs (box 460-845 x 486-1087 px at 110 dpi); signs.pdf and how-to-play.pdf
pixel-identical; pdffonts all embedded; A4, 1 page. The page key-signatures-chart.html shows the sheet as a picture
(img/sheets/key-signatures-chart-page-1.jpg, 909 x 1287, and the card keys.jpg, 606 x 858), both re-cut; at 412 / 1280
no sideways scroll, no page errors. Still HELD.
