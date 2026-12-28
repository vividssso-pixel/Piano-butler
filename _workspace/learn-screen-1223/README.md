# The Learn lesson screen: a sample on chapter 1 (Library, 23 Dec 2026)

Her 20:35 "응 1.2.3 추천대로" after claude/learn-quality-audit-2026-12-23.md: chapter 1 (Pitch 1, The keyboard) as the
sample of the new lesson screen. HELD: noindex, not linked, not in the sitemap. Nothing existing was changed.
Decision note: claude/decision-lesson-screen-2026-12-23.md.

## Files

| File | What |
|---|---|
| `learn/p1-player-preview.html` | the sample page; written by `build_sample.py` from `learn/p1.html` (head, header, chapter card and title, print links, parents line: the open page's own words) |
| `learn/lesson-screen.js` | one file, two jobs: on the chapter page (the screen frame, the drill fetched when needed, the result on the page) and inside the Read & listen frame (the reader rearranged into the screen) |
| `learn/scr/P1-a.webp` … `P1-d.webp` | the four pictures of the chapter, cut from the Handbook's own page at 2400 px a page (84 KB together); `make_figs.py` |
| `_workspace/learn-screen-1223/` | `build_sample.py`, `make_figs.py`, the tests `t1.js` … `t5.js`, `shots.js`, `compose.py` |

NOT changed: `learn/p1.html`, the other Learn pages, `learn/index.html`, `_workspace/learn-gen-1203.py`,
`books/read/index-preview.html` and `index.html` (so `check_read.py` has nothing new to check), any Handbook page.

Rebuild the page: `python3 _workspace/learn-screen-1223/build_sample.py` (from the repo root).

## How the screen works

The chapter page loads Read & listen in a frame as before (`../books/read/index-preview.html?embed=1#P1`). When the frame
is ready, `lesson-screen.js` adds itself to the frame (same site) and:

- makes the page area a 2:1 stage. The stage is still the Handbook page, in page coordinates, so the reader's own key
  marks land where they did; the page image is hidden and the picture being talked about is shown sharp on top of it
  (`FIG` in the file: `[x, y, w, h]` as parts of the page, set by hand for chapter 1);
- picks the picture for each caption line: set by hand for a line (`PIC`, two lines in chapter 1); else the keys lit
  now; else the keys this line will light; else the picture inside the part of the page being read; else the picture
  already up; else the next picture of this part; else the nearest on the page;
- draws an example ("pop") inside the stage, in one picture element for the whole chapter: the answer takes the
  question's place without a blink, the picture before stays up until the example has arrived, and every example of
  the chapter is fetched when Play is first pressed. The reader's marks stay on the example;
- gives the caption a fixed height (four lines on a phone, three on a computer); a longer caption scrolls so the words
  being said stay in the box; the opening line stays through the lead-in;
- replaces the reader's controls with one bar: Book page, back one line, Play / Pause, on one line (both cross the
  parts), speed; under it the parts button (the reader's own list behind one tap). A part chosen from the list shuts
  the list, brings the screen back into view and plays on to the end;
- takes the keys before the reader does: Left / Right step by line (in the reader they turn pages and chapters), Space
  presses the button that has the focus;
- hooks the reader by name (`tick`, `drawSide`, `clearFollow`, `showPage`, `sizePop`, `drawLens`): if one is missing
  the reader shows as it always did; if `lesson-screen.js` does not arrive the page shows the old reader after 6 seconds.

On the page:
- the screen's height is reserved in CSS and a still of the first picture sits under the frame while it loads, exactly
  where the picture comes (checked at six sizes), so nothing jumps;
- the drill is fetched when its box comes on the screen or when the last part of the talk begins (before: at page
  open, 2.4 MB). A line "Getting the questions…" holds its place; while the questions run the box only grows;
- at "Finished n / 10" the page shows the result under the score: 8 or more, "You know this one." and
  "Next: Middle C and the octave"; under 8, "Get 8 to move on.", the parts to hear again (set per chapter in
  `PB_LESSON.again`; for chapter 1: parts 2 and 3) and Go again. The drill's own Go again is hidden while the panel is
  up, so there is one. After a part heard again, the page comes back to the result;
- the page restyles the drill from outside, as the Learn pages always did: buttons 48 px high, and seven answer
  letters in a row become two rows when the drill's frame is under 420 px wide (63 x 48 at 390, 45 x 48 at 320;
  before 33 x 48 and 23 x 48). **Dollhouse: better fixed in the drill itself.**
- Book page: the talk pauses, the focus stays in the dialog and goes back to the button on Close or Escape;
- Space on the page plays and pauses while the screen is in view.

GA4 events from this page carry `held: true` and `page: 'p1-player'`: `chapter_play`, `chapter_done`, `drill_done`
(as before), and new: `drill_result {score, pass}`, `hear_again {part}`, `page_open`, `print_click`.

## Measured (cloud Chromium; real sound, a real phone and her iPad NOT checked)

| | Before (`learn/p1.html`) | After (sample) |
|---|---|---|
| Phone 390 x 844: Play button | 1,330 px down (1.6 screens) | 294 px (on the stage), 540 px (in the bar) |
| Computer 1280 x 800: Play button | 1,625 px down (2.0 screens) | 367 px (on the stage), 666 px (in the bar) |
| Example picture while the learner is at the player (phone) | above the screen (y -367 to -208) | on the screen (y 249 to 415) |
| The player's height while playing | moved (1,407 / 1,470 / 1,448 px in the audit) | fixed: 424 px (phone), 547 px (computer) |
| Controls | 13 to 28 px | all 44 px or more (Play 76 x 52) |
| Page open, phone | 30 requests, about 2.9 MB (gzip estimate) | 13 requests, about 0.55 MB |

Tests (they run in the cloud rig, not on the Mac):
`t1.js` idle, play, every picture and example · `t2.js <w> <h> <tag> <right answers>` long caption, example inside
the stage, marks on it, pause, speed, line back, parts list, book page, the end of the chapter, the drill with n right
answers, hear again, go again · `t3.js` 320 / 360 / 390 / 768 / 1280, dark system setting, the helper file missing,
real time from part 1 into part 2, a tap on the stage · `t4.js` bytes at page open · `t5.js` the fresh reviewer's
points, each as a check (46 checks, all OK): reserved height and the still at six sizes, arrows, Space, a part from
the list, the lines across parts, the pictures of part 3, question to answer, a slow example, the book page, Space on
the page, the lead-in, the drill's waiting line and heights, no hole under the score, the score said once, back to the
result after a part, letter buttons at 390 and 320.

## The fresh reviewer (23 Dec, a subagent that had not seen the work; whole chapter watched at real speed)

Fixed from its report: arrow keys changed the chapter; Space on a focused control played instead; a hole under the
drill's score (the old `h > 200` test; the Finished card is exactly 200); a part chosen from the list played out of
sight; examples fetched late left a white stage; the answer blinked in; words hopping lines under the highlight; an
empty box while the reader loads; the drill box growing and shrinking on every answer and a Start button that flashed;
left at the top after "hear again"; "on one line" dead at a part's end; Space scrolling the page; the book page (talk
running behind it, Tab leaving it, focus lost); "1 minutes"; the score said twice; letter buttons 33 and 23 px wide;
a phone on its side; the page's scrolls ignoring "reduce motion"; Next and All lessons under "Print it".

Found in the reader's data, NOT changed here (the sample changed no reader file; `_workspace/feedback-inbox.md` holds
another window's uncommitted lines today, so the findings are written here). They are in `books/read/index.html` and
`index-preview.html`, chapter P1, so the open page shows them too. Fix both copies, then `check_read.py`.

- Example 1 "Higher or lower?" (part 4, 14.7-16.2 s, the two notes played): the keys that light are C and G (x 0.477
  and 0.717 of `pops/P1-1.webp`, with their letters). The two red keys in the picture are the G at x 0.30-0.36
  ("first") and the E at 0.595-0.655 ("second"): measured on the picture by the builder too. Which two notes the
  recording plays was not checked by ear.
- Example 4 "Find three keys" (part 6, 11.7-13.9 s, "B is the last of F G A B"): F G A B light at x 0.649-0.885, the
  family to the right. The B it asks for (key 1) is at about x 0.41-0.47 and its F (red dot) at about 0.23-0.29:
  measured on the picture by the builder too. The reviewer's numbers for the fix: 0.2336, 0.2931, 0.352, 0.4115.
- Part 1: "Left is low, right is high" is said at 16.4 s; the low and the high key light at 26.5 s, with the two
  notes. Nothing lights for 26 s. Her call: light them when said as well?
- Smaller, from the reviewer, not measured again: part 3 "A to G" lights G and the A to its right; part 2 "walk one
  key" lights D for 0.8 s only; "every two starts on C" lights one C; Hot Cross Buns: the outline on the black key is
  a third taller than the key, and the repeated 2 2 2 2 / 3 3 3 3 stay lit without a blink.

## Her 23 Dec 22:28: "드릴 이름이 너무 건반 바로아래 있어서 ㅎㅎ 답을 바로 알잖아" (23:15 "너가 생각해서 해줘")

The drill (`note-names` level 1) always shows the seven white keys C to B, and its seven answer buttons C D E F G A B
sat right under them, one to a key: the button under the lit key was the answer. Measured: pressing "the button
right under the lit key" scored 10 of 10. It is the drill's own layout, the same on the open `learn/p1.html`.

Decided by the Library at her word: the answer letters go in the order **A B C D E F G**, in a row that stands apart
from the keys. Done here from the chapter page (in `tidy`, as the page already restyles the drill): the letters are put
in A to G order by their text, whatever order the drill gives them in, in a row 420 px wide, centred, 26 px under the
keys (two rows under 420 px). `t6.js`: at 1280, 768, 390 and 320 "the button under the lit key" now scores 0 of 10;
buttons 45 x 48 or more; no sideways scroll; 0 errors. The Tab order is still the drill's (C to B).

NOT done here, for the Dollhouse (board, For the Dollhouse): the drill itself, so every page that uses it is right,
and the keyboard starting on a different white key each question so that the black keys have to be read. The drill's
files were mid-build (uncommitted) on 23 Dec 23:16, so this window did not touch them. When the drill has its own
layout, take the letter order and the row out of `tidy`.

## Known limits (said to her)

- The small print inside the example pictures is 4 to 6 px on a phone, as before; the caption carries the words. Bigger
  print needs the examples drawn again for a narrow screen.
- In part 1 (28 s) the picture is still until the two keys at the end; the Handbook's lead has no keys to light.
- Other chapters: about 51 lit pictures on 34 pages in the 25 open chapters need their boxes set and looked at; four
  lines in Pitch 6 use a drawn lens that has not been tried in the 2:1 stage.
- After the Handbook is rebuilt (Library window 2 owns it since 23 Dec 21:10), run `make_figs.py` again and look at the
  four pictures: the boxes are parts of the page.

## If she says go (not done)

1. Her look at the sample, on her phone and iPad; her words on the result lines ("Get 8 to move on.", "You know this
   one.", "Hear these parts again:").
2. The reader's wrong marks (listed above), in both reader files, then `check_read.py`.
3. The screen as the reader's own mode (`?embed=2`) instead of a file added from outside: same code, inside
   `index-preview.html` and `index.html`, then `check_read.py`.
4. The six-part generator with the screen first; the picture boxes for the other 24 open chapters, each looked at.

---

# Chapter 2 with the same screen (Library, 24 Dec 2026, her 12:27 "다음")

`learn/p2-player-preview.html` (HELD like the first sample: noindex, not linked, not in the sitemap), `learn/scr/P2-a.webp`,
and a more general `learn/lesson-screen.js`. `learn/p1-player-preview.html` is rebuilt by the same builder.

## What is new in the files

- `chapters.json` (new): everything that differs from chapter to chapter, set by hand from the page itself: the Butler's
  line (a sentence of the open page, only words left out: the builder checks it), the idea (the Handbook's REMEMBER line),
  the pictures' boxes, the parts to hear again, the next and the previous lesson, and for a wide picture `snap`, `names`
  and `popcam` (below).
- `build_sample.py [p1 p2 ...]` and `make_figs.py <name> <outdir> <page pngs>` read it. A new chapter = one more entry and
  its pictures. Pictures are built on the Mac, in place (files sent from the cloud arrive with an extra chunk).
- `t7.js <name> [right answers]`: any chapter, line by line (still and reserved height at six sizes, two of them a phone
  on its side; every line's picture, lit keys and badges on the screen; caption and player height; end, drill, result).
- `rr.js <name> [w] [h] [from part] [to part]`: the chapter at real speed; logs the camera, the lit keys, the badges and
  blank frames every 150 ms and takes stills at every change. `g7.js`: one camera move, frame by frame.

## What the screen now does (all in `lesson-screen.js`, nothing in the reader)

1. **A close view on a wide picture** (chapter 2's is all 88 keys: on a phone the eight names were about 6 px type).
   Once a line lights its first key the camera goes to the part the line lights and stays for the line. It ends on the
   picture's `snap` points (midway between two Cs), so no name is cut at the edge; a narrow part leaves the tops of the
   keys out so that the names are big (Middle C with Bass C and Treble C: about 16 px type on a 390-px phone, before
   about 11.6). A view used before is used again when it still holds the keys (no sideways shuffle between parts).
2. **The camera glides** on the same picture (0.7 s, measured: 42 frames, one way only, opacity 1 throughout); only
   another picture fades in. It **arrives as the first key lights**: until then the view before stays (the first line
   of the chapter is said over the whole keyboard), and when the next line lights a key as it begins, the camera goes
   0.7 s early if the keys lit now stay in view.
3. **The names of the keys** (`names`, read off the picture: Lowest, Low, Bass, Middle, Treble, High, Very High,
   Highest C): on a line that lights named keys only, one at a time, the newest carries its whole name in the badge, at
   13 px or more at any zoom, kept inside the screen at the edges. A line that lights letters (C D E F G A B C) or all
   eight Cs at once keeps the reader's own letter badges.
4. **Examples on a phone** (under 520 px): cut to their keys and the names under them (`popcam`, by file name or by
   'part:line', also `[[second, part], ...]`, and a fifth entry for an outline that is not a plain box); the rest of the
   example is masked; the caption carries the words. The picture and its lit keys sit in one wrapper, so the keys stay
   on their keys while it slides. Wider screens show the whole example as before.
5. **Between two parts** the picture stays until the new part's first line, and the keys of the part before go dark.
6. **Before Play** a short picture goes up and the big Play button sits under it, not on it (the still on the page is
   placed by the same sum). A phone on its side: the screen is narrower so that picture and words fit (it comes to the
   top at Play), and the button stays on the picture (no room).
7. "Pause and try." on a touch screen says "Need more time? Press ❚❚." (it used to hide the whole hint).
8. The drill on a phone: the card's side padding is 8 px so the two octaves get the width (keys 20.8 px, before 19).

## Read & listen (both copies), one mark

Part 5 "The two ends", "After B comes one more key": the reader lit the B of the LEFT keyboard (the bottom of the
piano); the line is about the top. The rectangle is now the right keyboard's B (0.7838, 0.4679, 0.0668, 0.3698), in
`books/read/index.html` and `index-preview.html`; `check_read.py` run after it.

## Measured (cloud Chromium; real sound, a real phone, Safari and her iPad NOT checked)

- Open page `p2.html` on a 390 x 844 phone: the Play button is 1,344 px down (1.59 screens), 30 requests at opening.
  Sample: Play on the first screen at 320, 390, 768, 1280, 844 x 390 and 568 x 320; the still is where the first
  picture comes (2 px or less) and the height does not change.
- `t7.js p2 9` and `p2 3`: every line shows its picture with its lit keys and badges on the screen, phone and
  computer; caption 90 / 71 px and player 422 / 545 px never change; 9 right gives "You know this one." + Next, 3 right
  "Get 8 to move on." + "The octave" + Go again; no errors.
- `rr.js p2` at real speed, phone and computer, 121 s: 7 camera moves on the picture (never inside a sentence except
  the one move to the first lit key), 0 lit keys cut, 0 badges cut, 0 blank frames on the same picture (1-2 frames of
  the fade when an example gives way to the keyboard), every name shown as it is said or played.
- Chapter 1 again: `t5.js` 46 of 46; `rr.js p1` phone, 187 s: same pictures in the same order as on 23 Dec.

## The fresh reviewer (24 Dec, had not seen the work; chapter 2 watched at real speed, phone and laptop)

Done: names too small (1, 3 above); two lines said over the wrong view (2); the wrong B (the mark, above); examples
unreadable on a phone (4); names cut at the edge (1); white blink at each camera change (2); a 39-px shuffle between
parts 3 and 4 (1); the keys of the part before still lit (5); the Play button on Middle C (6); a phone on its side (6);
the pause hint (7); "no previous lesson" (a link in the foot).

Not mine to change, said to her and on the board:
- **The drill does not test this chapter.** `note-names` level 3 asks for key letters on two unmarked octaves (chapter 1's
  skill); nothing asks for Middle C, a named C or an octave, and "Get 8 to move on" gates chapter 3 on it. The drills have
  no such level (levels: name the key, find the key, two octaves, next letter, skip a letter). Until there is one the page
  says what the drill is ("find and name the keys, now across two octaves").
- Two octaves on a phone: keys about 21 px wide (Dollhouse: the drill's own layout).
- The talk says "the first full C is Lowest C" where the Handbook example says "first full group of two"; the page's
  first line says "your home", the talk "your home base" (both are the open page's and the recording's own words).
- From 23 Dec: chapter 1's Example 1 is put right in the reader by the other Library window (0667f06, 24 Dec: it plays
  and lights G then E, as the picture marks) and Example 4 by the nightly run (36d3be6); the phone's cut of both
  examples holds those keys. Still as it was: chapter 1 part 3, "Going left, the letters run backwards": the keys light
  on the lettered keyboard while the screen shows the walk-left picture (set by hand on 23 Dec, so they are off the
  screen).

## The second fresh reviewer (24 Dec, on the build above: chapters 2 and 1 at real speed, with video)

Done after it (the second commit of the day):
- **A white blink whenever the picture itself changed** (six times in chapter 1, once in chapter 2): the picture that
  leaves now stays under the one that comes and fades as it comes; after an example the picture is simply there and the
  example fades away over it. `rr.js`: 0 frames fading in over white, both chapters.
- An example part that follows another example showed the old picture in the new cut for 0.2 s: a cut is placed only
  when its own picture is up (never on the one before).
- The slide between two parts of one example crossed what lies between them: the new part now comes over the old one
  (no slide). "The two ends" goes to both keyboards at the piano line again.
- "And from one C to the next is an octave?": the view of the five Cs stays and the camera goes to the octave at 2.95 s
  (`cam` in chapters.json: 'stay', 'next'), so it is at rest when C D E F G A B C light; one move less. Letter badges
  are there at once (a letter said for a fifth of a second had no time to fade in).
- The same keys always give the same view: a tie between left and right goes left, and the store of views is gone (it
  made the view depend on what had been played before).
- A phone turned while the talk runs: the screen comes back to the top. On its side before Play: a smaller Play button
  under the raised picture, and the page's small top line is hidden so that it fits.
- "Back one line" on the first line of a part goes to the last line of the part before (it went to its start).
- The keys of an example no longer linger into the next part.

`c7.js` (back and on one line across parts, the camera on that line, the phone turned and turned back): 8 of 8;
`t7.js p2` ALL OK at six sizes; `t5.js` (chapter 1) 46 of 46; `rr.js` phone: chapter 2 has 6 camera moves on the
picture, chapter 1 the same pictures in the same order as on 23 Dec.

Not done: none of it is in this screen. Written into `_workspace/feedback-inbox.md` (24 Dec), for her and for the
reader's next pass:
- **Handbook pp. 22-23, Example 2 "Walk down from E", step 1, and the same words in the recording: "Start on E, between
  the two black keys."** On the keyboard D is the key between the two black keys; E is just right of them, and the
  example's own picture shows E there. Her call. The same example's keyboard runs from A to A, so its black keys read
  one, two, two.
- When keys light against the words (the reader's marks, chapter 2): part 5 keeps A lit through the sentence about
  the black key and lights Lowest C only at 12.2 s; part 4 lights Middle C for 0.9 s; part 6, "Left is Bass C, right is
  Treble C", lights nothing until Middle C at 18.3 s; part 2, "Those five", lights only the two end keys.
- Names on the lit keys of an example (they say "C"; the printed names are about 4 px on a phone): the name badge works
  on the chapter's own picture only.
- A phone on its side before Play: the Butler's line is below the fold. The lit colour is the reader's amber.

---

# 25 Dec 2026: chapter 3 (Pitch 3, The staff and the clefs) with the lesson screen, a third sample

Her 25 Dec 09:51 "다음". `learn/p3-player-preview.html` (HELD: noindex, not linked, not in the sitemap),
`learn/scr/P3-a.webp` (the two clefs), `P3-b.webp` (five lines, four spaces), `P3-c.webp` (the grand staff);
`learn/lesson-screen.js` with two additions; `learn/p1-` and `p2-player-preview.html` rebuilt on the same engine.
Chapter 3's pictures are diagrams with parts that are said one after another, not a keyboard, so this chapter is
the first where the picture and the camera are set by hand for every line (`pic`, `cam` in chapters.json).

## What is new in `lesson-screen.js`

1. **A camera box set by hand is shown exactly** (`cam`: `[x, y, w, h]` of the page; `'whole'` = the whole picture).
   The screen is 2 : 1 at every size (measured at six), so a box with h = w / 2.832 fills it and nothing beside it
   peeps in. Before, a box got the usual margins and the neighbouring part of the picture showed at the edge
   (the end of a staff, the tip of the other magnifying glass). No soft edge on a hand-set view.
2. **Words printed inside a picture light as they are said** (`labels: true` in chapters.json; chapter 3 only):
   the reader's own text highlights that lie inside the picture on the screen are shown ("line 1", "space 1",
   "Treble clef = G clef / curls round line 2: G", "Bass clef = F clef / its dots hug line 4: F"). All other text
   highlights stay off, as before (the caption has the words). Chapters 1 and 2 do not set it and look as they did.
3. The first screen before Play shows the first line's own picture also when that picture is set by hand.

## The chapter, line by line (chapters.json "p3"; times are the recordings' own)

| Part | Words | On the screen |
|---|---|---|
| 1 The staff | (before Clara speaks, 0 to 3.4 s) | the five lines, whole |
| | Clara's ladder; "That ladder has a name."; "Music is written on a staff: five lines" | the lines' half (line 5 to line 1) |
| | "and four spaces, counted from the bottom. Higher on the staff ..." | the spaces' half with the count-up arrow (13.1 s) |
| | "The clef at the start is the key to the code. It names one line ..." | the treble row: her staff, its G line, her magnifying glass |
| 2 Their Majesties | the Queen; the piano's G | the treble row; G lights with its letter |
| | the King; the piano's F | the bass row; F lights with its letter |
| | "So remember: the treble clef curls round G;" | the treble glass with its two printed labels, lit |
| | "the bass clef's two dots hug F." | the bass glass with its labels, lit (23.2 s) |
| | Clara: "A Queen for the high notes and a King for the low ones." | the whole picture |
| 3 Five lines and the grand staff | "line one is the lowest line," | the lines' half, "line 1" lit |
| | "space one the lowest space." | the spaces' half, "space 1" lit (3.7 s) |
| | "Piano music joins two staves with a brace: the treble staff on top ..." | the grand staff; a frame round the treble staff with its Middle C |
| | "and the bass staff below ..." | a frame round the bass staff with its Middle C (13.2 s) |
| | "Middle C sits between them ..."; the Queen and the King | both Middle Cs lit (to 30.6 s) |
| | "One trap ... Check the clef on every line." | a frame round each clef (34.35 s) |
| 4 Example: which staff? | "Here is a key on the piano ..." | phone: the whole keyboard; wider: the whole example |
| | "Find Middle C first ..." to the answer | phone: eight keys, E to E, with the question mark and Middle C (3.4 s); the answer's word "bass" on the key can be read |
| 5 Try it: Twinkle | | phone: the staff with its letters; wider: the whole card |

Camera changes on the pictures in the 138 s: 10 (phone and laptop the same; chapter 2 has 6 in 124 s): seven
0.7-s glides on the same picture, three cross-fades to another picture.

## Read & listen (both copies), Pitch 3: `p3_marks.py`

The lights of this chapter were partly wrong and the grand staff had none; both the reader and the screen read the
same data, so it is put right in the data (`books/read/index.html` and `index-preview.html`, nine lines of the
chapter; the script is safe to run again; then `python3 _workspace/book-v3/check_read.py`). The open chapter page
`learn/p3.html` embeds the reader, so these show there after a push:

1. A note light sat on blank paper beside the treble magnifying glass (the Queen's line). Out.
2. The Queen's line lit the King's half of REMEMBER; the King's line lit the two TREBLE labels. Each now lights
   their own half and their own labels; the Queen's second label lights whole ("curls round line 2: G"). The King's
   "the F clef" lit "clef = F"; now "F clef". His F note had two lights one after the other and dipped between
   them (18.2 s); now one light.
3. The Butler's "the treble clef curls round G; the bass clef's two dots hug F." lit halves cut one word out
   ("G;" went with the bass half). Now word for word, each with its clef's two labels.
4. "line one is the lowest line, space one the lowest space.": the labels "line 1", then "space 1" light; the
   sentence under the picture is lit whole (it had only "lowest line, space").
5. The four lines about the grand staff kept page 25 up; the words and the picture are on page 26. They now turn
   to page 26 ("The grand staff"): the paragraph's three phrases light word for word; a frame goes round the
   treble staff, then the bass staff; both Middle Cs light at "Middle C sits between them" and stay through the
   Queen's and the King's three lines.
6. The trap: a frame round each clef at "Check the clef on every line."; its first half lights the page's whole
   phrase ("Reading bass-clef notes as if they were treble:"; the data began at "notes").

Text boxes are the words' own boxes in the PDF (`pdftotext -bbox learn/print/hb-p3.pdf`); picture boxes are ink
boxes measured on the page picture; times inside a phrase are read off the sound (`words.py`: the pauses, and what
a speech recogniser hears from each moment on).

The labels beside the magnifying glasses are text in the PDF too, so their boxes are the words' own as well.

## A fresh reviewer (25 Dec; report kept in the cloud workspace, `rv4/findings.md`; its points and what was done)

Watched at real speed from the real Play button on 390x844 and 1280x800 (a still every 0.5 s, and filmed at 25
frames a second), spot checks at 320x568 and 844x390, word times against the sound.

| # | Found | Done |
|---|---|---|
| 1 | Two camera moves jumped in one frame instead of gliding (the treble row to the bass row, 2:9.92; the treble glass to the bass glass, 2:23.2): a view's signature held x and width only, and these two change y alone | the whole box is in the signature; `gl.js` now checks every move of a part (42 steps in 683 ms each; with the old line it reports the two as 1 step in 0 ms) |
| 2 | The two Middle C lights went out and came back at each change of speaker (three times in six seconds); the King's F dipped at 18.2 s | on the screen a note light no longer fades in (`#ov2 .mknote`), so a light that the next line lights again does not blink: `nl.js`, 810 painted frames from 16.9 to 30.4 s, both lights up in every one. The King's two overlapping F marks are one. **In the plain reader the three blinks stay** (each line draws its own mark with a 0.25-s fade-in): the reader's code, not changed |
| 3 | One frame of the wrong picture when example 2 follows example 1 (Twinkle in example 1's cut on a phone, stretched on a laptop) | another example: the one that leaves stays up, fading, and the new one is not drawn before its own picture has come and been placed (`px.js` samples what each frame paints: 0 such frames in chapters 1 to 3; with the old code it finds the frame). The question and its answer (`-q`) are one example and swap as before |
| 4 | The phone cut of example 1 cut off the top C key | measured on the picture (outline x 93-960): the whole keyboard, then eight keys from 3.4 s |
| 5 | "the F clef" lit "clef = F"; the trap's first half began at "notes" | both word for word from the PDF |
| 6 | The line that joins the two staves hangs out of the treble row and into the bass row; the F's letter is 7 px from the top at 390 and touches it at 320 | NOT changed: the line is part of the drawing, and the bass row cannot start higher (the treble glass's handle ends at 0.502) |
| 7 | Print too small on a phone when a picture is whole | part 1: the lines' half from Clara's first word (labels 8.5 px whole, 12 to 18 px close); example 1: eight keys (letters 6 px whole, 12 px close). Left small: the whole two-clefs picture under Clara's last line (3.4 s; its labels were just read large) |
| 8 | "five lines" had 0.35 s on the lines' half | the lines' half is up from 3.4 s to 13.1 s |
| 9 | Amber over the coral label lines is hard to read | the printed-label highlight is lighter on the screen (62%) |
| 10 | The pause hint is faint (3.3 to 1) | `#5d6096` on the screen (5.6 to 1) |
| 11 | "The same key": two lit notes, and the page's caption saying so is outside the picture | tried a letter badge "Middle C" on both notes: on a phone it covers part of the treble clef. NOT done; the Butler and the Queen say it |
| 12 | `c7.js p3` prints two lines that are chapter 2's own; no chapter 3 section here; the engine's header | this section; the header. `c7.js` stays chapter 2's |

Checked and found right by the reviewer: every line shows the picture its words are about, no blank frame in
either film, every light against the sound (table in the report), the caption's height, the first screen at four
sizes, the controls, the end, the drill and both result panels, the plain reader's eight changes on phone and
laptop, the live `learn/p3.html`, the music facts against pages 25-26, chapters 1 and 2 at 8 and 9 phone moments.

## Checks after the fixes (cloud Chromium; `site/` is the Mac's files of 25 Dec with this change)

- `t7.js p3 9` and `p3 3`: all OK (20 lines each) at 320, 390, 768, 1280, 844x390, 568x320.
- `rr.js p3`, phone and laptop, 138 s at real speed: 0 frames fading in over white, 0 lit things cut, 0 errors.
- `gl.js p3 1|2|3`: 8 moves on one picture, all glide. `px.js`: 0 wrong frames between examples (p1 4-5, 5-6, 6-7;
  p2 5-6; p3 4-5; phone, and p1/p3 on the laptop). `nl.js`: no dip in the Middle C lights or the King's F.
- Chapters 1 and 2 on the same engine: `t5.js` 46 of 46, `t7.js p2 9` all OK, `c7.js` all OK.
- The plain reader, phone and laptop, at 12 moments of the changed lines: the page turns to 26 at 6.72 s; every
  light on its own words, label, staff, note or clef.
- NOT checked: real sound through speakers, a real phone or iPad, Safari. The reviewer's list of what it could
  not check is in its report (60 frames a second, the drill's piano sounds, reduced motion, slow network).

## After the commit 4a422ea: the reader's cover over a waiting answer (same day)

Found while the pictures for her were made (a jump straight into Clara's answer line of example 1): the label
"Middle C" under the keyboard was half covered by a white band. The reader draws a white cover (`.hintl .hmask`)
over an example's answer line until Clara's last try is over, placed on the picture's own box; on the lesson screen
the picture sits in a wrapper that is moved, enlarged and cut, so the cover landed somewhere else (on a phone over
the label; on a laptop a few pixels off the line). Now the cover is put inside the wrapper each frame, so it moves,
grows and is cut with the picture it covers; a ghost of a leaving picture keeps its cover. In chapters 1 to 3 the
cover does not come up in normal play at all (every example with an answer line starts with a question picture, and
the reader then leaves the cover's contents as they were: its key holds no picture name), so nobody had seen it;
an example without a question picture would show it. Checked: the jump on a phone (label whole) and on a laptop
(the answer line covered during Clara's line, shown at "Correct."), `t7.js p3 9` all OK, `px.js` 0 in four
changes, `t5.js` 46 of 46, `t7.js p2 9` all OK.

## Tests added (cloud paths inside, as the others)

`sx.js` (stills at given moments), `rd.js` (stills of the plain reader), `ar.js` (the screen's shape at six
sizes), `gl.js` (does every camera move glide), `px.js` (one example after another), `nl.js` (lights that must
stay lit), `sheet.py` (contact sheets), `words.py` (what a speech recogniser hears from each moment on; needs
sherpa-onnx and whisper base.en, cloud only).

## Left for others (written into `_workspace/feedback-inbox.md` and on the board)

- Reader (Library): a light that the next line lights again blinks in the plain reader; the reader's text
  highlights are word-run matches and can be short by a few words (Pitch 3, part 1: "Higher on the staff ..."
  lights from "staff"; "The clef at the start ..." without "The"; "it names one line ..." without "it" and "from
  it"): `p3_marks.py` shows how to take the words' boxes from the PDF. Example 1's answer picture comes up at
  15.16 s; "the bass staff" is said at 16.7 s. The plain reader on a phone says "or the space bar". The page turns
  back from 26 to 25 as part 4 begins (the examples are cued to page 25).
- Library window 2 (Handbook and its pop-up pictures): picture a (the two clefs) has black staves and clefs,
  everything else is navy; example 1's question picture shows solving steps 2 and 3 during "Pause and think".
- Dollhouse (the drill, `whole-staff` level 1, live on `learn/p3.html` today): the clef is a music-font character
  (`"Noto Music", "Apple Symbols", "Segoe UI Symbol", serif`), an empty box on a device with none of them; a wrong
  answer says "Not quite: ..." (the books' rule: say plainly that it is wrong); the feedback names notes before
  they are taught.

---

# 25 Dec 2026: chapter 4 (Pitch 4, The staff and the keyboard) with the lesson screen, a fourth sample

Her 25 Dec 16:36 "다음". `learn/p4-player-preview.html` (HELD: noindex, not linked, not in the sitemap),
`learn/scr/P4-a.webp` (two octaves on the grand staff over their keys). The four pages are on one engine (stamp 1225b).

- **The screen.** One picture for part 1. Usual view: both staves, the keys and "Middle C". The camera goes closer to
  the bass staff and its keys for the scale's first notes and for Clara's "one step, line to space" (D and E). Boxes,
  phone cuts and their reasons: chapters.json "p4".
- **An example's line can be said over a chapter picture** (new: `pic` for a line that has an example). Example 1's
  answer ("the three black keys just below Middle C, and F is the first key") had no keyboard on its card: now page
  27's picture with F and its key. The Butler's last line ("a ladder beside the keyboard") was said over Frere
  Jacques: now page 27's picture.
- **The question no longer shows its answer** (new: `popwide`, a cut of an example on a wide screen too, only for the
  lines a chapter names). Example 1's question picture prints "F" under the note it asks for, and step 1 says "is F".
  The screen shows the staff without letters. The plain reader still shows the card as it was (a pop-up picture).
- Letters on lit keys were drawn too large for a tenth of a second when an example gave way to a page picture (their
  size eased over): they ease only during a glide now (`.scglide`).
- **Lights against the words** (`p4_marks.py`, both copies of the reader, 15 lines of this chapter; its head lists all).
- **Drill**: `whole-staff` level 7, "Tap this exact note on the keyboard" (the open page's own drill).

## A fresh reviewer (17 points)

Done: top C's letter cut off, A's letter clipped (one roomier view, the close view leaves earlier); no key in example
1's answer; its question did not say which note (ringed now); example 3's answer went back to "?"; last line's picture;
keys of Bass C and Treble C; the five counted keys one by one; "Play Middle C" lights it. t7.js now tests the letters
on hand-set cameras too.
Left: "rung" in the last line (voice and caption; her rule of 11 Oct; also Pitch 6 twice): DONE 25 Dec evening
("step up" in Pitch 4, "short line" in Pitch 6). 3.4-20.8 s has no light (the opening sentence). Phone, example 3: the keys leave at 4.2 s for the staff, which
holds the same question (Middle C, D, ?). Mirror notes: small staves on a phone. C's letter covers part of B and D.
Not this round: "I play the third white key up from Middle C" (nothing sounds until 18.7 s; "third up from" can be
read as F); Handbook p. 27 "Only Middle C sits between the two staves" (B and D stand there too, and the picture shows
it); the drill's white keys are about 13 px wide on a 390 phone and Middle C is not marked.

## Checks (cloud Chromium)

t7 p4 with 9 and with 3 right all OK (six sizes); rr phone and laptop 0 white frames, 0 errors; gl every move glides;
px 0 wrong frames in four example changes; the plain reader at 20 moments on a phone. On the same engine: t5 46 of 46,
c7 8 of 8, t7 p2 and p3 all OK. The changes made after the reviewer were looked at by the builder only. NOT checked:
real sound, a real phone or iPad, Safari, the plain reader on a laptop.

## 25 Dec 2026, evening: three lines voiced again (her 18:07 "쉽게")

Pitch 4 `05-try-it-fr-re-jacques.mp3` (last line) and Pitch 6 `c01-ledger-lines.mp3` (two lines). Same engine and voice
as the book: the old sentences rendered again match the old recordings (correlation 0.997 to 0.998). Every other
second is the old file's own MP3 frames, moved by whole frames (Pitch 6: +0.168 s after the first line, +0.528 s after
the second), and the captions, phrases and lights moved with it. A speech recogniser hears the new words. Not heard by
a person yet. The old files: `Claude outputs/_rung-1225/before/`.

# 25 Dec 2026, evening: chapter 5 (Pitch 5, Reading the notes), and fewer parts

Her words: 19:59 "다음"; 20:38 "꼭 필요한것만 남기고 필요없는건 과감히 버리는 일도 중요한 것 같아". HELD like the others:
`learn/p5-player-preview.html`, `learn/scr/P5-a.webp`, `P5-b.webp`. Stamp 1225e (all five pages rebuilt).

- **Five parts of seven** (`parts` in chapters.json, new; `build_sample.py` renumbers the settings and gives the reader
  its own `?clips=`): 2 min 32 s, before 3 min 15 s. Out: Example 1 (a line note with its sentence) and Example 4 (Treble C
  and Bass C); why is in `parts_why`. They stay in Read & listen; nothing is deleted. The reader covers what is outside
  a slice with "later": hidden on the lesson screen (`#veil`), and t7.js now fails if such a cover is seen.
- **The page's h1** (sample only, `h1`): "Read any note from one you know". The open page says "Read notes fast, by steps
  and skips"; no skip is taught in the audio.
- **Drill** (sample only, `drill`): whole-staff level 6, every line and space in both clefs. The open page's level 5 never
  asks a C, treble G, bass F, the bass clef's bottom line G or the treble's top line F (a reviewer's 90 questions and
  the code), so it never asks the trap of this chapter.
- **Lights** (`p5_marks.py`, both copies of the reader, 32 lines of this chapter; its head lists all). Two were wrong:
  "Bass: G, for Great" lit a treble note, and "Treble C" lit Bass C.
- Pictures, cameras, phone cuts and their reasons: chapters.json "p5".

## A fresh reviewer (18 points, on the seven-part version)

Done: the title; the frame over Middle C's letter; badges over the clefs and the time signature; "walk to the one you want"
now walks; rings no wider than the space between two notes; no letters at "line one, space one"; the unanswered half
of Example 3 off the laptop too; the drill. Four points were about the two parts now left out. Six are others' (inbox).
The version after the review was looked at by the builder only.

## Checks (cloud Chromium)

t7 p5 with 9 and with 3 right: 20 OK each (six sizes); t7 p4 9: 20 OK; t5 (chapter 1): 46 OK; rr phone: 0 white frames, 0
errors; gl part 2: 7 moves, all glide; px, two example changes: 0 wrong frames. NOT run again after the stamp change:
chapters 2 and 3 (one line of CSS differs). NOT checked: real sound, a real phone or iPad, Safari.

## The same for chapters 1, 2 and 4 (her 25 Dec 21:18 "어 근데 영어버젼만만들어줘", yes to the list put to her)

`parts` in chapters.json; why each part went is in `parts_why`. Chapter 3 keeps all five of its parts.
Chapter 1: 5 of 7 parts, 3:07 to 2:29. Chapter 2: 6 of 7, 2:01 to 1:36. Chapter 4: 4 of 5, 2:25 to 2:01.
Nothing else changed: no reader data, no engine, no recording. The lesson pages are in English only, as they were;
pictures made for her carry English labels from now on.
Checked: t7 p1, p2, p4 with 9 right: 20 OK each; t5 (chapter 1, its part numbers brought up to date) 46 OK; c7 8 of 8; rr on
a phone, all three: 0 white frames, 0 errors. Looked at by the builder only.

## 26 Dec 2026: chapter 2 has its own drill (her 24 Dec 23:57 and 25 Dec 18:07 yes)
- `learn/p2.html` (open) and the held sample now use `note-names` level 6, "The five Cs" (Dollhouse e2444dc; seen live 26 Dec before the change). Before: level 3, the letters again.
- `lesson-screen.js` keeps the letter order and the two rows in `tidy`: taken out in d8fee89, put back the same night, because `whole-staff` level 6 (chapter 5) has no layout of its own (seven buttons in a row: 37 px wide at 390, 27 px at 320). STAMP 1226b.
- Test: ten right answers at 1280, 768, 390 and 320 on both pages: 10 / 10, 0 errors, nothing cut, "Next: The staff and the clefs" at the end of the sample. t7.js's drill part for p2 looks for letter buttons and no longer fits chapter 2.
- Not checked: a real phone, Safari, real sound.

# 26 Dec 2026, night: chapter 6 (Pitch 6, Ledger lines), her 02:34 "다음. 그림만 설명하는게 더 깔끔하긴해"
HELD like the others: `learn/p6-player-preview.html`, `learn/scr/P6-a` to `P6-f.webp`. Settings and reasons: chapters.json "p6".
- **Five parts of seven**, 2 min 23 s: out are Example 2 (a low note, part 4 again) and 8va ("Extra, going further"). They stay in Read & listen.
- **Lights** (`p6_marks.py`, both copies of the reader): part 1 had no note lit at all; the A on the first ledger line was never lit;
  "Middle C, step up: C, D, E" lit the LOW C, D, E. The two Middle C lines now turn to page 31, where Middle C stands in both staves.
- **Example 1** is asked over page 30's own five notes, the C red and no letters; the letters come with the answer (`red` and `blank` in
  make_figs.py). The example's card has notes of about 9 px on a phone and prints F, G, A, B under them.
- A word's time in words.py's list is when it STOPS being the first word heard, less about 0.1 s, not when it first shows: the first
  version of these lights was up to 0.6 s early for that reason (a fresh reviewer found it).
- `st6.js`: stills of any chapter at given moments.
- A fresh reviewer (82 stills at each size): no wrong statement or note name; its points worked in, except: G, F and B of "step down from G"
  and "B sits on top" are not in the bass picture; the "far end" trap is shown on notes with one line. After its fixes: looked at by the builder only.
- Checks: t7 p6 18 OK (its drill part cannot read ledger notes: played with another script, 10 / 10 at 1280, 390, 320, "Next: Tones and
  semitones"); rr at real speed, phone and laptop: 0 errors, 0 white frames; the ordinary reader looked at in 14 stills; check_read.py no problems.
  NOT checked: real sound, a real phone or iPad, Safari.

# 26 Dec 2026: chapters 7 to 10 (Pitch complete), her 15:10 "이렇게 포맷을 맞췄는데 다른것도 맞추기는해야지": all 25 Learn chapters get this screen
HELD like the others. Settings and reasons: chapters.json "p7" to "p10" (`parts_why` says what each lesson leaves out; it stays in Read & listen).
Parts used: P7 5 of 6, P8 5 of 7, P9 5 of 6, P10 6 of 8.
- **Lights**: `p7_10_marks.py`, both copies of the reader (its head lists what was wrong). Three lit the wrong picture: "C to D has a black key between"
  (page 32), "C flat is B" (page 33), "C to E flat" (page 37, the C to E keyboard).
- make_figs.py: `card` (a cut from books/read/pops or pages, for a line with no picture on its page) and `paint` (printed marks painted out). Pitch 10's two
  examples are asked on page 37's keyboard without its colours and numbers: their own cards print the count that is the question. Pitch 8's line
  on key signatures shows Handbook p. 78's picture.
- Titles, samples only: Pitch 9 "How far apart are two notes?" (the open page says "Count the gap", the chapter's own trap is "not the gaps"); Pitch 10
  "Major, minor or perfect?".
- A fresh reviewer (about 80 phone stills, 38 laptop): no wrong theory in the words; 2 blockers and 11 should-fix, worked in, but for the "?" left on the
  answer card of Pitch 8 Example 3 on a laptop. After its fixes: looked at by the builder only.
- Checks: t7 stops at these drills (it looks for other buttons), so it gives its first 14 lines only: all OK for p7, p9, p10, one BAD for p8 on the
  phone, on purpose (the phone cut shows the staff, the card's small keyboard lights outside it). The rest by other scripts: `dr7.js` (new) answers the
  drill to its end on the page at 390 and 1280, 0 errors, the under-8 result shown (the over-8 one not seen for these four); rr.js at real speed, laptop all
  four, phone p7 and p10: 0 white frames, 0 errors. check_read.py no problems. NOT checked: real sound, a real phone, Safari.

# 26 Dec 2026, evening: Rhythm 1 to 7 (T5 T1 T2 T3 T4 T11 T12), her 17:13 "응 맞춰줘, 다음"
HELD like the others: `learn/t5-player-preview.html` ... `t12-player-preview.html`, `learn/scr/T*.webp`. Settings: chapters.json "t5" to "t12".
Parts used: T5 5 of 5, T1 9 of 9 (the pizzas are used again in Rests, Dotted notes and Ties), T2 8 of 10, T3 7 of 7, T4 6 of 7, T11 7 of 7, T12 8 of 8 (its
drill asks for polyrhythm and rubato too). `parts_why` says what is left out; it stays in Read & listen.
- **Lights**: `t_marks.py`, 90 lines in each copy of the reader. What was wrong before is in its head: two minims "with no tie" lit crotchets; the slur
  played in Ties lit the tied notes; Ode to Joy's "E, D, D" lit the bar before; the dot's half beat lit with the next note; both big rests lit throughout.
- make_figs.py: `from` (a picture cut on another page: the staccato sign for "a dot below the head", from hb-e3.pdf: give its page after the chapter's own)
  and `col:<x>` in `paint` (the staff as it is at x, over a box: Ties asks for two minims with no tie, so the tie is taken off the page's own picture).
  `make_figs.py t3 learn/scr <hb-t3 page> <hb-e3 page>`.
- The question pictures are cut above the printed counts (T11, T12, T5 Example 2); the answer cards' wrong badges (T3-1 "1½", T11-2 "?") are cut off.
- A fresh reviewer (206 phone stills, 108 laptop): 2 real blockers (the still before Play in Rests; the dot's light), worked in with most of the rest. Left as they
  are: the pizzas stay in the questions of T3 and T4 (they are the counting aid, the adding is the question); the heavy beats stay red in march or waltz (the
  card says so); the kicker "Rhythm 7, Rhythm: off the beat" is the Handbook's own title. After its fixes: looked at by the builder only.
- An opening light that starts under 0.7 s into the first line makes the still before Play a close-up (zoomBox): start it later.
- Checks: dr7 all seven drills to the end at 390 and 1280, 0 errors; rr at real speed, laptop t5 t2 t4 t12 t11, phone t1 t3 t11 t4 t5 t12: 0 white
  frames, 0 errors; check_read.py no problems. NOT checked: real sound by ear, a real phone or iPad, Safari.

# 26 Dec 2026, night: Bars and time 1 to 8 (B1 T6 T7 T8 T9 T10 B2 B3), her 20:30 "다음": all 25 chapters have the lesson screen
HELD like the others: `learn/b1-player-preview.html` ... `b3-player-preview.html`, `learn/scr/`. Settings: chapters.json "b1" to "b3".
Parts used: B1 3 of 3, T6 7 of 8, T7 5 of 8, T8 6 of 6, T9 6 of 8, T10 3 of 4, B2 5 of 6, B3 7 of 8. `parts_why` says what is left out; it stays in Read & listen.
- **Lights**: `bt_marks.py` (its head says what was wrong), 105 lines in each copy of the reader; helpers now in `marks_kit.py`. `phrases('B3')`: the highlight
  in the caption broke inside "D.C." and "D.S.".
- **New in lesson-screen.js: `lights`** in chapters.json, 'part:line' -> lights for the lesson screen only, for a line said over another picture than the reader's page has there.
  STAMP 1226c, so all 25 samples were rebuilt.
- **Pictures the book does not have**: `train34.py` makes the 3/4 train (T6-c) from the page's 4/4 one, because the voice asks for three seats; T6-g is the 4/4 train with seat 4 empty
  (the example card draws only three seats); B2-b is A B C without a start sign; B3-b and B3-c are the two maps cut from the example cards.
  Pages to give make_figs.py after the chapter's own: t6, hb-t7 p. 1; t9, hb-t7 p. 2.
- A fresh reviewer (about 250 phone stills, 80 laptop, all opening screens): no blocker; 10 should-fix, 8 worked in. Left: "a beam may cover beats one and two" is shown over two beams, one a beat
  (no picture has four quavers under one beam); the Play button covers the middle of the opening picture where the picture is tall (all chapters). After its fixes: looked at by the builder only.
- Checks: dr7 all eight drills to the end at 390 and 1280, 0 errors; rr at real speed, each chapter on one size and t6, b2, b3 on both, and p7 and t2 again after the change to the shared
  file: 0 white frames, 0 errors; all 25 opening screens looked at. check_read.py no problems. NOT checked: real sound by ear, a real phone or iPad, Safari.
- After 3cb28b4 (Handbook pictures redrawn, 26 Dec 20:45) the pictures of Rests (T2-a, T2-b) and Dotted notes (T3-b) were cut again from the new pages. When a Handbook page of a
  Learn chapter changes, run make_figs.py for that chapter again. P1-b and P2-a (keyboards too long, her 26 Dec 21:13) were cut again after 20fb641, with new boxes.

## 27 Dec 2026: the switch (her 18:03 "새 화면으로 바꿔줘. 공개는 바뀐 거 보고")

- `build_sample.py` now writes the REAL pages, `learn/<ch>.html` (25). They are still held: the robots line is copied from the page as it stands,
  so a rebuild never opens or closes a page. `python3 _workspace/learn-go-public-1204.py --go` is still the one step that opens Learn, on her word.
- The pages as they were are in `open-pages-1227/` (the builder's source for titles, share tags, card, print links). To go back: copy them to `learn/`.
- `learn/<ch>-player-preview.html` only sends an old link on to `learn/<ch>.html`. The test scripts here open `learn/<ch>.html`.
- Bodies are byte for byte the 25 reviewed samples. New in the head: the old page's description and share tags. Pitch 5 has its new title there too, and a real description.
- `learn/index.html`: the cards Pitch 2 and Pitch 5 look for the level their page now drills (6 and 6), so their stars show.
- Do not copy `learn-gen-1203.py` output over these 25 pages: it writes the old layout.
- Checked in the cloud: the deck to Pitch 1, then Next through all 25, at 390 and 1280 (order, no missing file, no error, no sideways scroll); old links; the tick on the deck; drills of Pitch 5 and
  Triplets to the end. NOT checked: real sound by ear, a real phone or iPad, Safari.

# 27 Dec 2026, evening: Scales and keys 1 to 6 (S1 S2 S3 S5 S4 S6), her 18:19 "어 바꿔줘. 이것만. 공개할 건 아니라"
HELD: `learn/s1.html` ... `s6.html` (they were the locked "opens soon" pages; the deck still shows them locked, a tap opens the lesson). Not to be opened: her
18:21 "앞에 만든 것도 다 공개할 건 아니에요" stops `learn-go-public-1204.py --go` for all of Learn until she picks the chapters. The other 42 locked chapters are not built.
- `scales_src.py` wrote their source pages into `open-pages-1227/` (titles and descriptions are new). `scales_screen.py` writes their entries in chapters.json: pictures, cameras, lights.
  Order: scales_screen.py, make_figs.py per chapter, keys10.py, build_sample.py. Handbook pages 75 to 83: when one changes, cut again.
- Parts used: S1 4 of 5, S2 4 of 5, S3 4 of 4, S5 3 of 3, S4 6 of 7, S6 5 of 5 (`parts_why`).
- Pictures the book does not have: S4-e (keyboard A to C, for "C major, then A natural minor": the voice's card there is about D), S5-d (one flat), S6-b and S6-c (the circle for the close
  view, b without the counts for the questions), S3-b and S3-c (each sign with its letter), "A minor" set over S2-c and S2-d. make_figs.py: new `copy`.
- A light is drawn only on the page the reader is on: lights over another page's picture carry the cue page's number (CUE in scales_screen.py).
- `s_marks.py`: seven lines with wrong lights put right in both copies of the reader (its head says which).
- Drills: S1 scales 3 (its answers are piano keys: `dr_scale.js`), S2 scales 9, S3 key-signatures 2, S5 and S6 key-signatures 15, S4 key-signatures 16.
- A fresh reviewer (all stills, every note heard against its light): no blocker; 8 of 10 points worked in. Left: the answer cards print F sharp, B flat, E flat, A flat on the WHITE key (Library window 2);
  "last bass note" is said over a treble staff. After its fixes: looked at by the builder only.
- Checks: stills at 390 and 1280; all six drills to the end at both sizes, 0 errors; rr at real speed on a phone; check_read.py. NOT checked: real sound by ear, a real phone or iPad, Safari.

# 27 Dec 2026, night: Chords 1 to 10 (H1 to H10), her 21:07 "계속 가줘 어차피 바꿔야하니"
HELD: `learn/h1.html` ... `h10.html` (they were the locked "opens soon" pages; the deck still shows them locked). First of the last 42 locked chapters; next Expression E1 to E10.
- New kit for a part: `screen_kit.py` (figures, what each line shows, lights at the time of a word; the page of a light is set by itself), `when.py` (the time of a word inside a line, from the
  caption phrases; on 464 words with a known time the median error is +0.09 s), `src_kit.py` (the source page). One file a part: `chords_screen.py`; with `--marks` it also writes its `say_r` / `notes_r`
  lights into both copies of Read & listen (22 lines: rings that covered the letters of the example cards, a wrong C), then check_read.py.
- Order: `chords_screen.py [--marks]`, `make_figs.py` per chapter, `build_sample.py`. Handbook pages 85 to 102: when one changes, cut again. H4-c and H4-d are cut from the example card H4-1 (`cols`, new in make_figs.py).
- All parts of all ten chapters are used. Titles, hooks and descriptions are new.
- Drills: H1 chords 1, H2 chords 3, H3 chords 8, H4 chords 9, H5 harmony-3 4, H6 hb-sevenths 1, H7 hb-colour 1, H8 hb-colour 2, H9 hb-tower 1, H10 hb-slash 1.
  H7's address asks for `only=sus`, which drills does not know yet: until it does, H7 also asks C5, C6 and Cadd9 (the next chapter). H3 asks only I, IV, V; H5 has no second inversion. All three are in the inbox for Dollhouse.
- A fresh reviewer (all phone sheets, laptop by sample, six drills): one blocker (H7's drill, above), 11 should-fix, 8 worked in, 3 left for the rooms that own the card or the drill. After its fixes: looked at by the builder only, on a phone size.
- Checks: stills at 390 and 1280 (H10 laptop stills made, not looked at), all ten drills to the end at both sizes, 0 errors; rr at real speed on a phone for H2 and H9. NOT checked: real sound by ear, a real phone or iPad, Safari.

# 27 Dec 2026, late: Expression 1 to 10 (E1 to E10), her 22:19 "다음"
HELD: `learn/e1.html` ... `e10.html` (they were the locked "opens soon" pages; the deck still shows them locked). 32 locked chapters left before this, 22 after: Harmony in music M1 to M7, Shape and style F1 to F7, Playing and listening L1 to L7, Going further G1.
- `expression_screen.py [--marks]`, then make_figs.py per chapter (e4 takes hb-t4's page after its own two), build_sample.py. Handbook pages 59 to 73 (and 43): when one changes, cut again.
- Most lines have Read & listen's own moving pictures (Chef Pepe). They are shown by the part that moves (`popcam`; `wide`, new in screen_kit.py, uses the parts named by line on a laptop too). Where the still before the
  music said something other than the voice, a moment of the moving picture stands instead (`cols` with `frame` and `fade`, new in make_figs.py): E2 the finished hairpins, E5 the animals, E8 the lid on and the tea towel.
- Pictures the book does not have: E8-i and E8-j, the two pedal mistakes (a gap; no change at all), made from p. 69's own picture.
- Parts left out (`parts_why`): E1 6, E5 7, E6 8, E7 6 and 7 (they read words out of the Glossary, or speak of an exam), E2 10 (a third example), E3 9 (non-legato in Baroque music).
- Drills: E1 dynamics 1, E2 dynamics 3, E3 dynamics 4, E4 dynamics 5, E5 terms 1, E6 terms 3, E7 terms 6, E8 hb-pedals 1, E9 hb-ornaments 2, E10 hb-ornaments 1 (asks all six ornaments, two of them grace notes: in the inbox).
- `--marks`: 4 lines of lights in both copies of Read & listen (E2 5:3, E6 10:1, E9 4:2 and 4:4).
- A fresh reviewer (all phone sheets, four laptop sheets): 2 blockers (E8: the picture said "no pedal" and "lid off" against the voice) and 14 should-fix; both blockers and 12 worked in. Left: E10's drill, and one sentence of its voice
  (inbox). After the fixes: looked at by the builder only.
- Checks: stills at 390 for all; at 1280 for E1, E2, E5, E6, E8, E10 (E3, E4, E7, E9 not); all ten drills to the end at both sizes, 0 errors; rr at real speed on a phone for E1 and E6, before the last picture changes. NOT checked: real sound by ear, a real phone or iPad, Safari.

# 28 Dec 2026, after midnight: Harmony in music 1 to 7 (M1 to M7), her 27 Dec 23:24 "다음"
HELD: `learn/m1.html` ... `m7.html` (they were the locked "opens soon" pages; the deck still shows them locked). 15 locked chapters left: Shape and style F1 to F7, Playing and listening L1 to L7, Going further G1.
- `harmony_screen.py [--marks]`, then make_figs.py per chapter (m2 takes hb-m1's first page after its own two), build_sample.py. Handbook pages 104 to 113: when one changes, cut again. All parts of all seven chapters are used.
- Pictures set differently from the book: M3-b to M3-e (each cadence card without its frame, its full stop, Amen, comma or ?! beside its name), M4-b (I, IV, V closer together), M5-c (the staff without the names Blocked and Alberti, for the close view), M1-e, M1-f, M3-g (an example card's two chords close together).
- The example card M1-3 shows C F Fm C while the voice plays C D G C: the lesson shows the page's staff instead (inbox).
- Drills: M1 hb-guest 1, M2 hb-guest 3, M3 harmony-3 6 (perfect or plagal only: the level with all four, harmony-4 3, is in four parts and goes to C sharp minor), M4 hb-melchords 2, M5 hb-melchords 1 (nothing asks blocked, broken or Alberti), M6 hb-progressions 2, M7 styles 5. Wishes in the inbox.
- `--marks`: 2 lines of lights in both copies of Read & listen (M3 3:4 of the example, M6 the pop four in A).
- A fresh reviewer (phone and laptop sheets, drill code): no blocker, 9 should-fix, 6 worked in, the others are drills or cards (inbox). After the fixes: looked at by the builder only.
- Checks: stills at 390 for all, at 1280 for all (M1, M3, M6 again after the fixes); all seven drills to the end at both sizes, 0 errors; rr at real speed on a phone for M5. NOT checked: real sound by ear, a real phone or iPad, Safari.

# 28 Dec 2026: Shape and style 1 to 7 (F1 to F7), her 02:26 "다음"
HELD: `learn/f1.html` ... `f7.html` (they were the locked "opens soon" pages; the deck still shows them locked). 8 locked chapters left: Playing and listening L1 to L7, Going further G1.
- `shape_screen.py [--marks]`, then make_figs.py per chapter, build_sample.py. Handbook pages 115 to 125: when one changes, cut again. Boxes are written in page pixels (`R`). All parts of all seven chapters are used.
- Long one-line examples are too small on a phone: they are shown a half at a time (`c.pop['part:line']`, F1, F2, F3, F5, F6).
- Pictures set differently from the book: F4-b to F4-d (the word the voice says over its plain meaning and its lines), F6-c (the three words of sonata form), F5-d (the card F5-1-q without the name F major, which gave the answer away; `patch`, new in make_figs.py), F6-g and F6-h (A B A from the map).
- Drills: F1 melody 6, F2 melody 4, F3 melody 7, F4 styles 1 (which texture; hb-texture asks words the lesson does not teach), F5 hb-modulation 2 (also asks relative minors and starts from D, A and B flat), F6 form 5, F7 styles 3 (has a fifth answer, Contemporary). Wishes in the inbox.
- `--marks`: 1 line of lights in both copies of Read & listen (F4 3:1, the right hand, then the left).
- A fresh reviewer (all sheets, drill log): 1 blocker (F5, the answer printed under the question), 6 should-fix. The blocker and 4 worked in; the other two are drills (inbox). After the fixes: looked at by the builder only.
- Checks: stills at 390 and 1280 for all (F4, F5, F6 again after the fixes at both sizes; F1, F3, F7 again at 390 only); all seven drills to the end at both sizes, 0 errors; rr at real speed on a phone for F6, before the last picture changes. NOT checked: real sound by ear, a real phone or iPad, Safari.

# 29 Dec 2026: more than one drill under a lesson (her 00:59 "드릴도 각 챕터마다 연관된거 몇개씩 다 붙여놔야할 것 같아")
All 65 lessons that are on the lesson screen, still HELD (noindex) as each page was.
- `make_drills.py` writes `drills.json` (the buttons of every lesson); `build_sample.py --root=.` puts them in the pages. First button = the lesson's own drill (its address stays in the page, the tick on the deck still counts it alone); the others are more practice. 164 drills on 65 lessons; 12 lessons keep one, because nothing else in the app fits what they teach.
- `learn/lesson-screen.js` (?v=1229b): a button changes the drill in the same box and pauses the talk; at 8 of 10 the button gets a tick and "More practice" offers the next one; the parts to hear again show for the lesson's own drill only. Analytics: `drill_pick`, and `drill` (1, 2 ...) on `drill_done` and `drill_result`.
- A fresh reviewer compared every button with the lessons' words and the drills' code: 25 of 110 extras asked something not yet taught, or repeated a neighbour. Taken out or changed. After that: checked by the builder only.
- Checks (cloud Chromium): every drill opens and shows its first question at 390 and 1280, 0 errors, no sideways scroll (320, 820 too, one page); the whole way on Pitch 1: finish under 8, change drill, go again, pass, next drill. NOT checked: every drill to its end, real sound, a real phone or iPad, Safari.
