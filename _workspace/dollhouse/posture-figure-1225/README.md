# The book's new person in the app and in Read & listen (25 Dec 2026, Dollhouse window)

Library window 2's board request of 25 Dec 10:40. Her yes: 25 Dec 10:20 "1,2,3,4 추천대로" (call 1: the moving
drawings of Read & listen and the app's posture room still showed the old jointed doll; draw them again to match the
book's new pictures). The model is `_workspace/level-books/pbfig.py` as it stood at 7fd0f3c / 6c9de87 (the final
hands from above, warm-ups 1 and 2 on the stool, the stool that stands back under a sloping thigh).

## What changed

One drawing code, in `drills.src.html` (the pen block), used by the app and cut from there into Read & listen:

| Where | Before | Now |
|---|---|---|
| "Set up the stool", side view (`sitPose376`, `sitChecks376`, `penSitShapes`) | jointed child, a blank box for the piano, the words "elbow" and "wrist" on dots | the book's player at the upright piano; nothing written on the player; red only where a check is wrong (the forearm's own line when it is not level, a ring round the elbow when it is squashed in or reaches out) |
| "Set up the stool", front view (`penFrontShapes`) | jointed child behind a box | the book's player from the front (as in warm-up 2), on the stool, the keys nearest to us |
| The hand from the side (`penHandSide`, `HAND_POSES`) | a chain of joints | the book's hand: forearm and sleeve, the hand in one line, fingers 3 and 4 behind, the thumb to the key, the soft ball behind the thumb; red rings only on what is wrong |
| Six warm-ups (`wuRagdoll`, `wuWings`, `wuGlideTop`, `wuDrop376`, `wuBridge`, `wuBalloon`) | standing rag doll and wings, old hands | rag doll and elbow wings on the stool (her 10:20), the arm glide from above, the three on the hand, as on Handbook p. 19 |
| The baked pictures of the same things (`PB_ART`: 36 of them) | strings baked from the first drawing | drawn by the same code when first asked for (`PB_ART_LIVE`); their old strings are gone (the app is about 0.25 MB lighter) |
| Read & listen `books/read/pen.js` | cut from the app + nine baked finger frames | the same cut (now with the new code), the finger numbers drawn live, both hands at once |
| Read & listen `books/read/warm.js` | 966 KB of frames taken from the app | 6 KB: the app's own six functions, drawn with pen.js's code when a frame is asked for |

The drill's pictures (`q-sit-*`, `q-hand-*`, `q-fingers-*`) carry no red marks: they would give the answer away.

## How the person is built (so it stays the book's)

`pbfig.py` makes each limb as a rounded, tapering shape round its bone, joins the shapes and rounds the hollows
(shapely). `pbfChain` does the same for a row of bones by geometry alone (tangent lines, the joint's own circle on the
outside, a rounding circle in the hollow). `t-chain.js` + `t-chain.py` compare it with shapely on the book's own arm,
leg and finger and on 60 random rows of bones: the two outlines are never more than 0.01 cm apart.
The parts that never change shape (head, hair, shoe, shirt, the seat of the trousers, the two hands from above, the
small hand of the arm glide, the front view's face, hair and shirt) are `pbfig.py`'s own outlines, written as numbers
by `export.py` into `pf-baked.js`. **If pbfig.py changes, run `export.py` beside a copy of it and apply the new
`pf-baked.js`.** Measures, poses and radii are pbfig.py's (BODY, HAND, POSES).

Kept from the app, not from the book: the sliders' own numbers (114 = the book's 54 cm seat; "too low" is 127 = 41 cm
and "too high" 104 = 64 cm, the book's A and C), the footstool, three more hand faults (tip joint caving in, wrist
dropped, wrist too high), the roller wrist, the car that drives over the knuckles.

Choices made here (each is easy to change):
- The feet stay flat up to a 65.5 cm seat (the book's "too high" picture, 64 cm, keeps them flat: her 10:20); above
  that they lift a little. So "Feet flat" fails only at the very top of the height slider.
- A player who sits too far or too high leans in until the hands reach (the hands never leave the keys).
- The good hand is the book's round hand: the knuckles clearly higher than the wrist (the old drawing's wrist was
  almost as high as the knuckles). `penHandChecks` follows.

## Files

- `p49.py`: the patch. `python3 _workspace/dollhouse/posture-figure-1225/p49.py`, then precompile. Refuses a second run.
  It inserts `pf-core.js`, `pf-baked.js`, `pf-sit.js`, `pf-hand.js`, `pf-more.js` (the drawing code) and replaces the
  app's functions with `pf-app-hand.js`, `pf-app-sit.js`, `pf-app-front.js`, `pf-app-warm.js`, `pf-app-art.js`.
- `make_read.py`: writes `books/read/pen.js` and `warm.js` from `drills.src.html` and `read_penui.js` (the lens's own
  code). **Run it after any change to the drawing code**: `python3 _workspace/dollhouse/posture-figure-1225/make_read.py`.
- `export.py`: pbfig.py's outlines as numbers (needs shapely and pymupdf).
- `tests/`: `s2.js` (the app's tools and the drill, 320 / 390 / 1280, English and Korean), `rl.js` (the real reader
  page with the two new files), `reg.js` (other chapters' pen drawings give the same svg as before), `book.js` (the
  chapter's books and the other posture tools open without errors), `perf.js` (0.2 to 0.5 ms a drawing), `art.js`.
- `review-p49.md`: the fresh reviewer's report and what was done about it.

## For the Library (Read & listen's builder)

`_workspace/book-v3/readpage.py` writes pen.js with `_penlib()` and copies `read_warm.js` to warm.js. If it is run
as it is, pen.js gets the new drawing code (it is cut from drills.src.html) but the OLD lens code
(`book-v3/read_penui.js`: old stool numbers, old good hand, the nine baked finger frames) and warm.js goes back to
the old frames. After a run of readpage.py, run `make_read.py` (above); or point `_penlib()` and the warm copy at
this folder's `read_penui.js` and at `make_read.py`'s warm.js. `book-v3/warmjs.py`, `warm_frames.json` and
`posture_svgs.json` are no longer needed for these two files. The reader pages themselves are not changed (they
still ask for `pen.js?v=…` and `warm.js?v=…`); the finger-number lens asks for 420 px of width by its own style.

## Not redrawn (said to her)

- The teacher's older chapter Lesson Book in the app keeps three story pictures in the first pen: the puppet on a
  string (the rabbit butler and the child), the mirror game (two children), the thumb seen from the front of the keys.
- Other chapters' children in the first pen (the sister walking, the brother running, the child who points).
- The teacher's older lesson steps (`ARM_EXERCISES`, `FrontArms`, `HandSide`, `ArmAlignment`, "Fix the pianist").

## 25 Dec 2026, 16:50: what went in, and what did not
- **Warm-up 1 (rag doll) keeps its first drawing**, still and moving, in the app and in Read & listen. Her 16:36: sit tall,
  back and head up, only the arm turning from the shoulder. It is drawn when Library window 2 says the page is final.
  `pbfRagdoll` (the flop) is still in pf-more.js but nothing uses it: replace it then.
- Changed after the first test build: the hollow between thumb and hand is rounded (`pbfHollows`), the stool no longer
  jumps between two heights, tiptoe on a stool that is far too high, finger-number buttons fit at 320 px.
- The fresh reviewer was stopped before it wrote a report. Its test pictures led to two of those fixes; the final build
  has been checked by the builder only.
- Checked in cloud Chromium: s2.js 320 / 390 / 1280 and Korean 390, rl.js 390 / 1280, wn.js (every warm-up frame), book.js,
  reg.js (17 other drawings unchanged). Not checked: a real phone, an iPad, Safari.
