# Burgmüller, L'arabesque Op. 100 No. 2 (Director's note 18 Dec 2026 22:54): the full model, HELD

Page: `analysis/burgmuller-arabesque-op100-2.html` (noindex, nofollow; no link; no sitemap line). One page: analysis and practice together.
**The piece is on the AMEB 2026 Grade 1 MANUAL list (List A), not Series 19** (Piano Syllabus 2026, Grade 1; our G1/data_g1.js says the same). Kabalevsky "A merry tune" is Series 17.

## Sources (read 18 Dec in her Chrome, read only; screenshots in scans/)
- First edition, Paris: Benoît aîné [1851], plate 410. B., IMSLP #888592 (BnF scan), Public Domain: the score we typed from, its fingering included.
- Mainz: Schott [1852], plate 11509, IMSLP #213101 (Sibley), Public Domain: the second reading.
- Dates and places: BnF authority record cb14788755q; Twelsiek, preface, Schott ED 173 (2006). They differ on the year he came to Paris (1832 / 1834) and the place of death (Paris / Beaulieu): the page says "in the 1830s" and names no place of death.
- The December 1851 announcement: as recorded in the IMSLP catalogue entry (the Bibliographie de la France itself not read).
- "Arabesque": Grove's Dictionary (1879), read as a search extract of the Wikisource text, not on the page itself.
- Plan A 1-11, B 12-19, A′ 20-27, coda 28-33, keys, slowing in bars 18-19, loudness, short left-hand chords: our reading.

## Build (cloud: pip lilypond, mido; node playwright)
`python3 engrave.py && python3 notes.py && python3 page.py <site>`; `python3 -m http.server 8777 -d <site> & node t-arab.js http://localhost:8777 <shots>`
score.py holds every note once: engraving, sound and lights come from it. notes.py compares it with LilyPond's own MIDI.

## Checks
- Two independent readers: proof-A.md (forwards, 1851) and proof-B.md (backwards, 1852): no wrong note, rhythm, tie, accidental or marking; bar 7 left hand 5 2 1 is the 1851 fingering (Schott 5 3 1).
- 285 noteheads, 283 struck, the 2 ties (bars 8-9, 25-26) struck once; same onsets and pitches as LilyPond's MIDI.
- Fresh reviewer (review-page.md): 2 blockers and the points fixed after it; not reviewed a second time.
- t-arab.log: ALL OK at 390 / 320 touch and 1280, real playback of the whole (45 s) each time. Not checked: Safari, a real phone, anyone's ear.

## For the Director
1. No Butler / Clara clips (the Mozart and Debussy pages have three). Rec. after her look.
2. "Listen" plays the printed ♩ = 152; practice starts at 76. Rec. keep.
3. Both endings are counted, so the last bar is 33; some books count 32 or fewer. Rec. keep, it is said on the page.

## 19 Dec 2026, morning: two pages, one map, the beat (MODEL.md section 9)
Analysis: `analysis/burgmuller-arabesque-op100-2.html`; practice: `analysis/burgmuller-arabesque-op100-2-practice.html` (both HELD). `page.py` now only gives its words and numbers to `../onepage/lib.py`; `page.js` and `page.css` here are no longer used.
The order you hear is checked against the signs and written to `order.json`: 55 bars: 1-10, 3-9, 11-27, 12-26, 28-33.
Check: `node ../onepage/t-onepage.js http://localhost:8765 burgmuller-arabesque-op100-2 order.json` (it replaces t-arab.js).

## 19 Dec 2026, evening: the royal conversations (MODEL.md section 11)
Two clips on the analysis page, with the cast strip above the first: piece 3, "Who runs now?" (bars 12-13: the hands swap jobs, 30 s) and piece 5, "Do not leave it there!" (bars 18-21, with its own score strip, 31 s). Both endings were rewritten later the same evening (her rule: end on the laugh); the new lines were not read again by the reviewer.
Script `../royal/arabesque.py`, sound and times `../royal/arabesque/`. A fresh reviewer read the first script against the notes: one blocker (it said the music stops in bar 19; the left hand plays on) and six points,
all changed before this recording; the changed lines were not reviewed again. No one has listened to it yet.
