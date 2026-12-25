# Learn Pitch 2's own drill: note-names level 6 (Dollhouse window, 25 Dec 2026)

Asked on the board by the Library room window ("Learn Pitch 2 has no drill of its own"); her yes 24 Dec 23:57
("1,2,3 추천대로") and 25 Dec 09:51 ("가줘").

**Address:** `drills.html?drill=note-names&tab=drill&level=6` (chip "The five Cs"; label "Middle C, the five Cs and the
octave"). Level numbers 1 to 5 are as they were.

## What it asks (Handbook p. 24, read on the page picture)
Ten questions a round: each of the five names once ("Tap Middle C": Low C, Bass C, Middle C, Treble C, High C) and five
of the eight octave moves (one C is red and named: "Tap the C one octave above / below the red C").
The picture is the Handbook's own: all 88 keys, a dot on each of the eight Cs (the outer three pale, no button). The five
named Cs have a round button each, joined to its C by a line: under its C on a wide screen, fanned out round Middle C on
a phone (44 px, 4 px apart; a key is about 6 px wide there). A tap sounds its C; an octave question sounds the red C,
then the C tapped. After the answer: a tick on the right C, a cross on a wrong pick, the five names under the buttons.

## Files
- `p48.py`: the patch (on f148d06's drills.src.html, md5 527cc237…), then `node tools/precompile.js`.
- `review-p48.md`: a fresh reviewer's two passes and what was done with each point.

## Also in this patch (the round code of every drill, lesson mode)
After a right answer the next question comes by itself in 2 s. "Next →" used to stay under it, and pressing it swapped
the unanswered question without counting it (found by the reviewer; seen before the patch in note-names 4,
time-signatures 1 and an ear ladder step). Now "Next →" goes away with the old question.
The line after a wrong answer breaks into even lines.

## Not changed, on purpose
- The room "Middle C and the octave" (`hbr-n-P2`) still lists level 3 as its drill: `_workspace/level-books/house.json`
  and the level books read the rooms' lists. Rec.: the room's list becomes level 6, then level 3, on a day the Library
  can follow.
- The old `first-steps` drill does not take the new level.
- The card's place on the drill page (about 370 px down, every level); the game's 1.2 s after a miss.

## Her calls
- Two-octave questions ("Tap the C two octaves above the red C"): the reviewer recommends two of the five octave
  questions; not built.
- The sound on a tap is new for this drill (levels 1 to 5 are silent).

## Tests (cloud Chromium; build L56 = the Mac's build, md5 of the five files)
t49.js at 320, 390, 768, 1280, English and Korean: the generator (300 rounds: five names once, five different octave
moves, none twice in a row; two rounds asked in turn keep their own decks), the picture (52 white and 36 black keys, the
dots, each button joined to its own C and nearest to it), buttons round and 44 px or more, names not touching, the
keyboard not moving through a round, right and wrong answers, what is heard, the round's end and its record.
g49.js: game mode; a frame of 358 and of 288 px with the Learn page's own style rules; levels 1 to 5, first-steps, the
house and the ear home still open. nx50.js: the round code in four drills, before and after. 0 page errors.
Not checked: real sound, a real phone, Safari, the game's own font (it cannot load in the test browser).
