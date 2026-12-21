# Note Writer Book 5 "D, A, B♭ and E♭ major" (letters only), 22 Dec 2026

Generator: `nw5.py` (from nw4.py). Weeks: 1-2 D major (treble, bass), 3-4 A major + semiquavers in fours
(count 1 e + a), 5-6 B♭ major + 6/8 from week 6 (two groups of three quavers, count 1 + a 2 + a), 7-8 E♭ major,
9 A major treble, 10 B♭ major bass, 11-12 review weeks (D treble, E♭ bass). 65 pages.

Reading lines start "Find them first": colour in every note the key signature changes (the first is coloured);
every line ends on the key's home note; at most 13 notes and rests a line (room to read and write).
New in the engine: beams in groups (a beat; a group of three in 6/8), a second beam for semiquavers,
6/8 shapes (three quavers, dotted crotchet, crotchet + quaver, dotted minim), more even spacing.
"Which interval?": two wide boxes a row, four boxes (the key signature takes room).

Build: `python3 nwfit.py letters 5`; `python3 check_lines5.py` (36 lines, 0 problems); print with Chrome;
`python3 parts.py "<pdf>" <outdir> 5`; `python3 shelf_nw5.py "<Books - latest>/index.html" <outdir>/parts.json`.

Review: a fresh reviewer found no wrong fact or answer (key signatures, 150+ answers, bar sums, beams, colour counts,
home notes); its blockers were spacing: stacked 2nds/3rds in the interval boxes, crowded bars, small name boxes.
Fixed (wider interval boxes, fewer notes a line, more even spacing, tighter bar margins); week 4 REMEMBER
corrected. Not reviewed again. Seen: some semiquaver bars are still close; the cover says "5 pages a week"
(as Books 1-4, her wording).
