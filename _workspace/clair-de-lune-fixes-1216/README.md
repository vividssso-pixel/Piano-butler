# Clair de lune fixes (run of 16 Dec 2026, 21:01)

## Bar 22, left hand
The low dotted-minim octave is **C2-C3**. Both the Fromont first edition (1905) and Schirmer (about 1920) show C,
and both read-throughs (proof-A.md, proof-B.md) confirm it. Ours had A♭; it is fixed in the engraving and the sound.

## Two independent read-throughs (proof-A.md front to back, proof-B.md back to front)
No pitch differs in any bar. Fixed, as both readers found on the Fromont scan (tools/proof_fixes_1216.py):
- Slurs added: left hand bars 9, 11, 15-16, 19, 21, 33, 55, 56, 57; right hand bars 20 and 22.
- Bar 20: left-hand tenutos removed (in Fromont those dashes are ledger lines); left-hand slur above.
- Bar 22: left-hand slur above.
- Clef changes moved: bar 6 stays treble (bass at its end); bar 24 bass for chords 1-6, treble before chord 7;
  bar 58 bass from the start of the bar.
- Bars 35-36: slur on the first left-hand group only, as Fromont (simile after).
- Rests: bar 66 none in the right hand; bar 67 crotchet rest + quaver rest; bar 68 none; bar 69 none.
- The sound (notes.json, 1491 notes) is unchanged by these.

Not changed (left for her eye):
- Courtesy accidentals: ours prints the modern "piano" style (extra reminders in bars 3, 28, 29, 31, 35, 36, 51, 53,
  57, 68, 71; Fromont's in 13, 57 and 67 are placed differently). A student-friendly choice; same sound.
- Rests in 9/8: ours writes a dotted crotchet rest where Fromont writes crotchet + quaver (bars 30, 51, 58, 72).
- Bar 42-43: no cancellation naturals at the key change.
- Bar 17 (and 14): in Fromont the m.d. B♭2 has no visible dot. Ours and Schirmer dot it (6 quavers, not 4). The
  readers disagree whether it is a missing dot on the plate. The pedal hides most of the difference.
- Bar 27, beat 3: a dot after A♭4 in both editions, possibly a stray mark; ours has none.
- Bar 61: Fromont writes the C♭4 as two tied dotted crotchets, ours one dotted minim (same sound).

## Ties and rolls
- Ties: tools/tie_check.py lists every tie (ties-clair.txt: 115 tied notes; ties-mozart.txt: none). Two re-strikes
  were folded: bar 33 right hand G♭5 and bar 49 left hand G♭4.
- Rolls: 12 rolled chords (bars 25-26 both hands, 55 and 57 left hand, 72 both hands), each hand bottom to top,
  0.04 beats a note.

## Checks
t-debussy, t-rhythm, t-model, t-phrase, t-strip: see the final run. t-practice (Mozart) fails "lit white keys 4/10" on
the committed pages too (before this run): not from this run. Screenshots: shots/.
Final reviewer: review-final.md (its must-fix items were fixed: internal comment, S1/S2 codes, the site's own
materials named under Sources, the Alberti name and the con sordina 'soft pedal' line cut, the 'for beginners' quiz).
