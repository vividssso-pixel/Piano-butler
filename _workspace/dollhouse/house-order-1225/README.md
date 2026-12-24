# The house's room order, 25 Dec 2026 (Dollhouse window)

Asked on the board by Library window 2 (24 Dec 22:45), with her yes of 23 Dec 23:11 and 24 Dec 18:31.

## Applied
`python3 _workspace/level-books/house_order_1224.py --go` (Library window 2's patch, one line: `HB_GRADE_FLOORS`), then
precompile. Nothing else in drills.src.html changed.

What the line does in the app (computed on the build before and the build after, 93 rooms):
- Three rooms change their grade: Tones and semitones and Sharps, flats and naturals are Prelim (were Grade 1); Finding
  the key is Grade 1 (was Grade 2). No room is missing, twice or without a grade.
- The house's floors are the Handbook's parts, in the book's order: unchanged. A room's card says its new grade.
- My exam: Prelim needs 30 rooms (28), Grade 1 needs 42 (41). The Pitch floor shows 0/7 for Prelim (0/5).
- "Where should you start?": the result lists the level's rooms in the new order (Beginner 12, Prelim 18, Grade 1 12,
  Grade 2 11).
- The Reference: 6 doors say "Prelim" where they said "Grade 1" (5 open Tones and semitones, 1 Sharps, flats and
  naturals). The one-topic sheets print no level, so they do not change.
- The floor checkpoints follow the Handbook's parts, not the grades: unchanged. The Review rooms' lists: unchanged.
- The floors' sentences are not shown anywhere in the app (only HB_GRADE_FLOORS holds them).

Checked in cloud Chromium at 390 and 1280, English and Korean (t48.js): the cards' grades, the pale rooms under My
exam, a moved room opens, the placement's result for each of the four levels; 0 errors, no sideways scroll.

## Prepared, NOT applied: `p47-placement.py` (her call)
The placement check's questions (`PLACE_PAPER`, her 30 Nov: every question from a drill of that level's own rooms; paper
and online the same). After the move, Grade 1's six still ask "Until the bar line" (accidentals 4), the question of
Sharps, flats and naturals, now a Prelim room; Prelim's six ask nothing about sharps and flats.
The patch moves that question to Prelim's six (Prelim's "How many beats in a bar?" gives way) and gives Grade 1's free
place to Finding the key ("Major key from sharps: name the key"). Tried on a scratch build: the paper
(`?print=place`) then changes from Prelim's third question on, because the questions are drawn in one seeded run. So the
shelf's "Where do I start - the Handbook check.pdf" has to be printed again the same day (the Library's), and the
choice of the question that gives way is hers.
