# Review of the three reference sheets (14 Dec 2026)

Reviewer: fresh reader. No file was changed except this one.
Method: rendered every page at 150 dpi and re-rendered at 400–450 dpi to zoom on each drawing; extracted the text with pdftotext. Checked against the Handbook PDF and text dump (pp. 26, 30, 33, 46, 48, 56, 57, 59–73, 78–83, glossary pp. 141–145, with page images for p. 61, p. 72 and the glossary), ref42 (`kit/src/signs.html`, `keys.html`, `how-to-play-old-words.json`), the Scales book, and `kit/content.py`.

BLOCKER = a wrong fact or a wrong symbol. POINT = wording or layout.

## Problems

1. **BLOCKER. Signs, p. 1, Touch, staccatissimo drawing.** The wedge sits below the note with its point facing down, away from the note. In the Handbook (p. 61, MARK column) and in standard engraving, a wedge below a note points up, toward the notehead. The drawing was carried over from ref42 (`path d="M27 38 L33 38 L30 47 Z"`), where it was already wrong.
   **Fix:** flip the wedge so the point touches the note: base at the bottom, tip at the top, e.g. `M27 47 L33 47 L30 38 Z`. Use the same drawing as Handbook p. 61.

2. **BLOCKER. Signs, p. 1, Touch, mezzo-staccato (portato) drawing.** The picture is one note with a tenuto line and a dot under it. The meaning printed beside it says "dots under a slur", and the Handbook (p. 61) draws two notes, each with a dot, under one slur. The picture contradicts its own words and the Handbook. It is the old ref42 drawing.
   **Fix:** redraw as on Handbook p. 61: two crotchets, a staccato dot under each, and one slur curving under both dots.

3. **POINT. Signs, p. 1, Lines and bars, "1st and 2nd time bars".** The sheet gives only half of the Handbook rule: "after the repeat, skip the 1st-time bar and play the 2nd". The first pass is not mentioned.
   **Fix (Handbook p. 56 wording):** "first time, play the 1st-time bar; after the repeat, skip it and play the 2nd-time bar".

4. **POINT. Signs, p. 2, Finding your way, "To Coda".** The text "jump to the coda sign and play the ending" leaves out the condition that the Handbook marks as a TRAP (p. 57): the jump works only after the D.C. or D.S.
   **Fix:** "after a D.C. or D.S., jump to the coda sign and play the ending" (Handbook p. 57: rule box and trap).

5. **POINT. Keys, p. 1, sharps sentence.** "The key note is a semitone above the last sharp." The fact is right (a semitone = the very next key, p. 33), but these are not the Handbook's words.
   **Fix (Handbook p. 79 REMEMBER):** "Sharps, always in this order. Last sharp, then the next key up."

6. **POINT. Keys, p. 1, bottom sentence.** "Same sounds, two names" is not a Handbook phrase. The Handbook (p. 33, glossary p. 142) says "one key with two names is called enharmonic". The facts themselves are right and match the circle on p. 82.
   **Fix:** "Enharmonic, one key with two names: B and C♭, F♯ and G♭, C♯ and D♭ major; G♯ and A♭, D♯ and E♭, A♯ and B♭ minor."
   The optional "a minor 3rd (3 semitones) below" (p. 80) could also replace "three semitones lower".

7. **POINT. Words, p. 1, "Speed, slow to fast" order.** Reading down the columns, the order is Largo, Larghetto, Lento. That places Larghetto ("a little faster than Largo") as slower than Lento, which the Handbook does not support. Handbook p. 64 lists Largo (40–60), then Lento (45–60), then Adagio. Tempo giusto is not a speed on the scale, but it sits at the fast end.
   **Fix:** use the order Grave, Largo, Lento, Larghetto, Adagio, … Then either move Tempo giusto to "Changing speed" (next to l'istesso tempo) or keep it last and drop "slow to fast" from the heading.

8. **POINT. Words, fermata is missing.** Fermata is Italian and is listed in the Handbook p. 65 table ("hold longer than written, then go on"). It is the only item from the p. 64, p. 65 or p. 67 tables that is not on the Words sheet. It is on the Signs sheet.
   **Fix:** add "fermata · a pause: hold the note longer than written" (glossary p. 142) to Changing speed, or accept the gap on purpose.
   Also on neither sheet: tremolo (glossary p. 145, "a note repeated, or two notes alternated, very quickly") and tempo (glossary, p. 39, "the speed of the beat"). Adding them is optional.

9. **POINT. Words, p. 2, mezzo-staccato pronunciation.** ref42 has a guide for it, `[MET-tsoh stahk-KAH-toh]`, but the sheet leaves it out. Every other ref42 guide for a word on the sheet is used.
   **Fix:** add it, or leave it out on purpose.

10. **POINT. Words, p. 1, pronunciation guides broken across lines.** Six guides split over two lines: Prestissimo [preh-STEES-see- / moh], Tempo giusto [TEM-poh JOO- / stoh], stringendo [streen- / JEN-doh], allargando [ahl-lar- / GAHN-doh], meno mosso [MEH-noh MOHS- / soh], smorzando [smor- / TSAHN-doh]. A hyphen at a line end looks like a syllable break, so a reader cannot tell where the line break is.
    **Fix:** set the guides with no-break hyphens and no-break spaces (`white-space: nowrap`) so each guide moves to the next line whole.

11. **POINT. Signs, p. 2, breath mark drawing is cut off.** The ’ glyph runs up into the top border of its card and its top is clipped (ref42 draws it with `overflow: visible`, text y=18 at font-size 30).
    **Fix:** move the glyph down, or move the staff down, so the whole comma sits inside the card above the top staff line.

12. **POINT. Signs, p. 1, glissando drawing.** The word "gliss." touches the glissando line at its "g".
    **Fix:** move the text 2–3 pt below the line, or set it along the line with a gap.

13. **POINT. Signs, p. 2, caesura drawing.** The two strokes cross all five staff lines. A caesura is normally drawn through the top of the staff only (about from the top line upward). This is ref42's drawing.
    **Fix (optional):** shorten the strokes so they start on the 4th line and finish above the top line.

14. **POINT. Signs, p. 2, text badges nearly touch their meanings.** "senza Ped.", "Ped. simile", "To Coda" and "con Ped." leave only about 1–2 mm before the bold name in the next column.
    **Fix:** widen the glyph column a little, or set these badges about 10% smaller.

15. **POINT. Layout on all three sheets: right margin is wider than the left.** The header rule runs to x≈1150 px (150 dpi), but the content stops short of it:
    - Keys tables at about 1047
    - Signs p. 1 cards at about 1085
    - Signs p. 2 cards at about 988 (so p. 1 and p. 2 card widths do not match)
    - Words columns at about 1013

    The left margin is 88 px, so every page looks pushed to the left.
    **Fix:** stretch the grids to the full text width (88–1150 px), and use the same card width on both Signs pages.

16. **POINT. Keys, p. 1, table head.** "MAJOR · RELATIVE MINOR" wraps so that "MINOR" sits alone on a second line, next to "SIGNATURE" on the first.
    **Fix:** widen that column, or use the head "MAJOR / MINOR" on one line.

17. **POINT (minor). Keys, p. 1, C major row.** Every other row prints its count (1♯, 2♭ …); C major has none.
    **Fix (optional):** add "no ♯ or ♭" (Handbook p. 80 uses "none").

18. **POINT (no change to the sheet). Source note.** Some items have no explaining chapter page in the Handbook; they are only in the glossary:
    - attacca, segue, tutti, volti subito, m.d. and m.s. have glossary entries with no page number.
    - Several glossary entries point to p. 64 or p. 67, but those tables do not list the word: Grave, Larghetto, Adagietto, Andantino, Allegro moderato, Vivo, Prestissimo, Tempo giusto, legatissimo, and most of the Mood words.
    - "inverted turn" points to p. 70, which does not explain it.

    The sheet's wording matches the glossary, so the sheets are fine. The Handbook's page references are what would need fixing. `content.py` also tags these words with those page numbers, so its tags are not independent evidence.

## Checked and found correct

**Keys sheet**
- Big staves: all 7 sharps sit in the right order on the right line or space (F5, C5, G5, D5, A4, E5, B4). All 7 flats do too (B4, E5, A4, D5, G4, C5, F4).
- The letters printed under them, F C G D A E B and B E A D G C F, are right.
- 14 small signatures (7 sharp, 7 flat) plus C major: every one has the right count, the right order and the right line or space.
- 15 major/relative-minor pairs and 14 counts are right. They match Handbook pp. 80 and 82 and the key names used in the Scales book.
- The flats rule ("From two flats, the second-last flat names the key (one flat: F major)") matches p. 79 word for word.
- The relative-minor sentence is correct (p. 80).
- The Scales book draws keyboards, not key signatures. Its key names (D♭, G♭, E♭ minor, B♭ minor, G♯ minor, C♯ minor) agree with the sheet. The extra enharmonic keys (C♯, F♯, C♭ major; A♯, D♯, A♭ minor) match the Handbook circle on p. 82.

**Signs sheet (71 items)**
- 69 drawings are correct. The two wrong ones are items 1 and 2 above. Correct, among others:
  - bar line, double bar line, final bar line (thin-thick), repeat signs (dots in the middle two spaces), 1st/2nd time bars, brace, ledger lines (note on the 2nd ledger line)
  - sharp, flat, natural, double sharp, double flat; every dynamic, both hairpins
  - slur, tie (same pitch), staccato, tenuto, accent, marcato (a v below the note, as on Handbook p. 61), spread chord
  - trill, upper mordent (no line), lower mordent (with line), turn, inverted turn (turn with a vertical stroke, as in ref42), acciaccatura (slash), appoggiatura (no slash)
  - segno, coda (circle with cross), 8va (hook down), 8vb (below, hook up), 15ma
  - fermata, metronome mark, Ped. … ✱, pedal line with notch
- All 71 meanings match the Handbook (pp. 26, 30, 33, 48, 56, 57, 59–61, 64, 65, 68, 69, 71–73, glossary) or ref42 where tagged: double sharp, double flat, 8va, 8vb, 15ma, breath mark, caesura, Sost. Ped. Exceptions are the two shortened rules in items 3 and 4. Nothing contradicts the Handbook.

**Words sheet (125 entries)**
- Every word is Italian and is in the Handbook: in the p. 59–67 tables or in the glossary, pp. 141–145. No non-Italian word.
- All 125 meanings match the Handbook's wording (table or glossary).
- All 55 pronunciation guides are on the right word and match ref42 exactly.
- Every item in the p. 64 table (9), the p. 65 table (except fermata, item 8) and the p. 67 table (16) is on the sheet.

**Layout**
- No blank area at the bottom of any of the 5 pages; every page fills down to the footer.
- No text is cut off or unreadable apart from items 10–14.
- Footers, QR codes and page numbers are all present.
