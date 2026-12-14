# Review: Signs sheet (signs-new.pdf), 14 Dec 2026

Rendered both pages at 150 dpi, re-rendered at 450 and 900 dpi, and cropped every one of the 15 new drawings plus brace, ledger lines, mezzo-staccato and the clefs inside the key signature. I measured the staff lines and clef dots in pixels. Meanings were checked against hb.txt (pp. 19, 25, 44, 48, 50, 56, 57, 61, 62, 78 and the glossary) and the AMEB Theory of Music and Music Craft lists for Preliminary to Grade 5.

## Findings

1. **BLOCKER: p. 1, "bass clef (F clef)" drawing.** The glyph sits half a space too low. Measured at 900 dpi, the staff lines are at y = 105, 153, 200, 248 and 295. The upper dot is centred at 152, which is *on* line 4, and the lower dot at 194, which is almost on line 3. The knob is below line 4 and the top of the curve is below line 5. The card says "its two dots hug line 4", but the drawing shows them hugging line 3½, so it reads as a wrong clef. Fix: in new_signs.py, change `glyph('bass', 10, 36, 6)` to `glyph('bass', 10, 33, 6)`, which raises it by s/2. Then re-measure: the dots should be centred at y ≈ 15 and 21 (the spaces either side of line 4, y = 18), and the knob should be on line 4.

2. **POINT (high priority): missing sign, the time signature (2/4, 3/4, 4/4, 6/8).** This is in AMEB Theory Grade 1 and Music Craft Preliminary ("recognise, write and use the time signatures"). The sheet has C and ¢ but not the ordinary numeric time signature they stand for. Fix: add a "time signature" card to Bars, repeats and time. Drawing: a stacked 3 over 4 on a staff. Meaning: "top: how many beats in a bar; bottom: what kind of beat (4 = crotchet)" (HB pp. 49-50). Page 1 has a free slot in Staff and clefs, or the card can go before "common time".

3. **POINT: p. 1, "key signature" meaning.** "they last the whole piece" is HB p. 78 wording, but it is not true once the key changes. It also sits beside the "double bar line" card, and a double bar line often marks a key change. Fix: "…at the start of every line: they hold for every octave, until a new key signature".

4. **POINT: p. 1, "double bar line".** It leaves out the most common reason for a double bar line in piano pieces, a change of key. Fix: "the end of a section, or a change of key, time signature or tempo". If the Handbook wording must stay exact, update HB p. 48 to match.

5. **POINT: p. 2, "phrase mark" drawing.** The stems are short, about 1¾ spaces against the normal 3½. Notes 2 and 3 almost touch, so the four notes look crowded and toy-like next to the cleaner "slur" card. The curve is clear of the stems, which is fine. Fix: space the noteheads about 15-16 units apart, or use three notes, and lengthen the stems to about 20. With stems up, strict engraving would put the curve under the noteheads. The over-the-top curve is acceptable for teaching but should not be copied into notation exercises.

6. **POINT: p. 1, "finger numbers" drawing.** The digits are centred over the stems (x = 25, 49), not over the noteheads (x = 20, 44), so each number looks like it belongs to the gap to its right. Fix: centre each number over its notehead, i.e. `text('1', 20, …)` and `text('3', 44, …)`. Optionally add a faint staff so the drawing matches the other new cards.

7. **POINT: p. 1, "m.d. · m.s." card.** Four lines, with three colons and two "·" separators, make it the most cramped card on the sheet. "(in French M.D. · M.G.)" also gives no words. AMEB Gr. 3 lists *main droite / main gauche*. Fix: "right hand · left hand (Italian). French: M.D., M.G. (main droite, main gauche)". Or drop the Italian expansion, since the Words sheet already carries it.

8. **POINT: p. 2, "coda" vs "To Coda".** The drawing is the coda *sign* ⊕, but the text "an ending section" describes the section, not the sign. HB p. 57 defines the sign: "at To Coda, jump to the coda sign and play the ending". Fix: "coda: the sign where the ending section starts: To Coda jumps here".

9. **POINT: p. 2, "metronome mark".** AMEB Grade 3 names "M.M. (Maelzel's Metronome)". Fix: name the card "metronome mark (M.M.)". The meaning could also read "♩ = 60: sixty crotchet beats a minute", which is concrete.

10. **POINT: p. 1, "staff (stave)".** "higher on the keyboard" can confuse beginners, because the keyboard is horizontal. Fix: "higher on the staff, higher in pitch (further right on the keyboard)".

11. **POINT (minor): p. 1, "repeat signs".** HB p. 56 adds "with only the end sign: go back to the start". This is common in Preliminary-Grade 2 pieces and is worth the half line. Fix: "play the bars between them twice (only an end sign: go back to the start)".

12. **POINT (layout, minor).** The gaps are all single empty slots: 1 on page 1 (Staff and clefs) and 4 on page 2 (2 in Ornaments, 1 in Finding your way, 1 in Pedals). They are harmless and much better than the old page 2's big blank bands. Adding the time-signature card (item 2) fills page 1's slot. Both pages now end at the same height above the footer.

## Checked and found right

- **Treble clef** (both cards): the curl centres on line 2 (G). The clef spans about a space above and 1½ spaces below the staff.
- **Key signature:** F♯ is centred on the top line and C♯ in the third space (C5). That is the correct D-major order and position, and the sharps are spaced clear of the clef.
- **Common time C and cut ¢:** both sit between lines 2 and 4, centred on the middle line. The ¢ stroke crosses the staff.
- **Triplet:** three quavers with the stems on the right of the heads, one beam, and the 3 centred over the beam.
- **Multi-bar rest:** the thick bar is on the middle line, the end strokes run from line 2 to line 4, and the bold number sits above the staff.
- **Tremolo:** a hollow minim with three slanted strokes on the stem, clear of the head (a single-note tremolo).
- **The text cards** (r.h./l.h., D.C. al Fine, D.S. al Coda): centred, with nothing touching the card edges.
- **Staff and brace:** five lines; the grand staff has a gap between the staves.
- **Unchanged since the old sheet:** ledger lines, accents, staccato, staccatissimo, tenuto, marcato, ornaments and pedal drawings are still correct. Articulations are on the notehead side, and marcato is shown as v below.
- **Meanings matching their cited Handbook pages:** pp. 19, 25, 44, 48, 50, 56, 57, 61, 62 and the glossary (tremolo, r.h./l.h., m.d./m.s., tie). The new D.C. al Fine and D.S. al Coda cards agree with the D.C., D.S., Fine and To Coda cards.
- **Group order** is sensible: reading basics first, then performance marks.
- **Coverage of the AMEB Preliminary-Gr. 5 lists:** pause, repeat signs, the three accents, 8va/loco, ornaments, M.D./M.G., una corda/tre corde, segno/D.C./Fine, triplets and C/¢ are all present.
