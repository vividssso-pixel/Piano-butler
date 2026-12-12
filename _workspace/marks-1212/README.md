# Read-along marks on empty paper (12 Dec 2026, rooms run fired from the Director room 20:53, Library)

Her 20:44 and 20:50: "하이라이트가 빈곳에 켜지는 듯". The Director's measurement found 34 of 280 S1-S6 boxes on empty paper.

## What the player really does (books/read/index.html, drawMarks)
A mark with `pop` is drawn on the pop-up picture `pops/<pop>.webp`, and only while that pop-up shows; `p` is then ignored.
Only marks without `pop` are drawn on the book page `pages/pNNN.webp`. The 34 S1-S6 boxes all carry `pop` (S1-1, S1-8,
S2-*, S6-* ...): they were measured against the book page, but they are drawn on their pop-up pictures, where every one
sits on its notes, keys or answer line (`measure.py`: 0 of S1-S6's boxes empty when measured on the right picture).
Real playback (Chromium, every mark of S1-S6 at its own time, 1280 and 390 px, marks hidden and the screen measured under
each box): nothing visible on empty paper. The only "empty" readings were boxes hidden under something: the page
highlights of S1 lines 3-4 under the pop-up keyboard (193f8cb), and the answer-line highlight during Clara's own answer,
which sits under the white cover until her answer is given (picture 7).

## The real cause (all 87 chapters)
Page images were redrawn after their marks were made: 6debc1a (30 Nov, "refresh 23 page images from current Handbook")
and e132773 / cb34c0e (25 Nov, Rhythm and Bars and time openers). The marks kept the old coordinates, so on some pages they
now sit a line off or on empty paper. Found with `measure.py` (every mark on its own picture), OCR word boxes (tesseract)
for the words a highlight should cover, and template matching of each box's area in the older page versions from git
(`realign.py`, `hifix.py`). Every candidate was looked at; repeating patterns (dots, notes) gave false matches, so only
moves confirmed by eye were applied.

## Fixed (`fixmarks.py`, both index.html and index-preview.html; only `mk[].r`, plus O3's list marks)
- p38 Rhythm opener (O2): the "Triplets" mark sat five rows low on empty paper.
- p47 Bars and time opener (O3): two marks on empty paper above the title; now one mark per list row (eight), timed through
  the caption phrase as O2's are.
- p46 Polyrhythm (T12): the text block and the figures moved up; 6 word boxes and 23 figure marks (triplet notes, steady and
  rubato dots) moved up (0.022 / 0.025 of the page, template score 0.97-0.99); the title line one box.
- p85 Chords and triads (H1): steps 1 and 2, and "On the staff, each layer sits on the next line up (or the next space up)".
- p89 Chords in a key (H3): "tonic" (was on the NAME header) and the vii° row (was on the vi row).
- p94 Sus chords (H7): the REMEMBER label and line (half a line low).
- pop E2-acc (E2): a glow ran 2% past the picture's foot.
Count: 28 boxes on empty paper or outside their picture before, 0 after (`check_read.py`); plus the 2 H3 boxes on the wrong
table row (on text, so not "empty"), found by eye. Left as they are: none known.

## Check added
`_workspace/book-v3/check_read.py` section 8 (from `markcheck.py`): every mark measured on the picture it is drawn on; a
word highlight needs ink under it (2% darker than 160), a key, note or glow anything but plain paper (2% darker than 235);
inside its picture. Reports chapter, clip, line, mark, rect. On the old data it reports the 28; on the new, none.

## Pictures
`Claude outputs/_nightly-1212o/for-her/1-6` (every mark of the page drawn, before left, after right), `7` (S1 Example 1:
during Clara's answer the answer line is covered; at "Excellent." it shows with its highlight).
