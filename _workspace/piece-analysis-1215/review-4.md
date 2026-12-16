# Review 4 (16 Dec 2026, rooms run on the Director's note 10:44): a fresh reviewer, real playback at 390 (touch) and 1280

Pass on the page after the one-strip excerpts and the map's new words. No blockers. Held: bar numbers, headings and tiles
match the 1878 scan; the lit tile and moving line within 0.01-0.06 beats of the sound (pieces 1, 3, 6, 9, 12, 13, 14,
normal and Slow); the whole Rondo, repeat and "Now:" line right; 104 word buttons open their cards; durations right.

| # | Point | Done |
|---|---|---|
| 1 | Stray marks from the neighbouring scan line (p2 slur under bars 5-8, p9 slur and stems, p5 dot) | Fixed: rows cut at the emptiest scan row between systems (`valley`), trim never past it; plate line and page number kept out |
| 2 | The pause in bar 52 was one ordinary beat (0.58 s) | Fixed: `HOLDS` (3 beats, 1.7 s; t-hold.js 1.78 s on the bar-52 tile); NOT in the recorded clip "The plan" (audio, Director call) |
| 3 | Piece 10 More detail: "an octave lower in bar 43" wrong | Fixed from notes.json: LH E4 bars 41-42, RH E4 bar 43, an octave below the RH's bars 29-30 |
| 4 | Audio "Listen first" 58-66 s: "When did he sleep?" suggests both were composed in one day | Director call: the words are true (entered in his list on one day); changing them means re-voicing clip 1 |
| 5 | "symphony" without a card | Fixed: card (terms.py Symphony) with a plain line, linked in Who and when |
| 6 | "turning figure" unexplained | Fixed: "four notes that turn around E: E, D sharp, F, E" (piece 7), the notes named again in piece 10 |
| 7 | Map at 390: piece boxes 16-20 px wide | Director call (rec. keep; the section row is the big target) |
| 8 | Piece 14's picture unreadable at 390 | Fixed: on phones 24 px a beat, the picture scrolls with the moving line |
| 9 | Loud and soft card's sound stops before the f in bar 4 | Fixed (to bar 5). Its pp line: left (terms.py, shared) |
| 10 | Slur card stops before the slur ends | Fixed (to bar 4 beat 2). Repeat card plays once: left |
| 11 | Piece 14: "falling broken chords (bars 68-69)" but 69 climbs | Fixed: falling in 68 and 70, each answered by a bar that climbs in thirds and steps down (69, 71) |
| 12 | Moving line over the clefs at a system's start | Fixed (`CLEFW`) |
| 13 | Output delay not allowed for | Fixed (`ctx.outputLatency`) |
| 14 | Uneven sizes between pieces; lone bar 52 tile in piece 13 | As asked: one scale inside a piece; lines break where the edition breaks |
| 15 | learn/pf.woff2 404 locally | The test copy lacks learn/; live file exists |
| 16 | Chromatic card says semitone; Major card no sound | Left (shared terms.py cards; nit) |
