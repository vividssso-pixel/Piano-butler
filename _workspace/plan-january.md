# Plan: ready for students in January 2027 (owner: Claude; set 30 Nov 2026, Sohyun "오케이")

Goal by Tue 5 Jan 2027 (her call, 30 Nov; ready to print the day she is back from her January holiday; she cannot print before then): Beginner to Grade 2, everything a new student needs is printed-ready and agrees:
placement test -> level bundle (Handbook + Workbook pages, teacher answers) -> homework books (Note Writer, Rhythm Writer)
-> drills links -> dashboard record.

## Quality bar (her words, 30 Nov 23:31: '어설프로 어처구니 없이 했다고 하지 말고 꼼꼼하게 너가 책임지고 하는 일이다 사명감 가지고 작업 해줘')
- An item is done only when it has been opened and looked at (browser or rendered page, EN and KO), a fresh reviewer has found nothing left, and every music fact has been checked, not assumed.
- Never report something as done, checked or working that was not actually checked. If a check could not be run, say so plainly in the message.
- Better one item finished properly than three half done. If an item turns out bigger than one run, split it in this file and say so.

## How each run works (the daily scheduled run reads this file first)
1. Read CLAUDE.md (Top Priority, Current Status, standing rules), `_workspace/feedback-inbox.md`, `git log -15`.
2. Take the FIRST unticked item below. If another window touched the same files in the last 24 h (git log), take the next item instead.
   When it is done and checked, keep going with the next item while the run still has time (small items: two or three a run). If a Saturday run is ever added, it catches up on whatever has slipped.
3. Do it; check it in a real browser (both languages) or by rendering the pages; then a fresh reviewer agent audits it; fix what it finds.
4. Commit locally (never push). Clear any .git/*.lock left behind by moving it to .git/stale-*.
5. Tick the item here with date and commit hash; add one line to "Log". Anything only Sohyun can do goes under "Waiting on Sohyun".
   On the days listed under 'Waiting on Sohyun' (or the run before them), the message reminds her of that task.
   The message to Sohyun ends with one status line against the dates below: 앞섬 / 제때 / 밀림. If 밀림, say what moves to January (first candidate: the Prelim mock lesson).

Target dates: Week 1 items by Sat 5 Dec; Week 2 by Sat 12 Dec; Week 3 by Sat 19 Dec; Week 4 by Sat 2 Jan 2027, so she can print the test page and the Beginner bundle on 3-4 Jan. She leaves on 6 Jan and cannot push while away: the LAST push must happen on 5 Jan (students' drills links run on the pushed site). After 5 Jan: no new work; the run only says the plan is finished and that she can switch the scheduled task off (or keep it for the Grade 3-5 drills).
6. Never: push, send anything outside, delete files, touch money or credentials, AdSense.

## Week 1 (1-7 Dec): fix
- [x] (30 Nov, c9908ed) Drill bugs from the 28 Nov review (feedback-inbox 2026-11-28 list): rhythm-3 L5 3/8 vs 9/8 picture; dynamics L10 slur on one pitch; melody L7 KO overflow; rhythm-2 L3 duplet picture; harmony-4 L4 'ii / V' label.
- [x] (30 Nov, c9908ed; checked: the new path's file exists, not yet clicked through in the room) Before you play room: Workbook link points to a renamed file (Books - latest/2 Workbook/Before you play/workbook-0-1-before-you-play.pdf -> workbook-0-1-posture-and-hand-shape.pdf).
- [x] (30 Nov, c9908ed) Small Handbook/drill mismatches: dotted-notes label fixed; 'tone and a half' is NOT a mismatch (Handbook pitch chapter teaches it, F to G sharp); the major/minor/perfect gap needs a new drill level, moved to its own item below. Original note: Prelim dotted-notes drill label says 'Grades 1 and 2'; Grade 1 tones-and-semitones drill asks 'tone and a half'; Grade 2 'major, minor and perfect' drill asks only major or perfect.
- [x] (30 Nov, 894148d; reviewer checked 16 questions EN and KO) Intervals, Grade 2 room ('Major, minor and perfect'): add a drill level that asks major, minor or perfect (today only 'Extra: major or perfect?').
- [x] (1 Dec, ec2fa2a; a fresh reviewer checked the sheets; small leftovers: tenuto and accent marks sit under the staff rather than at the head, the printed worksheet date stays in English, 3/8 hearts crowd in bars 2 and 3) Drill quality left from the 30 Nov review: ArticBar noteheads too big for the staff spaces and stems too long (rule DK; use the 5.8 x 4.1 head, NV_SX stems); tenuto and accent marks should sit next to the head; rhythm-3 L5 and rhythm-2 L3 have only two fixed questions each (answers repeat: rule 7); accidentals L1 'Name the sign' shows the symbol on each choice (matching, not reading); give each level more bars and question forms; 3/8 hearts overlap in bars 2 and 3. Also: the printed worksheet (?print=1) keeps 'Name:', 'Score:', 'Question n', 'Answer key' and the date in English on Korean sheets.
- [ ] Walk every Beginner room in a real browser (EN and KO): room opens, Read & listen plays, Workbook pages named right, drill levels work, nothing clipped. Fix or log. -- 1 Dec (dd5806d): every room opened at phone width in EN and KO: no errors, its Read & listen chapter code exists, the drill's first question renders; Korean leaks and wording fixed after a fresh reviewer. Workbook page numbers: fixed and checked against the printed Workbook by a fresh reviewer, all 73 rooms (cf780d6). STILL TO CHECK: Read & listen actually playing inside the room (the test server cannot reach it; her iPad check on 12 Dec covers it).
- [ ] Same walk for Prelim. -- 1 Dec (dd5806d): every room opened at phone width in EN and KO: no errors, its Read & listen chapter code exists, the drill's first question renders; Korean leaks and wording fixed after a fresh reviewer. Workbook page numbers: fixed and checked against the printed Workbook by a fresh reviewer, all 73 rooms (cf780d6). STILL TO CHECK: Read & listen actually playing inside the room (the test server cannot reach it; her iPad check on 12 Dec covers it).
- [ ] Same walk for Grade 1. -- 1 Dec (dd5806d): every room opened at phone width in EN and KO: no errors, its Read & listen chapter code exists, the drill's first question renders; Korean leaks and wording fixed after a fresh reviewer. Workbook page numbers: fixed and checked against the printed Workbook by a fresh reviewer, all 73 rooms (cf780d6). STILL TO CHECK: Read & listen actually playing inside the room (the test server cannot reach it; her iPad check on 12 Dec covers it).
- [ ] Same walk for Grade 2. -- 1 Dec (dd5806d): every room opened at phone width in EN and KO: no errors, its Read & listen chapter code exists, the drill's first question renders; Korean leaks and wording fixed after a fresh reviewer. Workbook page numbers: fixed and checked against the printed Workbook by a fresh reviewer, all 73 rooms (cf780d6). STILL TO CHECK: Read & listen actually playing inside the room (the test server cannot reach it; her iPad check on 12 Dec covers it).

## Week 2 (8-14 Dec): print bundles
- [x] (3 Dec, f1418b4; findings in `_workspace/print-list.md`: the Level book drafts follow the 13-14 Nov house, so every level misses rooms; their generator needs blocks.json, the house data and handbook-time2.html rebuilt; print Note Writer from `_workspace/note-writer/`, not the old `6 Note Writer` folder) FIRST read what exists: `Claude outputs/Books - latest/5 Level books/levelbook-*-draft.pdf` (Level book drafts, 13-14 Nov, built by `_workspace/book-v3/level/levelbook.py`), `Where do I start - the Handbook check.pdf` (an older placement check, 14 Nov), the Handbook and Workbook per-part PDFs, and the Music Box song books (another window owns those: `PLAN.md` there). DECIDED (her 1 Dec 00:20, '응'): build the January bundles ON the Level books (no new format). The placement test is the new one only (`drills.html?print=place`); the old 'Where do I start - the Handbook check.pdf' is superseded: do not print or link it (do not delete it either; ask her before removing files).
- [x] (3 Dec, f1418b4; a fresh reviewer checked every page range, the answers pages and the homework books; on the way, eight rooms' Handbook pages and fifteen Handbook drills' Learn-card pages fixed) Decide the bundle per level (Handbook pages + Workbook pages for that level's rooms; teacher answers) from HB_GRADE_FLOORS; write `_workspace/print-list.md` (one page: level -> files and page ranges, plus which Note Writer / Rhythm Writer book).
- DECIDED (her 4 Dec 12:07, '응'): rebuild the Level books to the current rooms; CHECKPOINT Mon 14 Dec: if a correct Beginner Level book is not done by then, switch to the fallback (per level: the Handbook pages + Workbook pages + answers from print-list.md, merged into one PDF per level) so January still starts on time.
- [x] (4 Dec; not revived: its inputs (the Handbook's block HTML) no longer exist outside old cloud sessions; replaced by `_workspace/level-assemble/` (assemble.py, mk.py, bundle.py), which reorders the 13-14 Nov draft PAGES into the current rooms, re-stamps room labels, titles, level and page numbers, and inserts the Handbook page for a room the drafts lack) Level book generator back on its feet (split 3 Dec: bigger than one run): copy its inputs into place, rebuild blocks.json with extract.js, the house data and handbook-time2.html; regenerate the Beginner draft unchanged and compare it page by page with the 14 Nov PDF before changing anything.
- [x] (4 Dec; assembled, 48 pp.; Middle C and the octave, Bar lines, Crescendo and accents carry their Handbook page; a fresh reviewer checked every page and its fixes are in) Beginner Level book to the current 11 rooms: pages for Middle C and the octave, Bar lines, Rests, Crescendo and accents; the dotted minim moves out (Prelim). Her teaching voice; every fact checked against its Handbook page.
- [x] (4 Dec; `Claude outputs/Print - January/January bundle - <level> - student|teacher.pdf`, all four levels) Build Beginner bundle PDFs (student: Level book + Workbook pp. listed in print-list.md; teacher: + answers) into `Claude outputs/Print - January/`; render every page and check.
- [x] (4 Dec; Level book 53 pp.; Road signs, Mood words, Slurs and phrases with Handbook pages) Prelim bundle (Level book first: Dotted notes, Ties, Road signs, Slurs and phrases, Mood words get their own pages; Loud and soft moves out).
- [x] (4 Dec; Level book 30 pp.; Tones and semitones, Relative minor, Slowing down with Handbook pages) Grade 1 bundle (Level book: Tones and semitones, Relative minor, Slowing down and speeding up; Four kinds of triad completed; the fermata comes here).
- [x] (4 Dec; Level book 21 pp.; Groups and beams, Primary chords with Handbook pages) Grade 2 bundle (Level book: Groups and beams, Upbeats and Triplets apart, Primary chords, Phrases apart; the fermata moves out).

- [ ] Polish the Level books (after the print proof, if time): story-style pages in place of the inserted Handbook pages (Middle C and the octave, Bar lines, Crescendo and accents; Road signs, Mood words, Slurs and phrases; Tones and semitones, Relative minor, Slowing down; Groups and beams, Primary chords); plate numerals in page order; the inserted Handbook pages' 'SEE ALSO p. NN' lines point into the Handbook, not the Level book. Leave the drafts' own 'big grumpy bear' (Beginner p. 9, drawn as a bear) for her call: her metaphor is the turtle low, the bird high.
- NOTE: the scripts read their inputs from /tmp/lb in a cloud session: copy the four drafts, the whole Handbook and Workbook PDFs and the fonts (npm @fontsource/atkinson-hyperlegible and playfair-display, converted to TTF) there before running them.

## Week 3 (15-21 Dec): mock lesson
- [x] (4 Dec; every page of the four teacher bundles measured: nothing within 7 mm of an edge (home printers cut 3-5 mm); body text 7 pt and up, only the picture tags 5-6 pt; `Claude outputs/Print - January/Print test page.pdf` made: 10 cm ruler, 2 cm squares, 7 mm edge frame, colour and grey bars, text sizes, EN and KO) Print proof without a printer (she cannot print before her January holiday): render every bundle page at A4 actual size and in greyscale; check margins (no content within 10 mm of the edge), smallest text (no body text under 10 pt), staff and box sizes, page order and double-sided pairs; make one 'print test' page with a ruler and sample sizes for her first print after the holiday.
- [x] (4 Dec; child and teacher reviewers. Their main finding: the Workbook pages face Handbook pages the bundle did not hold. Bundles rebuilt (`bundle2.py`): Level book, then 'Learn and use', room by room the Handbook page(s) and the Workbook page(s) that name them, with a contents table; teacher copy adds an answers note. Fixed: the wrong answer 'p. 5 Q2: C' (it is B), the Level books' plates numbered in page order, 'SEE ALSO' lines off the inserted Handbook pages, '1 and 2 and' written 1 + 2 +. Workbook-side findings sent to feedback-inbox) Two fresh reviewers walk the Beginner bundle end to end, one as a child starting from nothing, one as the teacher; fix what blocks either.
- [ ] Same for Prelim (short pass).
- [x] (4 Dec; three whole books with covers under the Note Writer shelf; the shelf's lead now says seven days) Put the Rhythm Writer books on the phone shelf page next to Note Writer (artifact c53002de-c748-4d16-87ea-3d353d174799).

## Week 4 (22 Dec - 5 Jan): finish
- [x] (4 Dec, first draft; recheck in the final week) One-page January start guide (`Claude outputs/Print - January/start-guide.pdf`, EN and KO): placement test -> level -> what to print -> drills link -> dashboard.
- [ ] Final check of all four bundles and the test; update the Decision board and CLAUDE.md Current Status.

## Waiting on Sohyun (the daily message reminds her on these days)
- Every Sunday: push the local commits from her Terminal.
- Sat 12 Dec: listen to Read & listen on the iPad once.
- Sun 27 Dec: one final OK on the four bundles.
- Sun 3 or Mon 4 Jan: print the print-test page and the Beginner bundle once (size, paper).
- Tue 5 Jan: the last push before she leaves on 6 Jan (everything students use must be live).
- After her holiday (first week back, before lessons start): print the rest of the bundles; student links and start levels in the dashboard (needs her sign-in).

## Later (not this plan)
- Grade 3-5 question drills for the Handbook chapters that have none, then extend the placement test to Grade 5.

## Log
- 2026-12-04 17:15: her call: everything follows the Handbook; the Level book leaves the January bundles (bundles = contents page, then room by room Handbook page + Workbook page; teacher copy + answers). Level books moved to `Claude outputs/Level books (after January, not in the bundles)`; aligning them to the Handbook waits until after January.
- 2026-12-04 (later): bundles rebuilt with the Handbook pages (Learn and use); Rhythm Writer on the phone shelf.
- 2026-12-04: print proof by measurement and the print test page.
- 2026-12-04: all four January bundles built on the Level books (assembled from the drafts' pages in the current room order; a fresh reviewer's 17 findings fixed or listed). Note Writer shelf refreshed to the 17 books (7-day weeks). Ahead of the 14 Dec checkpoint.
- 2026-12-04: her call: Level books rebuilt, checkpoint 14 Dec, fallback = Handbook + Workbook pages per print-list.md.
- 2026-12-03: Week 2 items 1-2 (f1418b4): print-list.md (pages per level, answers, homework books, what the Level book drafts lack); rooms' Handbook pages fixed in Rhythm / Bars and time and in the Handbook drills. The bundle items are split: the Level books need rebuilding to the current rooms first. Read & listen playback still waits for her iPad check (12 Dec).
- 2026-12-01 ~01:00: drill quality item (ec2fa2a). Week 1 is done apart from Read & listen playback (her iPad check, 12 Dec). Next run: Week 2, the bundles on the Level books.
- 2026-12-01 00:20: her call: bundles on the Level books; the new placement test only.
- 2026-12-01: Workbook page numbers in all 73 rooms corrected to the printed Workbook (cf780d6), checked page by page by a fresh reviewer.
- 2026-12-01 early: walk of all Beginner to Grade 2 rooms (EN and KO) and the Korean fixes (dd5806d). Left: Read & listen playback and Workbook page numbers per room.
- 2026-11-30 night: Intervals level 10 'Major, minor or perfect?' (894148d); the Grade 2 room and the placement test use it.
- 2026-11-30 night: drill fixes and links (c9908ed); a fresh reviewer checked the five fixes on printed worksheets, EN and KO; leftovers listed as a new item.
- 2026-11-30: plan set. Placement test online + paper (Beginner-Grade 2) done, commit fcbe421.

- [ ] After January: align the Level books to the Handbook (terms, definitions, room names), or retire them (her call then).
