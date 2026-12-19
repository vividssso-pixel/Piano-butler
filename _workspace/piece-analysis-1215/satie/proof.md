# Proof: our engraving against the 1895 print, read from bar 78 back to bar 1

Read by eye on enlarged crops of every system. Pitches, accidentals, note lengths, ties and bar lines: **no difference in any of the 78 bars**.
The differences are in slurs, hairpins and rests.

## To correct (sure)
1. **Bars 58-59, slur.** The print's slur from bar 52 ends over the E of bar **59** (the second, tied E). Ours ends at bar 58 beat 1. `SLUR ((52,1),(58,0))` -> `(59,0)`. The parallel slur (13-19) does end at the first E, bar 19.
2. **Bars 58-59, closing hairpin.** The print's hairpin from bar 55 closes at the E of bar **59**; ours closes at bar 58 beat 1. `HAIR ('>',(55,0),(58,0))` -> `(59,0)`. The parallel one (16-19) is right.
3. **Bars 8-9, slur.** The print's slur passes the whole of bar 8 and ends just past the bar line, immediately before the F sharp of bar 9. Ours ends on the A, bar 8 beat 1. Sure of what is printed; whether the engraver meant the F sharp is open. The parallel slur (44-47) ends on the A of bar 47, as ours does. Either print `(9,0)` or list it as a deliberate change.

## Small (sure of the print; a matter of taste)
4. **Bar 8, closing hairpin** ends about beat 3 in the print (clearly after the chord); ours ends at beat 2.
5. **Bar 30, closing hairpin** ends after the chord, about beat 3; ours at beat 2. (Bar 69 does close on beat 1, as ours.)
6. **Bars 44 and 52, opening hairpin** starts on the F sharp, beat 2, in the print. score.py says beat 2, but the engraved hairpin starts at beat 3, because the pp on the same beat pushes it right. Bar 5 looks the same in ours, but see "Not checked".
7. **Bars 37 and 76:** the print has two crotchet rests on beat 1, one on each staff. Ours has only the treble one, so the B-E voice on the bass staff has no rest before it.
8. **Crotchet rest on the other staff:** the print has it on the treble staff, ours on the bass staff, in bars 21, 23, 24, 29, 30, 31, 60, 62, 63, 64, 65, 68, 69, 70. (Follows from moving the chords.)
9. **Staff of the chord notes, beyond the known A3/B3 rule:**
   - Bars 21, 23-26, 29-31 and 60, 62-65, 68-70: the print puts the top D4/E4 on the treble staff, ours on the bass staff.
   - Bar 61: the print puts C natural 4 as well as A3 on the bass staff. In bar 22 C natural is on the treble staff.
10. Stem direction of the final chords (left hand up in bars 39, 77, 78 of the print; ours down). No effect on reading.

## Checked and the same
Dynamics: pp 1, 5, 13, 40, 44, 52; f 9, 48; p 22 (beat 1), 61 (just before beat 2). Hairpins 5-7, 13-15, 16-19, 22-24, 25, 26-28, 31-33, 36-37, 44-45, 46, 55-57 start, 61-62, 63-64, 65-67, 68-69, 70-72, 76-78. Slurs 13-19, 22-26, 26-31, 31-38, 44-47, 61-65, 65-70, 70-78. Ties 9-12, 19-21, 25-26, 30-31, 48-51, 58-60, 64-65, 69-70. Final bar line.
All **ten** slurs cross a line end in the print, not three (see review-page.md).

## Not checked
Bar 5: the top of the only scan is cut off, so the start of its slur and hairpin cannot be seen.

## Autograph
No pitch difference, apart from the known octave in the left hand of bars 39 and 78. Not pitch, but worth knowing:
- The heading is **"Tres lent"** (Très lent), not "Lent et douloureux".
- Bars 26, 31 and 70: the tune's D is a *dotted* minim followed by a crotchet (a slip); the print corrects it to a minim.
- Bars 63, 69 and 73 have corrections. Bar 69 has "ré" written beside the corrected note. The final readings agree with ours.
- The cancelled line on page 2 has the tune and bass of bars **32-37**, written where bars 27-31 should come.
