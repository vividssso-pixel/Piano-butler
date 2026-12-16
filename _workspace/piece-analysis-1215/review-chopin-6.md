# Review 6: Chopin, Nouvelle Étude No. 1 (held page), fresh reviewer, 16 Dec 2026

Checked: the page at 390 px (touch, mobile) and 1280 px, with screenshots read; real playback (pieces 3, 10 Slow, 12 at 390, 15, the whole study with the map, a term card's ▶); body.ly and notes.json against the scan at 2.2x and pixel zoom; model_chopin.py, scripts.py (the Chopin audio lines), SOURCES.md, ENCODING.md. No files edited.

## Blockers
None found. The notes, bar numbers and dated facts hold, and the playback timing is correct.

## Should fix
1. **Piece 3 (and every piece's note picture): the left hand is drawn at its pedalled length, not its written length.** mknotes.py stretches every left-hand note to the end of its Ped. span, so in the picture the left hand is a staircase of long overlapping bars. A child cannot count "left hand four" in piece 3, and in piece 2 ("rolls up and down") the falling half of each bar is hidden under the rising half. Fix: draw the roll from the written lengths (keep the pedal lengths for the sound only), or draw a short block at each onset.
2. **Top of the page: two orange Listen buttons, one after the other, with nearly the same label and time:** "Listen to the whole piece first (2:14)" and "Listen first (2:15)". A reader cannot tell which to press. Fix: rename the second to say what it is ("Listen to the Butler and Clara (2:15)"), or make it the secondary button.
3. **Tap targets at 390 px.** The inline term words "p" (10 px wide), "f" (6 px), "rf" (13 px) and "rit." (21 px) in pieces 1, 11, 12 and 14 are too small to tap. The 15 boxes in both maps are 16-29 × 34 px. Fix: pad the one-letter term buttons to about 32 px (e.g. min-width plus a negative margin), and make the map's box row taller.
4. **"Now the storm calms." (piece 13).** "Storm" is a new metaphor, which fun-rule-2026-12-15 does not allow ("comparisons only from her own metaphors or plain facts"). "A new colour … It sounds warmer" (piece 9) and "a journey away" (Its plan; What the whole shows) are borderline. Fix: "Now it gets calmer." and "Then it travels to other keys."
5. **Unsourced statements, while the footer says "nothing is guessed":**
   - The Andantino card says "a little faster than andante". No source row covers this, and the reading is disputed (some writers took andantino as slower). Fix: "At a gentle walking pace", or add a source.
   - The Romantic card says "about 1820 to 1900". P1 gives no dates for the Romantic period. Fix: add the dates to P1 from the cited article, or drop them.
6. **Fermata not heard (piece 15, the whole study).** The page says "Hold it: a pause sign", but HOLDS = [] and the last chord sounds 3.5 beats, shorter than written. ENCODING.md says the fermata was "left for the page's HOLDS", but HOLDS was never filled. Fix: HOLDS = [(bb(67), …)] as on the Mozart page.
7. **"Minor" has no card.** "F minor" appears in pieces 14 and 15, Its plan, the map legend and the Q&A. "Major" has a card, "minor" does not. Fix: add a Minor card (and link "F minor" once, in Its plan).

## Other points
- **D♭ major colour on the whole-piece map (bars 33-36).** C9 supports D♭ major at bar 33 only. Bars 34-36 add C♭ over the D♭ bass (a seventh chord leaning onward; body.ly bars 34-36). Either colour bar 33 alone or keep the span and say "D♭ major at bar 33" (the text already does). The D♭ colour #dfe1f4 is also hard to tell from the "on the way" grey #ecebf2 at 390 px.
- **Its plan (Know your piece): "Then a journey away, loud and restless."** Bars 22-40 are mostly soft (p, dolce). The loud part is 41-56. Fix: "Then a journey away. Then loud and restless."
- **Sentences over about 15 words in the main text:**
  - pieces_intro "Press ▶ to hear one: its bars light up…" (19 words).
  - whole_shows first sentence (32 words).
  - Q&A "A study trains a skill. This one trains three against four, and a smooth singing tune over a quiet left hand." (the second sentence is 17 words).
  - Split each.
- **Piece 7 and piece 12 words have no tappable terms.** "cresc., then dim." (piece 7) and "più f" (piece 12) are plain text, although the cards exist (chips below). Link them inline as elsewhere.
- **Card names:**
  - "Triplet (3 with a bracket)": this edition prints the 3 under an arc, not a bracket.
  - "Loud and soft: p · mf · f · pp": there is no mf in this piece.
  - "cresc. (crescendo)" and "cresc. · dim." are two cards for nearly the same thing.
- **Lead and intro say the same thing twice at the top:** "First we take it apart, piece by piece. Then we put it back together." and "We'll go through it piece by piece, then put it back together." Keep one.
- **At 390 px, while a 5-6-bar piece plays** (pieces 5, 11, 12, 14), the score strip is taller than the screen, so the moving line in the note picture is below the fold. A child can watch one or the other, not both. Acceptable, but consider a shorter row height for single-bar rows.
- **At 390 px the whole-map playhead line runs through the section labels** ("Toge|ther"). It is cosmetic.
- **Console:** /learn/pf.woff2 returns 404 on the local server (the same on the Bach and Mozart pages; probably present on the live site, worth one check). The Google Tag Manager request is blocked here, which is expected.
- **Score strips at 390 px:** readable but small (noteheads about 4 px). The ossia (bars 57-58) and the bass-clef change before bar 66 are visible. Piece 15 puts bar 67 alone on its own row, which looks odd but is correct.

## What I checked and found right
- **Playback timing.** On every piece tested, at 1280 and 390, the lit bar on the score and the line in the note picture were on the same beat, and the bar changed every 2.0 s (3.3-3.5 s with Slow, matching SLOW = 0.6). Piece 3 lit bars 9, 10, 11 and 12 in turn, and piece 10 Slow lit 37-40. Whole study: "Now: … bar 7" at about 14 s, and the map line at 10.3% (6.9/67). The card ▶ ("three against four") plays bar 9 and stops. Tapping map box 7 scrolls to piece 7.
- **Notes (body.ly against the scan):**
  - Bars checked: 1, 4, 5-7, 9, 10, 22-25 (LH zoomed), 27-29, 30-34 (LH low notes at pixel zoom: C2 in 30-32, D♭2 in 33-34), 37-39, 47-49, 57-59 and 64-67.
  - No wrong pitch, accidental, rhythm or hand found. Bar 25 LH is G2 D♮3 F3 G3 B♮3. Bar 39 RH is E♭5 D♮5 C♭6 B♭5 A♮5 A♭5. Bar 49 RH has A♮4 and E♮4. Bar 64 RH is D♭4 then G3 C4 E♮4. Bar 65 LH is F1/F2.
  - The pedal really is unbroken from bar 5 to bar 9.
- **Music facts on the page, against the scan:**
  - Hands alone 1-4 and 5-8; together from 9.
  - Three against four.
  - The left hand on C at the start of bars 17-20 and on F in bar 21. Low C (C2) in bars 29-32.
  - The pairs E♭F, D♭E♭, C D♭ in 22-24. The bar 1 figure a fifth higher at 25.
  - D♭ A♭ D♭ F in bar 33.
  - The highest note is C♭6, bar 39 only (notes.json, MIDI 83).
  - Dynamics and words at their bars: p 1, sempre legato 5, sempre legatissimo and cresc. 13, dim. 19, p 21, cresc. 25, dim. 27, p 29, cresc. 31, dolce 33, dim. 35, cresc. 37, f agitato 41, più cresc. 45, rf 49, più f 51, dim. 55, p 57, pp 58, rit. 62, lento and pp 66, fermata 67.
  - The last chord is F A♭ C.
- **Historical facts:** 1839, the Méthode des méthodes, Moscheles and Fétis, November 1840, Chopin's own method in sketches, 1810-1849 and Romantic all match C1-C3, C11 and P1. The audio lines match C1-C3 and C6-C8.
- **Maps:** the whole-piece map and the compact map show the plan as the text gives it (1-8, 9-21, 22-40, 41-56, 57-67). No label overlaps or truncation at 390 px (measured).

## Taste
- "It teaches each hand alone" and "The study is a lesson in its own shape" read Chopin's intent into the layout. It is a fair reading for a piece written for a Méthode, but it is an interpretation.
- "Hearing the hands apart first is what makes them easy to hear together": the house rules avoid "easy".

## Does seeing the pieces, then the whole, change how the piece is seen?
Yes, more than for most pieces. Taken piece by piece, the opening looks like a lesson: right hand, left hand, then both. The whole-piece map shows that this lesson order is also the shape of the music. A thin start grows into a long, smooth three-against-four line. It travels, warms into D♭, swells to the agitato at bar 41, then fades back to the bare F minor chord it came from. A reader who has heard bars 1-8 alone hears the later bars as the two opening threads woven together, which is the point of the study. The map would show this more strongly if its note picture let the four left-hand notes be seen (point 1).
