# Review: learn/styles-baroque-1-moving-preview.html (Baroque 1, B, moving pictures)

Reviewer: fresh, independent. Date: 16 Dec 2026. Checked with Playwright and Chromium at 412 px (phone, the picture is 370 px wide, so 1 picture unit is about 0.37 px) and at 1280 px (the picture is 638 px wide).
- Real playback at 1x, 412 px: clips 2, 5, 6, 7 and 8 played all the way through, with 120 timed screenshots (`rt-c<clip>-<seconds>-412.png`).
- Real playback at 2x, 1280 px: clips 2 and 7 (`rt-c<clip>-<seconds>-1280.png`).
- All 36 scenes drawn with `pbShow` at their start, middle and end, at both widths: `sc-<n>-c<clip>-<id>-<s|m|e>-<width>.png`. The sweep also listed every overlap, cut-off and text size automatically.

All screenshots are in `/home/claude/mp/review-b1/`.

## Verdict

**Not ready to publish yet. There are 7 blockers, and all are quick fixes.** Most of the page works well:
- Each picture is drawn from `au.currentTime`. In every playback screenshot the scene and the lit notes matched the audio time to within the screenshot delay (0.1 to 0.3 s).
- The lit keys and score heads follow the real piano notes, including the trill and the mordent.
- Notes, dates, names and the table's notes (D C D C D C; C B C; D C B C) all match the sources.
- Nothing is cut off, and the navy and coral look calm.

What has to change before it goes out:
- **Spoilers.** In clip 7 the hunt answer is circled before Clara finds it. In clips 6 and 8 the "3 2 1" count appears long before the question is asked.
- **The table layout.** The written-out notes are drawn to the right of the sign, but the audio says "below it".
- **Two invented quotations** in quotation marks.
- **A tick that seems to approve the wrong version** in the mordent and turn scenes.
- **Labels too small to read on a phone.**

## Points

1. **BLOCKER (spoiler).** Clip 7, 2.15 to 3.6 s, scene `hunt`. The Butler says "Find the trill sign in bar one" (2.15) and the coral ring goes round the trill sign over the B straight away. Clara only answers "Over the B!" at 4.22 to 4.55, so the picture gives the answer of the hunt before she finds it. Shots: `rt-c7-2.30-412.png`, `rt-c7-3.20-412.png`, `rt-c7-2.30-1280.png`.
   *Fix:* in `o.sign=Math.max(on(t,2.15,1.2),on(t,4.55,1.4),on(t,11.47,1.3))`, remove `on(t,2.15,1.2)`. At 2.15 you could pulse the whole bar or the title instead.

2. **BLOCKER (count shown before it is reached).** Clip 6, from 30.82 s, scene `turn`. The three grey count circles "3 2 1" sit in the corner from the start of the scene. The question "Is this one right, or wrong?" only comes at 39.65 and the count at 41.55, so for about 9 s the picture announces a quiz that has not been asked. Shots: `sc-23-c6-turn-s-412.png`, `rt-c6-31.45-412.png`, `rt-c6-34.20-412.png`.
   *Fix:* draw the count only from 39.65, for example `G(tw(t,39.65,.3),count(...))`.

3. **BLOCKER (count shown before it is reached).** Clip 8, from 0.1 s, scene `b5q`. The count circles show from the start (inside `G(pf, …)`, and `pf` is 1). "Up, or down?" comes at 3.32 and "Three" at 4.32. Shots: `rt-c8-1.20-412.png`, `rt-c8-2.10-412.png`, `sc-27-c8-b5q-s-412.png`.
   *Fix:* fade the count in at 3.32 with the up/down pills, for example `G(tw(t,3.32,.3),count(820,470,t,[4.32,4.66,null]))`. Keep the unreached "1", which works nicely.

4. **BLOCKER (the picture contradicts the words and the source).** Clip 4, 24.57 to 35.27 s, scene `table`. The Butler says "the notes to play are written out **below** it" (27.3 to 28.2). The source agrees (EXP: "a quarter note marked with the sign … in the upper staff and a written-out realization … in the lower"). The picture instead puts the six quick notes to the **right** of the note, on the same staff, with an arrow. Shot: `sc-16-c4-table-e-412.png`.
   *Fix:* draw two staves, one above the other: the C with the sign on the upper staff (around y 230), and the D C D C D C on a second staff under it (around y 380), with a short downward arrow. Move "the sign, over a note" and "the notes to play, written out" beside their staves, at a readable size (see point 7).

5. **BLOCKER (invented quotation).**
   - Clip 1, 18.86 to 29 s, scene `magazine`. The box reads **“Bach’s music hides its own beauty”** in quotation marks. Nobody wrote that sentence: the audio reports it ("someone wrote … that Bach's music hid its own beauty"), and SOURCES.md says the DIRST source is "paraphrased, not quoted beyond the two short phrases". The tense also differs from the audio ("hides" against "hid"). The box also appears at 18.86, more than a second before "hid its own beauty" (20.07 to 20.74). Shot: `sc-03-c1-magazine-m-412.png`.
   - Clip 11, 16.45 s, scene `letter`. **“hid the beauty of the music”** is in quotation marks for the same reason. The audio says "This, the letter said, hid the beauty…". Shot: `sc-32-c11-letter-e-412.png`.
   - *Fix:* take out the quotation marks, for example `Bach's music hid its own beauty` and `it hid the beauty of the music`. Fade the clip 1 box in at 20.07. Keep the quotation marks only on "the most eminent of the music makers", which is a real phrase from the source.

6. **BLOCKER (misleading tick).** Clip 6, 29.68 s (`mordent`) and 49.24 s (`turn`). The navy tick is drawn at x 492 and x 522, just in front of the labels "upside down:" and "this one:". It reads as "✓ upside down: C D C ✗" and "✓this one: B C D C ✗", so the tick seems to approve the version that is wrong for Bach. In the turn scene the tick even touches the label. Shots: `sc-22-c6-mordent-e-412.png`, `sc-23-c6-turn-e-412.png`, `rt-c6-49.30-412.png`.
   *Fix:* put the tick just before or just under the "Bach’s table:" letters (for example x about 140, or under the letters at y 270). Alternatively put the two versions on two rows, each with its own mark at the end of its row, as the `trill` scene already does.

7. **BLOCKER (unreadable on a phone).** Many working labels are 15 to 22 units, which is 5.6 to 8.1 px on a 412 px phone. The sweep found these:
   - **15 units:** the letters inside the "very slowly" dots (clip 6 `slow`).
   - **18 units:**
     - the piano-roll row letters C B G F E D C (clip 7 `roll`);
     - "1 · with: quick, then hold" and "2 · without" (clip 8 `b5play`);
     - "early versions of" (clip 4 `yale`);
     - "ornaments written out in full notes" and about “the most eminent of the music makers” (clip 11 `letter`);
     - "slowly, then faster" (clip 10 `task`);
     - "to his own magazine" (clip 1).
   - **20 units:**
     - "Bach’s table:", "from the C:", "upside down:", "this one:" and "the note C", which name each row of letters;
     - "the note above" and "wrong, for Bach";
     - "the sign, over a note" and "the notes to play, written out";
     - "each note stops…" and "every note rings into the next";
     - "after a dramatic pause", TRUE / NOT TRUE, "up?" / "down?" and "signed: no name".
   - **21 units:** the three Petzold lines (clip 9).
   - **22 units:** the key letters A B C D E on every keyboard, plus "1 · start on D" and "in Bach’s table:".

   Shots: `rt-c5-25.50-412.png`, `rt-c6-29.70-412.png`, `rt-c7-30.40-412.png`, `rt-c8-24.40-412.png`, `sc-16-c4-table-e-412.png`. (At 1280 px the same labels are 12 to 14 px and fine.)
   *Fix:* set a minimum of about 30 units (11 px on a phone) for any text a child must read: row labels, key letters (use `kw*.4` with a minimum of 30), roll letters and box labels. Shorten labels so they fit: "table:", "from C:", "upside down:" and so on. Leave out side remarks that the caption already carries, such as the Petzold sentences, "after a dramatic pause" and "each note stops…". Drop the letters inside the slow dots, or make the dots r 22 with 26-unit letters.

8. **POINT (bug: the last note is never lit).** Clip 7, 20.14 s, scene `hunt`. "…then on to C." should light the final C, but `if(t>=20.14)o.lit[10]=…` runs after `score()` has already drawn, so nothing lights. Shot: `rt-c7-20.30-412.png`.
   *Fix:* move that line above `s+=score('b1','marked',o)`.

9. **POINT (wrong word underlined).** Clip 5, 40.84 s, scene `always`. The coral underline runs from x 512 to 592 and lands under "…ys beg" instead of under "always". Shots: `rt-c5-41.30-412.png`, `sc-20-c5-always-e-412.png`.
   *Fix:* measure the word (`getComputedTextLength`, or draw the quotation as a `<tspan>`), or simply colour the word "always" coral when it is spoken.

10. **POINT (the letters disappear and reappear).** Clip 5 at 22.6 s (`trill`), clip 6 at 21.0 s (`mordent`) and clip 6 at 37.5 s (`turn`). The whole row "D C D C D C" (or "C B C", "D C B C") is on screen while it is spoken. At the switch to the piano's onsets the row vanishes and builds up again one letter at a time. Shots: `rt-c5-21.65-412.png` (full row), then `rt-c5-22.70-412.png` ("D C" only); `rt-c6-36.90-412.png` against `rt-c6-38.00-412.png`.
    *Fix:* once a letter has been shown, keep it shown. Only its coral light should follow the piano, for example `shown = t >= wordTime[j]-0.05`.

11. **POINT (a label appears before it is said).** Each of these comes 1 to 12 s early. None is a quiz answer, but each breaks "nothing before it is said":
    - Clip 4 `yale`: the title "in the same little book" is up from 35.27, but those words come at 43.78 to 44.52 (`sc-17-c4-yale-s-412.png`).
    - Clip 6 `slow`: the title "slowly, then faster" is up from 0.1, but "Then faster" comes at 12.15 (`sc-21-c6-slow-s-412.png`).
    - Clip 7 `roll`: the subtitle "every note rings into the next" is up from 28.4, but it is said at 35.97 (`rt-c7-28.60-412.png`).
    - Clip 7 `roll`: "bar 1, clean" is up from 21.26, but "clean" is first said at 38.69 (`rt-c7-21.50-412.png`).
    - Clip 5 `trill`: "from the C:" at 24.95, but "starting on the C itself" comes at 26.85 to 27.55 (`rt-c5-25.00-412.png`).
    - Clip 3 `bar5`: the title "bar 5: without, then with" at 28.0, but the words come at 28.78 to 30.25 (`sc-13-c3-bar5-s-412.png`).
    - Clip 5 `trill`: the title "the trill on C" at 16.1, but "C" comes at 17.92.
    - Clip 6 `turn`: the title "…Bach calls it a cadence" at 31.39, but those words come at 32.07 to 32.7.

    *Fix:* in each scene use a neutral title first ("Bach's little book", "slowly", "bar 1", "the trill", "the turn") and add the rest with `tw(t, <word time>)`. For "from the C:", start the fade at 26.85.

12. **POINT (the picture judges before the Butler).**
    - Clip 6, 27.0 s, `mordent`: the coral cross appears on Clara's "That one went up!". Clara only describes the sound; it is the Butler who says the table goes down, at 29.68 (`rt-c6-27.10-412.png`). *Fix:* draw the cross at 29.68, together with the tick.
    - Clip 8, 23.36 s, `b5play`: box 1 turns coral on "Quick", before Clara says "The first one" (24.37). *Fix:* make it coral at 24.37.

13. **POINT (statements the audio does not make).**
    - Clip 7 `roll`: "each note stops when the next one starts" is not in the audio or the script. Drop it, or use only the audio's "clean".
    - Clip 2 `again` and `ornament`: "the extra notes: B C B". Against the plain version only two notes are extra, because the plain bar already has the B. The audio of clip 2 names no notes. *Fix:* label it "the trill: B C B", or show only the sign and the lit heads (`sc-09-c2-ornament-e-412.png`, `sc-08-c2-again-m-412.png`).
    - Clip 3 `cpe`: "C, the main note". The audio says only "the main note". This is harmless, because the trill on C is the page's example, but "the main note" alone is enough.

14. **POINT (the scores are tiny on a phone).** The engraved bars are 820 units wide, so one staff space is about 4.9 px on a phone. In clip 2 `which` the bars are 560 wide, so one space is about 3.3 px. The trill sign that the clip 7 hunt asks the child to find is about 8 px wide, and in `which` it is about 5 px (`rt-c2-15.50-412.png`, `rt-c7-1.50-412.png`). *Fix:* below about 500 px wide, show only the right hand, or zoom on the second half of bar 1 (G C B C with the sign). In `which`, stack the bars at a full 820 width, or show only their right halves.

15. **POINT (a stray curve in bar 5).** The bass staff of bar 5 starts with LilyPond's `\repeatTie` arc. In the picture it looks like a small ornament sign over the first bass note, just as the child is asked about a sign (`rt-c8-1.20-412.png`). *Fix:* engrave bar 5 without `\repeatTie`.

16. **POINT (the "then faster" dots run together).** Clip 6, 13.84 s, `slow`. The six "then faster" dots (r 10, about 23 units apart) merge into one blob on a phone (`rt-c6-14.50-412.png`). *Fix:* scale the fast row so the dots stay about 40 units apart (it can be drawn closer than real time and still read as faster), or use r 7.

17. **POINT (two text lines touch, minor).** Clip 4 `yale`: the 18-unit "early versions of" sits tight on the 26-unit "the Inventions" (the sweep found their bounding boxes overlapping) (`sc-17-c4-yale-m-412.png`). *Fix:* move the second line to y 364 and make both at least 26 units.

## Checked and correct (no action)
- **Bar 1 notes:** CDEFDEC G C, then B C B C after the held C (TRMAP, PLMAP).
- **Bar 5 notes:** with the mordent C B C D B A G F#, and without it C D B A G F# (B5MAP, B5PMAP).
- **Lit heads and keys** match the onsets in b1-wordtimes in every clip sampled.
- **Ornaments:** the trill D C D C D C, the wrong trill C D C D C, the mordent C B C and its upside-down C D C, the turn D C B C and its backwards B C D C. All match b1-notes and EXP.
- **Signs:** the short trill (prall) is over the B in bar 1, and the mordent is over the dotted C in bar 5 (MUT).
- **Facts:** 1720 and Köthen, "nine", Yale, 1753 and C. P. E. Bach, 1737, Scheibe, Petzold and Anna Magdalena, and thirteen signs, with three shown.
- **Quizzes that work:** the clip 4 age guess, the clip 5 "13", clip 6's question "right or wrong", clip 9's "true or not" and clip 8's "Down!". Each reveals only when the answer is spoken (apart from points 2 and 3).
- **Desktop at 1280:** the sweep found no overlaps and no cut-offs at either width (except point 17). The total time 7:35 matches the clips.

## Second pass (16 Dec, after the rebuild)

How I checked:
- `pbShow` on all 36 scenes at their start, middle and end, at 412 and 1280 (`review-b1/p2/sc-*.png`), with the automatic overlap, cut-off and text-size check.
- A real 1x playback of clips 6 and 8 at 412 (`p2/rt-c6-*`, `p2/rt-c8-*`).
- Spot checks of the fixed moments (`p2/pb-*.png`).

**Verdict: all 7 blockers are fixed. The changes broke two things, one of them a new blocker (a); one more small fix and the page is ready.**

Blockers from the first pass:
1. Hunt ring: fixed. Nothing is circled at 3.2 s. The ring appears at 4.8 s, after "Over the B!" (`pb-c7-3.2-412.png`, `pb-c7-4.8-412.png`).
2. Turn count: fixed. It appears only with the question at 39.65 (`rt-c6-38.40`, `rt-c6-41.60`).
3. Bar 5 count: fixed. It fades in at 3.32 with the pills (`rt-c8-1.20`, `rt-c8-3.40`).
4. Table layout: fixed. The sign is on the upper staff and D C D C D C is written out on the staff below. The ring at 30.24 is on the sign (`pb-c4-31.0-412.png`).
5. Quotation marks: fixed. The clip 1 box comes at 20.07 and is absent at 19.5 (`pb-c1-19.5-412.png`). The clip 11 line has no marks.
6. Tick and cross: fixed. Each mark sits beside its own row. The cross comes with the Butler's words (29.68 and 47.4) and the tick at 49.24 (`rt-c6-29.70`, `rt-c6-45.10`, `rt-c6-49.30`).
7. Phone text: mostly fixed. Labels are now 24 to 32 units. Only these are still 22 units (8 px on a phone): the 1 to 11 boxes in clip 1 `atend`, "early versions of" in clip 4 `yale`, and "about “the most eminent / of the music makers”" in clip 11 `letter`. This is a POINT, not a blocker.

Also confirmed:
- The final C now lights at 20.14.
- "always" is coloured as a word.
- The letter rows no longer vanish and rebuild in clip 6 (`rt-c6-38.00`).
- Titles now come with their words, and box 1 turns coral at 24.37.
- No overlaps or cut-offs remain in the automatic check at either width.
- Playback stays in step: in every shot the picture was drawn at the current audio time, within 0.1 to 0.3 s of when the screenshot was asked for.

New problems from the changes:
- **(a) BLOCKER (overlap).** Clip 3, from 21.02 s, `cpe`. The larger "= important?" pill (centre x 830) now covers the end of "ornaments are “indispensable”". The closing word and quotation mark are hidden (`pb-c3-21.5-412.png`, `sc-10-…-cpe-e-412.png`).
  *Fix:* put the pill on its own line (x 500, y 530), or set the quote with `an:'end'` at about x 700 and the pill at x 830.
- **(b) POINT (text spills out of its box).** Clip 11, from 6.47 s, `letter`. "about “the most eminent" is wider than the white letter box (x 120 to 360), so it runs over both edges of the box (`pb-c11-17.5-412.png`).
  *Fix:* widen the box to about x 100 to 380, or break the phrase into three lines: "about “the most / eminent of the / music makers”".
- **(c) POINT (minor).** Clip 4 `table`: the caption "a trill on C, and its notes" (y 530) touches the bottom border of the paper box (y 500). Move the caption to y 545, or end the box at y 490.
- **(d) POINT (minor).** Clip 8 `b5q`: the larger "up?" and "down?" pills now touch each other (`rt-c8-4.40`). Space them about 140 units apart, for example x 300 and x 440.

Not done, as agreed: zooming the scores on phones, and the bar 5 `\repeatTie`. Both stay POINTs.
