# Part 6: chords with a 2nd, engraved clear of each other (the Director's note of 20 Dec 20:03)

`engrave6.py` runs after engrave2.py to engrave5.py and rewrites only its own examples in engraved2/3/4.json; then build.py, build2.py, build3.py, build5.py and print.js as in README5.md.
It reads every chord of engrave.py to engrave5.py and takes all that hold a 2nd: nothing is listed by hand.

| Sheet | Examples changed |
|---|---|
| 12 Intervals | all 27: shorter ledger lines; more room before an accidental (the ledger line of C stood right at it) |
| 14 Inversions and figured bass | V7 a-d; V7 going home; figured bass 6 5, 4 3, 4 2 (also away from the dots of the clef) |
| 15 Chord symbols | C6, Cm6 |
| 16 Chromatic chords | French 6th, German 6th |

What was wrong: LilyPond already put one note of each 2nd on the other side, but its two whole-note heads overlapped a little, C's ledger line ran into D, the flat and the sharp of the German 6th nearly touched, and the next chord stood too close.
The other 20 sheets hold no chord with a 2nd: read from the sources; the ten sheets with music were also looked at as pictures. Time signatures is the app's own print and has no chords.
Checks: the unchanged scripts first gave all 23 built PDFs pixel for pixel; after, only these four differ; the same words; the same number of drawn signs; one A4 page each; 300 dpi crops looked at. No fresh reviewer, no real print.
Seen, not changed (an open sheet she has approved): on The staff and the clefs the ledger lines of neighbouring notes join into one line at the top right and the bottom left.

## 21 Dec 2026: Reference 09 Keys and key signatures (the Director's note, her 21 Dec 00:21)
`build2.py` keys(): the coral count under each major name ("1♯", "none") is out, the drawn signature shows it; both boxes share the same 8 rows, so sharps and flats stand level and the flats end with an empty row.
The unchanged scripts first gave the old keys.pdf pixel for pixel. After: one A4 page, same words but the 15 counts, QR code decodes, looked at. Only keys.pdf and its two pictures changed; the kit ../open-shelf-1220 has new lists.
