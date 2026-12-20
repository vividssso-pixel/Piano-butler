# Mozart, Sonata in C, K. 545, first movement: the full model on two pages, HELD (nightly run, 21 Dec 2026)

Pages: `analysis/mozart-sonata-c-major-k545-first-movement.html` and `-practice.html` (noindex, nofollow; no link from an open page; no sitemap line).
Order: claude/director-queue-2026-12-18.md, "Next pieces"; third on her list of 16 Dec. Built on `satie/` and `elise/`; the shared `onepage/` files are unchanged.
It has the page top that all pieces except Für Elise have today. When she has said yes to Für Elise's lighter top, this page gets it with the others.

## Sources (read 21 Dec in her Chrome, read only; nothing downloaded)
- Mozarts Werke, Serie 20 No. 15, Breitkopf & Härtel 1878, pp. 174-176 (Bayerische Staatsbibliothek, bsb11363278, scans 184-186): every note, slur and dot typed from it.
- Schlesinger, Berlin, about 1845 (bsb11141812): looked at beside it for bars 1-30. It writes bars 22 and 23 with small notes.
- Two encodings by others, for a comparison by machine only; nothing of them is in this folder: craigsapp/mozart-piano-sonatas (CC BY-NC-SA) and Mutopia KV545 (CC BY-SA).
- Henle preface (HN 164), Bärenreiter preface (BA 5763) and Köchel Catalogue online: read through a web reader that summarises, not page by page. The 1805 first print itself was not seen.
- IMSLP was opened and left before any file came, because its page starts a download.

## Our choices
- No loud and soft signs in the score: both prefaces say the early prints have none. The loudness of the sound is ours (`notes.py` V).
- Speed 126, the small slowings (bars 12, 41, 73) and the trills are ours. The trills start on the written note: 3 notes in bars 4 and 45, 5 in 15, 17, 60, 62, 21 in 25 and 70, then the two small notes.
- Both repeats are played, as printed.
- Bars 26 and 71 are cut after beat 1 (MODEL.md 9b): the cadence lands at the end of pieces 6 and 17.
- Plan A (1-12) B (13-28) Middle (29-41) A' (42-57) B' (58-73). "Middle" and not "C", because C is also a note and a key on this page.

## Build (cloud: pip lilypond, mido; node playwright)
`python3 engrave.py && python3 notes.py && python3 page.py <site>`. Trill notes are extra rows in notes.json with ids from 9000; they are not on the score.
So the notehead count of `onepage/t-onepage.js` needs one condition more: use the copy here, `t-onepage.js` (ids under 9000 only). When the engine is next changed, put that line into the shared test.

## Checks
- 1283 noteheads; LilyPond's MIDI = the table. Against the first encoding: one difference, bar 23, G sharp (ours and the print) or G natural. Against Mutopia: its small notes in bars 22, 23, 67, 68, and the left hand of bars 31 and 32 an octave higher there.
- Fresh reviewer (review-page.md), from bar 73 back to 1 against the scans: no wrong note, rest, clef, tie or trill; four slurs or dots differed and were corrected after a closer look at the scan. On the text: one wrong harmony line (piece 10) and about 25 points; nearly all changed, NOT reviewed a second time.
- t-onepage.js (the copy here) ALL OK at 390 (all 18 pieces), 1280 and 320, real playback, the whole played once at each width (4:39, 150 bars and part bars in the order of the signs).
- onepage/t-place.js with this page added to its list: OK, but at 390 and 320 fewer numbers of the map are free to tap at one time (2 and 1) than its limit, because the map has ten rows on a phone (both repeats). Every number that was tapped worked. The lighter top on trial on Für Elise takes this map away from the top.
- Not checked: Safari, a real phone, anyone's ear.

## For the Director
1. Trills from the written note or from the note above? Rec. keep; the page says many teachers start above.
2. Speed 126 and both repeats in "Listen to the whole piece" (4:39). Rec. keep.
3. No royal scene: her ear is still open on the new story style (07d3d72). Idea: the Queen comes home and knocks at the King's door in F by mistake (bar 42).
4. With the Rondo this is two of the three movements; the Andante would make "the whole sonata" bundle of 16 Dec.
