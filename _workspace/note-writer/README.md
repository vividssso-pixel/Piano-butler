# The Piano Butler Note Writer (26 Nov 2026)

A note-naming drill book in the style of Korean 계이름 쓰기 books: the drills on paper. It does not teach;
it gives the child lots of repetition at home, a few notes at a time, and the range grows with the hand.

## The year: four terms, ten lessons a term, one book a term
One week = the six days between two lessons, one page a day. Weeks 1-9 have six pages each; week 10 is the check-up
(three pages) and the end of the term (all the term's tunes, my speed checks, a certificate). Book 1 is 65 pages.

| Day | Page |
|---|---|
| 1 | Meet the notes (trace, draw, which key) · review weeks: step or skip + which key |
| 2 | Name it (50 notes; 30 on the grand staff) + say them aloud, timed on three days |
| 3 | Write it (40 notes; 24 on the grand staff) + check by playing |
| 4 | Step or skip, up or down (8 pairs) + name them again |
| 5 | Play it: a public-domain tune (name, say, play, sing; Mon-Sun ticks) + copy it onto the staff |
| 6 | Game (odd one out or secret words) + speed check |

**Book 1, Term 1, Middle C** (built): W1 treble C D E (Hot Cross Buns) · W2 treble F G (Ode to Joy) · W3 treble C-G (Lightly Row) ·
W4 bass C B A (Hot Cross Buns, darker) · W5 bass G F (Au clair de la lune) · W6 bass F-C (Mary had a little lamb) ·
W7 both staves (Yankee Doodle) · W8 both staves, writing (Ode to Joy, middle and end) · W9 both staves, keys (Twinkle in G) · W10 check-up.
**Book 2, Term 2, The whole staff**: treble lines and spaces to G above the staff; bass from F below; the five landmarks; landmark hops.
**Book 3, Term 3, Ledger lines**: high C, low C, ledger lines up and down; same place, two names.
**Book 4, Term 4, Sharps and flats**: accidentals; key signatures G, F, D, B flat major on the staff.

## Files
- `book1.py`: the book. Data in `WEEKS`; every page and the answers come from it. `python3 fit.py [letters|doremi]` builds
  `book1.html`, measures every page in Chrome (nothing may overflow) and reports free space; then print to PDF with headless
  Chrome (`--virtual-time-budget=8000`). `gen.py` holds the shared drawing code (staff, notes, keyboard, page frame).
- `Note Writer Book 1 (letters).pdf`, `Note Writer Book 1 (Do Re Mi).pdf`.
- Fonts: `npm i @fontsource/atkinson-hyperlegible @fontsource/noto-music @fontsource/playfair-display @fontsource/figtree @fontsource/caveat`.

