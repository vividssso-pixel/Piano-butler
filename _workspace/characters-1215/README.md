# Characters design (HELD), 15 Dec 2026

**18 Dec 2026: the clip and the page generator here are superseded by `_workspace/characters-1218/` (one goal, moving picture). SOURCES.md and the two drawings are still the ones in use.**

Director's note 15 Dec 16:57 (her "시작"; her 13:20-13:22; claude/fun-rule-2026-12-15.md item 7-8). Library, one job.

**Page:** `learn/characters-preview.html` (noindex, nofollow; not linked; not in sitemap.xml). GA events `chapter_play` / `chapter_done` carry `page: characters` and `held: true` while the robots line says noindex.
**Clip:** `learn/characters/mr-bach-visits.mp3` (55 s; ?v=e0253198 on the page).

## What is on the page
- The house rules for guests (real words only; asked anything else, silence; instruments may talk, facts checked; no joke at anyone's expense).
- "Mr Bach visits": knock, the Butler, Clara and Mr Bach; Mr Bach says only his 1723 signature and title page (J1, J2), translated; the ice-cream question answered by a ticking silence; cliffhanger to C. P. E. Bach. Transcript lights line by line; tap a line to jump.
- Two original drawings in the house style (navy line, one coral accent): Mr Bach as a cameo (like the Butler's oval portrait; a generic periwig in profile, not a copy of any portrait) with the Clavier-Büchlein 1720; the Harpsichord with a face and a quill.
- The cast: J. S. Bach, C. P. E. Bach, Mozart, Beethoven, Chopin, Debussy (own words, each sourced), the Harpsichord, the Clavichord, the Fortepiano (made-up lines, sourced facts), Scheibe (his 1737 words), the Examiner (questions only). How each speaks, one or two lines, one prop.

## Files (`_workspace/characters-1215/`)
- SOURCES.md: every line and fact with its source.
- build_clip.py: the clip (needs `_workspace/book-v3/audio.py`, `_workspace/piano-story-1214/onevoice.py` in one folder, Kokoro v1.0 at /tmp/claude-0/tts, FluidR3_GM). Mr Bach's voice: Kokoro am_onyx 0.92 (a new voice 'J', set in this script only; audio.py unchanged). "Kapellmeister" said with German stress in the speaker's own voice (onevoice's way).
- make-page.py: writes the page from the clip json and the two SVGs.
- draw-bach.svg, draw-harpsichord.svg: the drawings.
- t-page.js, t-seq.js: the checks. review.md: the fresh review and what was done with it.

## Checked
- Cloud Chromium 320 / 412 / 1280: no sideways scroll, no page errors, robots "noindex, nofollow"; Play starts the clip; every one of the 17 transcript lines lights when its time is reached (t-seq.js, 0 mismatches); duration 55.4 s.
- Facts: SOURCES.md; fresh reviewer (review.md): no blocker, no invented words in a real person's mouth.
- Not checked: Safari, a real phone, her ear (the new Bach voice; "Kapellmeister"; "Köthen").

## For the Director (calls)
1. Mr Bach's voice (am_onyx, an American voice reading British phonemes) for her ear; or one of the British voices lowered (all four are already given to the Butler, the King, the Doorkeeper, the Stationmaster).
2. Clip length 55 s (asked about 40): the reviewer's two extra beats ("It does sing!", "About ice cream?" / "About trills.") and the ticking silence. Rec. keep; or cut "In German?" / "In English, today." (about 4 s).
3. Composers drawn as cameos (like the Butler) rather than full figures. Rec. keep: it fits the house look and avoids copying portraits.
4. Beethoven's line rests on two English translations; open the German letter (Beethoven-Haus) before it is used in an episode.
