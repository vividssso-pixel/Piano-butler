# Handbook fixes, 16 Dec 2026 (nightly rooms run, Director's note 15:10; feedback-inbox Handbook items)

The Handbook has no page source in the repo (its PDFs are patched, as wbj/flat.py did for p. 76), so `hb_fix_1216.py` patches
`Books - latest/1 Handbook/The Piano Butler Handbook (whole).pdf`:
- p. 6 contents and p. 74 Part V opener: 4 · Finding the key, 5 · Relative minor (as the chapter pages 79 and 80 are numbered).
- p. 9 The levels, Grade 1: Relative minor 80–81 (was 79); p. 10 Grade 2: Finding the key 79 (was 80–81).
- p. 36: "The two smallest moves have everyday names" (was "intervals": the unison is a smaller interval).
- p. 69 Changing the pedal: the pedal line under, hooks up, ^ notches (as the table below and real scores); the old line covered in the page's white.
- p. 115 Beethoven's Fifth motif: each group of three quavers beamed (flags covered in white, the staff lines under them drawn again, one beam per group, 0.5 staff space).
Text is written with the page's own embedded fonts (Atkinson Hyperlegible; the zero in Figtree, as the book), same size, colour and baseline.

`swap_1216.py` (cloud) swaps the changed Handbook and Workbook pages into every shelf PDF and January bundle where the page is the old one
(same text and picture). `rl_patch.py` pastes only the changed region into the Read & listen pictures books/read/pages/p006, 009, 010, 036,
069, 074, 115.webp, after checking that the old picture and the old page agree there (several pictures are older than the PDF or carry their
own header, e.g. p. 115 "THE SEED BED", p. 10 older page numbers in other rows: those parts are left as they were).

Not done here (see the board): p. 75 "THE SECRET DOOR" (with the January plan task and S1 job 2); the Read & listen audio of Pitch 9 still says
"intervals" if its script says so (re-voicing is its own job).
