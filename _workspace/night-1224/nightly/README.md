# Nightly rooms run, 24 Dec 2026 (04:50 Sydney): Dollhouse patch, NOT applied

## What
Board, For the Dollhouse: "`note-names` level 1 gives its answer away by position" (her 23 Dec 22:28; the Library's call
23:15, her "너가 생각해서 해줘": letters A B C D E F G, in a row that stands apart from the keys).
`p-nn-letters.py` puts that into the drill itself (NoteNameQuestion, "name the key" on white-key levels, note-names levels 1 and 3),
so the open `learn/p1.html` (level 1), `learn/p2.html` (level 3), the house room "The keyboard" and every other place get it.
- Letters in the order A B C D E F G.
- The row at most 420 px wide, centred, 26 px under the keys, buttons at least 48 px high; under 440 px of screen two rows (4 + 3), as the Library's sample page.
- Black-key level (Tones and semitones level 4, 12 names in 4 columns) unchanged. Keyboard shortcut A-G unchanged. Nothing else changed.
- NOT done: the board's option (1), the keyboard starting on a different white key. Not needed for the giveaway (see the test) and not decided.

## Why not applied
`drills.src.html` is under the Dollhouse window's standing claim and changed within 24 h (2197d94, 23 Dec 23:17 Sydney).

## Apply (the Dollhouse window, or her)
```
python3 _workspace/night-1224/nightly/p-nn-letters.py
NODE_OPTIONS=--max-old-space-size=3000 node --stack-size=8000 tools/precompile.js
git add drills.src.html drills.html drills.app.js ear-training/index.html ear-training/grade-4/index.html
```
The script stops without writing if its two old texts are not each found exactly once.
Tested on HEAD 11c986e's drills.src.html (md5 b1a422a2…, which builds byte-equal to the committed drills.html 415cf445… / drills.app.js 95f615f9…, v=72dbcb8b04).
Patched source md5 77dfba35…, built drills.html 64ea5dd4… / drills.app.js 1e1d2286… (v=5892656ae1). On a newer source the md5s differ; the patch still applies if the two texts are unchanged.
After it is in: the Library can take the letter order and the row out of `tidy` in `learn/lesson-screen.js` (harmless if left: it sets the same order).

## Tests (cloud Chromium, React 18.2.0 from npm in place of the CDN; `tests/t-nn.js`, `tests/right.js`)
| Build | Level | 1280 | 768 | 390 | 320 |
|---|---|---|---|---|---|
| before (HEAD) | 1: score from "tap the button right under the lit key" | 10/10 | 10/10 | 10/10 | 10/10 |
| after | 1: the same | 0/10 | 0/10 | 0/10 | 0/10 |
- After: order ABCDEFG at every width; one row at 1280 / 768, two rows at 390 / 320; 26 px under the keys (29 at 1280, the page's own zoom); 0 sideways scroll; 0 page errors.
- Right answers: 10/10 in English and in Korean (끝! 10 / 10).
- Level 3 (two octaves, both ways) runs with 0 errors; letters A-G there too.
- Inside learn/p1.html (the drill in its frame): row 290 px at 390, 420 px at 1280, A-G, no sideways scroll.
- Not checked: a real phone, her iPad, game mode's look (it opens on a start screen; same component).
Pictures: `Claude outputs/_nightly-1224/for-her/` (01 before 390, 02 after 390, 03 after 1280, 04 after 320).
