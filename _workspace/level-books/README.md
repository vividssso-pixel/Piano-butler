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
  `learn-print-recut-1209.py` and `rl_1223.py` / `rl_box.py` / `rl_whole.py`; the seven Workbook chapters the app opens for everyone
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
which Handbook page and room is meant and in which level (or which room must be the next one), and why. `{p}` in an
entry is this book's own page number, filled in by the numbering. An entry counts only while its page stands in its
level: `"level"` may be a list (a page that is in Grade 1 today and in Prelim after a change of the house's order), and
`"else": "rule"` lets an entry sleep until the page it names stands in the level it names (till then the rule writes
the line). So one file serves the house's order of today and the order asked for on 24 Dec; the checker prints which
entries are asleep. 24 Dec evening: twelve entries (Beginner 1, Prelim 1, Grade 1 or Prelim 2, Grade 1 1, Grade 2 3 for
today's order, Grade 1 4 for the new one).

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
   room goes on to, the new lines decided by hand). Those changed parts were read on 24 Dec evening by two more fresh
   readers (review 5: all four shelf books, and the same books in the order asked of the Dollhouse) and by a third
   for what was fixed after them (review 6): 0 blockers in all three (`records/review-5-shelf-findings.md`,
   `review-5-new-order-findings.md`, `review-6-findings.md`; the evening section below says what was done with their
   points). Read by the builder only, after review 6: page 3's "Online" sentence in its new words, Grade 2's cover
   (line breaks) and the three captions on Handbook p. 44. What the reviewers found in the whole books' own pages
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

## 24 Dec 2026, evening: what was done (her 18:31 "응" to the four order calls put to her that day)
Before any room was asked to move, each move was read on the pages (what the moved room needs before it, and which
rooms need it). One recommendation was wrong as it stood: Time signatures cannot simply go before Dotted notes,
because its own practice page used two dotted notes. One was refined after a fresh reader: fingering goes just after
Bar lines, not to the end of the Beginner floor (see the next section). So:
- **Whole-book fixes** (`fix_1224.py`, record `records/fix-1224.json`, 10 changes on 5 pages; `check_fix.py …
  fix-1224.json`: only the noted places differ, the other 286 pages identical):
  - Handbook p. 44 (Triplets): "Count 1 +", "Count 1 + a", "Count 1 e + a" under the three pizzas; the box one line
    taller (its path is edited in the page's embedded drawing, 16 of its units = 15.6 pt); the three captions set
    alike, each broken after its colon ("Two quavers:" / "one beat cut in 2" / "Count 1 +"), so the three counts
    stand on one line. Four semiquavers counted
    aloud is asked on Workbook p. 50 and was printed nowhere. The Workbook's own bar on p. 50 is left as it is.
  - Handbook p. 50: a sliver of a notehead outside the edge of the picture "Changing time signature" taken out.
  - Handbook p. 80 (Relative minor, first page): the room's three foot lines taken off; they stand on the room's last
    page (p. 81), as in the other 17 rooms that run over more than one page. They sat inside the TRAP block, whose
    closing rule came under them: the rule is drawn again under the TRAP line, as far under it as on p. 81 in this
    page's scale (the page is set at 0.795 of p. 81's size; measured by the script, not typed).
  - Workbook p. 45 ex. 1 "Add the bar lines": no dotted notes (3/4 bar 3 a crotchet and a minim; 4/4 bar 2 crotchet,
    crotchet, minim), each new sign an exact copy of a sign on the same line, on the line's own beat grid; the answers
    row on p. 56 follows ("after notes 3, 5 and 7, final bar line after note 10; 4/4 after notes 3 and 6, final bar line
    after note 7").
  How a drawing is taken out of a page: a redaction box with `PDF_REDACT_LINE_ART_REMOVE_IF_COVERED` takes out only
  what lies wholly inside it. `…_IF_TOUCHED` goes by bounding boxes and took out the page's clips and panels with a dot.
  (PyMuPDF's `Rect |=` skips a rect of no width, such as a stem: add the corners by hand.)
- **Into every live copy**, in two rounds and a third for p. 44's captions (`find_copies.py hb:44 wb:45,56`, then `hb:44,50,80`; `swap_1223.py`, records
  `records/swap-1224-report.json`, `swap-1224b-report.json`, `swap-1224c-report.json`: ALL OK): 18 files in all: the 2 whole books, 9 part and
  chapter PDFs, 7 January bundles; `learn/print/hb-t11.pdf`, `hb-t6.pdf`, `hb-s4.pdf`, `wb-t6.pdf` re-cut (second dry
  run 0); the free chapters: 0 behind. The files as they were that morning: `Claude outputs/_books-1224/before/`.
- **Read & listen** (held page): `pages/p044.webp`, `p050.webp`, `p080.webp` drawn again whole from the fixed pages by
  `rl_whole.py` (it first draws the OLD page the same way and refuses unless the picture that is there is that page);
  the reader's own measures by `rl_marks_1224.py` (p. 44: the veil "more" and the three yellow frames reach down to
  the counts; `rl_marks_1224c.py` the same for the three marks that light all three pizzas at once, missed at
  first and found by listing every mark on the page) and `rl_marks_1224b.py` (p. 80: the TRAP block and the body
  end at the new rule), both copies;
  `check_read.py`: no problems. `rl_box.py` (a whole box pasted into the picture, lined up by its own ink) was used
  for the first round and is kept for a page that must not be redrawn whole. **A picture must reach the Mac inside a
  .tgz**: a picture put into the session's outputs folder gets a 5.8 KB C2PA chunk written into it (the six pictures
  of 23 Dec, p009, p010, p045, p052, p054, p136, carry one; they show as they should).
- **The four level books** rebuilt from the fixed whole books and put on the shelf with `checks.txt` beside each:
  Beginner 37 / 38 pp., Prelim 46 / 48, Grade 1 39 / 40, Grade 2 29 / 30 (today's order of the house). Against the
  noon build these pages differ: page 3 of every copy; the last answers page of each teacher's copy; Prelim pp. 22
  and 24, the Prelim teacher's p. 47; Grade 1 p. 21; Grade 2's cover and p. 10. Self-test (135 body
  pages, 0 pixels outside the written places, 0 failing places), checker (8 x ALL OK) and `mutate.py` (the checker
  changed that day: Prelim 16 of 16, Grade 1 16 of 16) as before.
- **Two fresh readers (review 5)** read the shelf books (63 pictures) and the same books in the new order (50
  pictures, all four texts): **0 blockers in either**; records `records/review-5-shelf-findings.md` and
  `review-5-new-order-findings.md`. What they found in the level books was then fixed in the kit: Prelim's page 3
  lacked the "Extra" sentence (the box's head is spaced capitals); page 3 of Prelim, Grade 1 and Grade 2 now says how
  a count is said ("Counting. In a count, + is said “and”": only in a level whose pages print a + count); the
  teacher's note under the answers also names tasks "to explain in the child's own words"; "Ask your teacher for
  the link." no longer leaves one word on a line; in the new order a Guest named without "the" still gets her card
  (`met()`), and Prelim's sentence says "road signs and repeats", the order of its rooms.
- **A third fresh reader (review 6)** read what was changed after review 5 (59 pictures: page 3 and the contents
  page of each book, the teacher's note, Handbook pp. 44, 50 and 80 before and after, the level-book pages that
  hold them, the new order with fingering after Bar lines, the three reader pictures): **0 blockers**; the three
  pages are as described and nothing else on them changed; in the new order nothing before the fingering room needs
  it and the two rooms after it ask only for what is taught by then. Done with its points: page 3's "Online"
  sentence in plain words ("A LISTEN line tells you where to hear the page explained online: first the name of the
  part, then the number of the chapter in that part."), "Ask your teacher for the link." kept whole on a line, a
  cover sentence whose last line would be a word alone set in lines of even length (Grade 2 today; Grade 1 in the
  new order), p. 44's captions set alike. Left, and why: the Beginner book's sentence names fingering last while its
  list has it as Room 4, and Prelim's says "repeats and road signs": both are the house's own of today, the book
  says what the house says, and the order asked of the Dollhouse cures both. Its points on the whole books' own
  pages (the ff bar cut off on Handbook p. 59; the double bar line "or a change of time signature" on p. 48 against
  p. 50) and its calls for her are in the feedback inbox.
- **The request to the Dollhouse and the books in the new order, tried**: see the next section.

## 25 Dec 2026: the posture and finger-number pictures drawn again (her 24 Dec 23:05)
Her words after her first look at a level book: "봤어 근데 자세랑 손가락 번호 너무 어색한데 너가 다시 손봐줘". Read as the
pictures (said to her with a first draft; she had not answered when this was written): the player was a jointed
mannequin at a blank box, the two hands were mittens, and the hands seen from the side were jointed rods. Those drawings
were only on Handbook pp. 18, 19, 20 and 127 and Workbook p. 5 (both books searched for the old drawings' own marks).
- **`pbfig.py`**: the drawings, computed (shapely 2.x in the cloud: `pip install --break-system-packages shapely`): a
  skeleton of points, each limb a shape round two joints, the shapes joined and smoothed, drawn as vector paths with a
  45 degree hatch for cloth. One person everywhere (straight back leaning a little from the hips, long sleeves hatched
  the other way so an arm shows in front of its shirt), an upright piano in profile, hands seen from above as a child
  traces a hand, the playing hand from the thumb side (`POSES`: round, flat, caved, above). Lengths are in cm; a
  `Canvas` places a drawing on a page at a scale. `LOW, RIGHT, HIGH` in `fix_1225.py` are the stool's three heights
  (41, 54, 64 cm against keys at 73.5): the forearm comes out uphill, level and downhill by itself.
- **`fix_1225.py <handbook> <workbook> <out dir>`** (record `records/fix-1225.json`, 15 changes on 5 pages): takes the
  old drawings out (a path goes only if it lies wholly inside its measured box; MuPDF wants the box wider than the
  path by half its line width times the miter limit, so the cut is widened and refused if the wider box would take
  anything else), takes out the drawings' own small labels and writes them again, draws the new pictures in the same
  places and the same order. No sentence, heading, table or answer changed: Handbook Example 1 is still A flat, B the
  knuckle caved in, C round; Example 2 A too low, B right, C too high; Workbook p. 5 ex. 2 A flat, B round, C caved in
  (answer B, p. 27). Labels: "key level" 10.4 pt (p. 18) and 8 pt (p. 20, was 6); "elbow leads" and "sitting back:
  room for the arm to travel" 8 pt (were 4); "left hand" / "right hand" 12.5 and 13 pt (were 7 and 10).
  `check_fix.py … fix-1225.json`: only the noted places differ, the other 286 pages identical. `ERASE_ONLY=1` makes
  the script take the old drawings out and draw nothing: the noted places were then empty but for the page's own two
  floor lines on p. 19 and a box's border (nothing of an old drawing is left; one old sleeve was a pattern fill, which
  the list of a page's drawings does not show: seen in the page's picture, its box is widened by hand).
- **Two fresh readers** (reviews 7 and 8, `records/review-7-findings.md`, `review-8-findings.md`): 0 blockers both
  times. Review 7's six SHOULD FIX and eleven MINOR were all worked in (the caved-in hand on the same level arm with a
  clear sag; the thumb in front of the ball; a straight back; no label under 8 pt; elbows clearly out with curved
  arrows; the high stool's feet clear of floor and piano; the key-level line unbroken across the player; one kind of
  sleeve; shelf and line under the Handbook's quiz hands; a whole line for the real ball). Review 8 found 13 of its 17
  checks cured and 4 partly, and six new SHOULD FIX: all six worked in after it (the arm glide's arm now lies over the
  shoulders so its elbow is seen; the left little hand mirrored; the line's white margin only over cloth, so no limb's
  outline is cut; shoes clear of the piano's foot; the rag doll's knees give and its shake marks are larger; the two
  names larger). **What was changed after review 8 was looked at by the builder only.**
- **Into every copy** (`find_copies.py hb:18,19,20,127 wb:5`; the ten live files as they were:
  `Claude outputs/_books-1225/before/`): the two whole books, six part and chapter PDFs, the Beginner January bundle
  (student and teacher): `records/swap-1225-report.json`, RESULT ALL OK; `learn/print/hb-l1.pdf` re-cut; the Read &
  listen pictures p018, p019, p020, p127 drawn again whole (`rl_whole.py`); the reader's own measures of the moved
  labels (`rl_marks_1225.py`: the "l" lists of pp. 18, 19, 20, both copies); `check_read.py` afterwards.
- **Not changed, and why it matters:** the moving drawings of Read & listen (`books/read/pen.js`, `warm.js`: "the
  app's warm-up drawings", her 11 Nov) and the app's own posture room still show the old jointed figure beside the
  new page pictures. They are the Dollhouse's drawings; whether they follow is her call (feedback inbox). Older forms
  that still hold the old pictures and are not kept up: `Claude outputs/Sale files/`, `books/handbook-draft*.pdf`,
  `books/workbook-draft*.pdf` (not tracked), `Claude outputs/Piano Butler - teacher pack (draft).pdf` (17 Nov).
- **Two pop-up pictures of Read & listen, the same commit** (asked on the board by the Library room window; her yes
  24 Dec 23:57 "1,2,3 추천대로"): `books/read/pops/P1-3.webp` and `P1-3-q.webp`, Example 2 "Walk down from E", step 1
  now reads "Start on E, just right of the two black keys." (was "between the two black keys": D is between them).
  Only that step's two lines were set again in the pictures (Atkinson Hyperlegible at 23.2 px, fitted to the old
  words first: the old sentence drawn this way lies on the old one); the rest of each picture is the old picture
  saved again (largest difference 25 of 255). The old two are in `Claude outputs/_books-1225/before/read-pops/`.
  **The printed Handbook does not carry this example** (both whole books searched for "Start on E", "Walk down from
  E", "between the two black keys": no page): nothing to change on paper.
- **The level books, the same night, in the house's new room order** (the Dollhouse's f148d06, 25 Dec 00:35; see the
  next section): Beginner 37 / 38 pp., Prelim 52 / 54, Grade 1 35 / 36, Grade 2 27 / 28. Self-test 135 body pages, 0
  pixels outside the written places, 0 places that fail; checker 8 x ALL OK (78, 122, 76 and 61 page references; 16,
  25, 15 and 13 answer rows). `mutate.py` was not run again: builder and checker are as on 24 Dec evening.

### 25 Dec 2026, the same day: her answer to the new pictures (10:20)
Her words, with a screenshot of the morning's hands, Example 2 and the round hands: "1,2,3,4 추천대로 그리고 새끼손가락 팔이랑
파인거 없이 잘 이어지도록 고쳐줘". The four calls as they were put to her at 10:05, each with its recommendation:
(1) the app's and Read & listen's moving drawings follow the new look (the Dollhouse's job: asked on the board the
same hour, with her yes); (2) warm-ups 1 and 2 seated on the stool; (3) in Example 2 the feet stay on the floor in all
three pictures and only the forearm differs; (4) the list's numbers 1 to 5 on the p. 18 player.
- **The hand from above** (`hand_top`, Handbook pp. 19 and 127). The palm was a hull with a narrower wrist set under
  it: that step above the cuff, on both sides, was the dent she saw. The outline is now two smooth lines (`spline`):
  the little-finger side runs down the finger's own edge, round the knuckle, along a slight swell and into the wrist
  and the arm; the thumb side comes up the arm and round the ball of the thumb. The skin between thumb and finger 2
  is one round hollow, the thumb a little longer and slimmer, and the hatched cuff sits just under the wrist.
  `two_hands` fits the pair to its box and can set the discs and digits in points: on p. 19 the digits are 8 pt (were
  6.9), on p. 127 9 pt.
- **Warm-ups 1 and 2** (`ragdoll_seated`, `wings_seated`; the standing `person_ragdoll` and `person_front` stay in
  the file, unused): both on the player's stool, at one scale (0.48 pt to the cm), on the page's own floor lines.
  Rag doll: from the side, the back one arc over the thighs, the head hanging, the feet a little back, the two arms
  hanging a little apart; each hand ends in white (about 1 mm from the shin and from the other hand, 2.5 mm above
  the shoes and the floor); the shake marks are two short curved ticks (`shake_ticks`), no longer a zigzag. Elbow
  wings: from the front, the stool wider than the player so the seat shows on both sides, the knees towards the
  reader, the elbows out, **each hand resting on its knee** (the fourth try: hanging hands ended at the stool's
  corners and read as holding it; lifting the elbows to clear them made the movement too big; hands at the top of
  the thighs read as arms akimbo: reviews 9, 10 and 11). Where the hands are is not in the page's words: said to her
  in the report.
- **Example 2** (`posture_scene(feet='floor')`): the feet are flat on the floor in A, B and C. The high stool stands
  about 2 mm further back on the page, so that the thigh rests on its front corner and does not pass through the seat
  (`posture_scene` moves a stool back only when the thigh drops more than 12 cm from hip to knee; A, B and the p. 18
  player are as they were). Left as it is: C's player therefore sits nearer the stool's front than A's and B's
  (review 10, minor: true to life on a high stool; her call if all three should sit alike).
- **p. 18** (`posture_scene(badges=…)`): coral discs with white 8 pt digits: 1 above the forearm, 2 on the elbow,
  3 under the seat's front half, 4 above the toes, 5 behind the back. In Read & listen the cues of that part have
  named these labels since the chapter was made (`lab: ["1"]` …) and found none; `rl_marks_1225b.py` (run after
  `rl_marks_1225.py`) adds them to the part's label list, so the reader rings the number on the picture while its
  line is read. It also moves the ten numbers and two names of p. 19's hands.
- **Three fresh readers** (`records/review-9-findings.md`, `review-10-findings.md`, `review-11-findings.md`).
  Review 9 (the first draft of these changes): all four requests met, 0 blockers, 4 SHOULD FIX, all worked in (the
  hands of Elbow wings ended at the stool's corners; the rag doll's hand was drawn into the shoe; picture C's thigh
  passed through the seat; the digits on p. 19 were 6.9 pt). Review 10 (those fixes): 0 blockers, 1 SHOULD FIX,
  worked in (the rag doll's hands still touched the shin and each other: posed again, the clearances measured). Its
  smaller points: Elbow wings' lifted elbows (the hands went to the thighs), C's stool (left, see above), the
  hands long for their width (the cuff moved up). Review 11 (what changed after review 10): 0 blockers; the rag
  doll's five faults cured; the hands' "no dent" request met on all four hands (one soft bend where the little finger
  meets the palm, then to the cuff with no step, notch or hollow); 1 SHOULD FIX, worked in (Elbow wings read as arms
  akimbo: the hands are on the knees now) and two of its three minor points (the rag doll's stool 1 mm clear of the
  heel; the thumb-side line of the hands is one round turn from the arm onto the thumb's own edge, no nick where two
  lines met). Not changed: the digits on p. 19, measured by that reader at 7.3 pt on the picture, are set at 8.0 pt.
  **What changed after review 11 was looked at by the builder only.**
- **Into every copy.** Only Handbook pp. 18, 19, 20 and 127 changed; the Workbook is the file of adf8027 (0da47a48…),
  not touched. The seven Handbook files of that morning's `scan/live.json`: the whole Handbook (now 108188ed…), four
  part and chapter PDFs, the Beginner January bundle (student and teacher), in two goes the same afternoon
  (`records/swap-1225b-report.json`, then `swap-1225c-report.json` after review 11: pp. 19 and 127 once more), each
  RESULT ALL OK. `check_fix.py` on the final build: only the noted boxes differ from the books of 24 Dec. `learn/print/hb-l1.pdf`
  cut again; the reader's pictures p018, p019, p020, p127 drawn again whole (`rl_whole.py`: each picture that was
  there agreed with the morning's page, mean difference 0.6 to 0.8 of 255); `check_read.py`: no problems. The Beginner
  level book rebuilt (its pp. 5, 6, 7 and 30; self-test 33 body pages, 0 pixels outside the written places; checker
  ALL OK, 78 references, 16 answer rows). Prelim, Grade 1 and Grade 2 hold none of these pages: built again in the
  cloud to be sure, no page differs from the shelf's, so the shelf's files stay. The morning's PDFs were not kept:
  they can be built again from adf8027's kit.
- Run it: `python3 fix_1225.py <the books of 24 Dec> <out dir>` as before (the script now draws these pictures).

### 25 Dec 2026, evening: warm-up 1 sits tall (her 16:36 and 16:37)
Her words on the seated rag doll: "이거 그냥 앉아있는 상태에서 허리랑 고개 숙이지 않고 ㅎㅎ 팔의 회전축만 느끼도록"; then, to a draft
with new words, "1앞뒤로 맞아 한바퀴 돌리기까지 안해도 돼 2응 그대로" (2 = the name "Rag doll" stays).
- Handbook p. 19 only. `armswing_seated` (pbfig.py): the player sits tall, back and head upright, the arm hanging
  straight; a coral dot on the shoulder is the axis, two dashed arms and an arrow the swing forward and back.
  `ragdoll_seated` stays in the file, unused. **Its three lines of words are new, the only sentence fix_1225.py
  changes:** "Sit tall, arms hanging heavy. Swing them from the shoulders. Float the hands up onto the keys."
- One fresh reader (`records/review-12-findings.md`); what changed after it was looked at by the builder only.
- Into the whole Handbook (dd359e4b...), two part and chapter PDFs, the Beginner January bundle, the Beginner level book
  (self-test, checker ALL OK), the reader's picture p019 (`records/swap-1225d-report.json`).
- Read & listen (`ragdoll_1225.py`): the sentence voiced again and set into `audio/BP/04-finger-numbers.mp3` in the old
  one's slot (the old sentence rendered the same way matches the old recording, correlation 0.998; outside the slot the
  decoded sound is identical). Until the Dollhouse redraws `warm-ragdoll`, the two rag doll lines show the page, not
  the old flopping figure. Not heard by a person.

### 25 Dec 2026, 17:01: no shoulder pads, no hatching on the body; "The levels" set again
Her words: "근육이 있어보여 어깨에 ㅎㅎ 어깨뽕좀 빼줘 그리고 빗금으로 몸 안해도 돼 / 다음거".
- **The people** (Handbook pp. 18, 19 warm-ups 1 to 3, 20 Example 2): sloping shoulders, slimmer arms, a plain white
  body; the arm grows out of the shirt (`join_arm`: near the shoulder only the outline of both together is drawn) and
  the sleeve ends in one line (`cuff`). The stool and the piano keep their hatching, and so do the cuffs of the close-up
  hands (pp. 18, 19, 20, 127; Workbook p. 5): she spoke of the body.
- **pp. 9-10 "The levels" in the house's order** (`levels_1225.py`, run AFTER `fix_1225.py` on its hb.pdf): p. 9 and
  p. 10's left column taken out and set again from `house.json`; proved first on the old lists; the page read back says
  exactly the list. p. 10's right column (Grades 5 to 8) is not touched: its Grade 6 sentence lacks the house's "and
  cadences by ear" (one more line there would move the column).
- One fresh reader (`records/review-13-findings.md`). Into the whole Handbook, three part and chapter PDFs, the Beginner
  January bundle, the Beginner level book, the reader's pictures p009, p010, p018, p019, p020.

### 25 Dec 2026, 17:11: the Workbook, first batch of "what a child cannot do alone" (her "다음")
`fix_1225w.py <workbook.pdf> <out dir>` (88 changes on 50 pages; its head lists them; `records/fix-1225w.json`): "Not sure?"
names the Handbook page(s) on 30 pages; bigger boxes and lines (pp. 17, 34, 46, 62, 66); clearer or untaught words (pp. 6, 12,
13, 32, 45, 50, 53, 73-75, 77, 85, 132); the scan on p. 134 mixed; a keyboard on pp. 23-24; the answers rows follow.
One fresh reader (review 14). Into 64 live files, the four level books (one new line in `byhand.json`), 42 `learn/print`
files and 4 of the 7 public chapters. The files as they were: `Claude outputs/_books-1225w/before/`.
The order of the scripts from the books of 24 Dec: `fix_1225.py`, `levels_1225.py` (Handbook), `fix_1225w.py` (Workbook).

## When the house's room order changes (asked of the Dollhouse on 24 Dec; her yes 23 Dec 23:11 and 24 Dec 18:31)
**IN THE HOUSE since 25 Dec 00:35 (the Dollhouse's f148d06, `house_order_1224.py --go` as it was). On the Mac `extract_house.py` reported exactly the eight differences below; `house.json` here is the new order; the four level books on the shelf are built in it (see the section above). Step 2 below is done too (25 Dec evening, `levels_1225.py`).** As written on 24 Dec: Five moves in `HB_GRADE_FLOORS`, one line of
drills.src.html, with the four floors' sentences (English and Korean): `house_order_1224.py` (dry run by default;
`--go` writes; it stops if the four floors are not as they were on 24 Dec; its head says why each move, read on the
pages). Beginner: Piano finger numbers and fingering from 4th place to 9th, just after Bar lines (NOT to the very end,
as first recommended: a fresh reader found that Crescendo and accents then asks "Play C D E F G ..." one room before
the five-finger position is shown). Prelim: Time signatures before Dotted notes; Tones and semitones and Sharps, flats
and naturals in from Grade 1, just before Major scales. Grade 1: Finding the key in from Grade 2, between Key
signatures and Relative minor. The patch was run on a scratch copy of the drills.src.html of 24 Dec 20:16 (md5
2b265c4c…): one line differs (same length: the same words move between the sentences); `extract_house.py` on that copy
reports 8 differences (4 ROOMS MOVED, 4 SENTENCE CHANGED); the house list it gives is `scan/house-after-1224.json`
(not tracked).
**Tried in the cloud on 24 Dec with that list, from the fixed whole books** (nothing of it is on the shelf: the book
never runs ahead of the house): Beginner 37 / 38 pp., Prelim 52 / 54, Grade 1 35 / 36, Grade 2 27 / 28; self-test and
checker pass; what the kit needed for it is in the kit now (a fourth line on the cover, of even length; `byhand.json`
entries that follow their page between levels; a line for "a Guest (p. 34)" on Handbook p. 78, whose rule result ran
25 pt past the line; the Guest's card). A fresh reader read the four books in that order (review 5, part 2, with
fingering still LAST): 0 blockers, "the new order is sound", no move broke a task; its one SHOULD FIX is the reason
fingering now stands after Bar lines; review 6 then read the Beginner book with fingering as Room 9 (see above).
When the Dollhouse has written its line on the board:
1. Mac: `python3 _workspace/level-books/extract_house.py`. It must report the eight differences of
   `house_order_1224.py` (four ROOMS MOVED, four SENTENCE CHANGED) and nothing else.
2. Cloud: the Handbook's "The levels" pages (pp. 9-10) in the new order, then every copy of them (the steps under "To
   build again": `find_copies.py hb:9,10`, swap, `learn/print`, the pictures p009 and p010 drawn again whole with
   `rl_whole.py`). This time rows move between lists and columns, so `fix_1223.py`'s swap of rows is not enough: the
   lists are set again. Measured on 24 Dec (pt; measure again before use): two columns, x 43.5-289.5 and 306.0-552.0;
   p. 9 is set at 0.976 of p. 10's size. On p. 9 a level's name is Atkinson Bold 13.72 navy (p. 10: 14.06); its
   sentence Regular 10.07 grey 6d6f9c on a 13.5 / 12.75 grid; a navy rule 1.5 high; rows Regular 10.98 (p. 10: 11.25),
   the name navy at the column's left, the pages grey and right-aligned, 17 pt apart (16.5, 17.25, 17.25); under each
   row a dotted line 4.5 pt below the baseline, drawn as 164 single dots 0.75 wide every 1.5 pt, colour .89 .882 .933
   (thousands of small drawings: take them out with one COVERED box per column); 28.5 pt from a level's last row to
   the next level's name; p. 9's columns end at about y 685, p. 10's at about 773; a list may break between rows from
   the left column to the right (Prelim will: about 6 rows left, 12 and Grade 1 right). Set it from `house.json`, and
   prove the setter first: set today's order and compare with today's pages.
3. Cloud: `levelbook.py` for the four levels, the self-test, the checker; the books and `records/` to the shelf (the
   folders' names carry the date: a new folder, the old one to "Older versions" with her yes).
4. A fresh reader for whatever no reader has seen by then (the new pp. 9-10 at least).
5. Feedback inbox: tick the three order lines; plan doc and board.

## 25 Dec 2026, night: one clear answer to every question (her 18:08)
Input: the whole books of the evening. `fix_1225x.py <wb> <out>` (46 Workbook pages), then `hb_1225x.py <hb> <out>` (pp. 27, 57, 59, 85);
one record, `records/fix-1225x.json`. **The answers live in `answers_1225.json`** (page → [exercise, answers]): to change an answer, change it
there and set the pages again; never patch a row. It is the whole answer key of a book to be sold: on the Mac only, ignored by git. An exercise's number stands on a coral disc, the worked first answer is listed too.
A new "Complete it" goes into `OPEN` (page, old title, words to choose from, sentences); the script refuses one whose answers and blanks
do not match. `fonts/signs.ttf` holds the signs. Whole books now: Handbook 18d83a7d…, Workbook c59ca0eb…. 62 live PDFs, 8 level books,
32 learn/print files, 5 of the 7 free chapters, 4 Read & listen pictures (`?v=1225`) and six marks of Road signs.
As they were: `Claude outputs/_books-1225x/before/`. Review 15 solved every exercise: no wrong answer.

## 25 Dec 2026, night, second pass (her 18:55 "다음")
`books_1225y.py <hb> <wb> <out>` after hb_1225x / fix_1225x: Handbook pp. 11, 30, 31, 42, 44, 49, 52, 60, 61, 143, 145 and Workbook pp. 31,
34, 44, 59; `records/fix-1225y.json`. The time signature's numbers speak of COUNTS (6/8 has six counts and two beats). Whole books now:
Handbook 899088e7…, Workbook 598a4631…. 32 live PDFs, 8 level books, 11 Read & listen pictures (`?v=1226`), four marks of Time
signatures. As they were: `Claude outputs/_books-1225y/before/`. Review 16, 0 blockers, all five points worked in.

Then `say_1225z.py` (her 19:23, "원이앤다"): Handbook p. 44 says how the three counts are said, "one ee and a". Whole Handbook now effda72c….

## 25 Dec 2026, night: asked before taught (her 19:32 "다음")
`early_1225.py <hb> <wb> <out>` after say_1225z: Workbook pp. 10, 11, 29-33, 37, 43, 62, 63, 115, 131 (answers pp. 42, 56), Handbook p. 64;
`records/fix-1225e.json`. Whole books now: Handbook 21ec97aa…, Workbook 23868d78…. Review 17: 0 blockers, seven should-fixes worked in.
**New: `put_in.py`** puts a pack from the cloud into every live copy on the Mac, keeps what was there, refuses a file the scan did not name
and compares all 192 shelf files with the whole books at the end. Use it instead of a copy script written by hand.

## 25 Dec 2026, night: the Secret word (her 20:01)
`secret_1225.py <hb> <wb> <out>` after early_1225 (needs `pip install wordfreq`): 57 True-or-false blocks become one game, the same shape on
every page; the letters beside the right ones never spell another common word. It writes `answers.json`, kept on the Mac as
`answers_1225s.json` (ignored by git): **the answers to change from now on**. `fix_1225x.answers()` can set the answers pages again as often
as needed. Whole Workbook now ae15846d…, Handbook unchanged (21ec97aa…). 76 live PDFs, 8 level books. Review 18.

## 25 Dec 2026, night: music big enough (her 20:01)
`bigger_1225.py <hb> <wb> <out>` after secret_1225, with `reset.py` (moves and scales what a page paints; words and notes untouched):
Workbook pp. 30, 33, 43, 48, 58, 86 have the same music 1.3 to 1.8 times as big; p. 61 draws its four curves instead of describing them
(answers row on p. 72 follows). **Answers to change from now on: `answers_1225b.json`** (git-ignored). Whole Workbook now 44c16978...
Records: fix-1225big, swap-1225big-report, review-19-findings. 20 live PDFs, 8 level books. When the live list is made, take only paths
that START with the shelf folders: an old archive holds folders of the same name.

## 25 Dec 2026, night: only what is needed (her 20:38 and 20:42 "1,2ok")
`trim_1225.py <hb> <wb> <out>` after bigger_1225: 33 exercises that repeated another go (CUT, by the old number); at most four a page
(the Reviews and p. 95 apart: p. 95 has four), one tick-a-circle, one Secret word; the rest numbered again; answers pages set again.
Pp. 38, 39, 47 have bigger music. **Answers to change from now on: `answers_1225t.json`** (git-ignored). Whole Workbook now 820b1bcc...
Left out on purpose though it was the only practice: con brio and scherzando (p. 64), playing a mordent (p. 68). The books as they were:
`Claude outputs/_books-1225t/before/`. 53 live PDFs, 8 level books. Review 20.

## 25 Dec 2026, night: the last small music (her 21:25)
`bigger2_1225.py <hb> <wb> <out>` after trim_1225: Workbook pp. 44, 45, 49, 54, 59 (notes 1.3 to 1.5 times as big; p. 54's score box clear
of the foot line). Whole Workbook now 62442e73... Answers unchanged (`answers_1225t.json`). 11 live PDFs, 8 level books. Checked by the
builder only (a change of size, no words). P. 47 stays small: its bars are too full to grow without touching.

## 25 Dec 2026, night: the Handbook, nothing twice, a line for a laugh (her 22:31)
**UNDONE the same night (her 22:54): the live books are the ones before this step** (Handbook 21ec97aa..., Workbook 62442e73...), put back from
`Claude outputs/_books-1225h/before/` and git. The scripts stay as tools; do not run hbtrim_1225.py again without her asking.
`hbtrim_1225.py <hb> <wb> <out>` after bigger2_1225 (`reset.flatten()` opens pages whose body is one form): six repeated boxes out, 20
lines in, full pages tightened in their own empty places. It writes `moves.json`; **`rl_moves.py records/moves-1225h.json --go` moves
every light and named part of Read & listen with the page** (use it for any later move; run it once only). Whole Handbook now
3535e119..., Workbook unchanged (62442e73...). 43 live PDFs, 8 level books, 25 reader pictures (`?v=1229`), 55 learn/print files. Review 22.

## 25 Dec 2026, night: only the lines that teach (her 22:58)
`lines_1225.py <hb> <wb> <out>` (Handbook 21ec97aa..., Workbook 62442e73...): 30 of the 72 King and Queen lines on the Workbook's Learn pages
out, 42 stay. **The test for any joke in the books: does the line alone bring back what the page teaches?** Whole Workbook now 47446a4f...
Answers unchanged (`answers_1225t.json`). 46 live PDFs, 8 level books. Checked by the builder only.

`spread_1225.py <hb> <wb> <out>` (her 25 Dec 23:10 "위로 다 쏠리지 않게"; Workbook 47446a4f...): 77 Workbook pages use the page down to the foot:
rows up to 13 pt taller, more space between exercises; no word, size, drawing or answer changed. 37 of 122 exercise pages had more than 50 mm empty at the
foot, now 1 (p. 116: three short tasks, left airy; nothing added to fill it). **After any cut run it, then balance_1225.py.** Whole Workbook now da1b4634...
Answers unchanged (`answers_1225t.json`). 82 live PDFs, 8 level books. The Handbook was measured too: no content page over 50 mm. Checked by the builder only.

`balance_1225.py <hb> <wb> <out>` (her 25 Dec 23:25 "위아래 어디로 쏠림 없이"; Workbook da1b4634...): the ten pages that still had room over at the
foot share it evenly between their exercises (30, 45, 52, 88, 90, 109, 116, 122, 124, 127); bigger notes on p. 40 ex. 3 and p. 47 ex. 1 and 2; p. 78's clock and
its words bigger. No word, note or answer changed. Whole Workbook now 52120c0d... 27 live PDFs, 8 level books. Checked by the builder only.

## 26 Dec 2026: Grades 3 to 8 read closely (her 00:26 yes)
`read_1226.py`, then `read2_1226.py` (Workbook 52120c0d...): 34 Workbook pages. P. 67's ornament signs are drawn, not described; nine exercises that asked again
what the page or the facing page had just answered are out (pp. 68, 69, 78, 96, 103, 105, 123, 137, 140); questions with two fair answers have one (pp. 99, 100, 118, 141);
p. 48's 3 + 3 + 2 stands in 8/8. One fresh reader (`records/review-23-findings.md`) worked every exercise: no wrong answer; what was changed after that reading
was looked at by the builder only. Left as they are: p. 69 (practice of two hard words), p. 119 ex. 3 (two-note chords), p. 122 ex. 4. Answers: `answers_1226.json` (not
tracked). Whole Workbook now fc4021629b13... 37 live PDFs; the level books (Beginner to Grade 2) hold none of these pages: built again, every page the same.

`hb121_1226.py` (Handbook 21ec97aa...): Handbook p. 121's four bars stand inside their frame, the key names clear of the stems. No note or word changed; elsewhere on the
page the colours round by at most 2 of 255. Whole Handbook now a4d434ad... 3 live PDFs, `learn/print/hb-f5.pdf`, the Read & listen picture (no light stands on the music).

**The last step for EVERY finished PDF, level books too: `glyphs.py <in> <out>`, then `strict.py` (0 not by the rules) and a run through pdf.js in Chrome (every page drawn, no
warning).** (26 Dec, her 15:15 "비기너 보고 있는데 워크북이 중간에 왜 안뜨고 비지".) `reset.py`'s clean_contents wraps the drawn signs (Type 3 glyphs) in q ... Q, which the PDF rules do not allow. The
first repair (a4d5170, 01:15) cut the pair off as text and left "Q q" at the end of a sign: MuPDF drew it, poppler complained, and pdf.js stopped in the middle of all 18 Workbook pages of the
Beginner book, as on her phone. **MuPDF alone proves nothing: it forgives everything.** Now 199 PDFs are written by the rules; 1,438 pages in 195 live PDFs drawn in pdf.js with no error;
words and pictures as before. Whole Handbook 0b91d7a2..., whole Workbook 10a730a9.... As they were: `Claude outputs/_books-1226g/before/` and `_books-1226p/before/`.

## 26 Dec 2026, evening: her own look at the level books (20:35 to 20:45)
`align_1226.py`, then `slur_1226.py` (Handbook 0b91d7a2..., Workbook 10a730a9...), then `glyphs.py`. Her words, and what was done:
- "코드에서 solid말고 blocked chord로": **blocked** everywhere ("block chord" too); Handbook p. 86 names "solid" once, because Read & listen still says it.
- "라인을 벗어난 그림들 안에 잘 맞춰서 정렬": Handbook pp. 41, 42 inside their rows; pp. 91, 92, 98 the pale lines stop before the words; p. 109 the numerals clear of the chords.
- "슬러는 머리 아래쪽으로": stems up, slur under the heads (Handbook pp. 62, 63, 116); "on the curve", "on the notes" where "under" and "over" would be untrue.
- "인터벌은 그림이랑 글씨 배열이 안맞아": words centred under their notes (Handbook pp. 35, 91, Workbook p. 21).
- Level books: "How to practise 빼줘 프릴림"; "앞장 ... 캐스트는 안넣어도 되고 간결하게": one page before the contents (whose book, how it works in seven lines, imprint); "무드워드는 그레이드 2-3 섞여있는거
  같은디": Mood words now in Grade 2 (the 2026 AMEB Manual's theory lists: four of the words Grade 2, six Grade 3, three Grade 4). `house_for_books.py` makes these two changes to the
  house's list for the books only (`house_books.json`); the house itself is not asked yet, because she is weighing whether to divide by grade at all (20:45).
**With the next recording of Read & listen:** Handbook p. 62 (on the curve), p. 86 (blocked), p. 111 (blocked), p. 70 (the main note and the turn).
Whole Handbook now fd4f910e..., whole Workbook 5bc6eee2.... 43 live PDFs, 8 level books (checker 8 x ALL OK), 16 Read & listen pictures; 1,109 pages drawn in pdf.js, no error. Checked by the builder only.

## To build again (a cloud session: PyMuPDF is not in the Mac's shell)
Stage the two whole books and this folder; `pip install pymupdf==1.26.7 uharfbuzz fonttools brotli numpy pillow`; `python3
extract_house.py` on the Mac first if the house may have changed; run `levelbook.py <hb> <wb> house.json <out>
beginner prelim grade1 grade2`, the selftest, `check_levelbook.py`; send the PDFs back to `5 Level books/`. The swap's output folder must be NEW each time (on 25 Dec an old one put yesterday's copy of one chapter back; found by comparing every
shelf file's pages with the whole books, put right the same minute). After ANY
fix to a whole book: move `scan/done.txt` and `scan/hits.jsonl` aside, `find_copies.py` (Mac) → the live files into
`scan/live.json` (shelf `1 Handbook`, `2 Workbook`, `Print - January`; no `.bak`) and a copy of each as it was →
swap (cloud) → `learn-print-recut-1209.py --go` (Mac; a second dry run must find 0) → `recut_free_chapters.py --go`
(Mac) → Read & listen pictures (`rl_whole.py`; to the Mac inside a .tgz) and, if a box grew or moved, the reader's measures of that page (`rl_marks_*.py` are the models) →
`check_read.py` → the level books again.
Grades 3 to 8: the same script; it stops at each line the rule cannot write, and that line goes into `byhand.json`.

## Known, left as it is
- **Read & listen's pop-up pictures still print "&" for the count** (seen 24 Dec on `pops/T11-1`, `T11-1-q`, `T11-2`,
  `T11-3`, `T12-1`, `T12-2`, `T9-1`: "2 & a", "3 e & a", "on &"; how many of the 860 pop-ups: not counted). Her rule
  (23 Dec) is "+"; the two books follow it since 23 Dec. The pop-ups are not the books' pages: a job of its own
  (feedback inbox, board).
- After the moves: Handbook p. 77 (Minor scales, Prelim) still shows two ledger lines; Ledger lines stays a Grade 1 room.
- A foot line that runs over (SEE ALSO with a level's name in it) goes on at the page's left edge, under its label:
  the Handbook's own way (pp. 120, 125, 133), kept so that a level book reads like its Handbook. A reader finds the
  last words look like an item of their own; a hanging indent would be a change to the whole book first (inbox).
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

## 26 Dec 2026, 21:35: keyboards drawn too long
Her 21:13, on the First Keys sample: "건반 너무 긴거 즐 정돈좀 이게 아마 런에도 있었어". `keys_1226.py`: Handbook p. 24 (all 88 keys: 10 times as long as wide, now 6.4, as on a
real piano) and p. 22 (the second keyboard: 4.3, now 3.1). No word changed; the marks, names and captions follow. Into 6 live PDFs, the two Beginner level books (rebuilt and
checked), learn/print hb-p1 and hb-p2, the Read & listen pictures p022 and p024 and 53 lights (`keys_1226.py --rl … --go`). Checks: 192 shelf files, strict 0, pdf.js no error,
check_read.py no problems. Looked at by the builder only. What was there: `Claude outputs/_books-1226k/before/`. Rule for a new drawing: a white key about 3 times as long as wide.

## 29 Dec 2026: every level, and one book of all of them (Director; her "2. 레벨별로 하고 한권 합친 버젼 만들면 두개 다 가능해지는거지?")
- `levelbook.py … grade3 … grade8`: six more level books (student and teacher), `check_levelbook.py` 12 x ALL OK. Beginner to Grade 2 build pixel for pixel as they were.
- `allbook.py <hb> <wb> house_books.json <out.pdf>`: **The Piano Butler, All in one**, 262 pages, one numbering, answers at the back: every room Beginner to Grade 8 (How to practise
  too, at the end of Prelim), the Workbook's reviews and progress pages, glossary and index with this book's page numbers. `check_all.py <out.pdf> <hb> <wb>`: every page once, the
  picture unchanged outside the number lines, 528 page references right (its three "REF extra" lines, pp. 8, 229, 231, are "keep." and "up." before a number, not references).
- Then `glyphs.py` and `strict.py`, as always. `byhand_all.json`: this book's own lines. `lean.py`: slanted words (some MuPDF builds do not report them).
- Later the same day (her yes): `nonchord_1229.py` adds Workbook pp. 145 and 146, Non-chord notes, which Handbook p. 140 had always named; answers on p. 144, p. 4 lists the part. No page number moved. The All in one is 264 pages now, Grade 5 36. As it was: `Claude outputs/_books-1229n/before/`. **Put these pages back after any rebuild of the Workbook from its HTML source: they are not in it.** Checked by the builder only.
