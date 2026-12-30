# Debussy, La fille aux cheveux de lin (Préludes 1, no. 8): analysis and practice, HELD (Director room, 30 Dec 2026)

Her ask, 30 Dec 12:27: "D 먼저" (List D; the piece proposed for D). For her own students. Pages: `analysis/debussy-la-fille-aux-cheveux-de-lin.html` and `-practice.html` (noindex, nofollow; no link; no sitemap line).

## Sources
- Notes: typed from the first edition, Durand 1910, D. & F. 7687, separate issue (archive.org `lafilleauxcheveu00debu`, scans 2-3). No free encoding of this piece was found, so there is NO second machine-readable copy to compare with: only eyes.
- History: Henle HN 1319 preface; BnF catalogue data. Read through a web reader that summarises.

## Our choices
- Speed 66 is printed. Slowings, the numbers behind p / pp / mf, the roll of the chords and the long ring of bar 35 are ours. No pedal sign in the edition, none in ours.
- Parts I 1-11, II 12-27, III 28-39. Twelve pieces. No royal talks. Count word below the staff (between the staves it is free on 57 % computer / 38 % phone).
- Left out of the engraving: slurs and ties that cross to the other hand (bars 9-11, 18, 19, 20, 23, 25), the curve from the small note of bar 16 to its chord, the lines that show where a Cédez ends, the bracket of bar 18, "(très peu)" of bar 15.
- The right hand's lowest notes in bars 24-26 stand on the left-hand staff as printed; sound, colour and "right hand alone" count them as the right hand (`RIGHT` in score.py).

## Build
`python3 engrave.py full && python3 engrave.py && python3 notes.py && python3 page.py <site>` (cloud: pip lilypond, mido).
Shared files changed, small: `onepage/engine.js` (flag 4: a note held inside a bar is not struck again; an 11th value: how long a tied note rings when the next bar is not played), `onepage/lib.py` (`col`: the printed place of a note that sounds a little later). Other pages are unchanged until rebuilt.

## Checks
- LilyPond's MIDI = the table (known: two voices on one key in bars 8, 9, 10, 19; the small note of bar 16; two ties to another voice).
- Fresh reviewer, 30 Dec: all 39 bars against 1910 by staff-line position: every pitch, octave, accidental and rhythm right; one tie (bars 12-13, low G flat) and one slur (31-32) were missing: added. Eleven points on the words: all changed, NOT reviewed again.
- `k545i/t-onepage.js` (the `#nowbar` line guarded, see s13) and `onepage/t-line.js`: see the commit message.
- Not checked: anyone's ear, a real phone or iPad, Safari.
