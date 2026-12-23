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
