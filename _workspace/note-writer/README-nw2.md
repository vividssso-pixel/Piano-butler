# Note Writer Book 2 "The whole staff" (rebuilt 21 Dec 2026)

Letters edition only (her 21 Dec 21:56). Plan: claude/plan-note-writer-2026-12-19.md (DECIDED 21 Dec).

- `nw2.py` builds `nw2-letters.html` + `-answers.json` + `-lines.json`. It imports `nw1.py` (Book 1, unchanged:
  its output stays byte-equal) and replaces only what grows in Book 2: reading lines in five-finger hand positions
  (`pos` per week, named under each line), moves up to the week's largest interval (`ivmax`), ring every 3rd/4th/5th
  (`ring`), dotted minims (3), quaver pairs ('qq', a 3rd at most, one staff, one beat) and minim rests ('r2');
  "Which interval?" (write 2nd to 5th, 6 boxes) and "Draw the second note" up to a 5th.
- Weeks: 1 treble A B C (dotted minim) · 2 D E (4th) · 3 F G, EGBDF / FACE · 4 bass E D C (quavers) · 5 B A G (5th) ·
  6 low F, GBDFA / ACEG (minim rest) · 7-10 both staves · 11-12 holiday (3 pages).
- `python3 nwfit.py letters 2` measures every page in Chrome and drops rows where a page overflows (`nw2-letters-fit.json`).
- `python3 check_lines2.py`: every reading line (bars add up; notes, rhythms and times met; inside the hand position;
  moves within the week's interval; ring count; quaver pairs; no known tune; none repeats a Book 1 or Book 2 line).
- Print: `google-chrome --headless --no-sandbox --no-pdf-header-footer --print-to-pdf=nw2-letters.pdf file://…/nw2-letters.html`,
  then `parts.py "Note Writer Book 2 (letters).pdf" <out> 2` for the shelf parts and thumbnails,
  `shelfkit/shelf_nw2.py <Books - latest/index.html> <parts.json>` for the shelf (exact once).
