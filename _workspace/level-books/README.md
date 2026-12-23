# Level books: one book per level, cut from the two whole books

Library window 2, 23 Dec 2026. Her words (20:57): "레벨 묶음으로 하려고했는데 막 또 뒤죽박죽이 됐다가 … 너가 책임지고 맡아서 다 잘
해준다면". Plan, state and her open calls: project doc `claude/plan-level-books-2026-12-23.md`.

## The rule
- **Two originals only**: `Claude outputs/Books - latest/1 Handbook/The Piano Butler Handbook (whole).pdf` and
  `…/2 Workbook/The Piano Butler Workbook (whole).pdf`. A fix is made there, nowhere else.
- **Which room is in which level** comes from the house: `house.json` = `HB_GRADE_FLOORS` + `HB_ROOMS` copied out of
  `drills.src.html` by `extract_house.py` (it only reads that file; drills is the Dollhouse's).
- **Every other form is cut from the two by a script**: the level books here; the shelf's part and chapter PDFs, the
  January bundles, `learn/print/*.pdf` and the Read & listen page pictures by `find_copies.py` + `swap_1223.py`,
  `learn-print-recut-1209.py` and `rl_1223.py`. Nobody edits a copy.
- The PDFs are never committed (the repository is public): they live in `Claude outputs/` on the Mac.

## A level book
`python3 levelbook.py <handbook.pdf> <workbook.pdf> house.json <out dir> beginner` writes the student's and the teacher's copy.

| Page | What |
|---|---|
| 1 | cover (the Handbook's cover with the level's name and the house's sentence for that floor; the teacher's says TEACHER'S COPY · WITH ANSWERS) |
| 2 | "This book belongs to" (the Handbook's own block), "Meet the cast" (the Butler, Clara, the Queen, the King: cut from Handbook p. 11), the imprint |
| 3 | How to use this book |
| 4 | contents: room, READ pages, WRITE pages |
| 5 … | room by room: the Handbook page(s), then the Workbook page(s). Four pages in front, so that printed on both sides a one-page lesson faces its practice page |
| last | teacher's copy only: Answers |

Every body page is the whole book's page. Only these places are written again, in the books' own fonts (`pbtext.py`,
`fonts/`): the running head (`THE PIANO BUTLER · BEGINNER` and the area), the coral label at one size (`ROOM 3`; on
practice pages `ROOM 3 · LEARN · READ P. 14 FIRST`, naming the room's whole lesson, with the room's name only where
the page has no such title: `ROOM 1 · POSTURE AND HAND SHAPE · USE · READ PP. 5–7 FIRST`), the page number, the words
after SEE ALSO and PRACTISE IT, a `p. N` inside a sentence, and "in this chapter" → "in this room" on practice pages.
A page in another level is named by its level (`Ledger lines (Grade 1)`), the glossary by `(Handbook)`. A line whose
rule-made result reads badly is decided by hand in `OVERRIDES` (Beginner: one). Where the printed line goes on after
a rewritten piece (a note sign, more words), the piece is spread over its old length, so nothing after it moves.
The answers are cuts of the Workbook's answer rows
at one type size, under this book's page numbers. What every change was: `<out dir>/edits-<level>-<who>.json`
(23 Dec's: `records/`). The script stops rather than guess: a sentence it cannot rewrite, words that need more lines
than the page has, a title that is not the room's name, a practice page whose head names a page of another room.

## The checks (all must pass before she sees a book)
1. `levelbook.py … --selftest`, then `cmp_masked.py <book> <edits json> <handbook> <workbook>`: every line is written
   again with its OWN old words; the result must be the whole book's page. 23 Dec: 0 pixels differ outside the written
   places on all 33 body pages, both copies.
2. `check_levelbook.py <book.pdf> <handbook> <workbook> house.json beginner [student|teacher]`: independent of the
   build. Order and page count from the house; every body page pixel for pixel against the whole book outside the lines
   that may change; the foot number on page N is N; every page reference followed to its page (SEE ALSO to the room's
   title, PRACTISE IT to the room's practice pages, READ … FIRST to the room's lesson pages, the contents, sentences);
   nothing of the old numbering left; a level in brackets is the house's level for that room; fonts inside the file; one
   page size; the teacher's cover says so; the answers word for word under the right page. It also reports where the
   Handbook's own "The levels" pages disagree with the house. Nine kinds of damage were tried on it (two pages
   swapped, a page left out, a wrong number in SEE ALSO, a 1 pt dot, one body word, an answer label, a foot number,
   a wrong READ range, the student's file passed as the teacher's): it caught all nine.
3. A fresh reviewer (an agent that did not make the book) reads every page picture. 23 Dec: two reviewers, one on the
   whole book and one on what changed after it; 0 blockers both times. Their points about the book are in; their
   points about the whole books' own pages are in `_workspace/feedback-inbox.md` (top of Open). Their reports:
   `records/review-1-findings.md`, `records/review-2-findings.md` (page numbers there are of the builds they read:
   36 and 37 pages).

## 23 Dec 2026: what was done
- **Beginner**, student 37 pp. and teacher 38 pp.: `Claude outputs/Books - latest/5 Level books/Beginner (new, 23 Dec)/`.
  A sample for her look. Prelim, Grade 1 and Grade 2 stop at their first line that points outside the level (by
  design): each needs a few lines decided by hand and its own review, after her look.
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

## To build again (a cloud session: PyMuPDF is not in the Mac's shell)
Stage the two whole books and this folder; `pip install pymupdf uharfbuzz fonttools`; `python3 extract_house.py` on
the Mac first if the house may have changed; run `levelbook.py`, the selftest, `check_levelbook.py`; send the PDFs back
to `5 Level books/`. After ANY fix to a whole book: `find_copies.py` (Mac) → swap (cloud) → `learn-print-recut-1209.py
--go` (Mac; a second dry run must find 0) → Read & listen pictures → `check_read.py` → the level books again.

## Not kept up (older forms: do not use, do not patch)
`Claude outputs/Sale files/` (November), `Claude outputs/Books - latest/5 Level books/levelbook-*-draft.pdf` and
`Claude outputs/Level books (after January, not in the bundles)/` (the storybook drafts of 13-14 Nov),
`_workspace/level-assemble/` (the January bundles' script: superseded by `levelbook.py` once she OKs the sample).
`Claude outputs/Workbook chapters/` (7 free chapters the app opens; public): cut on 17 Nov, 9 of their 11 pages are not
the Workbook's pages now. Re-cutting them changes public files: her yes first.
