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

## Signs: more signs, balanced (Director's note 14 Dec 13:31; her 13:29 "유용하게 쓰일 수 있는 건 추가해도 좋으니 더 리서치해서 많이 나오는 기호들이나 있으면 좋을 것 맞춰서 밸런스 맞게")
Still HELD (page noindex, nofollow; card hidden; not in the sitemap).

**Research: which signs the theory syllabuses ask for (Grades Preliminary-5), and what the sheet lacked.**
- AMEB, *2026 Manual of Syllabuses (Music)* (the Mac's `AMEB Syllabus/2026 AMEB Manual of Syllabuses (Music) (digital).pdf`):
  Theory of Music pp. 30-33 (Gr. 1 signs: tie, slur, barline, double barline; treble and bass clefs; time signatures
  2/4 3/4 4/4 and C; Gr. 2: pause, repeat sign, accents > ^ -, the semibreve (whole-bar) rest; Gr. 3: MM., 8va,
  loco, M.D. / M.G., una corda / tre corde, more time signatures incl. 2/2; Gr. 4: upper / lower mordent, turn,
  trill, acciaccatura, appoggiatura; terms incl. tremolo); Music Craft pp. 17-29 (Prelim: bar lines, double bar lines;
  Gr. 1: accents, phrasing signs, slurs, ties, repeat signs; Gr. 2: 8va, 8vb, loco, first / second time bars, dal segno,
  al fine, da capo; Gr. 4: ornaments); Musicianship from p. 37 (the same signs).
- ABRSM, *Music Theory Grades Qualification Specification*, v1.2, April 2023 (abrsm.org), pp. 16-18, Grades 1-5 signs:
  crescendo, diminuendo, slur, tie, staccato, accent, pause, metronome indications, repeat marks, common time, strong
  accent, semi-staccato, staccatissimo, tenuto, 8va, alla breve, multiple-bar rests, volta brackets; p. 17 trill, turn,
  mordents, acciaccatura, appoggiatura, pedalling signs, m.s. / m.d., arpeggiation; treble and bass clefs (Gr. 1).
- Trinity College London, *Theory of Music Syllabus, Grades 1-8 from 2009* (online edition April 2026), "Musical words
  & symbols" per grade: Gr. 1 (p. 13) accents, staccato, slurs, repeat marks, C; Gr. 2 (p. 15) 1st and 2nd time bars,
  octave signs, pause, phrase marks, tenuto, metronome marks, ¢; Gr. 3 (p. 17) marcato, semi-staccato, triplets;
  Gr. 4 (p. 19) fp, sfz; Gr. 5 (p. 22) pedal signs, una corda, trills and mordents.
- The Handbook (*The Piano Butler Handbook (whole).pdf*, printed pages) explains each sign added: pp. 19, 25, 44, 48-50,
  56, 57, 62, 78 and the glossary pp. 141-145.
- Common to the boards and missing from the 8a81dd5 sheet: the staff, treble and bass clefs, time signature, common
  time, cut common time (alla breve), triplet, multi-bar rest (ABRSM; Handbook has none: our own words), key
  signature, phrase mark, tremolo, finger numbers, r.h. / l.h., m.d. / m.s. (M.D. / M.G.), D.C. al Fine, D.S. al Coda.
  Sixteen added (86 signs in all). Not added: half pedal (in no board's Grades 1-5 sign list), alto clef (ABRSM / Trinity
  Gr. 4, not a piano clef), cresc. poco a poco and other written words (the Words sheet's job), pause on a rest or bar
  line, a key change, grace-note groups, tenuto-staccato.

**Build.** `new_signs.py` draws the 16 in the app's box and style; clefs, C, ¢ and the sharp are Noto Music's outlines
(SIL OFL) saved as path data by `make-glyph-paths.py` → `glyph_paths.json`, so the print needs no music font.
`content.py` SIGNS: page 1 Staff and clefs · Hands · Time · Bars and repeats · Sharps and flats · Loud and soft;
page 2 Touch · Ornaments · Finding your way · Speed · Pedals. Both pages now fit at the same scale (1.00 / 1.00; the old
sheet was 1.08 with page 2's groups far apart), 18 px above the foot on each page.

**Fresh review** (`review-signs-1214t.md`, an agent that did not build it): 1 blocker, fixed: the bass clef sat half a
space low (dots on line 4 instead of either side) → raised. Points fixed: time signature card added; key signature
"they hold until the key signature changes"; double bar line adds "a change of key"; phrase-mark drawing spaced and
clear of its stems; finger numbers over the noteheads; m.d. / m.s. card shortened; coda = "the sign where the ending
starts: To Coda jumps here"; "metronome mark (M.M.)"; staff "higher in pitch"; repeat signs gain the Handbook p. 56
clause "with only the end sign, go back to the start".

**Checked.** Keys and Words PDFs pixel-identical to before at 110 dpi (only signs.pdf changed); print-ref-sheets.js: no
cut, nothing wider, no page errors; pdffonts all embedded; A4, 2 pages; both pages and every new drawing looked at
(300 dpi). Page `printables/music-signs-and-symbols.html`: lead, description (the old one ended "…pedals and the.")
and "On the page" lines updated; pictures re-cut (page-1, page-2 909 x 1287, card signs.jpg 606 x 858); Chromium
412 / 1280: no sideways scroll, no page errors.

## Words for how to play: every word said aloud (her 14 Dec 13:32 "발음 표시 전부"; Director's note 13:54)
- Every one of the 119 entries now has a guide (was 56), in the 10 Dec style: English-reader spelling, the stressed
  syllable in capitals, a double consonant written across the break. The guides live in `content.py` SAY, keyed by the
  printed word; `build_words()` stops if an entry has none. An abbreviation gets its full word (accel. → accelerando,
  V.S. → volti subito, m.d. → mano destra); multi-word terms and the little words (ben, più, poi as BEN, PYOO, POY) too;
  mezzo-staccato (portato) carries both.
- Changed from the 10 Dec guides: Allegro ah-LEH-groh → ahl-LEH-groh (double l, as Allegretto and Allargando); mezzo
  MET-tsoh → MED-dzoh (mèzzo "half" has a voiced z, /ˈmɛd.d͡zo/); con grazia, grazioso GRAH-tsyah, grah-TSYOH-zoh →
  GRAHT-tsyah, graht-TSYOH-zoh (/ˈɡrat.t͡sja/); sostenuto sos-teh- → soh-steh- (s + consonant starts the syllable, as
  eh-spres-SEE-voh). Asked about by the note and right as they were: Andantino ahn-dahn-TEE-noh (new), Larghetto
  lar-GET-toh, smorzando smor-TSAHN-doh, perdendosi per-DEN-doh-see. Kept for English readers: smor- (Italian says
  zmor-), skair- in scherzando.
- Sources: Wiktionary's Italian entries (IPA, read through kaikki.org, https://kaikki.org/dictionary/Italian/ ; the
  session could not reach wiktionary.org, treccani.it or dipionline.it), Merriam-Webster (larghetto), and the 10 Dec
  sheet's 56 guides for consistency (54 unchanged).
- Fresh reviewer (an agent that did not write the guides): all 119 checked, 24 looked up (pianissimo, fortissimo,
  smorzare, grazia, grazioso, mezzo, quasi, subito, amabile, cantabile, energico, semplice, segue, andantino,
  diminuendo, espressivo, maestoso, affettuoso, deciso, pesante, larghetto, smorzando, perdendosi), the rest from
  knowledge. No wrong stress. Found and fixed: pianississimo pyah-nee-SEES- → pyah-nees-SEES-, fortississimo
  for-tee-SEES- → for-tees-SEES- (the first double s), grazia / grazioso and sostenuto as above.
- Layout: the guide 0.68 em (was 0.82), rows 2 px (was 3), column gap 10 px (was 14), line height 1.27 (was 1.35), only
  on this sheet (`.rs-words.say`); a guide breaks only between its own words. Words scale 1.194 (was 1.188: the words
  are not smaller); pages 35 and 18 px above the foot; same sections on the same pages.
- Checked: the kit first reproduced 8a81dd5's how-to-play.pdf pixel for pixel; print-ref-sheets.js no cut, nothing
  wider, no page errors; keys.pdf identical; pdffonts all embedded; A4, 2 pages; both pages looked at (110 and 300 dpi);
  printables/italian-music-terms.html "Every word has a guide to saying it aloud" (4 places), Chromium 412 / 1280 no
  sideways scroll, no page errors.
