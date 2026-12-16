# The Library's shelves, balanced and following the Handbook's parts (Dollhouse, 17 Dec 2026, nightly run)

From the board (Dollhouse): "The Reference shelf 'Time / 박자와 리듬': balance the shelves" (her 16 Dec 15:09 "발란스 맞춰서 어디에 쏠리지 않게 보기좋게", Director's note 15:10; feedback-inbox l. 29).
**Prepared and checked, NOT applied** (drills.html is the live app: she applies).

## What changes (drills.src.html only; `patch.py`, 8 exact-once replacements)
1. **The shelves are the house's floors, the printed Handbook's parts** (b7a14e1):

   | Before (10 shelves) | After (11 shelves) |
   |---|---|
   | Time: Notes and rests, Rhythm, Time signatures | **Rhythm** (Part II): Notes and rests, Rhythm · **Bars and time** (Part III): Time signatures |
   | Scales and keys: Scales, Keys, Related keys, Modes · Extra, Transposition · Extra | Scales and keys: Scales, Keys, Related keys |
   | Harmony in music: Cadences, Chromatic chords, Non-chord notes | Harmony in music: Cadences, Chromatic chords |
   | Playing and listening: Aural | **Going further**: Non-chord notes (Handbook G1, Part X), Aural (L4-L5, inside Going further since her 18 Nov), Modes · Extra, Transposition · Extra |

   Korean: 리듬, 마디와 박자, 더 나아가기 (as the house floors). Every other shelf unchanged; 27 books, each once.
2. **Each book's Handbook chapter chips**: Rhythm = Pulse and tempo, Triplets, Rhythm: off the beat (was also Groups and beams, Upbeats);
   Time signatures = Bar lines, Time signatures, Compound time, Irregular time, Groups and beams, Upbeats (Part III 1-6; Repeats and Road signs stay with Signs).
3. **Rows**: the shelves, in order, are cut into rows that hold about the same number of books (at 390-1280 px: 6 / 7 / 8 / 6; at 320-360 px: 5 / 4 / 6 / 6 / 6,
   where before every shelf stood on its own row); every spine the same width (the widest that fits, 58 px at most); **each row centred**; no shelf narrower than the
   longest word of its name, so names no longer run into each other (before, "PLAYING AND LISTENING" ran into "REFERENCE" at 390). Replaces the fixed `pairs` table,
   so it keeps working if a shelf is added.

Not changed: the house, the Map's Topics view, the printed Reference (29 pages), search, the shelf tools (Metronome on Time signatures).

## Checks (cloud Chromium, 17 Dec; `tests/t-shelf.js`)
- The unpatched source builds byte for byte to the committed drills.app.js (3ad2344c…) / drills.html (efcfc1cc…).
- EN and KO at 320, 360, 390, 412, 768, 1024, 1280: 11 shelves in the house's order, 27 books once each, books per row within 2 of each other, one spine width (≥ 36 px),
  rows centred (≤ 2 px), no shelf name overlapping the next, no page errors, no sideways scroll. Opening Rhythm, Time signatures, Notes and rests, Aural,
  Non-chord notes, Modes at 390: panel opens, the chips as above. Printed Reference 29 pages, no errors. **113 / 113 OK**, on the build from b7a14e1 AND on the build
  with sf-from-1214 (Scale finder count) underneath.
- `apply.sh` on a scratch git copy from both starting files: one commit of the three files, the tested md5s; a second run stops.

Tested md5s: from b7a14e1 (25233cb0…): src 44569517…, app 8ce2e1bf…, html b608a9f4… (v=c5355fc73f);
with sf-from-1214 first (3e0736c0…): src a5d0c55c…, app b0b14661…, html 090981b0… (v=ddc17bac1d).

## To apply (hers)
(optional, first) `bash _workspace/dollhouse/sf-from-1214/apply.sh` · then `bash _workspace/dollhouse/shelves-1217/apply.sh` · push.
(If this one goes first, sf-from-1214's apply.sh will stop; a run can re-guard it.)

## For the Director
1. Modes and Transposition (Extras the Handbook does not teach) moved to Going further with Non-chord notes and Aural. Rec. keep (matches the house's Going further floor); or back on Scales and keys (that shelf would be 5 again).
2. "BEFORE YOU PLAY" and "BARS AND TIME" sit under a single book, so their names take two to three short lines. Rec. keep.
3. The Korean shelf name 음계와 조성 differs from the house floor 음계와 조 (unchanged, as before). Rec. one name later, her pick.

Not checked: a real phone, Safari, her iPad.
Pictures: `Claude outputs/_nightly-1217s/for-her/` (01 390 before/after, 02 1280, 03 320 Korean, 04 Time signatures opened).
