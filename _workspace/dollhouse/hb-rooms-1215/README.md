# House rooms follow the Handbook (Dollhouse, 15 Dec 2026, nightly run)

From `_workspace/feedback-inbox.md`, "House rooms, Read & listen inside the room" (the January plan run, 14 Dec, 9f1dfd6; logged for the Dollhouse).
**Prepared and checked, NOT applied** (drills.html is the live app: she applies).

**SUPERSEDED (nightly run, 15 Dec 23:15 Sydney): do not run apply.sh.** The January plan run fixed the same three things in drills.src.html itself, b7a14e1 (15 Dec 21:01 Sydney: the 15 rooms' part and number as the Handbook, the floors, hbr-n-T8's place, the Read & listen frame no longer grows). apply.sh would stop anyway: its guards name fae95812… / dbe37a0f…, and drills.src.html is now 25233cb0…. Kept for the record; the test build `out/` is removable with her yes.

## What changes (drills.src.html only; `patch.py`, exact-once replacements)
1. **The Read & listen frame no longer grows by itself.** The read page (books/read/index.html?embed=1) reports
   `document.documentElement.scrollHeight`, which is never less than the frame's own inner height; the room set the frame to
   that + 8, so it grew about 5 px every 1.5 s up to 2600 px, leaving a growing blank under the book. Now `HbRead` grows the
   frame only when the page's content is taller than the frame's inside, and listens only to its own frame. The read page
   (Library's file) is not touched.
2. **15 rooms show the Handbook's part and number**, read from the Handbook part PDFs' own headings
   (`Claude outputs/Books - latest/1 Handbook/Part II Rhythm`, `Part III Bars and time`) and the Read & listen data:

   | Room (key) | Before | After |
   |---|---|---|
   | Pulse and tempo (T5), Notes (T1), Rests (T2), Dotted notes (T3), Ties (T4) | Part II · Time · 1-5 | Part II · Rhythm · 1-5 |
   | Triplets (T11), Rhythm: off the beat (T12) | Part II · Time · 11, 12 | Part II · Rhythm · 6, 7 |
   | Bar lines (B1) | Part III · Bars and repeats · 1 | Part III · Bars and time · 1 |
   | Time signatures (T6), Compound time (T7), Irregular time (T8), Groups and beams (T9), Upbeats (T10) | Part II · Time · 6-10 | Part III · Bars and time · 2-6 |
   | Repeats (B2), Road signs (B3) | Part III · Bars and repeats · 2, 3 | Part III · Bars and time · 7, 8 |

   Korean: Part II · 시간 → **Part II · 리듬**; Part III · 마디와 도돌이표 → **Part III · 마디와 박자** (her look).
   **The house floors follow** (her 17 Nov rule: the floors are the Handbook's parts, rooms in book order): TIME 0/12 and
   BARS AND REPEATS 0/3 become **RHYTHM 0/7** and **BARS AND TIME 0/8**; the room picker and search the same; Korean floor
   names 박과 리듬 / 마디와 반복 → 리듬 / 마디와 박자. All other floors identical (checked by evaluating the floor list before and
   after). Room ids, progress, grade floors and the house's piece per floor (both floors are "knight") unchanged.
   Follows from the move: the "next room" after Ties is now Triplets (book order), and each floor's checkpoint covers its own
   rooms (Time signatures to Upbeats now in the Bars and time floor's).
3. **hbr-n-T8 (Irregular time)** moved in HB_ROOMS from among the Grade 1 rooms to after hbr-n-L7, matching its Grade 5 floor (no visible change).

## Checks (cloud Chromium, 15 Dec; `tests/t.js`, before = today's build, after = the tested build)
- The unpatched source builds byte for byte to the committed drills.app.js (a6680edf…) / drills.html (170bea93…).
- Frame, sampled every 3 s for 15 s: before it grew 60-70 px in hbr-T2 (1024, 390), hbr-S1 (1280), hbr-n-B3 (390);
  after 0 px, no scroll inside the frame, 8 px under the book's content.
- The 15 rooms' kickers as in the table (EN), 4 in Korean; house floors at 390 and 1280, EN and KO; the room picker's
  two groups in book order (EN and KO). No page errors, no sideways scroll anywhere.
- The same tests on the build with the Scale finder count (sf-from-1214) underneath: the same results.
- `apply.sh` on a scratch git copy, from both starting files: one commit of the three files, the tested md5s; a second run stops.

Tested md5s: from 277f242's source: src 9f997bdf…, app 616395cc…, html 7a4371ac… (v=c2cd01d784);
with the Scale finder count first: src 72fe396c…, app 75853c9f…, html a893da5a… (v=70c163a1fe).

## To apply (hers)
(optional, first) `bash _workspace/dollhouse/sf-from-1214/apply.sh` · then `bash _workspace/dollhouse/hb-rooms-1215/apply.sh` · push.
(sf-from-1214's apply.sh stops if run after this one; a run can re-guard it.)

Not checked: a real phone, Safari, her iPad.
Pictures: `Claude outputs/_nightly-1215a/for-her/`.
