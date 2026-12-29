# Bach, Sinfonia 13 in A minor, BWV 799: analysis and practice, HELD (Director room, 30 Dec 2026)

Her ask, 30 Dec 01:50: "7급 먼저 만들자". First of the pieces for her own students. Pages: `analysis/bach-sinfonia-13-a-minor-bwv-799.html` and `-practice.html` (noindex, nofollow; no link; no sitemap line).

## Sources
- Notes: started from Mutopia no. 206 (public domain), then every bar compared with the Bach-Gesellschaft edition of 1853 (Bayerische Staatsbibliothek bsb11131446, scans 52-53), twice: by the maker and by a fresh reviewer.
- Elsewhere: Mason re-strikes A in bar 44 and ends bar 51 on A; Busoni puts the left hand of bars 37-38 an octave higher. We follow 1853. Bar 14: our staff change is two notes earlier (C, B in the left-hand staff).
- History: Peters EP 11422 preface; Henle HN 592 remarks; Hall, Understanding Bach 10. Read online, not on paper.

## Our choices
- Quaver = 132, slow 66; short trill = four notes from above; theme a little louder; slowing in 62-64. Sixteen pieces; parts I 1-20, II 21-40, III 41-64. No royal talks.
- Count word below the staff: between the staves it is free on 52 % (computer) / 39 % (phone) of the beats.

## Build
`python3 engrave.py full && python3 engrave.py && python3 notes.py && python3 page.py <site>` (cloud: pip lilypond, mido).

## Checks
- MIDI of the first typing = Mutopia's, note for note. LilyPond's MIDI = the table (bar 32: D5 in two voices, one key).
- Fresh reviewer, 30 Dec: no wrong note; 15 points, all changed (fermatas, rests of bars 1-4, the C and B of bars 43-44 in the upper staff; bars 5-6 are too wide for one hand; and others). The changed words were NOT reviewed again.
- `k545i/t-onepage.js`, `onepage/t-line.js`: see the commit message. t-onepage.js still looks for `#nowbar`, which pages with the new top line do not have: run with that line guarded.
- Not checked: anyone's ear, a real phone or iPad, Safari.
