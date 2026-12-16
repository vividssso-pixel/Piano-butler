# Final review: Clair de lune and Mozart Rondo analysis pages (fresh reviewer, 16 Dec)

Files read: analysis/debussy-clair-de-lune.html, analysis/mozart-rondo-sonata-c-major-k545.html, both -practice.html pages, the 390 px shots.

## Checks

1. **Page order: PASS (Debussy), PASS with a note (Mozart).**
   - Debussy: h1, compact map (#tmap), Listen first, Know your piece, Rhythm: how to count it (4 grids), Piece by piece (19 pieces, all 19 with "↑ Rhythm: how to count it" to #rhythm), The whole piece with "What the whole shows", Practise it, then "Every word on this page" and "Check yourself", then Sources at the foot.
   - Mozart: the same, with no Rhythm section and no rhythm links in its 14 pieces. Its pieces also have no one-line summary under the title, which the Debussy pieces have.
   - Both pages put "Every word on this page" and "Check yourself" between Practise it and Sources. That differs from the order in the brief, but Sources is still last.
2. **No internal text: FAIL (two small items).**
   - Passes: no M1/C8/D7-style citations (the only hits are SVG paths "M2", "M38" and the sample name "C7"), no "Director", "TODO", "Suggested count", exam board, student name, time or fee in any of the 4 files. "pend" is only a JSON key, and `.todo` is an unused CSS class.
   - Debussy JS comment: `/* the count line: her words (counting.md), one under each cell, lit in time; none until they exist */`.
   - Mozart card sources: "Piano Butler Learn, S1 (major scales)", "Piano Butler Learn, S1" and "Piano Butler Learn, S2 (minor scales)". S1 and S2 are internal codes, and a reader sees them in "More detail".
3. **Counting: PASS.** The exact sentence "Slowly, count every small beat. At speed, count the three big beats." appears under every grid. The slow grids count 1-9 (with "·" for the half cells in r3/r4). Fast counts 1 + a 2 + a 3 + a, with the duplet's second note on "+", halfway. No '&' is used as a count on any page. The "How to count" box states it too.
4. **Rolled chords: PASS.** The "rolled" card is named "Rolled chord (arpeggiato)" with the exact kid sentence (it is also in piece 7's text). In the JSON, beats 72, 74, 75 and 77 (both hands), 164 and 170 (left hand) and 213 (both hands) carry increasing offsets, 0.04 a note from the lowest pitch up, inside each hand. The lowest note has no 6th field (0). Beats 164 and 170 right hand are not rolled, which matches the card ("55 and 57 (left hand)").
5. **Ties: PASS.** Bar 33 right hand G♭5 (78) is one note, [96.0, 1.5], with no note-on at 97. All 115 ties in ties-clair.txt were checked against the JSON: each is one note held to the tie's end, with no re-strike at its end. 15 same-pitch overlaps remain (for example F5 at 37 for 2 beats against F5 at 38.5; D♭3 at 27 against D♭3 at 27.333; G♭5 at 62 against 62.5). None of them falls at a tie end, so they look like two voices sharing a pitch. Spot-check bars 10, 12, 13 and 21 by ear if they sound like a doubled strike. Mozart: 0 overlaps, 0 ties.
6. **Sources: FAIL.** Wikipedia is never named.
   - Debussy: 8 cards cite "Piano Butler Learn (…)" (compound, dottedbeat, tie, syncopation, chord, rubato, pedal, keysig, coda), but the Sources list does not name Piano Butler Learn.
   - Debussy piece 6's More detail: "Schirmer prints them as duplets". There is no Schirmer edition in Sources.
   - Debussy score note: "a public-domain encoding of it (Mutopia)" and "a second public-domain source". Neither is in Sources.
   - Mozart: cards cite "Piano Butler Learn, S1/S2", "Handbook dictionary (semiquaver)", "Piano Butler app" (chromatic) and "Piano Butler sheet 'Signs'". Sources lists only the named reference sheets.
   - Facts with no fitting source:
     - Mozart "alberti": "Named after Domenico Alberti, who used it a lot." It is sourced only to "bars 8-11 and 60-67 of the 1878 score".
     - Debussy "consordina": "(many pianists take it as the soft pedal)". It is sourced only to the first edition.
     - Debussy "temporubato": "'robbed time'". The etymology is sourced only to the first edition.
     - Mozart Know, "Its style": "Mozart lived in the Classical time of music…". Its More detail cites only "(the 1878 edition)"; the "periods of music" sheet would fit.
     - Mozart Know, "At the piano": "Allegretto: fairly fast, a little slower than allegro." It has no source in its More detail.
7. **Plain language: PASS, with a few spots.**
   - Debussy piece 11: "Four sharps can mean C-sharp minor or E major. The music moves between such colours here." This is abstract for a 7-year-old.
   - Debussy piece 5: "a rest and a chord, two even steps in the time of three".
   - Mozart Listen first: its part 1 is also called "Listen first" ("1. Listen first · 0:45").
   - The sentence "Say 'and' for +. The word to say lights up." is printed 4 times, under every grid, as well as in the "How to count" box.
8. **Screenshots: PASS (with a caveat).**
   - No overlap or sideways page overflow in what the shots cover. The grids scroll inside their own box by design.
   - Caveat: both full-page shots loop back to the page top (Debussy after piece 2, at about y 7,600; Mozart after piece 5). So pieces 3-19, the whole map and Sources on Debussy, and pieces 6-14 onward on Mozart, are NOT covered by the shots. The roll-bar25 and tie-bar33 shots cover Debussy pieces 7 and 9: clean.
   - Mozart "Its plan": the line "…then an ending, the coda ." leaves the full stop alone on the next line (there is a space before the full stop).

## Must fix
- Debussy JS comment "her words (counting.md)": reword it, for example "the count words, one under each cell, lit in time".
- Mozart card sources "Piano Butler Learn, S1 (major scales)", "Piano Butler Learn, S1" and "Piano Butler Learn, S2 (minor scales)": drop S1 and S2.
- Name every cited source in the Sources lists:
  - Debussy: add "Piano Butler Learn", the Schirmer edition (or drop "Schirmer prints them as duplets") and Mutopia (plus the "second public-domain source" by name).
  - Mozart: add Piano Butler Learn, the Handbook dictionary and the Piano Butler app, or point those cards to the reference sheets that are listed.
- Mozart alberti "Named after Domenico Alberti, who used it a lot.": source it or cut it.
- Debussy consordina "(many pianists take it as the soft pedal)": source it or cut it.

## Could fix
- Debussy temporubato "'robbed time'": give the etymology a source.
- Mozart "Its style" and "At the piano" More detail: cite the "The periods of music" and "Words for how to play" sheets.
- Mozart "the coda ." has a space before the full stop, which orphans it on its own line.
- Mozart Listen part "1. Listen first": rename it.
- Debussy piece 11: simplify "The music moves between such colours here."
- The rhythm instruction under each grid repeats the "How to count" box: keep it once, or keep only "The word to say lights up."
- The Mozart pieces have no one-line summary under their titles, unlike Debussy.
- Debussy Know More detail says "a C♯ minor key signature", while piece 11 says "C-sharp minor or E major": make them match.
- Re-take both full-page shots; the current ones loop, so the lower halves were not checked visually.
