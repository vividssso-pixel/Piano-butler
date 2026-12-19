# Review of the 15 sheets

Coordinates are pixels on the 150 dpi pictures in rv/. HB = Handbook.

## BLOCKERS

1. **chords · big staff at the top (x 290, y 207).** The treble clef is cut: its top curl is sliced flat (seen at 450 dpi in the PDF). Fix: start the drawing's viewBox higher, or set overflow visible; leave at least one staff space above the clef. The clefs on staff-and-notes, ornaments and signs are whole.
2. **signs · "1st and 2nd time bars" (x 495, y 820).** The picture is five empty lines under two brackets: no bar line between bar 1 and bar 2 and no repeat sign closing the 1st-time bar, so "after the repeat" has nothing to point at. (Was the same in the old sheet.) Fix: end-repeat sign (two dots, thin, thick) under the join of brackets 1 and 2, and a bar line at the start of bracket 1.
3. **ornaments · "tremolo, one note" sign (x 190, y 1350).** Stem goes UP on C in the third space. It must go DOWN, as it does in every other row and in this row's own written-out version. The slashes also run above the staff because of it. Fix: stem down on the left, two slashes on it.

## POINTS: music and wording

4. **rhythm · "grouping in 4/4".** Words: "beams show the beats". Picture: 4 + 4 quavers, which show half bars, not beats. HB p. 54 uses the same words with a picture of PAIRS (2+2+2+2). The rule is true, the picture does not show it. Fix: beam in pairs; or keep 4+4 and write "a beam may cover beats 1–2 or 3–4, but never crosses the middle of the bar".
5. **rhythm · rubato line.** "time given and taken back" differs from HB pp. 46 and 145 and from how-to-play ("time stretched and given back"). Fix: "time stretched and then given back, for expression; the pulse always returns".
6. **rhythm · syncopation.** True, and it matches the HB glossary, but HB p. 45 explains it better: nothing in the picture marks where the stress is. Fix: an accent (or coral note) on the crotchet that starts on "1 &"; words "a note starts between the beats and is held through the next beat".
7. **rhythm · hemiola.** Nothing shows the three twos. Fix: three small brackets "2 2 2", or colour the tied middle pair.
8. **rhythm · quintuplet, sextuplet.** The only beamed example with no time signature or bar line, though it makes a full 2/4 bar. Fix: add 2/4 and a final bar line, or leave and accept as a fragment like swing.
9. **ornaments · upper mordent.** In Bach and other Baroque keyboard music this same short zigzag means a short trill starting on the note ABOVE (Bach's own table, "Trillo"). The sheet makes the Baroque exception only for "tr", so a student will play Bach's sign wrongly. HB pp. 71 and 143 do not say it either. Fix: add "in Baroque music: a short trill from the note above", in this row or in the footnote.
10. **ornaments · "on the beat" is uneven.** HB p. 72: trill, mordent and turn all begin on the beat. The sheet says so for the mordents only; turn, inverted turn, trill, slide and spread chord say nothing. The footnote claims the written notes show "where the beat falls", but only the acciaccatura row has a bar line. Fix: footnote "All begin on the beat; only the acciaccatura comes just before it."
11. **ornaments · acciaccatura written out.** Correct by count, but it alone has two rests, a dot and a bar line, and does not equal its sign (a lone minim); students will ask what the rests are. Fix: drop the two rests (tiny note, bar line, minim), or add "the rests are the beat before".
12. **ornaments · appoggiatura.** "two-thirds of a dotted note" is not in HB p. 73 (it says only "about half"). It is true by standard practice (C. P. E. Bach, Quantz). Keep; no fix needed on the sheet.
13. **ornaments · heading "SIGN ON C".** Not true of the spread chord (C E G) or the two-note tremolo (C and E). Fix: "THE SIGN".
14. **signs-loud-soft-touch · breath mark (x 140, y 1280).** Drawn as a straight-cut slanted wedge that overlaps the top staff line: it reads as a tick or a cut-off stroke, not a comma. Fix: the round-headed comma from the music font, wholly above the top line.
15. **signs-loud-soft-touch · caesura (x 495, y 1305).** The two strokes run through all five lines. Standard engraving: short strokes through the top line only. Fix: shorten.
16. **signs · double sharp (x 139, y 1303).** A blocky text-font glyph, small and sitting about 15 px below the middle of its card. Same glyph on every-scale (G♯, D♯, A♯ minor). Fix: draw the music-font double sharp, centred.
17. **signs-loud-soft-touch · tremolo.** Words name two kinds, only the one-note kind is drawn. Fix: add the two-note sign, or cut the words to "one note repeated, very quickly" and leave the other to the ornaments sheet.
18. **scales-and-intervals · title.** Title and running head say "Scale patterns", but half the sheet is Intervals (old running head: "Scales · Intervals"). Fix: running head "Scales and intervals".

## POINTS: layout

19. **rhythm · hemidemisemiquaver rest (x 835, y 773).** Its stem ends on the bottom border of the card, all but touching. Fix: more padding under the last row of the right-hand table.
20. **rhythm · two tables side by side.** Headers are at different heights (y 229 and 226) and no row lines up with its neighbour; the crotchet's stem comes close under NOTE. Fix: same header height and equal rows in both.
21. **rhythm · BEATS header** runs past its column to about 7 px from the card edge, in both tables. Fix: narrow the NAME column or add right padding.
22. **rhythm · "1/16"** is full-size text beside small stacked ¾ ½ ¼ ⅛. Fix: a built fraction ¹⁄₁₆.
23. **rhythm · swing (y 1533 and 1542).** The two halves sit on different line heights. Fix: same baseline.
24. **scales-and-intervals · INTERVALS band (y 820-860).** Its staff lines are twice as thick as in the title band, and it is squeezed about 12 px under the Scales card. The intervals table (ends y 1267) touches the notes card below (starts y 1268). Fix: same line weight, a gap of about 10 px at both places.
25. **ornaments · lone last words:** "fast" (trill, tremolo one note), "above" (Baroque trill), "the beat" (upper mordent). Fix: widen the middle column or trim words.
26. **how-to-play · stray dots.** A "·" starts the second line at pianissimo, crescendo and sforzando. Fix: no-break space before the dot.
27. **periods · balance.** Wide empty bands above and below the timeline (y 185-275 and 330-427), and the timeline's names are tiny beside the very large list. Fix: taller timeline with larger names, smaller gaps. Only "(polyphony)" wraps alone.
28. **signs · cards left alone.** Appoggiatura sits alone in its row beside a gap of two cards; gaps also after multi-bar rest, 1st/2nd time bars and coda. Acceptable; better: pair appoggiatura with acciaccatura on one row by moving inverted turn down.
29. **chords · "vii°" in the table:** thin, small degree ring, unlike the bold one under the staff. Use the same one.
30. **All 15 · page box "1"** on sheets that are each one page: says nothing, and 15 sheets all numbered 1 confuse in a folder. Remove it. The PDF document title is "sheet" on all 15: set the real title.

## VERIFIED BY COUNTING (400-800 dpi)

- **12 notes:** breve with side strokes, dotted semibreve, semibreve: no stem. Minim and dotted minim: open head, stem. Crotchets: filled head. Flags: quaver 1, dotted quaver 1, semiquaver 2, demisemiquaver 3, hemidemisemiquaver 4. Stems up from A in the second space, about 3½ spaces, longer for 3 and 4 flags. Dots in the space.
- **12 rests:** breve fills the space between lines 3 and 4; semibreve hangs from line 4; minim sits on line 3; hooks 1, 2, 3, 4. Beats 8, 6, 4, 3, 2, 1½, 1, ¾, ½, ¼, ⅛, 1/16 all right.
- **Examples:** tie 2+2 | 2+1+1, tie crosses the bar line. Upbeat 1 | 2+1 | 2, last bar 2 + upbeat 1 = 3. Triplet 1+1+1+1 = 4. Duplet 3+3 quavers = 6/8. Quintuplet 5 and sextuplet 6 notes, two beams, one beat each. Whole-bar rest hangs from line 4, centred in its 3/4 bar. 4/4: 8 quavers, 4+4. 6/8: 3+3. Syncopation ½+1+½+1+1 = 4. Hemiola 2+1 | 1+2, tied = 2+2+2. Swing pair = triplet crotchet + quaver. 3 against 2: second lower note falls midway between upper notes 2 and 3. Nothing is said twice on the sheet.
- **Ornaments, in crotchet beats:** trill C D C D C D C, 6×¼+½ = 2. Baroque D C ×4 = 2. Upper mordent C D C, lower C B C: ¼+¼+½ tied to 1 = 2. Turn D C B C, inverted B C D C: 4×¼, last tied to 1 = 2. Appoggiatura D C 1+1 = 2. Acciaccatura ½ + ⅜ rests + ⅛ note (3 flags) = 1, then minim C. Slide A B C ¼+¼+½ tied 1 = 2. Spread chord C, C E, C E G, chord: ¼+¼+½+1 = 2, all ties present (1, 2, 3). Both tremolos 8×¼ = 2, two slashes or beams = semiquavers. Signs, including the turn and its mirror image, are right for their names.
- **Signs:** 86 cards on the old pages, 86 now (40 + 46). No card cut, none lost. Every sign matches its name except as noted above. Key signature F♯ C♯ in the right places; clefs on the right lines.
- **Old sheets against the old pictures:** staff-and-notes, chords, kinds-of-chords, scales, every-scale (15 major, 15 minor, spellings checked), both word sheets, instruments, ranges (23 rows), periods (6), styles (10): no content lost. All 15 titles fit; every PDF is one A4 page; all 15 QR codes read and match the printed address (I did not check that the pages are live).
