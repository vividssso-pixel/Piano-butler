# Review of p40 + p41 (build L42): ear training, "listen and choose"

Fresh reviewer, 24 Dec 2026. Nothing was changed. Sound was judged by recording every note and click the pages schedule (scripts `/root/t/rv-*.js`, pictures `/root/t/shots/rv-*.png`). The syllabus PDF is not in this workspace, so "what the exam asks" is checked only against each page's own "In the exam" line.

## Clear problems
1. **Grade 3 clap test: the count-in answers "Two or three beats in a bar?"** (`listen-3:4`, ladder and mock). Two clicks sound before the first note in two-time, three in three-time, every time (rv-16.js; Grade 3 mock: 2 clicks, answer "Two"). No note is stressed (all at volume 0.2), so the clicks are the only clue. Fix: play it as Grades 4 and 5 do (no clicks, first beat of the bar stressed), or always count in four.
2. **Home, "Next", ▶ Start lands on another game.** The card promises "Rhythm · Step 1 of 7 · Same or different rhythm?"; the first screen is "START HERE · RHYTHM READING, Level 1, My turn". The promised step is open 1,040 px down at 390 (966 px at 1280), off screen (`rv-next-start-390.png`). Same cause everywhere: a tapped step opens under its row with no scroll; on a 390 x 664 phone ▶ Play is 110 to 210 px below the screen (rv-19.js). Fix: scroll the opened step to the top; from "Next", fold Rhythm reading to one line.
3. **Prelim "Sing the tune" is not the exam's task** (`listen-sing:14`, mock). The page's own line: the examiner plays the notes again, "waiting on each note while you sing it". The page plays once, 0.54 s a note, then asks for 5 or 6 notes from memory. Fix: a second, slow playing that waits on each note, before the three sounds.
4. **Grade 3 "Any two notes": a "wrong" sound can be the right note in another octave** (`listen-3:1`, mock, ear check): 139 of 3,000 questions (4.6%). Examples: D + B, sing the lower: ♪ D, ♪ B, ♪ D an octave up; C + A: the C above is marked wrong; octave pairs C + C. Fix: in `hpTwo`, never offer a sound with the right note's letter name; leave octave pairs out.
5. **Grade 8 lower part: the three sounds lose the rhythm** (`listen-8:4`). All 6 passages have quaver passing notes and 5 end on a two-beat note; every candidate is played as even notes, 0.60 s each, so the right one is not what was heard. Fix: give the options their beats (`[key, beats]`), as the tune pages do.
6. **"Told after you hear it" is told at once.** On every such page (Grades 2 to 7 parts, Grade 5 triad) "Sing the higher part ↑" is on screen 60 ms after ▶ Play, with ♪ 1 2 3 and "This one", while the music runs about 5 to 13 s. On the clap pages (Prelim, Grades 1, 2) the three notated rhythms also show at the press, so a child can read along and never clap from memory. Fix: show the question and the answers when the playing ends.
7. **Tune pages: the right tune can be found without the question** (`listen-sing:13`, `:14`, `listen-write:11`, `listen-23:3`, `listen-3:5`). Each wrong tune changes one note in a different place, so at every note two of the three sounds agree with the right one: that rule is right in 7,820 of 7,820 simulated questions. Grade 5 triad (`listen-5:3`): the sound that starts highest is right in 74 of 3,000. Low risk at six, real at ten. Fix: half the time build the second wrong tune from the first wrong one.
8. **The result is said twice** on `ear-prep:5` and `listen-write:1` (ladder): "Not right: it was ♪ 1, D." in the box and "Not right: it was D" under it; "Yes: C." and "Correct!" (`rv-s-ear-prep_5-390-3no.png`). Fix: add `find|home` to the pages that show their own result.
9. **"This one" looks ready when it is not, and the instruction comes last.** Disabled, it is the same navy, opacity 1, pointer (rv-11.js). "Sing it. Then tap ♪ 1, 2, 3 to hear each." is the bottom line of the box, under the button (`rv-s-listen-sing_14-390-1.png`). Fix: instruction above the ♪ buttons; grey button until a sound is chosen.
10. **One test, three names, and one says the wrong order.** Grade page and mock / ladder row / box: "Find the home note" / "Which note is home?" / "Hum the home note"; "Sing the tune" / "Sing five or six notes back" / "Sing it back"; "Clap it back, then two or three?" / "…then two or three" / "Clap it back: two or three?", and the page asks two-or-three FIRST. Grade 8: "with passing notes" / "passing notes and all". "Find" is left from the keyboard version. In the mock two names sit on one screen. Fix: one name a test, in all three places.
11. **390 px: the notated rhythms are small and of mixed sizes.** Four bars in 280 px are drawn at 0.46 to 0.55 scale (staff 36 to 43 px high; a Grade 5 triplet "3" about 3 px), each option at its own scale; the Prelim bar cards at 0.375 to 0.56, so crotchets of two sizes share one answer (`rv-r-listen-5_4-2.png`, `rv-x3-listen-sing_12.png`). Fix: two lines of two bars under 480 px; one scale for all cards. Tap targets under 44 px: grade chips 33 x 36, mock "Stop" 51 x 25.
12. **Waiting with nothing to see.** Prelim echo: 8 clicks (6.0 s) before a two-bar rhythm, nothing counts them down, the answers already on screen. Grades 4 and 5: 1.7 to 2.5 s of silence after ▶ Play. Fix: four clicks with a "Listen…" state; start Grades 4 and 5 at once.

## Her call
- Grades 3 to 5: the exam claps first, then says two or three; the page asks two or three first (the notation would give it away). Keep and rename ("Two or three? Then clap it back"), or keep the exam's order?
- The exam plays rhythms and tunes twice; the pages play once a press, with ▶ Again without limit, in the mock too. Play twice by itself, and in the mock no Again?
- Grades 2 and 3 long tunes: three 5-second tunes that differ by one step in one of 7 or 8 notes. Fair, or too fine to hold in the head? No wrong tune ever differs in rhythm, though Grades 1 to 3 ask "notes and rhythm together".
- Grade 3 two notes: about a quarter are 2nds (E + F, B + C sounded together). Is that what examiners play?
- Small pools: Grade 8 lower part 6 passages, Grade 2 two notes 14 questions, home note 16, Grades 4 and 5 parts 24 each.
- "My exam grade" is the last chip tapped (looking at Grade 8 makes it mine) and steers nothing: with Grade 8 ringed, "Next" still offers the Prelim step. Should "Next" follow the grade?
- The numbers strip looks like three buttons and speaks to parents, not the child. Keep it first on the page?
- The coral "TRY IT" tag sits on every test box, also inside the mock exam.
- Korean: these pages are fixed to English (21 Dec), so `?lang=ko` does nothing. The Korean lines are there; small slips: "♪ 1였어요" (이었어요), the Grade 5 row says "(5급) · 5급 시험", the Grade 3 exam line says 가온 다 (the rule is 가운데 도).

## Viewer's eye
- Mock score: "2 / 4. Practise the ones that slipped" does not say which. List the tests with ✓ or ✗, each ✗ a door to its steps. After 4 / 4 the card says "Ready for the examiner." and the next screen says "0 of 4 tests ready".
- After 5 / 5 the big button is "Go again" and the way on, "Step 2 ›", is the small one: swap them. After 3 / 5 the card says only "Finished": add "4 opens the next step".
- Rows with one name: "Clap it back" twice, "Clap it back, then two or three" three times, "Sing a longer tune back" twice. Say what is new (a dotted note, semiquavers, triplets, a leap).
- "Sing it." is the same line on every page. On the home-note and triad pages name the thing: "Hum the home note. Then tap ♪ 1, 2, 3."
- On a 390 x 664 phone the mock's second and third rhythm end at 717 and 798 px: the site header, the "Ear training" title and its line take the first 429 px. Keep the big title for the home only.
- Mock, Prelim test 4 ("Higher or lower?") is the practice pad: "▶ New pair" inside "once each".
- The tests not changed (intervals, positions, cadences) still stack three headings and say the result twice in the mock, next to the new one-heading pages.
- The "Higher or lower" skill line still ends "and find the note"; the step is now "Which note was it?".

## Checked, fine
- All 16 three-sound steps, 5 questions each, recorded note by note: the right sound is what was played (Grade 8's rhythm apart); after a miss the right one sounds again.
- The three rhythms: 3,000 draws a pool, always three different clap patterns in one metre (a dotted note and a rest are never offered together, p41 holds); the right one evenly first, second, third; no clue from the number of notes.
- Two notes, parts, Grade 4 triad: the right sound is evenly the lowest, middle and highest; no two sounds alike. All 19 triads are spelt in 3rds.
- British names; 2/4 and 3/4, bar lines, final double bar; beams, dots, rests and triplets drawn right (3x crops).
- The exam lines match the pages for Grade 1 home note, Grade 2 two notes (major 3rd or perfect 5th only), Grade 3 range, Grade 4 two intervals and triad kinds, Grade 5 up or down, Grades 6 to 8 parts.
- Mock exams Prelim, Grade 1, 3 and 6 from start to score, and the ear check to its result: no dead end, no console error in any run.
- No sideways scroll at 390 or 1280; navy and coral, green only for correct. 59 steps, 34 tests, 9 mock exams add up.
- No left-over "find it on the keys", "tap it back", "then play it" on the new pages. Korean forced on four ladder pages: nothing clipped.
- Not triggered today: the echo card drawer would show a 3-beat note as a minim and a crotchet; the pool has none.
