# Beethoven, Für Elise WoO 59: the full model, HELD (nightly run, 19 Dec 2026)

Page: `analysis/beethoven-fur-elise.html` (noindex, nofollow; no link; no sitemap line). One page: analysis and practice together.
Order: claude/director-queue-2026-12-18.md, priority 1 ("one piece a night"; Für Elise first on the famous list). Built on `burgmuller/`.

## Sources (read 19 Dec in her Chrome, read only)
- First edition: Nohl, Neue Briefe Beethovens, Stuttgart 1867, pp. 28-33 (Beethoven-Haus Bonn, Digital Archives). Our screenshots of it are NOT in git (the site marks its pictures © Beethoven-Haus); they are in `Claude outputs/_nightly-1219a/nohl-1867/`.
- Beethovens Werke, Serie 25 No. 298, Breitkopf 1888 (Wikimedia Commons copy of IMSLP #51818, public domain): `scans/`.
- Start encoding: Mutopia 931 (Stelios Samelis, CC0). Changed from it: bars 7, 21, 44, 58, 88, 102 (D for E); bars 23 and 30-33 stay as in 1888; pedal marks of 21 and 99 from 1867; second endings and the start-repeat at bar 9 written out; bar numbers.
- Henle HN 1347, preface and comments (J. Cobb Biermann, 2016), read through a web reader that summarises: bar numbers and D / E readings agree with what we saw in the scans. The printed PDF itself was not opened.
- Beethoven-Haus, BH 116 (the 1810 draft): its text only; the draft itself was not read.

## Readings we chose
- **Bar 7 and its returns: D.** 1867 has E in bar 7 and D in the other five; 1888 has E in all six; Beethoven's draft (per Henle) D. The page says many books print E.
- **Bar 74, second chord: F** as in 1867 and 1888; Henle has E from the draft. Said in the fold.
- Bars as in scholarly editions, 1-103; both endings of 8 and 22 carry the same number (108 and 122 in the code).
- Speed 126 quavers a minute, loudness (only pp is printed) and slowings (bars 37, 75, 76, 81, 102, 103) are ours, and the page says so.

## Build (cloud: pip lilypond, mido; node playwright)
`python3 engrave.py && python3 notes.py && python3 page.py <site>`; `python3 -m http.server 8777 -d <site> & node t-elise.js http://localhost:8777 [shots]`
score.py holds every note once: engraving, sound, lights and practice come from it. notes.py compares it with LilyPond's own MIDI.
Never shorten the numbers inside `scale(…)` of the SVGs: at two decimals every notehead vanished while the old tests stayed green; t-elise.js now measures every notehead.

## Checks
- Two independent readers (both sub-agents of the run): proof-A.md (1 → 103, against 1888) and proof-B.md (103 → 1, against 1867): no wrong note or rhythm beyond the readings above. 904 noteheads = LilyPond's MIDI. There are no ties in the piece.
- Fresh reviewer (review-page.md): 7 blockers (wording) and 27 points; the blockers and nearly all points fixed after it, NOT reviewed a second time. Left: "piece" means both the work and its 18 parts (the house's own line); phone pictures of long pieces slide (now said).
- t-elise.log: ALL OK at 390 / 320 touch and 1280, real playback of the whole (3:00) each time. Not checked: Safari, a real phone, anyone's ear.

## For the Director
1. Bar 7 D or E. Rec. keep D, with the note on the page.
2. No Butler / Clara clips (as Burgmüller; Mozart and Debussy have three). Rec. after her look.
3. New here: a word opens its card on the spot (bottom of the screen) instead of jumping to the end of the page. Rec. give it to the other pieces at their next build.

## 19 Dec 2026, morning: two pages, one map, the beat (MODEL.md section 9)
Analysis: `analysis/beethoven-fur-elise.html`; practice: `analysis/beethoven-fur-elise-practice.html` (both HELD). `page.py` now only gives its words and numbers to `../onepage/lib.py`; `page.js` and `page.css` here are no longer used.
The order you hear is checked against the signs and written to `order.json`: 127 bars: pickup, 1-8, pickup, 1-7 and the second ending of 8, 9-22, 9-21 and the second ending of 22, 23-103.
Check: `node ../onepage/t-onepage.js http://localhost:8765 beethoven-fur-elise order.json` (it replaces t-elise.js).

## 19 Dec 2026, evening: each piece starts on its own upbeat
Bars 4, 14, 37, 51, 95 are cut at beat 3 and bars 8 (ending 2), 45, 89 on the "+" of 2 (`score.py` CUT); their last notes stand at the start of pieces 2, 3, 5, 10, 11, 12, 17, 18. The joins show the bar whole.
The whole piece sounds exactly as before: 1040 sounding notes, every start, pitch, loudness and end the same as on the page before (0 s difference). "Listen" of piece 2 now also plays the two upbeat notes between ending 1 and the second time.
In piece 2 the pedal release sign of bar 4 stands under the upbeat, as printed, and the text says so.

## 19 Dec 2026, evening: the royal conversations (MODEL.md section 11)
Her OK on the sample (cd09f8f) reached the run in the Director's note of 17:53. Both clips are on the analysis page, with the cast strip above the first: piece 1 "Whose tune is it?" (37 s) and piece 13 "The King’s one note" (35 s).
Sound, script and times stay in `../../royal-talk-1219/`; `page.py` copies the mp3s to `analysis/media/beethoven-fur-elise/royal/`. Every note in clips.json was compared with today's notes.json: no difference.

## 21 Dec 2026: the talks under the title, a lighter top (a TRIAL on this page only, HELD)
Her 00:55-01:03 and claude/decision-royal-talk-placement-2026-12-21.md. `page.py` says `topline=True`; the code is `../onepage/topline.py`, `topline.css`, `topline.js` (the practice page and every other piece come out byte for byte as before).
- Title, then both talks as big buttons with the cast strip; then one sticky line (▶ Whole piece, A 1 2 …, Practice →). One small score window at the foot of the screen serves the line, the whole and the talks (words + the score line that sounds).
  It moves to the top only when the foot would cover the button just tapped. At the bars of a talk only "👑 The talk about these bars ↑" is left.
- On a phone the two big buttons scroll away and the line stays (56 px): a small ▶ at its left, "Practice →" at its right end.
- The full map (order heard, keys) was not thrown away: it stands under "What the whole shows".
- Gone: the bands "The whole piece" and "Listen", the small bar at the top, "↑ Map" (the line does their work).
- Check: `node ../onepage/t-line.js http://localhost:8765 beethoven-fur-elise order.json` (widths 320, 390, 768, 1100, 1280). t-onepage.js, t-place.js and t-royal.js still hold for the other pages; on THIS analysis page they look for the old top.
- After her OK: fold `topline.adapt()` into engine.js, give it to the other pieces, write the rule into MODEL.md. If she says no: take `topline=True` out and rebuild; the old page comes back.

## 21 Dec 2026, morning: the talk window on short screens (the reviewer's points on the trial)
- A phone held sideways (844 x 390) and a short laptop screen (1280 x 650): the talk window sat at the foot and covered the talk just tapped or the line. Now (`topline.js` place/fit) it takes the free stretch of the screen: the foot when it fits there (a phone held upright: as before), else above the button; the line counts only where it stays on screen (a computer, or a phone once the line is stuck); if no stretch is tall enough the line may be covered, never the button. If the window is still too tall, its score draws smaller (`--twmax`). Nothing on the page moves.
- "The King's one note": its notes are bars 59-63 (bar 63 sounds 22.7-24.2 s), so "about bars 59-63" is right. The window turned to the line 63-66 for bar 63 and stayed there for the last 10 s of talk; now, once a talk's music is over, the window goes back to the line that holds most of its notes (59-62).
- A phone held sideways: the words row in the window is two lines high (was one: the Butler's pedal-point line was cut). The line is below the first screen there at the top of the page (as before; the test no longer asks it).
- Not done: the window is placed when a talk starts and on resize, not again while the reader scrolls.
- t-line.js gains 844 x 390 and 1280 x 650 and checks that the window covers neither the button nor the line (where the line stays).

## 21 Dec 2026, noon: the lighter top on every short page (her 10:21 OK; the Director's note 11:52)
- `topline=True` now also in `mozart-k2/`, `satie/`, `k545i/`, `burgmuller/` page.py. MODEL.md section 14 holds the rule. A piece without talks keeps the line (topline.talks returns nothing).
- topline.js: a talk's window turns to the next piece's score when its bars run on (L'arabesque talk 2); both windows shrink their score step by step on short screens (#win too: Gymnopédie at
  1280 x 650 and 844 x 390); topline.css: wide chips for long section names. Für Elise's page changes only by these shared files.
- `onepage/open.json` (empty): the slugs she has opened; lib.py writes `index, follow` and `held=false` for them, so a rebuild keeps an opened page open. The kit `../open-1221/` fills it.
- t-line.js: the no-talks checks, and the piece it plays at the end is piece 9 or the last one (the Minuet has six), waiting up to 40 s (Gymnopédie's piece 9 is 22 s).
