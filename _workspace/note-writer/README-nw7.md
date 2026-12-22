# Note Writer Book 7 "A, E, D, B, G and C minor" (Minor keys 1; letters only), 22 Dec 2026

Generator: `nw7.py` (from nw6.py). One minor key a week: 1 A minor treble, 2 A minor bass (2/4 from here), 3 E minor
treble, 4 D minor bass, 5 B minor treble, 6 G minor bass, 7 C minor treble, 8 E minor bass, 9 D minor treble and
10 C minor bass (no new notes), 11-12 review weeks (G minor treble, B minor bass). 65 pages.

A minor key uses its relative major's key signature (REMEMBER on page 1). The reading lines are in the harmonic minor:
hand positions hold the raised 7th (G♯, D♯, C♯, A♯, F♯, B♮), every line uses it and ends on the home note; the sign
lasts to the bar line and is written again in the next bar, and after a tie a later note on that line in the bar shows
it again. Name / Write / interval pages use the key signature's notes (rows have thin lines between the notes, so a
sign never carries). "Find them first" colours every note the key signature or a sign changes (every B♮ in C minor).

Build: `python3 nwfit.py letters 7`; `python3 check_lines7.py` (36 lines, 0 problems; also: only harmonic-minor notes,
the raised 7th in every line); print with Chrome; `python3 parts.py "<pdf>" <outdir> 7`;
`python3 shelf_nw7.py "<Books - latest>/index.html" <outdir>/parts.json`.

Review: a fresh reviewer found no wrong fact (relative pairs, key signatures, raised 7ths, about 70 answers, all lines
by script). Fixed: a sign not repeated after a tie inside the next bar (2 lines), signs carrying across unbarred name rows
(7 rows; now thin lines), low signs and ties touching the boxes (more room), how-line commas, the 2/4 REMEMBER, the
certificate's wording. Not reviewed again. Left: empty space in some "Draw the second note" boxes; small boxes under
semiquavers; titles of weeks 3-7 do not name the clef (as Books 5-6).
