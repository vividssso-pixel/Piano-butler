# Level books: one book per level, cut from the two whole books

Library window 2, 23-24 Dec 2026. Her words (23 Dec 20:57): "레벨 묶음으로 하려고했는데 막 또 뒤죽박죽이 됐다가 … 너가 책임지고 맡아서 다 잘
해준다면"; 23:11, to the five calls put to her with the Beginner sample: "내가 지금 검사를 못하니 일단 추천대로 다 일단 가줘".
Plan, state and her open calls: project doc `claude/plan-level-books-2026-12-23.md`.

## The rule
- **Two originals only**: `Claude outputs/Books - latest/1 Handbook/The Piano Butler Handbook (whole).pdf` and
  `…/2 Workbook/The Piano Butler Workbook (whole).pdf`. A fix is made there, nowhere else.
- **Which room is in which level** comes from the house: `house.json` = `HB_GRADE_FLOORS` + `HB_ROOMS` copied out of
  `drills.src.html` by `extract_house.py` (it only reads that file; drills is the Dollhouse's).
- **Every other form is cut from the two by a script**: the level books here; the shelf's part and chapter PDFs, the
  January bundles, `learn/print/*.pdf` and the Read & listen page pictures by `find_copies.py` + `swap_1223.py`,
  `learn-print-recut-1209.py` and `rl_1223.py`; the seven Workbook chapters the app opens for everyone
  (`Claude outputs/Workbook chapters/`, tracked and public) by `recut_free_chapters.py`. Nobody edits a copy.
- The PDFs are never committed (the repository is public): they live in `Claude outputs/` on the Mac.

## A level book
`python3 levelbook.py <handbook.pdf> <workbook.pdf> house.json <out dir> beginner` writes the student's and the teacher's copy.

| Page | What |
|---|---|
| 1 | cover (the Handbook's cover with the level's name and the house's sentence for that floor; the teacher's says TEACHER'S COPY · WITH ANSWERS) |
| 2 | "This book belongs to" (the Handbook's own block), "Meet the cast" (the Handbook's own cards, cut from its p. 11: the Butler, Clara, the Queen, the King, and whoever else speaks in this level: the Doorkeeper, the Guest, the Stationmaster), the imprint |
| 3 | How to use this book (its TRAP / Extra, "You will need" and Online lines are made from what this level's pages hold) |
| 4 | contents: room, READ pages, WRITE pages |
| 5 … | room by room: the Handbook page(s), then the Workbook page(s). Four pages in front, so that printed on both sides a one-page lesson faces its practice page |
| last | teacher's copy only: Answers |

Every body page is the whole book's page. Only these places are written again, in the books' own fonts (`pbtext.py`,
`fonts/`): the running head (`THE PIANO BUTLER · BEGINNER` and the area), the coral label at one size (`ROOM 3`; on a
page the room goes on to, which has no title, `ROOM 3 · SHARPS, FLATS AND NATURALS · CONTINUED`; on practice pages
`ROOM 3 · LEARN · READ P. 14 FIRST`, naming the room's whole lesson, with the room's name only where the page has no
such title), the page number, the words after SEE ALSO and PRACTISE IT, a `p. N` inside a sentence (a Handbook page),
a `page N` inside a sentence (a page of the SAME book: on a practice page the Workbook's own number), and "in this
chapter" → "in this room" on practice pages.
A page in another level is named by its level (`Ledger lines (Grade 1)`, the bracket kept with the word before it;
a room's own bracket is left out there: `Upbeats (Grade 2)`; inside a bracket `(Major scales, Prelim)`; a bare
`(p. 60)` after a description becomes `(see Beginner)`), the glossary by `(Handbook)`. Where the new words need a line
more than the foot gave them, the lines under them move down a line (the script stops if there is no room). The books
have no italic font: their slanted words are upright letters leaned over by a quarter, and a rewritten line leans
them the same (`leaning()` reads it from the page's drawing record). Where the printed line goes on after a rewritten
piece (a note sign, more words), the piece is spread over its old length, so nothing after it moves.

**Lines decided by hand: `byhand.json`** (read by the build AND by the checker). One entry per line where the rule's
result reads badly or the rule has no answer: the level, the book and page, the words to find, the words to put,
which Handbook page and room is meant and in which level (or which room must be the next one), and why. 24 Dec:
eight entries (Beginner 1, Prelim 1, Grade 1 3, Grade 2 3). `{p}` in an entry is this book's own page number, filled
in by the numbering.

The answers are cuts of the Workbook's answer rows (all its answer pages, also a part's second, untitled one)
at one type size, under this book's page numbers. What every change was: `<out dir>/edits-<level>-<who>.json`
(kept in `records/`). The script stops rather than guess: a sentence it cannot rewrite, words that run past the text
edge or into their neighbour, no room under the foot lines, a title that is not the room's name, a practice page
whose head names a page of another room. A Review room (a list of earlier rooms in the app) has no pages and is not
listed, as in the Handbook's own "The levels" pages; Ear training is listed as "online".

## The checks (all must pass before she sees a book)
1. `levelbook.py … --selftest`, then `cmp_masked.py <book> <edits json> <handbook> <workbook>`: every line is written
   again with its OWN old words; the result must be the whole book's page. Outside the written places: pixel for
   pixel. Inside them: the same letters in the same places (a place that differs strongly is drawn four times finer
   before it is judged, because a baseline on half a pixel may round either way). 24 Dec, four levels, 135 body
   pages: 0 pixels differ outside the written places; 0 written places fail to give back the original. (This test
   found the leaning word "Extra" written upright on Handbook p. 65.)
2. `check_levelbook.py <book.pdf> <handbook> <workbook> house.json <level> [student|teacher]`: independent of the
   build. Order and page count from the house; every body page pixel for pixel against the whole book outside the lines
   that may change; the foot number on page N is N; every page reference followed to its page (SEE ALSO to the room's
   title, PRACTISE IT to the room's practice pages, READ … FIRST to the room's lesson pages, the contents); a line
   that names a page inside a sentence must be the whole book's line changed by the rule, which the checker writes a
   second time for itself (`expect()`), or the line in `byhand.json`, whose facts it checks against the house;
   nothing of the old numbering left; a level in brackets is the house's level for that room; fonts inside the file;
   one page size; the teacher's cover says so; the answers word for word under the right page, none missing. It also
   reports where the Handbook's own "The levels" pages disagree with the house.
3. `mutate.py <student> <teacher> <handbook> <workbook> house.json <level> <scratch dir>`: does the checker say NO?
   Seventeen kinds of damage on a copy (two pages swapped, a page left out, a dot of ink, a word changed, a wrong foot
   number, SEE ALSO with a wrong number / a wrong level / its second line gone, PRACTISE IT wrong, a sentence naming
   the wrong page / the wrong page of its own book / the wrong level, a wrong READ range, an answer under the wrong
   page, an answer changed, the last answers page gone, the student's copy handed in as the teacher's). 24 Dec:
   Prelim 16 of 16 caught, Grade 1 16 of 16 (one kind has nothing to damage in each book; every kind was caught in
   one of the two). Run it after any change to the checker.
4. A fresh reviewer (an agent that did not make the book) reads every page picture, follows the references and works
   the answers. Beginner: two reviews on 23 Dec (`records/review-1-findings.md`, `review-2-findings.md`). Prelim,
   Grade 1, Grade 2: one reviewer each on 24 Dec (`records/review-3-<level>-findings.md`): 4 blockers in all, each a
   reference the script then did not know ("page 19", the Workbook's own page number: Prelim 2, Grade 1 1) or the
   house's order (Prelim's scales before sharps and flats: hers to decide); no wrong answer in 53 answer rows.
   Their points about the level books were then fixed (the "page N" rule, the front pages, the label of a page a
   room goes on to, the new lines decided by hand). **Those changed parts have NOT had a fresh reader yet**: the builder
   looked at them on pictures, and they pass the checker, the self-test and `mutate.py`, but the second reviewer
   started for them was cut off by the session's usage limit before it reported. Start one before anything is
   printed or sold (pages 2-4 of each book, every `· CONTINUED` label, the lines in `byhand.json`, the lines with
   "page N", the answers pages' note). What the reviewers found in the whole books' own pages
   is in `_workspace/feedback-inbox.md` (top of Open). **What the checker cannot see, only a reader can**: a
   reference in words the rule does not know, a sentence that is true in the Handbook's order and not in the level's
   ("Warm-up for Relative minor", "the next chapter"). So: no level book goes out without a reader.

## 23-24 Dec 2026: what was done
- **Four level books** in `Claude outputs/Books - latest/5 Level books/<Level> (new, <date>)/`, student and teacher:
  Beginner 37 / 38 pp., Prelim 46 / 48, Grade 1 39 / 40, Grade 2 29 / 30. `checks.txt` beside each. Built with her
  23:11 "추천대로 다 일단 가줘": she has not looked at any of them yet.
- **Whole-book fixes** (`fix_1223.py`, record `records/fix-1223.json`; `check_fix.py`: only the noted places differ, the
  other 279 pages identical):
  - counting is written with + (her rule): Handbook pp. 44, 45, 52, 54, 136; Workbook pp. 35, 36, 37, 38, 42;
  - the Handbook's "The levels" pages follow the house (her 4 Dec room order): p. 9 Beginner (Pulse and tempo, Notes,
    Rests, Bar lines; its sentence), p. 9 Prelim (Road signs before Repeats), p. 10 Grade 2 (Triplets before Upbeats;
    its sentence).
- **Into every live copy** (`find_copies.py` on the Mac found them by their words; `swap_1223.py` swapped a page only
  where its picture was the old page's too; record `records/swap-1223-report.json`): the 2 whole books, 16 part and
  chapter PDFs on the shelf, 7 January bundles; `learn/print` 9 files re-cut (second dry run: 0); Read & listen pictures
  p044, p045, p052, p054, p136 patched in place, p009 and p010 drawn again whole (they showed an older page with
  other page numbers; no chapter shows them); `check_read.py`: no problems. The files as they were:
  `Claude outputs/_books-1223/before/`. After it no live file holds an old page (64 backups and archives and 5 Sale
  files do; those are not kept up).
- **The seven free Workbook chapters the app opens** (public): they were the 17 Nov cut (Major scales still said
  page 71; no royal lines). Cut again from the whole Workbook, `recut_free_chapters.py --go` on the Mac, 24 Dec: 11
  pages, each the Workbook's page in picture and words; a second dry run finds 0; titles kept.

## When the house's room order changes (asked of the Dollhouse 24 Dec: Beginner, fingering to the end of the floor)
1. Mac: `python3 _workspace/level-books/extract_house.py` (it says what differs from the house.json that was here).
2. Cloud: the Handbook's "The levels" list for that floor (pp. 9-10) in the new order, as `fix_1223.py` did it; then
   every copy of that page (the steps under "To build again").
3. Cloud: `levelbook.py` for that level (the rooms renumber by themselves), the selftest, the checker, `mutate.py` if
   the checker changed; a fresh reviewer for the pages whose references changed.

## To build again (a cloud session: PyMuPDF is not in the Mac's shell)
Stage the two whole books and this folder; `pip install pymupdf uharfbuzz fonttools brotli numpy pillow`; `python3
extract_house.py` on the Mac first if the house may have changed; run `levelbook.py <hb> <wb> house.json <out>
beginner prelim grade1 grade2`, the selftest, `check_levelbook.py`; send the PDFs back to `5 Level books/`. After ANY
fix to a whole book: `find_copies.py` (Mac) → swap (cloud) → `learn-print-recut-1209.py --go` (Mac; a second dry run
must find 0) → `recut_free_chapters.py --go` (Mac) → Read & listen pictures → `check_read.py` → the level books again.
Grades 3 to 8: the same script; it stops at each line the rule cannot write, and that line goes into `byhand.json`.

## Known, left as it is
- Printed on both sides, about half the rooms have their last lesson page facing their first practice page; the
  others need a page turn (two lesson pages, then two practice pages, read as two spreads). A blank "notes" page
  where a room ends on a left-hand page would make every room open on a spread: her call, it adds pages.
- The book for sale (one copy with the answers at the back, her 23:11 "추천대로") is the teacher's copy with another
  cover line and an "Online" line that gives the address: built when she has decided where a buyer listens.

## Not kept up (older forms: do not use, do not patch)
`Claude outputs/Sale files/` (November), `Claude outputs/Books - latest/5 Level books/levelbook-*-draft.pdf` and
`Claude outputs/Level books (after January, not in the bundles)/` (the storybook drafts of 13-14 Nov),
`_workspace/level-assemble/` and `Claude outputs/Print - January/January bundle - *.pdf` (the January bundles:
superseded by the level books; moving them to an "Older versions" folder is hers to say).
