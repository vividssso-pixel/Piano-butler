# Warm-up 1 "Rag doll" as Handbook p. 19 draws it: a kit, PREPARED, NOT applied (nightly run, 2 Jan 2027)

The board's Dollhouse request of 25 Dec ("THE PAGE IS FINAL since 25 Dec 16:50, 8ecff49 ... Dollhouse, YOURS NOW:
warm-up 1 in this pose in `warm.js` and in the app, and the app's words, English and Korean"). Her words: 25 Dec 16:36
"이거 그냥 앉아있는 상태에서 허리랑 고개 숙이지 않고 ㅎㅎ 팔의 회전축만 느끼도록", 16:37 forward and back, not a full
circle, the name "Rag doll" stays; 17:01 no shoulder pads, no hatching on the body.

Not applied because drills.src.html is under the Dollhouse window's standing claim (board, For the Dollhouse). Its
last change, f0904fa9 (31 Dec 14:35 UTC), is more than 24 h old; the kit refuses any other drills.src.html.

## Apply (Dollhouse window, or her)

    python3 _workspace/night-0102/dollhouse/p-armswing.py          # dry run
    python3 _workspace/night-0102/dollhouse/p-armswing.py --go
    node tools/precompile.js
    python3 _workspace/dollhouse/posture-figure-1225/make_read.py  # books/read/pen.js + warm.js
    python3 _workspace/night-0102/dollhouse/p-reader-cues.py --go  # Library's files: the two rag doll lines get their moving drawing back
    python3 _workspace/book-v3/check_read.py

Tested build: app v=07d1b4cb0a, pen.js 99,473 bytes, warm.js 6,417 bytes.

## What changes

- `pbfArmSwing` (new, in the pen block so pen.js carries it): `pbfig.py` `armswing_seated` in JS. The player sits
  tall on the stool (seat 50 cm, back 1° from upright, head over the shoulders), one arm hangs straight from the
  shoulder, the coral dot is the axis, the dashed arms are the two ends (-41° and -127°), the arc arrow under the
  stool. No hatching on the body, the cuff one line; the stool keeps its hatching (as the page). Near the shoulder only
  the outline of shirt and arm together is drawn (pbfig's `join_arm`, done with a clip circle of 7 cm).
- `wuRagdoll`: the arm swings -127° to -41° and back, one swing in 4.2 s (the card's old length); still picture
  -90° (straight down, as the page). The old jointed doll (`WU_RAG`, `WU_RAG_UP`) goes. `pbfRagdoll` (the forward
  flop, unused) stays in the file.
- `PB_ART.ragdoll`: drawn live from `wuRagdoll(null)`; its old baked string goes (about 10 KB).
- `ExRagDoll` (the Lesson Book's "Watch it move"; `ArmExercises` is rendered nowhere today): the same moving picture.
- Words, English / Korean:
  - warm-up card: "Sit tall, arms hanging heavy. Swing them from the shoulders. Float the hands up onto the keys." /
    "곧게 앉아 팔을 무겁게 늘어뜨려요. 어깨에서부터 팔을 앞뒤로 흔들어요. 손을 둥실 올려 건반 위에 내려놓아요."
    (the English is the page's own sentence)
  - `ARM_EXERCISES` how / watch (3 steps + "The back and head stay still: only the arms swing. Shoulders stay down.")
  - posture checklist, "Sit tall": "Rag doll: sit tall, swing the arms from the shoulders, then float up" /
    "헝겊 인형: 곧게 앉아 어깨에서 팔을 흔들고, 둥실 올려요"
- `make_read.py`: its cut marker and warm.js's head line.

## Checked (cloud Chromium, React 18.2.0 from npm; a git archive of HEAD c73b8022)

- HEAD's source builds byte-equal to the committed drills.html / drills.app.js (v=1c68e23040) and make_read.py gives
  the committed pen.js / warm.js byte for byte (baseline).
- `tests/tst.js`: ?tool=arm-moves at 390 / 1280, English and Korean: six warm-ups, new words, no old words, 0 errors,
  no sideways scroll.
- `tests/tst2.js`: sit-check, finger-numbers, hand-shape, posture-hands drill levels 1-3, arm-moves, drills home,
  ?tool=reference, ear-training/ and grade-4/, at 390 / 1280, English and Korean: 0 errors, no sideways scroll.
  All 48 `PB_ART` pictures compared with HEAD (ids normalised): only `ragdoll` differs.
- `tests/tst3.js`: warm.js with pen.js: six warm-ups, the rag doll's 60 frames are the new drawing; the reader page
  (index.html after p-reader-cues.py) has the two lines with "warm-ragdoll", 0 errors.
- `check_read.py` on the Mac, on a scratch copy of books/read with p-reader-cues.py applied: 88 chapters, 429 clips,
  No problems found.
- NOT checked: a real phone, Safari, how the card moves at full speed by eye beyond four still moments.

## Left for later (not in this kit)

- Her 17:01 rule for every person (sloping shoulders, no hatching on the body) still waits for warm-ups 2-6 and the
  posture room's other drawings (they keep 25 Dec morning's shirt with hatching).
- Clara's Read & listen line "I'm a rag doll! Floppy, floppy." no longer matches the movement: her ear / the Library.
