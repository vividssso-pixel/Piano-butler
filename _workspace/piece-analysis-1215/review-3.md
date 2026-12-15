# Review 3 — Mozart Rondo K. 545 piece analysis (held page)

## Blockers
1. **Bar 29, LH, chords 3-4: wrong pitches.** Scan: `<b d'>8 <b d'>8` (B3-D4, sitting between the ledger lines, only the C4 ledger drawn). Ours: `<c' e'> <c' e'>` (copied from bar 28). This removes the E7 harmony under the RH's D sharp, in the very bar the page and narration showcase ("Listen for a tiny turning figure", the "A minor" clip bb(28,2)-bb(30,2)). Fix in body.ly line `<a c'>-. r <c' e'>-. <c' e'>-.` -> `<a c'>-. r <b d'>-. <b d'>-.`.
2. **Bar 51: no cresc. in our encoding** (`grep cresc body.ly` = 0). The scan prints *cresc.* under the LH in bar 51. The page teaches it ("It grows louder"), the card says "Bar 51" and plays bars 50-51, but playback stays flat.
3. **p2 'more': "the upbeat to bar 8 is played twice" is wrong.** The whole A section (upbeat to bar 8, beat 1) is played twice. Suggest: "the repeat sign stands inside bar 8, after the first beat: everything from the upbeat to here is played twice."
4. **p5 words: "four little runs climb up".** There are three (bars 16, 17, 18: G-A-B-C, B-C-D-E, D-E-F-G). The 'more' line itself lists three.

## Should fix (notes, to check against a second edition)
- **Bar 35, RH, last note:** scan prints D with no accidental after D sharp earlier in the bar, so by the bar rule it reads D sharp (makes sense: D sharp to E, over the F-A + D sharp augmented-sixth chord). Ours plays D natural and engraves a natural that is not in the scan.
- **Bar 44, LH, 2nd chord:** scan `G-B` with no accidental, at the same pitch as the G sharp 3 earlier in the bar, so by the rule it is G#3-B3. Ours prints a natural (G3). Either follow the scan, or note the edition choice in SOURCES.
- Otherwise all 73 bars plus the upbeat agree in pitch, rhythm, rests and hand (aes'' in bar 19 is correct; the per-bar listing calls it "G#5", which is only a MIDI label). Dynamics and articulation match the scan apart from the cresc.: mf/p/f, sf 35, sfp 44, the hairpins in 46-47, p 47, the fermatas in both hands in 52, poco f 52, legato 8 and 60. Our extra LH slurs in 10-11 don't change the sound.

## Facts and signs
- D minor at 33-35: 33-34 yes (B flat, C sharp, D-F). Bar 35 is the F-A (+D sharp) chord heading to E, not D minor. 45-47: 46-47 yes. Bar 45 is a falling sequence. The map tints a bar too much at each end. Minor issue.
- B "in G major" to bar 20: from bar 17 the F naturals (G7) mean we are already on C's dominant. Fine for kids. The 'more' line could say "bars 16-19 stand on G, leading home".
- p6 "bars 21-28 are the same notes as bars 1-8" and p13 "53-60 = 1-8": not quite. Bar 28 and bar 60 differ after beat 1. Say "21-27 and the first beat of 28".
- p14 "The tune's first chords come back, loud, as a goodbye" (bars 68-71): unsupported. They are new broken C chords and falling thirds, not the opening chords. Cut it, or say "the same pairs of notes as the tune's start, now going down".
- p9 cites "(#M6, 'A minor arpeggios bar 37')", but M6 holds no such text. KNOW 'Its plan' cites #M6 for "through D minor", but M6 does not mention D minor. Add a row (for example M9, "keys read from the notes").
- Card ranges: cadence plays bars 6-8 but says 7-8; arpeggio plays 36-37 but says 36-39; staccato plays bar 1 but says 1-2; scale says 16-19 (19 is the chromatic fall). These are small mismatches.
- Built page shows "((source list M6))", with doubled brackets.
- Historical facts (26 June 1788 entry and wording, Symphony 39 the same day, 40/41 dates, 1805, "facile", purpose unknown, 1756-1791, Classical 1750-1820) all match M1-M4 and P1. In the narration, "When did he sleep?" implies he composed both that day. The list only records entry, so the joke slightly overstates. The answer "His list does not say" keeps it honest.

## Read as a 7-year-old
- **"Chord" is used from the first line and never explained** (no card). Add: "A chord is a few notes played together."
- **"Bar" is never explained.** Add to the upbeat line: "Music is cut into small boxes called bars."
- Sharp card: "the very next key up" uses *key* for a piano key, while the Key card says *key* = home note. Use "the very next piano key up, black or white."
- p8 "Each pair of notes leans, then gets lighter." -> "In each pair, play the first note stronger. Play the second softer."
- p4 "It is the same shape, moved up to G." -> "It is the start of the tune again, but higher." The words "curly run" are a new metaphor; use "a fast run".
- p5 "slide down by the smallest steps: A, A flat, G, F sharp, F": five names and an unexplained flat. -> "At the top, the notes slide down by the smallest steps."
- KNOW 'Its style': "Classical music likes a clear tune, tidy phrases and clear keys." -> "Music from Mozart's time has clear tunes. They ask and answer."
- Classical card: drop "about 1750 to 1820" from the kid line (it belongs in the fold).
- p3 "The music has moved to a new home" contradicts the rondo idea that C is home. -> "The music is visiting a new key: G major."
- The rest pass (short, one idea each).

## The whole view
Partly. The A-B-A-C-A boxes and the light that moves while the music plays show the rondo shape at a glance, which the piece-by-piece part does not. But the key strip is a thin, pale band. A minor and D minor tints are nearly identical, and the repeat is a tick, not a visible second A. So "away and home" is not felt. To make it stronger:
- make the key colour the box fill itself, with stronger tints;
- draw the repeat as a loop arrow or a second A box;
- put a home mark on each A and have the light pulse on each return;
- add a "home!" prompt (from the narration game) when each A lights;
- move the bar-1 label out from under the playhead.

## Page sanity
No sideways scroll at 390 or 1280. No JS errors. Play/Stop/Slow are large. The inline term buttons are 19-27 px tall (below a 44 px tap target, acceptable inline). At 390, the "Pause" and "Coda" map labels nearly touch, and the "1" axis label is hidden under the playhead.

## Scores
Time-to-understanding 3/5 · Fun 4/5 · Facts 3/5 (two note errors, a missing cresc., three wrong statements).
