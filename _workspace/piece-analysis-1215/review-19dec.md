# Review, 19 Dec 2026: six held pages (fresh reviewer)

## BLOCKERS
1. **Rondo, all sound, left-hand loudness (rondo/notes.json).** The printed p / mf / f never reach the left hand: it is .709 in bars 1-50. The cresc. of bar 51 then leaves it at .929 for all of bars 53-73. After the engine's x .78 the left hand is as loud as the tune in every p (bars 2-4) and louder in bars 54-56 (gain .48 against .39). The page itself says "Keep the left hand quieter than the tune", and the Butler says it aloud. Fix: give both hands the printed loudness in rondo/body.ly (or map it, as make_notes.py does for Debussy), then keep the left hand below the right.
2. **Rondo, bars 35-36 and 44, sf and sfp.** sf: the loudness 1.0 stays on three notes (C and D sharp in bar 35, E at the start of 36), not one; the words say "one note is suddenly strong". sfp: bar 44 has no strong first note and no drop; bars 44-45 are one flat .709. The words and the sfp card ("strong and then soft at once", with "Hear it") describe something you cannot hear. Fix: sf only on the high C; bar 44 first note strong, then p until the hairpin in 46.

## POINTS
1. **Short practice pages, Loop (engine.js, play again at the end).** Every turn adds about 0.25 s: click gaps at full speed are .48 ... .73 (Für Elise) and .56 ... .80 (Minuet). Count-in stays lit, but only the first turn has one; Rondo and Clair count in again each turn. Für Elise piece 1 also counts 1 2 3, 3, 1 at the join, because the pickup comes after a full bar 4. Fix: count in on every turn, as on the long pages.
2. **Arabesque practice, part label, both widths.** "Coda" is cut to "Cod". Fix: let the label grow (min-width, side padding).
3. **Für Elise, piece 2, "D or E?".** "In bar 7 the lowest note here is D" is not true: the left hand plays a low E. Fix: "In bar 7 the right hand's low note here is D."
4. **Arabesque, Rhythm.** It says count 1 e + a 2 e + a slowly, but the beat square and the Count switch show only 1 + 2 +, also at Slow. Fix: show the four parts at slow speeds, or explain that the square shows 1 + 2 +.
5. **Rondo, bar 52, "poco f: a little loud".** The sound is .772, louder than its f (.748). Fix: below f.
6. **Rondo, card "Loud and soft: p, mf, f, pp".** There is no pp in this piece. Fix: remove it.
7. **Clair de lune, score pictures.** Where bar pictures meet, a double bar line appears (bars 1-2-3, 5-6-7, at 1280 and 390). In print that is a real sign. Fix: crop one of the two lines.
8. **Für Elise, map.** "pp" stands in the middle of A, over bar 5, not at the start; the other printed pp (bar 77) is missing. "part 2 again" needs a capital or "A, part 2 again".
9. **Phone, small top bar.** With a message it grows to four lines ("A new place, bright and warm. B · 6. A new song · bar 23": 95 px; normal 66-77) and jumps. Fix: message only, or fixed height.
10. **Words across pages.** Short pages and Hot Cross Buns say "orange square", long pages "coral square". Use "orange". Rondo and Clair say "a word with a line under it"; it is a dotted line.
11. **All pages, page source.** The inlined code comments carry internal notes ("her 19 Dec 08:04-08:05"). Not visible on the page, but public once live. Fix: strip comments when building.
12. **Rondo, piece 2 and others.** A lone half bar stands on its own line, with much white space. Cosmetic.

## CHECKED
**Order played (whole piece, real playback, against the scans):**
- Arabesque: 1-10, 3-9, 11, 12-27, 12-26, 28-33 (55 bars). Right.
- Für Elise: pickup, 1-8 (ending 1), pickup, 1-7, 8 (ending 2), 9-22 (ending 1), 9-21, 22 (ending 2), 23-103. Right.
- Minuet K. 2: 1-8, 1-8, 9-24. Right for the 1878 edition.
- Rondo: upbeat to bar 8 beat 1, twice; then bar 8 beat 2 to 73. Right.
- Clair de lune: 1-72, no repeats. Order and note count right against our encoding.
- Hot Cross Buns: lines 1-4, from the code and data, not a full timed run.

**Signs:** Arabesque ties (8-9, 25-26) struck once, accents, sf, rall. and In tempo, last pause: right. Minuet pause in bar 20 held. Für Elise grace notes (23, 26), 8va and triplets right. Rondo pause in bar 52 and staccato right. Clair rolled chords (25, 26, 55, 57, 72), ties and loudness are in the data; no Fromont scan is in the folder, so they were checked against clair.ly only.

**Beat square:** five whole pieces: every cell that falls on a note is within 0.1 ms of it; screen late by 28 ms at most. Pickup cells "3 +" in Für Elise, upbeat "2 +" in the Rondo. Count-ins: Für Elise 1 2 3 1 2; Minuet 1 2 3; Rondo phrases 1 and 8 1 2 1; Clair 1 to 9: right. Clicks fall on the beat there.

**Layout (390, 1280):** one map under the title, small bar at the end Play, switches in one row, no sideways scroll on 11 pages. Viewed: top, piece 2, end Play, practice switches; not every piece.

**Words:** 228 tappable words open a card without moving the page. Visible text read in full: no exam board, grade, internal note, or words about removed parts. The Butler / Clara talk was read as text, not heard.

**Not checked:** sound by ear (loudness is from the note data and engine formula); a real phone; every practice phrase.
