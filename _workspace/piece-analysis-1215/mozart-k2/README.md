# Mozart, Minuet in F, K. 2: the full model on one page, HELD (nightly run, 19 Dec 2026, 08:10 Sydney)

Page: `analysis/mozart-minuet-f-major-k2.html` (noindex, nofollow; no link; no sitemap line). Order: claude/director-queue-2026-12-18.md, priority 1.
**A true Series 19 piece:** Piano Syllabus 2026, Grade 1, "From AMEB Piano Grade 1 Series 19": MOZART, W.A. Minuet K 2 (List B in G1/data_g1.js). The page names no exam board.
First page on the pop-up standard (her 19 Dec 07:58): every word in the text opens its card on the spot, no chip rows, a small lit score inside 15 of the 20 cards.

## Sources (read 19 Dec in her Chrome, read only; pictures in scans/)
- Mozarts Werke, Serie XXII No. 2, Breitkopf & Härtel 1878, plate W.A.M. 2.4., IMSLP #56677, public domain: the score we typed from, its slurs and pauses included.
- First print: Nissen, Biographie W. A. Mozart's, Leipzig 1828, music sheet to p. 15, No. 15 (Internet Archive bub_gb_BRRbAAAAQAAJ leaf 69, public domain). The sheet is folded over in all four
  copies tried (also 2lpDAAAAcAAJ, 9TtBAAAAcAAJ, wJxeAAAAcAAJ): readable are bars 9-14, the end of 22, 23, 24. Same notes; a slur only in bar 12.
- Mutopia 1770 (Nicolas Morant, public domain), from the same 1878 edition: used only to compare.
- W. Plath, foreword to NMA IX/27/1 (1982), English PDF of the Digital Mozart Edition, and Köchel Catalogue Online KV 2: read through a web reader that summarises.
- Not read: the NMA's own music text of No. 58 (its site asks to accept terms).

## Build (cloud: pip lilypond, mido; node playwright)
`python3 engrave.py && python3 notes.py && python3 page.py <site>`; `node ../serve.js <site> 8765 & node t-k2.js http://localhost:8765 [shots]`
score.py holds every note once. notes.py stops unless LilyPond's MIDI and Mutopia's pitches equal it. page.py stops if a card has no word in the text that opens it.

## Checks
- A fresh reader (sub-agent) read the scans from bar 24 back to bar 1 against our engraving: no difference in either hand.
- The same reader reviewed the page (review-page.md): 4 blockers and 16 points. Fixed after it, NOT reviewed again: all 4 blockers and points 1-9, 11, 12, 14-16. Left: 10 ("piece" means the minuet and its six parts: the
  house's own line) and 13 (a word low on the screen is covered by its card; the card repeats the word).
- t-k2.log: ALL OK at 390 / 320 touch and 1280, with the whole played (0:54) each time. Not checked: Safari, a real phone, anyone's ear.

## For the Director
1. Speed 108 and the length of the pause are ours. Rec. keep.
2. Her Series 19 book may differ: fingering, a repeat of the second half, its slurs. Rec. one look beside her book.
3. No Butler / Clara clips, as Burgmüller and Für Elise. Rec. after her look.
4. Cards do not link to Learn yet (no chapter is open).

## 19 Dec 2026, morning: two pages, one map, the beat (MODEL.md section 9)
Analysis: `analysis/mozart-minuet-f-major-k2.html`; practice: `analysis/mozart-minuet-f-major-k2-practice.html` (both HELD). `page.py` now only gives its words and numbers to `../onepage/lib.py`; `page.js` and `page.css` here are no longer used.
The order you hear is checked against the signs and written to `order.json`: 32 bars: 1-8, 1-8, 9-24.
Check: `node ../onepage/t-onepage.js http://localhost:8765 mozart-minuet-f-major-k2 order.json` (it replaces t-k2.js).
