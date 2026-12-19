# Satie, Gymnopédie No. 1: the full model on two pages, HELD (nightly run, 20 Dec 2026)

Pages: `analysis/satie-gymnopedie-1.html` and `analysis/satie-gymnopedie-1-practice.html` (noindex, nofollow; no link; no sitemap line; NOT yet on `analysis/index.html`).
Order: claude/director-queue-2026-12-18.md, "Next pieces"; fourth on her list of 16 Dec. Built on `mozart-k2/` and `elise/` with the shared `onepage/` files unchanged.

## Sources (read 20 Dec in her Chrome, read only)
Our screenshots of the two BnF scans are NOT in git (the BnF sets its own terms for commercial re-use of its pictures); they are in `Claude outputs/_nightly-1220a/scans/`.
- First separate edition, Paris: Erik Satie, 6 rue Cortot, 1895 (BnF, Gallica btv1b520000770, views 9-12): every note, slur, hairpin and loudness sign typed from it.
- Autograph, 1888 (BnF Ms. 8537, Gallica btv1b52000852z, views 9-11): compared for pitches.
- Mutopia 37 (Evin Robertson, CC0): compared by machine, its repeat unfolded.
- Henle HN 1072, preface and notes: read through a web reader that summarises, not page by page. BnF data page: from the search result's text.
- The August 1888 magazine print was not seen.

## Our choices
- Chord notes A3 / B3 stand on the same staff as the rest of the chord (the print splits them between the staves).
- The left hand plays all low notes and chords; in bars 37-39 and 76-78 the right hand plays the upper staff. The print does not say which hand.
- Plan A (1-21) B (22-39) A (40-60) B' (61-78). Two letters a half, so that each row of practice numbers fits on a phone.
- Speed 72, the pedal in the sound (a change at each bar), the slowings in 37-39 and 76-78, and the numbers behind pp / p / f are ours. The page says so.
- Bars 26, 31, 65, 70 are cut at beat 3 (MODEL.md 9b); here the left hand is held over the cut, which Für Elise did not have: the note keeps its length in notes.json and the engraving prints it whole.

## Build (cloud: pip lilypond, mido; node playwright)
`python3 engrave.py && python3 notes.py && python3 page.py <site>`; notes.py compares with Mutopia only where its file exists (env MUTOPIA).

## Checks
- 469 noteheads, 455 struck; LilyPond's MIDI = the table; onsets and pitches = Mutopia 37.
- Fresh reviewer (proof.md, from bar 78 back to 1 against 1895): no wrong note. Two slurs and some hairpins ended one bar or one beat early, and two rests were missing: corrected.
- Same reviewer on the page (review-page.md): 7 blockers and 30 points. All 7 blockers and most points dealt with, NOT reviewed a second time.
  Left: P6 (the tie runs through the G in bars 20 and 59, as in the print), P7 (naturals close together in 73 and 75), P8 ("↑ Map" can cover text on a phone: shared code), P24 ("piece" has two meanings: the house's line).
- t-onepage.js ALL OK 390 / 320 / 1280, the whole played (3:16) each time; t-place.js (its list of pages extended in a copy) OK 390 / 320 / 1280. Not checked: Safari, a real phone, anyone's ear.

## For the Director
1. Speed 72. Rec. keep.
2. `analysis/index.html` does not list the page: its script was used by a room window within 24 hours, and it stops now on `burgmuller-arabesque-op100-2-preview` (not in its list). Add both, then run it.
3. No royal scene: her ear is still open on the new story style (07d3d72). Rec. write one after she has chosen; idea: the first half ends on F♯, the second on F♮.
4. `grid()` in onepage/lib.py paints a held low note over a chord that is struck on a later beat if the low note comes later in notes.json. Avoided here by the order of the voices.
