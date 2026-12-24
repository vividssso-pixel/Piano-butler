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
