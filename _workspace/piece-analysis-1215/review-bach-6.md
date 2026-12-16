# Review 6: Bach, Fantasia in C minor BWV 906 (held page), fresh reviewer, 16 Dec 2026

How I checked: I loaded the page in Playwright at 390 px (touch, mobile) and at 1280 px, took full-page screenshots and looked at them. I used real playback: piece 1 at normal speed, piece 5 on Slow, and the whole piece from map0 for about 4.5 minutes. I wrapped `AudioBufferSourceNode.start` to log when each note was scheduled, and compared that with the lit bar, the playhead and the moving line in the note picture. I tapped the map, a term card and the card's ▶. For the notes, I cut bars out of `score-pages/bach-*.png` with PIL and enlarged them 3-5x. For two doubtful notes I also read the pixel rows. I checked 1, 6, 8, 13, 16, 17, 18, 25, 28, 33, 37 and 40 against `bach/body.ly`. I changed no files.

## Blockers

1. **Both maps: the A/B row is in the wrong order** (compact map `#map0` at the top, and the whole-piece map). The buttons come out as A(0-64) A(64-128) B(128-196) **B(224-292) A(196-224)** A(292-320). That reads as "A A B B A A". You actually hear A A B A' B A'. The piece row under it (1-5, 1-5, 6-14, 6-14) is correct, and so is the colour row on the big map. So the top row disagrees with the two rows beside it.
   - What this does during playback (seen, screenshots `whole_d`/`whole_e`): at 3:05 (bar 34, the return) the playhead crosses the box labelled **B**, while the lit **A** sits further right. At 3:35 (second time through bar 19) the lit B box is to the left of the playhead.
   - This is the one picture of "two halves, each played twice; home at bar 34", and right now it shows the plan wrongly.
   - Fix: output the section buttons sorted by `data-s` (HEARD order), not grouped by section. `mlight` indexes `D.sections[si]` by DOM position, so `D.sections` must follow the same order (check the "Now:" line afterwards).
2. **Bar 1's notes are wrong in piece 1 "More detail" and in SOURCES B9.** Both say bar 1 opens "A♭ G E♭, C G E♭, C". The scan has **C G E♭, C G E♭, C** (high C on two ledger lines). `body.ly` is right (`c''' g'' ees''`). Fix in model_bach.py p1 `more` and in SOURCES.md B9.
3. **Bar 6 has a wrong pitch** (body.ly line 10, beat 3, the third note of the group `f''( e'') aes''`). The scan has **g''**: in the space above the staff, with no ledger line. In the pixel rows the head is centred at y≈666, the top line is at 671, and there is no line wider than the notehead. Compare bar 5's a'' at the same place, which has a 14-px ledger line at y 662-663.
   - It is also a sequence: bar 5 goes g''(f'') a''; bar 6 is the same a step lower, f''(e'') g''.
   - Fix: `f''( e'') g''`. Then rebuild midi/notes.json and the audio for pieces 2 and the whole.
4. **Piece 13 calls the wrong sign a trill.** It says "Bar 37 has two signs together: a [trill] and a [turn], ∞". More detail says "a trill and a turn sign". In the scan, the sign beside the turn over c''8. is a **mordent** with (♮): zigzag with a vertical stroke. ENCODING.md agrees (`\mor`). The trill in bar 37 is the hooked one on beat 2, and it has no bracket.
   - Fix: "a short shake (mordent) and a turn", and add a mordent card (it exists in terms.py).
   - The "∞" is also the wrong symbol. The turn is ∽, which is what the card itself says.

## Other points (music and facts)

5. **No mordent card anywhere, though mordents are printed in bars 1, 2, 4, 5, 34, 35 and 37.** The text treats them as trills:
   - piece 1: "The wiggly signs over some notes are trills" (the left-hand signs in bars 1-2 are mordents);
   - the bracket card's "In this piece" says "Under the **trills** in the left hand of bars 1, 2 and 4". Those are mordents.
   - Fix: add `mordent` to piece 1's and piece 13's terms; change the bracket card to "under the mordents…".
6. **The bracket card's title "…under a sign" is wrong for bar 8.** There the (♮) is printed **above** the trill sign. Piece 3's own More detail says "over", correctly. Retitle the card "Small accidental in brackets by a sign", or say that bar 8 is the exception.
7. **The trill card says "In this piece: Bars 1-2…".** The bar 1-2 signs belong to the hooked-trill card. Say "Bar 8 (long); bars 13, 15 (short)", or similar. Piece 6 (bars 17-18) shows the plain Trill chip; the hooked-trill chip fits there.
8. **Piece 3, "Underneath, the left hand keeps running."** In bar 8 the left hand repeats F♯ eight times and runs only in beats 3-4. Under the trill, the **right hand itself** plays repeated Cs: two voices in one hand, which is the real difficulty of the bar. Fix: "Under the shake, the same hand taps a low C again and again; the left hand repeats F♯."
9. **Piece 2, "The left hand leaps: a low note, then up high."** In bars 5-6 the left hand climbs a fast broken chord (C E♭ G C E♭ G, from low C up two octaves). It does not leap. Fix: "The left hand climbs fast, from low to high."
10. **Piece 2, "They change the colour, bar by bar."** This is a metaphor a 7-year-old won't follow, and the notes in scripts.py ask for no new metaphors. Fix: "They make the music sound new in every bar."
11. **Piece 9, bars 25-27: probably a hand crossing, and the page doesn't say so.**
    - The page says "The running notes move down to the left hand". notes.json gives the bass quavers (A♮, at 1.5 and 2, B♭, at 3.5 and 4) to the left hand.
    - But those quavers alternate exactly with the right-hand chords (chord 1, bass 1.5 and 2, chord 2.5 and 3, bass 3.5 and 4, chord 4.5). Under them the triplets run G♭-E♭' without a break. One hand cannot play A2 against a run up to E♭4.
    - This is the mirror of bars 9-12: here the **right** hand most likely crosses down to play the bass.
    - Fix: check this against a fingered edition. If it holds, say so on the page, in the "Where do the hands cross?" answer, and in the hand colours of the note picture.
12. **Piece 10, "They take turns with short runs."** In bars 29-30 both hands start their triplets together on beat 1.5 (the left hand f' a♭' c'' under the right hand's (r) g' a♭'), so they overlap rather than take turns. Fix: "Their quick notes weave together."
13. **Piece 13, "Bar 36 tumbles down."** Bar 36 falls, climbs back up and falls again; the note picture shows a V shape. Fix: "Bar 36 tumbles down, climbs, and tumbles again."
14. **Piece 8's title "More turns"** collides with the ornament called a turn (a card on the same page). Rename it "More taking turns", or "Long notes and runs".
15. **A claim that no source supports.**
    - "Its style": "That was the style of his sons' music, **not his usual one**". Piece 4's More detail adds "not Bach's usual style (#B4, #B6)".
    - B4 says only that triplets and hand crossings were features of the sons' music. B6 says nothing about Bach's usual style.
    - Fix: drop "not his usual one", or add a source.
16. **Two more claims with no SOURCES row.**
    - The bracket kid text: "a hint from the editor, not from Bach". It is not in B13. It is probably right for BGA's brackets, but add a source or soften it to "printed small, in brackets".
    - The hooked-trill realisation (the card cites "EXP Doppelt-Cadence"; that is not in this page's SOURCES.md rows).
17. **The "acc" card's "bar 4 has many"** is weak: bar 4 has three or four accidentals, while bars 5-6 are full of them. Use "Everywhere; bars 5-6 have many".
18. **Every other fact I checked holds**, from the scan or from SOURCES rows B1-B14 and P1. Checked:
    - bar 16 ending on G, the repeat signs at 16 and 40, bar 17 from G, bars 34-35 = 1-2;
    - the treble clef in the left hand from bar 28's last beat to bar 32 (the clef stands right before the left hand's c');
    - rests in bar 32, the rest in bar 33, slurs in bar 38, the final C;
    - 1685-1750, 1726-1731, ~1738 with the fugue, "per il Cembalo", Forkel 1802, Schulenberg.

## Notes spot-check (body.ly against the scan)

- Read and matching for pitch, accidental, rhythm and hand: bars **1, 8, 13, 16, 17, 18, 25, 28, 33, 37, 40**. Bar 28's left-hand e♭ was checked by pixel rows.
- **Wrong: bar 6, a♭'' should be g''** (blocker 3).
- Bar 37: as ENCODING.md describes. Our engraving prints the turn on the same note as the mordent, while BGA places it slightly later (a delayed turn). Print only, no effect on the sound.
- Doubts already in ENCODING.md (bars 17-18 chord tops) look plausible at 3x. I could not settle them better than the encoder did.
- Hands: see point 11 (bars 25-27).

## Plain words (main text, read aloud to a 7-year-old)

19. **Main-text sentences over about 15 words:**
    - pieces intro "Press ▶ to hear one: its bars light up…" (20 words);
    - map note "The score has 40 bars, but you hear 80…" (22);
    - "What the whole shows": "It starts the piece in C minor, starts the second half from G, and brings…" (24);
    - Check yourself "Underneath is a clear plan…" (17);
    - piece 4 "The left hand plays a low note, then jumps over…" (16).
    - Split each in two.
20. **Words with no card where they are used:**
    - "keys" in piece 8 (a `key` card exists; link it);
    - "phrase" in the cadence card;
    - "a question" on bar 16 is fine, but the cadence card is only a chip, not linked in the sentence.
21. The top of the page says the same thing twice. Lead: "First we take it apart, piece by piece. Then we put it back together." The very next line: "We'll go through it piece by piece, then put it back together." Cut the second.
22. **Two buttons both say "…first"** ("Listen to the whole piece first (4:51)" and "Listen first (2:22)"), stacked one above the other. A parent won't know which to press. Rename one, e.g. "Hear the whole piece (4:51)" and "The Butler and Clara: listen first (2:22)".
23. "Slur or tie" (the tie card) and "Curved line (slur)" both appear in the word list. Name the tie card "Tie".

## Maps at 390 px

24. **Compact-map piece boxes are 9-15 px wide.** "12" and "13" are cut to "1:" (both passes, both maps). The final A boxes are 30 px wide.
    - Taps do reach the right piece: I checked pcs 25 → p12, sec 3 → p6, sec 4 → p12.
    - But the targets are far below 44 px.
    - Fix: at narrow widths, drop the digits for boxes under ~16 px (or show every other one), or make the row taller and use smaller digits.
25. **On the big map, the "Home" marker appears only at the first bar 34.** "What the whole shows" says "you hear the way home twice", so add the second Home at heard beat 292. "Repeat" also appears once only, which is fine.
26. **The keys row of the big map is correct** (pink, grey, pink, grey, pink, grey, pink in heard order). Once blocker 1 is fixed, the three rows will agree.

## The experience

27. **Playback sync is good.**
    - Piece 1 at normal speed: the lit bar changes at 3.64 s per bar, as expected at crotchet = 66. The strip playhead and the note picture's line move together.
    - Piece 5 on Slow (×0.6): the bar changes at about 6.1 s, as expected.
    - Whole piece: the lit piece box matches the heard bar at every sample (0:05, 1:02, 2:05, 3:05, 3:35, 4:35). Only the section box is wrong (blocker 1).
28. **Term card:** it opens as a bottom sheet, and "▶ Hear it in the piece" plays (47 notes started). It turns into "Stop" during playback.
    - The card hides the score, and nothing on screen shows which bars are sounding (the trill card plays bar 8 while piece 1's score is behind it).
    - Optional: name the bar on the button: "▶ Hear it (bar 8)".
29. The score strips at 390 px (one bar per row) are readable. The densest bars come out small, though still legible: 23-24 and 33.
30. Console: `../learn/pf.woff2` gives a 404 on this local server, so the heading font falls back. Check that the file exists on the live site. Analytics is blocked here, which is expected.

## Taste questions (not errors)

- Calling the return "A" is a little generous: bars 34-40 repeat only bars 1-2 and then end differently. "A′" or "Home" would be more truthful.
- The section letters A/B have no key on the compact map. A child sees letters with no meaning until they scroll down.
- "Use little or no pedal" is sound advice, but nothing on the page supports it. "(our advice)" would match how the tempo is labelled.

## Does seeing the pieces, then the whole, change how a reader sees this piece?

Yes, and more than for most pieces, because the "fantasia" title leads you to expect something free. Piece by piece, the reader meets one gesture, the falling C-G-E♭ shape, in bars 1-3. They meet it again from G at bar 17, and back home at bar 34. In between come runs, crossings and a stretch in the treble clef. The whole-piece view then shows these were not wanderings: two repeated halves, with the falling shape marking each start and the return. That turns "it sounds made up" into "it sounds made up but is built". But this only works if the map shows the order truthfully. With the current A A B B A A row, the map suggests the return comes after both B passes, which hides the plan's best point: you go home twice. Fix blocker 1 and the payoff is there.
