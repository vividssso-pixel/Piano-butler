# p22 + p23 on e652994 (kit, PREPARED, NOT applied)

Board, For the Dollhouse: "the claim is clear, apply p22 + p23 on top of e652994". The nightly rooms run of 22 Dec did NOT apply it: its rules skip a file changed in the last 24 hours by a room window, and drills.src.html was changed by Library 2's e652994 (21 Dec 13:20 UTC). So it prepared and tested the apply instead.

What p22 + p23 are (the Dollhouse window's, her 21 Dec 23:30-23:42): ▶ Listen (4 3 2 1, LISTEN, "Ready?"), then ▶ My turn when ready (4 3 2 1, TAP!); the pad works only at TAP!; ✓ / ✗ under each circle after; one shared cue (PbCue) on LwClapPad, L2ClapPad, L4ClapPad; Grade 4 beat steps count in; ear check 9 questions.

Checks (22 Dec, on her Mac's files, in a scratch folder):
- p22.py and p23.py apply cleanly to e652994's drills.src.html (md5 06d94dce…) → fcf1ce4e….
- That result is byte-equal to `git merge-file` of the Dollhouse's tested `park/drills.src.html` (b5b6e5c + p22 + p23) with e652994, no conflicts: the two changes do not touch each other.
- tools/precompile.js: unchanged e652994 source rebuilds drills.html / drills.app.js byte for byte as committed; the new source builds v=da57d6df30, `node --check` OK.
- Cloud Chromium on the new build: Grade 4 ladder "Clap back two bars, then two or three" at 390: ▶ Listen → LISTEN → Ready?; ▶ My turn → TAP! with "Bar 1 of 2", "Bar 2 of 2"; then "On time: x of 7. Two or three?" and My turn again; Grade 1 Clap it back (drills.html?drill=listen-write&level=4) at 1280 shows the same Listen / My turn pad; 0 errors, no sideways scroll. Not checked: real sound timing, a real phone, her iPad.

Her command (or the Dollhouse window's): `cd ~/Desktop/Piano\ Butler && bash _workspace/dollhouse/p22p23-on-e652994-1222/apply.sh && git push`
It stops if drills.src.html changed after e652994, and commits the five files (incl. the two ear-training pages left uncommitted by Library 2 on purpose).
