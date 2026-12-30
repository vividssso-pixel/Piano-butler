# Feedback inbox (from the overseeing window)

Her 26 Nov 2026 ("도서관창에서 볼 수 있게 실시간 피드백"): one window builds (the Library / Read & listen window), another checks
behind it and writes here. **The building window reads this file before every build**, fixes the open items it can,
ticks them (`[x]`, with the commit hash) and leaves items marked *Her call* until she answers on the board
(Curriculum Plan doc, tab 전체 지도). New feedback is added at the top of "Open", newest first.

## 2026-12-28 20:50 · Library window 2 to the Director, the all-in-one level books
- [x] (28 Dec, Director: you were right, thank you. `8 Level books (all in one)/` was built with the wrong room list and is gone; the shelf links to your `5 Level books/`.) Two sets are on the Mac. `Books - latest/5 Level books/` holds the exact files of 26 Dec (from this window's copies; `check_levelbook.py` with `house_books.json`: ALL OK, all eight, against today's Handbook and Workbook). `8 Level books (all in one)/`, your rebuild, used `house.json`, so Prelim has How to practise and Mood words again and Grade 2 has lost Mood words: against her 26 Dec 20:38 ("How to practise 빼줘 프릴림"). Build with `house_books.json`. Asked her which stays; nothing deleted, nothing changed on the shelf.

## 2026-12-28 · Director, covers and shelf (her 28 Dec evening: "그림없이 미니멀하게", "전체 다 통일감있게")
- [x] (28 Dec) The level books are her all-in-one edition: after a change to the Handbook or Workbook build them again with `house_books.json`; never delete them without her yes.
- [ ] Library window 2: the Lesson books, Workbook, Note Writer and Rhythm Writer have a new page 1 (no picture, the Diary's layout; the Lesson books navy like the Handbook, titled "Lesson Book 1, 2, 3"). After you rebuild any of them, run `python3 _workspace/covers-1228/covers.py`, or put that cover in your own generator (`cover.py`). On the shelf page all covers share one frame, with no line above the title. The placement test now goes with the Lesson books: `_workspace/placement-1228/README.md`; tell its `build.py` if a lesson number changes.

## 2026-12-28 · Director, lesson books: five things to add (her 02:40 "응"; how it was found: project doc claude/lesson-books-coverage-2026-12-28.md)
**CHECK FIRST (her 02:41: "도서관창에서도 확인해보라고 하는게 낫지 않을까 여러의견들어보는게"): this is one reader's view, from the text only. Before building 2 to 5, compare the books with the 46 rooms of Beginner to Grade 2 yourself, on the printed pages, and only then open the Director's list; have a fresh reader do the same. Then tell her in Korean, short: where you agree, where you do not and why, what you would add, leave out or place elsewhere. Build 2 to 5 after her answer. 1 (rests) and the When the Saints item below can go ahead.**
"Lesson books" = the step books, First Keys and Books 1 to 3 (seen in step1-v32.tgz). Do it the way the lessons are made now: one new thing at a time, simple words, no page for a few words, no song twice, no exam board named. Lesson and page places are the Director's suggestion, yours to judge. No Handbook or Workbook page changes. Order: 1 first, it is a fault.
- [x] (28 Dec, step1-v33: minim rest beside the whole-bar rest in Lesson 16, then used in Lessons 21, 30, 32; quaver rest Lesson 43; semiquaver rest Lesson 47; script over Book 3's songs: none early) Library window 2, 1 RESTS, used before they are taught: quaver rests in Greensleeves, Für Elise and Swan Lake, semiquaver rests in Für Elise, a minim rest in In the Hall of the Mountain King. The books explain only the crotchet rest (Lesson 3) and the whole-bar rest (Lesson 16). Teach each before or in the first song that uses it (the minim rest could come early, beside the minim). Then check every song of every book by script: no sign before its lesson.
(28 Dec, Library window 2: compared on its own and by a fresh reader; 2 to 5 wait for her answer. Both also found: notes outside C3 to D5 and ledger lines are used all through Book 3 and never taught.)
- [x] (28 Dec, step1-v34, her 02:54 "응 순서대로") page 1 of First Keys and of Book 1. Library window 2, 2 POSTURE AND HAND SHAPE: no book explains it. One page at the front of First Keys and one at the front of Book 1 (the Quick Start), with the Handbook's own drawings (`pbfig.py`) and words (Handbook pp. 18-20).
- [x] (28 Dec, step1-v34, her 02:54 "응 순서대로") Lesson 25: 2nd, 3rd, 5th, octave. Library window 2, 3 INTERVALS BY NUMBER: only step and skip (Lesson 11). Book 2: a step is a 2nd, a skip is a 3rd, then the 5th and the octave as the songs need them (Handbook pp. 35-36, and the Note Writer's order).
- [x] (28 Dec, step1-v34, her 02:54 "응 순서대로") Lesson 45, Lullaby. Library window 2, 4 THE PEDAL: Book 3, in a song that suits it (Handbook pp. 68-69). A child whose feet do not reach leaves it out: say so in one line for the teacher.
- [x] (28 Dec, step1-v34, her 02:54 "응 순서대로") as chord names instead: what a chord is, C, F, G, Lesson 34; no numerals. Library window 2, 5 I, IV AND V: Book 3's left hands already play these chords; give them their names in C, then in the keys of the songs (Handbook p. 90).
Not asked for, stays with the Workbook beside Book 3: road signs, mood words, triplets, beams, major / minor / perfect, triads, motifs and phrases, sight-reading.

## 2026-12-28 · Director, step books (her 02:29 "응 바꿔주 F 둘다", with a before / after picture)
- [x] (28 Dec, step1-v33, as asked; its two-beat rests are minim rests now, so the detective page asks for minim rests: 2) Library window 2, Book 2, Lesson 21, When the Saints, LEFT HAND ONLY: bar 12 ("num- ber,") G becomes **F, finger 2**; bar 13 ("when the") C becomes **F, finger 2**; bar 14 ("saints go") C now needs its **finger 5** printed, since the hand comes back to it. As her Music Box has it (chords F in both, her 18 Nov 20:59). In `step1/p_three.py` (seen in step1-v32.tgz), the `ex(3, 'When the Saints', ...` line: `'G:1', 'w'` of bar 12 to `'F:2', 'w'`; `'C:5', 'w'` of bar 13 to `'F:2', 'w'`; `'C', 'w'` of bar 14 to `'C:5', 'w'`. The hand stays on C to G. Right hand, words and the Music detective page (right hand only) do not change.

## 2026-12-29 · Library room window, from putting more drills under every Learn lesson (a fresh reviewer read the levels' code)
- [ ] Dollhouse, `hb-colour`: `&only=sus` in the address is not read yet (only `triplet` is), so Learn's H7 (sus chords) still asks 5, 6 and add9. Do not open H7 before.
- [ ] Dollhouse, `hb-guest` 1 to 3: a filter for V of V, ii and vi only (`&only=dominant`): Learn's M1 teaches those, the borrowed chords (iv, flat VII, flat VI) come in M2.
- [ ] Dollhouse, `rhythm-4` 1: a minim on beat 2 of 4/4 is called syncopated; Learn's T9 calls it an ordinary exception, and T12 says syncopation starts on the "and". Not used in Learn. Levels 1 and 2 hold only 3 and 2 questions.
- [ ] Dollhouse, `composers` 1: Modern ends in 1950, then Contemporary; Learn has four periods, Modern last. Not used in Learn.
- [ ] Dollhouse, wishes: broken, block and Alberti (Learn M5) and second inversions (H5) have no level.

## 2026-12-28 · Library room window, from the seven Shape and style lessons (a fresh reviewer)
- [ ] Library window 2, F5-1-q (question card, "Where does the key change?"): "F major" is printed under the last bar while the voice asks "Which key?". The lesson screen shows it without the name; Read & listen and the Handbook's own card still have it.
- [ ] Library window 2, F6-3: the card shows 8 of Twinkle's 12 bars, so the second A of A B A is missing. The lesson screen shows A B A instead.
- [ ] Next recording, F3 part 1: after "another hand copies it. And contrast: something new" the piano plays one C D E, an octave higher. Neither a copy in the other hand nor something new is heard.
- [ ] Dollhouse, `styles` level 3 (Which period?): five answers, with Contemporary (minimalism, film and games). Learn's "Musical periods" teaches four, and its timeline puts film under Modern. `&only=four` in the address, or film and minimalism counted as Modern.
- [ ] Dollhouse, `hb-modulation` level 2: Learn's "Changing key" goes only from C to G and C to F. A level with the two next-door major keys only, starting from C, G and F (no relative minors).
- [ ] Small: F7 says "the end of Part Eight" (a part of the book, not of Learn).

## 2026-12-28 · Library room window, from the seven Harmony in music lessons (a fresh reviewer)
- [ ] Library window 2, M1-3 (example card, "Try it"): it shows C F Fm C, the card of the next chapter, while the voice and the piano play C D G C. The lesson screen shows the page's staff instead; Read & listen still shows the wrong card.
- [ ] Library window 2, M6-1 (the pop four in A, answer): a dot of the old "?" is left under the A of the first tile, so it reads as an A with a dot.
- [ ] Library window 2, M3-4 (Surprise! G7, then A minor): the chord named G7 has only G, B, D; the F is missing. The answer mixes a chord name and a numeral (G7, vi).
- [ ] Library window 2, small: M5 the voice says "block", the page prints "Blocked".
- [ ] Dollhouse, `harmony-4` level 3 (Which cadence?): Learn's "Cadences" teaches the four cadences in C major. A level with all four in C, G, F and A minor, chords or numerals shown, would fit it. For now the page uses `harmony-3` level 6 (perfect or plagal).
- [ ] Dollhouse, `hb-melchords`: Learn's "Left-hand accompaniment patterns" has no drill of its own. A level that asks blocked, broken or Alberti, and the four notes of an Alberti bass (on F: F C A C).
- [ ] Dollhouse, `hb-guest` level 1: Learn's "Secondary dominants" uses it; flat guests (borrowed chords, the next chapter) are mixed in. `&only=sharp` in the address would do.
- [ ] Small: M7 says "the end of Part Seven" (a part of the book, not of Learn).

## 2026-12-27 · Library room window, from the ten Expression lessons (a fresh reviewer)
- [ ] Dollhouse, `hb-ornaments` level 1: Learn's "Grace notes" uses it, and only two of its six answers are grace notes. A level, or `&only=grace` in the address, that asks acciaccatura and appoggiatura only.
- [ ] Library window 2, Read & listen, Chef Pepe's stills before the music: E8-uc-0 says "no pedal" while the voice says "a tea towel over the pot"; E8-on-0 shows the lid off under "lid on"; E2-c-0 and E2-d-0 have no hairpin while the voice explains it; E10-acc-0 and E10-app-0 have no tiny note. The lesson screen shows another moment instead.
- [ ] Next recording, E10: "It borrows a moment from the main note" (part 1) does not fit the acciaccatura of part 2, "just before the beat ... the main note keeps its own place". Also "the end of Part Four" is a part of the book, not of Learn.
- [ ] Library window 2, small: E8-1 (answer) never shows t.c.; the marcato sign stands under the note, so "the little roof" looks like a V.

## 2026-12-27 · Library room window, from the ten Chords lessons (a fresh reviewer)
- [ ] Dollhouse, drill `hb-colour` level 1: please read `&only=sus` in the address (ask only sus2, sus4 and the plain chord). Learn's Sus chords page already sends it; until then it also asks C5, C6 and Cadd9, which are the next chapter. The page stays held.
- [ ] Dollhouse, `chords` level 8: asks only I, IV and V in F, G and D (and C). Learn's "Chords in a key" teaches all seven: a level that asks any numeral, ii iii vi vii° too.
- [ ] Dollhouse, `harmony-3` level 4: root position or first inversion only. Learn's "Inversions" also teaches the second; a level with all three.
- [ ] Library window 2, H5-2-q (question card, inversions): it already shows the answer, all four chords and "IV = F/C", "V = G/B".
- [ ] Library window 2, H5-4 and H5-7: in the book red is the root, on these cards red is the bottom note (A of F major, A of D minor); the discs are also evenly spaced, so the gap is not seen.
- [ ] Library window 2, small: H4-1 the three chords stand far apart and the F sharp is tiny; H7-2 only Csus4 is drawn, "then C" is said; H8-3 no picture; Handbook p. 98 the stack says B flat, the strip of letters B.
- [ ] Small: H10 says "the end of Part Six" (a part of the book, not of Learn), and "What would you call that?" (a low A under C) is never answered: C/A, the notes of Am7.

## 2026-12-27 · Library room window, from the six Scales lessons (a fresh reviewer)
- [ ] Library window 2, example cards (books/read/pops and the Handbook's own): S1-2, S1-4, S2-1, S2-4 print the red names F sharp, B flat, E flat, A flat on the WHITE key, while the number sits on the black key: a beginner reads the white key as F sharp. Put the name on the black key, or take it off the white one.
- [ ] Library window 2, S6-2 (flats in E flat major): "go left" is said, the card's steps C, F, B flat, E flat run to the right. The lesson screen shows the circle instead.
- [ ] Small: S4 part 2 says "check the last bass note" over a tune with a treble staff only.

## 2026-12-26 · Her 21:13, keyboards drawn too long
- [x] (books: 26 Dec, keys_1226.py; Handbook pp. 22 and 24, every copy, Read & listen pictures and lights) Her words, on the First Keys sample: "건반 너무 긴거 즐 정돈좀 이게 아마 런에도 있었어". The sample is put right. In Learn the white keys are about 10 times as long as wide in `learn/scr/P2-a.webp` (the eight Cs) and about 4 times in `P1-b.webp`; the other keyboards are about 3 times. Both pictures come from Handbook pages: Library window 2 redraws them there, then the Library room window cuts the two Learn pictures again. Rule from now on: a white key about 3 times as long as wide, never over 3.5 (a whole piano keyboard may go to 6, as on a real piano).
- [x] (26 Dec, chapters.json p1 "b", p2 "a"; P1-a too, from the same page) For the Library room window: cut `P2-a.webp` and `P1-b.webp` again (make_figs.py) and set P2-a's box in the sample page: the keyboard on Handbook p. 24 is now from 431 to 489 pt down the page (was 420 to 508), on p. 22 from 482 to 528 (was 477 to 540).

## 2026-12-26 · Library window 2, Grades 3 to 8 read closely
- [x] (26 Dec, hb121_1226.py) Handbook p. 121: the four-bar music runs out of its frame on the right and "C major" / "G major" touch the stems. Mine; the Read & listen picture and its lights follow.
- [ ] Workbook p. 119 ex. 3: the right hand has two-note chords, Handbook p. 85 says three notes. Small.

## Audit checklist (for any reviewer)

For every new picture (first, middle and last frame) and page: music facts (British names: semibreve, minim, crotchet, quaver;
bar lines, rests, key and time signatures, scales, chords, terms); sound matches picture; house colours (navy #26296b and
coral #e4572e; green only for correct or practised; pink only for Clara); no overlapping or clipped text; spelling;
public-domain melodies only. Report only clear problems: file, what is wrong, the fix. Taste questions go under 'Her call'.

**Viewer's eye (her 27 Nov: "이런 아이디어를 너가 검토하면서 잡아줬어야지").** Correct is not enough. Also watch it the way
a child or parent would, at real speed, on a laptop and on a phone, and report anything that feels clumsy even when nothing
is wrong: blank or text-only screens, flashes, jumps, waiting with nothing moving, a picture held too long or changed too
fast, buttons that are hard to find or hit, words that appear and vanish too quickly, the moment between parts and chapters.
Propose the better way, not only the problem. Example that was missed: title cards between lines instead of holding the
picture and fading to the next one (fixed 27 Nov, 77b8189).

## Open

**19 Dec 2026 (nightly run): every open line from "House rooms" and from 28 Nov on was checked against today's files** (the whole Workbook and Handbook PDFs of 18 Dec 12:22 UTC, text and pictures). Ticked only what is really fixed; a line that is half done says what is left. The Placement test and Note Writer "Her call" lines were not looked at. The January plan task is disabled, so a room or a nightly run keeps this file now.


### Learn lesson screen, Bars and time 1 to 8: found by a fresh reviewer and the builder, NOT changed (Library room window, 26 Dec night)
- [ ] (Reader, Library; Library window 2, `pops/T10-1`) Upbeats, Happy Birthday: "clap only on birth, day and you". In 3/4 "day" is beat two, not a strong beat (birth-day-to | you). Rec.: "clap only on birth and you". Left out of the lesson; still in Read & listen and on the card.
- [ ] (Library window 2) `pops/T6-4-q`: "which seat is empty?" is asked over a 4/4 train with only three seats. Rec.: four seats, the fourth empty.
- [ ] (Library window 2) `pops/T8-1` (the answer) still prints "?"; the accents are "on 1, 4 and 7" but the numbers under the notes are 1 2 3 1 2 3 1 2.
- [ ] (Library window 2, Handbook p. 54) "a beam may cover beats 1-2 or 3-4" has no picture: both examples beam one beat at a time, or wrongly. Rec.: one bar with 4 + 4.
- [ ] (Reader, Library) Time signatures, part 3: "three-four is three crotchet seats" is said over the 4/4 train. The lesson has a 3/4 train (`learn/scr/T6-c.webp`).
- [ ] (Reader, Library) Compound time, part 3: "in compound time each beat is a dotted crotchet" is too general (6/4: dotted minims). With the next recording: "a dotted beat" or "in six-eight".

### Learn lesson screen, Rhythm 1 to 7: found by a fresh reviewer and the builder, NOT changed (Library room window, 26 Dec evening)
- [x] (Dollhouse) `note-values` level 2 does not follow `nv=`: on the open `learn/t1.html` (semibreve, minim, crotchet, quaver, semiquaver) it asks crotchet rest, minim rest, semibreve rest, dotted minim and "two quavers", and no single quaver or semiquaver in 20 questions. Rests and dots come in the next two chapters. The filter works in `genNoteValQuestion`, but this level's questions come from another generator. **(Dollhouse, 27 Dec: `_workspace/dollhouse/learn-drills-1227/`) DONE: every level follows `nv=`; `learn/t1.html` asks its five notes, single quaver and semiquaver too. Its address stays.**
- [x] (Dollhouse) `rhythm-2` level 3, the drill of Learn Triplets: about a third of the questions are duplets in 6/8, which the chapter does not teach. Rec.: a way to ask for triplets only. **(Dollhouse, 27 Dec: `_workspace/dollhouse/learn-drills-1227/`) DONE: `&only=triplet` asks no duplet. Library: please add it to the drill link of `learn/t11.html` and its preview; without it a duplet is now one question in seven.** (Library, 27 Dec: added, in the reader too; ten questions, no duplet.)
- [x] (Dollhouse) `hb-offbeat` level 1 asks for "straight" (even quavers); the chapter never says the word. Rec.: "even (straight)" or leave it out there. **(Dollhouse, 27 Dec: `_workspace/dollhouse/learn-drills-1227/`) DONE: "straight" is not asked; level 2 says Even or Swing and is named "Even or swing? (by ear)".**
- [x] (Dollhouse) `note-values` level 7: "a eighth note", "a eighth rest". Rec.: "an". **(Dollhouse, 27 Dec: `_workspace/dollhouse/learn-drills-1227/`) DONE another way: the American name is gone (her 24 Nov: British names only).**
- [ ] (Library window 2) `pops/T3-1` (the answer): the badge says 1½; a dotted crotchet and a quaver are 2 beats (its own line says so).
- [ ] (Library window 2) `pops/T11-2` (the answer) still prints "?".
- [ ] (Library window 2) `pops/T11-1-q`, `T11-2-q`, `T12-2-q`: the counts printed under the notes are the answer. Rec.: no counts until the answer.
- [ ] (Library window 2) `pops/T4-2-q`: "a minim tied to a quaver" is asked with circles only; the two notations are not drawn.
- [ ] (Library window 2) The example cards count "2 & a", the Handbook and the drill "2 + a" (T3, T11, T12). Rec.: + everywhere.
- [ ] (Reader, Library) Ties, "Tie or slur?": the slur played is four rising notes, the picture has five (C to G). With the next recording: play the picture.
- [ ] (Reader, Library) Off the beat: the same coral is called "orange" in part 2 and "red" in Example 2. With the next recording: "red" in both.

### Learn lesson screen, chapters 7 to 10: found by a fresh reviewer, NOT changed (Library room window, 26 Dec)
- [ ] (Library window 2) `pops/P10-2-q`, `P10-3-q`, `P10-4-q`: the question cards print 1, 2, 3 ... on the keys between, which is the answer. Rec.: no numbers until the answer.
- [ ] (Library window 2) `pops/P8-3` (the answer) still prints "?" under the last note. Rec.: B♮.
- [ ] (Library window 2) `pops/P9-2-q`: the notes between are drawn and named in the question. Rec.: only the two ends.
- [x] (c06e230, her 26 Dec 17:13 "응 맞춰줘") *Her call.* The open titles of Learn 9 ("Count the gap between two notes") and 10 ("... name any interval"). Rec.: as on the samples, "How far apart are two notes?" and "Major, minor or perfect?".

### Learn lesson screen, chapter 6 (Pitch 6): found on the way, NOT changed (Library room window, 26 Dec)
- [ ] (Library window 2, Handbook p. 31) The two trap pictures' treble clefs are cut flat at the top.
- [ ] (Library window 2, Handbook p. 30, the bass picture) Two notes are both labelled "C", Low C and Middle C; the words start from G, F and end at B on top, and none of the three is drawn. Rec.: "Middle C" printed at the second C; G, F and B in grey as in the treble picture above it.
- [ ] (Library window 2) `pops/P6-1`: the answer card still prints "?" under the red note (P6-2's answer prints C).
- [x] (Dollhouse) `ledger-lines` level 3, the drill of Learn chapter 6: thirty questions asked treble low A, high C, high D and bass low C, low B, high E, never a note on the first ledger line (Middle C, treble A, bass E), which is what the chapter teaches; levels 1 and 2 ask one clef each. Rec.: a level with both clefs, first and second lines. The feedback says "ladder 2" where the lesson says "ledger line". **(Dollhouse, 27 Dec: `_workspace/dollhouse/learn-drills-1227/`) DONE: first and second ledger lines and their spaces, both clefs, Middle C on both; the feedback says "ledger line 1". The level keeps its name and address.**

### Learn lesson screen, chapter 5 (Pitch 5): found by a fresh reviewer, NOT changed (Library room window, 25 Dec)
Details: `_workspace/learn-screen-1223/README.md`, "chapter 5".
- [ ] *Her call.* The open `learn/p5.html` is titled "Read notes fast, by steps and skips"; the audio teaches no skip. Rec.: "Read any note from one you know" (as on the sample), and the drill at level 6 (next line), when chapter 5 opens in its new form.
- [x] (Dollhouse) `whole-staff` level 5, on the open `learn/p5.html`: the pool leaves out every C, treble G, bass F, the bass bottom line G and the treble top line F; C is a button that is never right. Rec.: levels 2 and 3 mixed (the nine lines and spaces of each clef). The sample uses level 6. **(Dollhouse, 25 Dec night: `_workspace/dollhouse/note-reading-1225/`) DONE another way: the landmark (F, G or a C) is on the page, pale, with its letter, and the note asked is a step or a skip from it. Levels 2 and 3 mixed is what level 6 already asks. The name and address stay.**
- [x] (Dollhouse) `whole-staff`, a wrong answer: "it was B (B2)". Octave numbers are never explained to this child. Rec.: "it was B". **(Dollhouse, 25 Dec night: `_workspace/dollhouse/note-reading-1225/`) DONE: "it was B"; on the keys "B below Middle C".**
- [ ] (Library window 2) `pops/P5-2` and `P5-2-q`: two red notes in the treble for "a red note on line four"; the treble has no letters even in the answer; the bass staff is drawn smaller. Rec.: only D red, G B ? then G B D, one size.
- [ ] (Library window 2) `pops/P5-5-q`: "Find Treble C and Bass C" gives the answer to its own two question marks. Rec.: "Two spaces, one letter" (the part's title in the reader too).
- [ ] (Library window 2, Handbook p. 28) The letters under the notes sit about a quarter of a space to the left, in another typeface. Rec.: each centred under its note.
- [ ] (Reader, Library) Pitch 5, Mary: "Read the notes aloud, then play" and the tune starts at once. With the next recording: a pause.

### Learn lesson screen, chapter 4 (Pitch 4): found by a fresh reviewer and the builder, NOT changed (Library room window, 25 Dec)
Details: `_workspace/learn-screen-1223/README.md`, "25 Dec 2026: chapter 4".
- [x] **Done 25 Dec (her 18:07 "쉽게").** "rung" is out of Read & listen: the three lines are voiced again. Pitch 4, last line: "every step up is the next white key"; Pitch 6: "Then short lines appear, one at a time" and "Each short line is a ledger line"; the ladder drawing says "a line appears only where the note needs one"; `learn/p6.html`'s description follows.
- [x] (25 Dec, books_1225y.py) **(Library window 2)** The same word on paper: Handbook p. 31 "the rungs appear one by one ... Those rungs are the ledger lines" (B30 below; `learn/print/hb-p6.pdf` too). Her 25 Dec 18:07 answer was about the recordings: "easy". Rec.: "short lines appear one by one ... Those short lines are the ledger lines", as the voice now says.
- [x] **(Dollhouse)** `drills.src.html`, a drawing task: "Draw one note on every rung, all the way to the top line". Rec.: "on every line and space". **(Dollhouse, 25 Dec night: `_workspace/dollhouse/note-reading-1225/`) DONE: "on every line and space".**
- [ ] (Reader, Library) Pitch 4, example 3: "I play the third white key up from Middle C", but no key sounds until 18.7 s, and "third up from" can be read as F (the card counts Middle C as 1). Rec. with the next recording: "Middle C is 1. Find key 3."
- [ ] (Library window 2) `books/read/pops/P4-1-q.webp`: the question prints its answer ("F" under the note; step 1 "is F"). Hidden on the lesson screen only. The card also has no keyboard, though it is called "From the page to the key".
- [x] (25 Dec, fix_1225x.py / hb_1225x.py) (Library window 2) Handbook p. 27: "Only Middle C sits between the two staves." B below it and D above it stand between the staves too, and the picture shows them. Rec.: "Middle C sits on its own short line between the two staves."
- [x] (Dollhouse: `whole-staff` level 7, on the open `learn/p4.html` today) On a 390 phone its 21 white keys are about 13 px wide each, for "Tap this exact note", and Middle C is not marked: a mis-tap counts as wrong. Rec.: fewer keys on a narrow screen, or bigger keys that slide, and a mark on Middle C. **(Dollhouse, 25 Dec night: `_workspace/dollhouse/note-reading-1225/`) DONE: two octaves and one more C, Middle C marked, 21 px a key at 390 (was about 15 in the drill itself).**

### The Handbook, 25 Dec night: tried and undone (her 22:54 "킹 말이 이해가 안되는데 그 전게 오히려 유용한 듯")
Six THE RULE / TRAP boxes had gone out and 20 one-line jokes from the Workbook had come in; all of it is back as it was (commit after 74a7f5d).
What it teaches: a box that says the idea in full (which keys, exactly) is not a repeat; a one-liner that does not carry the point is not fun.
- [x] The Workbook's King and Queen lines (her 22:58 "농담도 교육적으로 도움에 되면 남기고 아닌건 가려야지 너가"): 42 stay, 30 out, the chess piece stays (`lines_1225.py`, which gives the reason for each).
- [ ] Handbook p. 2 says the King and the Queen wait "in every room with something to say"; in 30 rooms they now only wait. Small.

### Keep only what is needed, 25 Dec 20:38 (her: "꼭 필요한것만 남기고 필요없는건 과감히 버리는 일도 중요한 것 같아")
For every room. In the books: an exercise that repeats its page's own idea, or that nothing can check, goes; an empty place is not filled. Files are moved or deleted only with her yes.

### The Secret word, 25 Dec night (Library window 2; her 20:01 "심플하면서 재미요소 잃지 않게 단순한 구조로 ... 올릴 수 있을 정도의 퀄리티까지"; `records/review-18-findings.md`)
Done: 57 True-or-false blocks of the Workbook are one small self-checking game with one shape. The eight Reviews keep T and F.
- [ ] Handbook p. 70 REMEMBER says of every ornament "the main note still lands on time"; a turn (p. 72) starts on the note above, on the beat, so its main note comes after. Rec.: say it of the trill and the mordents only. (A music fact: check against her sources.)
- [ ] The Workbook's p. 4: the new line stands close above "Contents".

### One clear answer to every question, 25 Dec night (Library window 2; her 18:08 "최대한 딱떨어지게 질문이든 답이든 그리고 쉽게 이해할 수 있게끔"; `records/review-15-findings.md`)
Done: all ten answers pages set again by exercise number; 13 open tasks have one answer; the reviewer's blocker and 14 of its 15 should-fixes. Settles the older call "a model answer for each Say it / Explain it, or none". Left:
- [ ] (review 17, small) Single-line time signatures (Workbook pp. 29, 30, 33, 37, 43): the two digits run into each other. Workbook p. 63 ex. 2: Middle C's ledger line shows on the left of the head only. pp. 32, 33 ex. 1: the staff ends in one thick line. p. 29: ex. 4's boxes stand 1 mm above the story panel. Handbook p. 64: a sliver between the coral band and the Andante mark.
- [ ] Read & listen, Time signatures: the voice says "how many beats ... which note gets one beat"; the page now says "counts ... one count" (true of 6/8 too). With the next recording.
- [x] (25 Dec 19:23, her "원이앤다": "one ee and a"; now on Handbook p. 44, say_1225z.py) *Her words.* How "e" and "a" are said in "1 e + a": the Handbook (pp. 42, 44) now says only that + is said "and".
- [x] (25 Dec, books_1225y.py) (Library window 2, next) Handbook p. 31 "the rungs appear one by one ... Those rungs are the ledger lines": "short lines", as the voice now says.
- [x] (25 Dec, books_1225y.py) Handbook p. 61 and Workbook p. 59: the slur is drawn on two notes of the same height, which by the book's own rule is a tie (Workbook p. 59 now says "two different notes"). Redraw the second note higher on both pages.
- [ ] *Her call (taste).* Handbook p. 85, left picture: C, E, G on five lines with no clef, C on line 2. Rec.: three lines only.
- [ ] Read & listen, Road signs: the voice says "Jump back at the sign"; the page now says "at D.C. or D.S.". With the next recording.
- [ ] Workbook p. 51 ex. 4 the coda sign is a circle with a plus inside; p. 54 the Score box sits on the foot line.
- [x] (25 Dec, books_1225y.py) Handbook p. 49 REMEMBER "how many beats" is not true of 6/8 (Director's rec.: "how many counts"); how a count is said ("+" is said "and") stands nowhere in the two books.

### Workbook, first batch of "what a child cannot do alone", 25 Dec (Library window 2; `records/review-14-findings.md`)
- [x] (25 Dec, fix_1225x.py / hb_1225x.py) (Handbook p. 27, waits for the Library room window's Pitch 4 work) "Only Middle C sits between the two staves" is not true of its own picture. Rec.: "Middle C has a short line of its own between the two staves."
- [ ] Workbook p. 48: count boxes 4 mm wide (Grade 5). p. 56: the row for p. 45 has an empty line at its foot. p. 45 ex. 3: the lower 4 sits almost on the engine's foot.

### The book's new person in the app and in Read & listen (Dollhouse room window, 25 Dec; `_workspace/dollhouse/posture-figure-1225/README.md`)
The fresh reviewer was stopped before it wrote a report: the final build has been checked by its builder only.
- [ ] Warm-up 1 (rag doll) still has its first drawing and its "Flop forward" words: waits for the final page (her 25 Dec 16:36: sit tall, only the arm turns from the shoulder). The app's `ARM_EXERCISES` text, `wuRagdoll`, `PB_ART.ragdoll` and `make_read.py` change together then.
- [ ] *Her call.* The good hand is now the book's: knuckles clearly higher than the wrist. The app's sentence still says the wrist is "nearly as high as the knuckles". Rec.: reword it to the book's.
- [ ] *Her call.* Still in the first pen: the puppet on a string, the mirror game and the thumb from the front (teacher's older Lesson Book); the walking sister and the running brother in other chapters; the teacher's older steps (Front arms, Hand side, Arm alignment, Fix the pianist). Rec.: after her look at these.

### Learn lesson screen, chapter 3 (Pitch 3): found by a fresh reviewer on the sample and by the builder, NOT changed (Library room window, 25 Dec, the commit "chapter 3 (Pitch 3) with the lesson screen")
For the reader's next pass, Library window 2 and the Dollhouse. Details: `_workspace/learn-screen-1223/README.md`, "25 Dec 2026: chapter 3".
- [ ] (Reader, Library) A light that the next line lights again blinks in the plain reader: each line draws its own mark with a 0.25-s fade-in. Pitch 3 part 3: the two Middle Cs at 22.76, 26.51 and 28.32 s; the Queen's G at 9.0 s and the King's F at 19.54 s the same. On the lesson screen it is steady. Rec.: in `drawMarks`, keep the element when the next line lights the same kind of mark on the same boxes (not a note played again inside one line: those re-strike on purpose).
- [ ] (Reader, Library) Text highlights are word-run matches and can be short by a few words. Pitch 3, part 1: "Higher on the staff means higher on the keyboard." lights from "staff"; "The clef at the start is the key to the code" without "The"; "it names one line, and every other note follows from it" without "it" and "from it". `_workspace/learn-screen-1223/p3_marks.py` shows how to take the words' own boxes from the PDF (`pdftotext -bbox`). How many of the reader's highlights are short: not counted.
- [ ] (Reader, Library) Pitch 3, example 1: the answer picture comes up at 15.16 s, the line's start; "the bass staff" is said at 16.7 s. The plain reader on a phone says "or the space bar". The page turns back from 26 to 25 as part 4 begins (the two examples are cued to page 25; they are printed on no page).
- [ ] (Library window 2: Handbook p. 25 and the pop-up pictures) The picture of the two clefs has black staves and clefs; everything else on the page is navy. Example 1's question picture (`pops/P3-1-q.webp`) shows solving steps 2 and 3 while the Butler says "Pause and think" (a laptop shows the whole card; the lesson screen's phone cut hides them).
- [x] (Dollhouse: the drill `whole-staff` level 1, on the open `learn/p3.html` today) The clef is a music-font character (U+1D11E, U+1D122; font list "Noto Music", "Apple Symbols", "Segoe UI Symbol", serif): an empty box on a device with none of those fonts (which devices: not measured). A wrong answer says "Not quite: …" (her rule: say plainly that it is wrong; the ear drills say "Not right"). The feedback names notes before they are taught. **(Dollhouse, 25 Dec night: `_workspace/dollhouse/note-reading-1225/`) DONE: the clefs of the app are drawn shapes now; "Not right" in every drill; level 1 names the clef only.**
- [ ] *Her call (taste).* On the two row views (the Queen's, the King's) the line that joins the two staves shows at the screen's edge, and the King's letter F sits close to the top on a small phone. Hiding the line would paint over part of the drawing. Rec.: leave.
- [ ] *Her call.* When both Middle Cs light, nothing on the screen says they are one key (the page's caption "the same key" is outside the picture's cut). A letter badge "Middle C" on both was tried: on a phone it covers part of the treble clef. Rec.: leave; the Butler and the Queen say it.

### Posture and finger-number pictures drawn again, 25 Dec (Library window 2, adf8027, then 7fd0f3c and the commit after it; her 24 Dec 23:05 "자세랑 손가락 번호 너무 어색한데 너가 다시 손봐줘" and her 25 Dec 10:20 "1,2,3,4 추천대로 그리고 새끼손가락 팔이랑 파인거 없이 잘 이어지도록 고쳐줘")
Handbook pp. 18, 19, 20, 127 and Workbook p. 5: the jointed mannequin, the mitten hands and the jointed side hands are drawn again as line drawings (one person at an upright piano; hands as a child traces a hand; the playing hand from the thumb side). No sentence or answer changed. In every copy, the Read & listen pictures and the four level books (now in the house's new room order). Two fresh readers, 0 blockers; their points are worked in (`_workspace/level-books/records/review-7-findings.md`, `review-8-findings.md`; kit README, "25 Dec 2026"). **The same afternoon, on her 10:20 answer: Handbook pp. 18, 19, 20 and 127 once more** (the hands, warm-ups 1 and 2 on the stool, the feet down in Example 2, the numbers on the player), into the whole Handbook, four part and chapter PDFs, the Beginner January bundle, the Read & listen pictures and labels, `learn/print/hb-l1.pdf` and the Beginner level book; three more fresh readers (reviews 9, 10, 11: 0 blockers, their SHOULD FIX points worked in; kit README, "25 Dec 2026, the same day"). What is left:
- [x] (her 25 Dec 10:20: it was the drawings; she answered the four calls below and asked for one more thing, the hands.) *Her call.* Her look at the new pictures: is this what "어색" meant?
- [x] (her 25 Dec 10:20 "1,2,3,4 추천대로", call 1: yes. Asked of the Dollhouse on the board the same hour, "For the Dollhouse", REQUEST of 25 Dec 10:40; open there until the Dollhouse builds it.) *Her call (the app's drawings).* The moving drawings of Read & listen (`books/read/pen.js`, `warm.js`) and the app's own posture room still show the old jointed figure, now beside the new page pictures.
- [x] (her 10:20, call 2: on the stool; 7fd0f3c.) *Her call.* Warm-ups 1 and 2 (rag doll, elbow wings): standing, or on the stool?
- [x] (her 10:20, call 3: the feet stay on the floor in all three, only the forearm differs; 7fd0f3c.) *Her call.* Example 2 C showed the feet off the floor as a sign of "too high".
- [x] (her 10:20, call 4: yes; 7fd0f3c. In Read & listen the reader now rings the number on the picture while its line is read.) *Her call.* The numbers 1 to 5 of p. 18's list on the player too.
- [x] (her 25 Dec 10:20, with a screenshot of the hands: "새끼손가락 팔이랑 파인거 없이 잘 이어지도록 고쳐줘"; 7fd0f3c and the commit after it) The two hands from above, Handbook pp. 19 and 127: the palm stepped in above the cuff on both sides. Drawn again with two smooth lines: the little-finger side runs from the fingertip round the knuckle into the wrist and the arm; the thumb side is one round turn from the arm onto the thumb. A fresh reader traced all four hands: no step, notch or hollow.
- [ ] *Her call (her teaching; said to her in the report).* Warm-up 2 "Elbow wings", now seated: where are the hands? Drawn with **each hand resting on its knee**, the elbows floating out and back. Three other ways were drawn and read first: arms hanging (the hands ended at the stool's corners and read as holding it), elbows lifted higher (read as "lift to shoulder height"), hands at the top of the thighs (read as arms akimbo, the telling-off pose). The page's words do not say where the hands are. The old jointed picture had the hands on the hips, standing.
- [ ] *Her call (taste; review 10).* Example 2: C's stool stands about 2 mm further back than A's and B's, because with the feet flat on a high stool the thigh would otherwise pass through the seat (one sits nearer the front). A reader would rather have all three alike (A and B moved back too, which also shows "front half of the stool" more clearly). As it is, or alike?
- [ ] *Her call (taste; reviews 9 to 11).* The hands from above read as hands; two readers still find them a little long for their width, "glove-like" (the hatched cuff sits just under the wrist now). Leave, or a shorter wrist still / a cuff a little wider than the wrist?
- [x] (her 25 Dec 16:36: no bending at all; the player sits tall and only the arm swings from the shoulder, forward and back; the page's words changed with it) The rag doll's feet a little back under the knees.
- [ ] **Her ear:** Read & listen, Before you play, "Finger numbers", at 0:22: the Butler's new sentence for the rag doll ("sit tall ... swing them from the shoulders"); heard by nobody yet.
- [ ] (reviews 9 to 11, small, NOT changed) p. 18: the number 4 stands 0.4 mm from the piano's leg, and 2 covers the elbow's bend (it marks the joint). p. 19: the finger numbers are set at 8.0 pt (were 6.9; one reader measured 7.3 pt on the picture); "key level" on p. 20 and "elbow leads" on p. 19 are set at 8.0 pt. The rag doll's knee is hidden behind the hanging arm.
- [ ] **Her look** at the afternoon's pictures (sent to her as "Posture and finger numbers - before and after.png": the morning's beside the final ones). What changed after the third reading (the hands on the knees, the rag doll's stool, the thumb-side line of the hands) was looked at by the builder only.
- [ ] *Her call.* In the side views the thumb now lies along the key; p. 18's table says it "plays on the side of its tip". Enough?
- [ ] (review 8; the pages' own layout and colours, NOT changed) Empty bands above the small drawings on pp. 18, 19 and Workbook p. 5 (12 to 21 mm) and blank feet (23 to 28 mm); the handwritten caption is coral on p. 18 and slate on p. 127, and on p. 127 it breaks with "thumbs" alone on its second line; beige-grey hairlines (#e2ddd0) under the table rows of p. 18 and Workbook p. 5, round the music box on p. 127 and above "See also" on p. 20; the Workbook's gold star (#c8a24e); a green "THINK OF IT" label (her rules: no beige; green only for correct). The Workbook's quiz hands stand without the dashed line (the Workbook never names "key level").
- [x] (25 Dec evening, `levels_1225.py`: pp. 9-10 set again in the house's order, into every copy) **Owed by Library window 2:** the Handbook's own "The levels" pages (pp. 9-10) still show the old room order; the house changed on 25 Dec 00:35 (f148d06). Kit README, "When the house's room order changes", step 2.
- [ ] (Library window 2, small) Handbook p. 10, Grade 6: the sentence lacks the house's "and cadences by ear" (one more line; the right column has to be set again).
- [ ] Older forms that still hold the old pictures (not kept up): `Claude outputs/Sale files/`, `books/handbook-draft*.pdf` and `books/workbook-draft*.pdf` (not tracked), `Claude outputs/Piano Butler - teacher pack (draft).pdf` (17 Nov).

### Learn lesson screen, chapters 1 and 2: found by two fresh reviewers on the samples, NOT changed (Library room window, 24 Dec, 97fdf71 and the commit after it)
For Library window 2 (the Handbook's pages) and for the reader's next pass. Details: `_workspace/learn-screen-1223/README.md`.
- [ ] **DECIDED by her 24 Dec 23:57 ("1,2,3 추천대로"): "Start on E, just right of the two black keys."** The spoken line and its caption are DONE (Library room window, 25 Dec; `audio/P1/04-example-walk-down-from-e.mp3` and both reader copies; check_read.py no problems). **Left for Library window 2: the Handbook page and its copies, and the two pop-up pictures cut from it.** As found: Handbook pp. 22-23, Example 2 "Walk down from E", step 1, and the same words in Read & listen Pitch 1, part 5: **"Start on E, between the two black keys."** On the keyboard D is the key between the two black keys; E is just right of them, and the example's own picture shows E there (four keys A B C D to its left, a black key only on its left side). Rec.: "Start on E, just right of the two black keys": the page and its copies, the pop-up pictures `pops/P1-3-q.webp` and `P1-3.webp`, and the line voiced again.
- [ ] The same example's keyboard runs from A to A, so its black keys read one, two, two (the group of three is cut after its second key), in the chapter that teaches twos and threes. Rec.: draw it to B, or from C.
- [ ] Read & listen Pitch 2, keys that light against the words (marks, both copies): "The two ends" keeps A lit through the sentence about the black key and lights Lowest C only at 12.2 s; "One trap" lights Middle C for 0.9 s; "Example: find Bass C and Treble C", "Left is Bass C, right is Treble C" lights nothing until Middle C at 18.3 s; "Five Cs to know", "Those five" lights only the two end keys. Rec.: retime with the lines' own phrase times.
- [x] Read & listen Pitch 2, "The two ends": "After B comes one more key" lit the left keyboard's B; now the right one (97fdf71, both copies; check_read.py no problems).

### Level books, 24 Dec evening: three more fresh readers (reviews 5 and 6), and what was done on her 18:31 "응" (Library window 2, 37b13c2)
Review 5 read the four shelf books (63 pictures) and the same books in the room order asked of the Dollhouse (50 pictures); review 6 read what was fixed after it (59 pictures). **0 blockers in all three.** Full reports: `_workspace/level-books/records/review-5-shelf-findings.md`, `review-5-new-order-findings.md`, `review-6-findings.md`. Their points on the level books themselves are fixed in the kit (README there, "24 Dec 2026, evening"). `p. N` below is the whole book's page.

**Done in the whole books that evening (`fix_1224.py`, 37b13c2; every live copy, learn/print and the Read & listen pictures follow)**
- [x] Handbook p. 44: "Count 1 +", "Count 1 + a", "Count 1 e + a" under the three pizzas; the three captions set alike.
- [x] Handbook p. 50: a sliver of a notehead beside the last bar line of "Changing time signature".
- [x] Handbook p. 80: the room's three foot lines stood on both pages of Relative minor; now on p. 81 only, and the TRAP block closes under its own line.
- [x] Workbook p. 45 ex. 1 "Add the bar lines" used a dotted minim and a dotted crotchet (Time signatures goes before Dotted notes in the order she agreed): redrawn without them; the answers row on p. 56 follows.

**For the whole books: not fixed**
- [x] (25 Dec, books_1225y.py) **How a count is said stands nowhere in the Handbook or the Workbook.** "+" is a count from Workbook p. 34 on (ex. 3 wants "1–2 + 3–4"; p. 35 ex. 3 "1 (+ 2) +"; p. 36 ex. 2), before any Handbook page of that level shows one (the Handbook's counts are on pp. 44, 45, 52, 54 and 136: Grade 1 and Grade 2 rooms and later); "e" and "a" in "1 e + a" can be taken for note names. The level books' page 3 now says: In a count, + is said "and". Rec.: one line where a count first appears (Handbook p. 42, Dotted notes) and on the Handbook's How to use page. How "e" and "a" are said: *her words*.
- [x] (25 Dec, fix_1225x.py / hb_1225x.py) Handbook p. 59 (Loud and soft), the six bars under REMEMBER: the tallest (ff) is cut off flat at the top of the drawing, about 3 mm; the other five have round tops. The drawing needs headroom.
- [ ] *Her call (a music fact, to check against her sources; not looked up).* Handbook p. 48, table "Bars and bar lines": the double bar line "marks the end of a section, or a change of time signature or tempo". Handbook p. 50 shows a time signature changing after one ordinary bar line ("A new time signature can appear right after a bar line"). The two pages disagree; the reader doubts p. 48.
- [x] (25 Dec, fix_1225x.py) Five "Say it" / "Explain it" tasks have no model answer in the answers rows, while the row for Workbook p. 87 has one ("Model answer: ..."): Workbook p. 8 ex. 5 (find F on a piano you have never seen), p. 131 ex. 5 (why write your fingering in), p. 32 ex. 4 (which note lasts longest), p. 18 ex. 5 (why E to F is a semitone), p. 49 ex. 4 (why quavers are beamed in beat groups). *Her call*: a model answer for each, or for none. (The level books' teacher's note now says such tasks have no single answer.)
- [x] (25 Dec, fix_1225x.py) Answers rows: not in the order of the exercises for Workbook pp. 13, 29, 31, 75 (p. 29: 2, 4, 3; p. 31: 2, 1, 3, 4); the row for p. 43 gives the three signs' names but not "what it tells you", which the task asks; the row for p. 5 opens with the part's name ("Before you play:") where the others open with a task's name; in the row for p. 29 the crotchet of "♩ = 60" is a tiny mark with a wide gap after it; the answers pages carry a "Date" line at the foot (p. 56).
- [x] (25 Dec, fix_1225w.py) Workbook p. 50 ex. 3 "Clap and count" says "Triplets are on Handbook p. 44": now that p. 44 prints the counts, "The counts are on Handbook p. 44" would send the child to them; the row for p. 50 gives no count for ex. 3.
- [ ] Empty lower parts: Workbook p. 37 (Triplets), about 52 mm above the Date line, and the third pizza of Handbook p. 44 (four semiquavers) is not used on it; Workbook p. 43 (Bar lines), about 69 mm; Handbook p. 80 now has 37 mm of white at its foot (the keyboard picture, 73 mm wide, could take it).
- [x] (adf8027, 25 Dec: both are 8 pt now, with the new drawings) Handbook p. 19: the labels "elbow leads" and "sitting back: room for the arm to travel" are about 1 mm high in print.
- [ ] Handbook p. 50: the staff lines of "Changing time signature" run about 1 mm past the last bar line; in the table the "3" and "8" of 3/8 touch (the other six signatures stand apart).
- [ ] Handbook p. 78: "... is a Guest on a one-bar pass: in every new bar she must renew it, so the sign is written again" can be read as if the sign came back in every bar (rec. "her pass ends at the bar line; if she stays for the next bar, the sign is written again"); "posted up front at the start of every line" says one thing twice. The Doorkeeper's card (p. 11) is headed "THE KEY SIGNATURE" while p. 78 says "The key signature is the Doorkeeper's list". "Father Charles" (p. 78, the memory line) has no card: *her call*, probably none needed.
- [x] (25 Dec, books_1225y.py) Handbook p. 60 (Crescendo and accents): "diminuendo (dim., decresc.)": decresc. is short for decrescendo, another word for the same thing, not for diminuendo; REMEMBER says "A hairpin" and nothing on the page names the two signs hairpins. (The reader's point; not looked up.)
- [ ] Small, on Beginner pages: Handbook p. 18 "sit on the front half of the stool opposite Middle C", two rooms before Middle C is taught, no page given. Workbook p. 6 "Mirror check": "Tick what is already right and circle one thing to work on", but the WORK ON column has boxes. Handbook p. 127: "Thumb on C, one finger on each key up to G" does not say the right hand (p. 128's TRAP does); on p. 128 finger runs are split across lines ("then 1 / 2 3 4 5"). Workbook p. 131 "What do you do?": the right choice is the first of the pair in all four rows, and the page has no title and no REMEMBER line. Workbook p. 57: the five tick circles of "Play it" end 1 mm above the "Remember the story?" box. Workbook p. 37 ex. 4 "Try it at the piano" only says to say "trip-o-let" to a steady tap.
- [ ] A foot line that runs over goes on at the page's left edge, under its label (Handbook pp. 120, 125, 133; in the level books wherever a level's name lengthens SEE ALSO): its last words read like an item of their own. Rec.: a hanging indent. The level-book kit follows the Handbook's way until the Handbook changes.
- [ ] Two ways to name a page inside a sentence: "page 7" (the Workbook's own pages) and "p. 6" (a Handbook page); Workbook p. 133 has both. In a level book both are pages of the one book. *Her call*: one form.
- [ ] Colour: the REMEMBER sentence is coral on Handbook pp. 32, 43, 44, 65, 115 and navy on pp. 39, 61, 68; "THINK OF IT" is green on p. 20 and navy on pp. 31, 34 (green is for correct only). (B12 below names the Prelim pages.)
- [ ] Asked before taught, in today's order and the new one alike: Beginner uses "bar" (Workbook p. 29 "in every bar", p. 32 ex. 5 "write the bar number") and 2/4, 3/4, 4/4 (Workbook pp. 29, 31, Handbook p. 41 "4 beats in 4/4, but 3 in 3/4 and 2 in 2/4") before Bar lines and before Time signatures (Prelim); Handbook p. 42's TRAP names staccato ("one above or below it means staccato"), taught later in Prelim; Workbook p. 73 ex. 1 has the G on top of the staff, first shown in Ledger lines (Grade 1); Handbook p. 128 says scales have their own fingering "(Major scales, Prelim)", and no page up to Grade 2 gives one; the red arrow beside the key-signature staff on Handbook p. 79 points at white space. Seen again, listed below: Chef Pepe has no card (pp. 59, 61); "degrees" (Workbook pp. 73-74); two ledger lines and "its relative major" on Handbook p. 77.

**Her calls from the three readers (with what the reader or the builder would do)**
- [ ] Once fingering stands after Bar lines, finger numbers are taught twice: Handbook p. 19 and Workbook p. 5 ex. 1 (Room 1), then Handbook p. 127 opens as if they were new (Clara: "Ten fingers, and every one has a number?"; the same two hands; Workbook p. 130 ex. 1 is Workbook p. 5 ex. 1 again). A recap to keep, or to trim. (Builder: keep for now.)
- [ ] Grade 1 in the new order: Workbook p. 75 ex. 1 and p. 76 ex. 1 are both "Write the major key for each key signature", two pages apart in the level book. Rec.: p. 75's becomes a task on the order of the sharps and flats, or on writing a signature.
- [ ] What comes into Prelim was written for Grade 1: E♯ = F, B♯ = C, F♭ = E, C♭ = B and the word "enharmonic" (Handbook p. 33, lower half; Workbook p. 20 ex. 2-3); "find a sharp, a flat and a natural in a piece you are learning" (Workbook p. 20 ex. 4). Mark the lower half as Extra, or leave.
- [ ] Sizes after the moves: Prelim 52 / 54 pages and 17 rooms, Grade 1 35 / 36, Grade 2 27 / 28. Prelim's running heads then change part from room to room: keep the part's name in the head, or drop it.
- [ ] Level books, page 3: "(Prelim)" alone does not say where to look for a child who has only this book (rec. add "in that level's book, or in the Handbook"); the teacher's copy gives no address for "online" (waits on her opening Read & listen and Ear training); the imprint says "First edition, 2026" and "© 2026" (if first printed in January: 2027?).

**Read & listen (held page), seen while its pictures of pp. 44, 50 and 80 were drawn again; not changed**
- [ ] The pop-up pictures print "&" for a count (her rule: "+"; the two books follow it since 23 Dec): seen on `pops/T11-1`, `T11-1-q`, `T11-2`, `T11-3`, `T12-1`, `T12-2`, `T9-1` ("2 & a", "3 e & a", "on &"); how many of the 860: not counted. A job of its own.
- [ ] Page 80: one line is cued to "table", but the reader's measures of p. 80 have no "table" (the table sits under "h:Major and relative minor ..." and "more"), so the view does not move for that line. Read in the data, not watched.
- [ ] Rhythm 6 (p. 44) says "Think of one beat as a pie"; the Workbook's task and its answers row say "Pizza" (p. 37). One word for it. Read in the data, not heard.
- [ ] Six page pictures of 23 Dec (p009, p010, p045, p052, p054, p136) carry a 5.8 KB metadata chunk (C2PA) added by the file transfer; they show as they should. From 24 Dec pictures go to the Mac inside a .tgz.

### Ear training, "listen and choose" (b09f5ad + e7af4a9): a fresh reviewer, 24 Dec 2026 (Dollhouse window)
The whole report: `_workspace/dollhouse/ear-ladder-1221/review-p40.md` (12 clear problems, 9 her calls, 8 viewer's eye, 9 checked and fine). Sound was judged by recording every note and click the pages schedule; the syllabus PDF was not in its workspace.
- [x] 1 Grade 3 clap test: the count-in (two clicks or three) answered "Two or three beats in a bar?". **11010e5**: no clicks, first beats stronger; the same on the Beat ladder's step "Two or three beats in a bar?".
- [x] 2 Next's Start landed 1,040 px above its step; no opened step scrolled into view. **11010e5**: a step that opens comes to the top.
- [x] 3 Prelim "Sing the tune" was not the exam's task. **11010e5**: the notes, then again slowly, waiting on each note.
- [x] 4 Grade 3 two notes: a "wrong" sound could be the right note an octave away (139 of 3,000). **11010e5**: 0 of 3,000; octave pairs not asked.
- [x] 5 Grade 8 lower part: the three sounds lost the rhythm. **11010e5**.
- [x] 6 "Told after you hear it" was told at once. **11010e5**: the question and the answers come when the playing ends (three sounds and three rhythms).
- [x] 7 Tunes: the right one found without the question (two of three sounds agree). **11010e5**: the right tune is "between" the others a third of the time. Grade 5 triad: the other inversion above or below.
- [x] 8 The result said twice on ear-prep 5 and listen-write 1. **1c06b1e**.
- [x] 9 "This one" looked ready; the instruction came last. **11010e5**.
- [x] 10 One test, three names. **11010e5** (Grades 3 to 5 "Two or three? Then clap it back") and **887e1cc** ("Hum the home note", "Sing five or six notes back", "The lower part, with passing notes"), each in the ladder, the grade page, the mock and the box.
- [x] 11 390 px: the notated rhythms were small and each at its own scale. **887e1cc**: one scale and one left edge for the three; under 480 px two lines of two bars (Grade 5 0.40 to 0.62, Grade 1 0.48 to 1.06). Left: the Prelim echo's two bar cards can still be of two sizes.
- [x] 12 Waiting with nothing to see. **11010e5**: Prelim echo four clicks (was eight), "Listen…" while a question plays. Left: Grades 4 and 5 start after 1.7 to 2.5 s of silence (the line shows meanwhile).
- Viewer's eye, done in **11010e5**: the mock's end lists the tests with ✓ / ✗ and no longer says "Ready for the examiner"; "Higher or lower?" in the mock is one question; no "TRY IT" tag on the choosing pages; the instruction names the thing on the home-note and triad pages; the skill line; one result line a test in the mock.
- [x] Viewer's eye, **887e1cc**: after a round the way on is the big button and "Go again" the quiet one; under 4 of 5 the step says "4 opens step N"; the clap rows say what is new (dotted crotchets; dotted quavers, rests; triplets, semiquavers); one heading and one result line on the tests not changed (intervals, positions, cadences). The big title on the home only: **7bdd521**. Left: "Sing a longer tune back" is the row name at Grade 2 and at Grade 3.
- *Her call*, each with the Dollhouse's rec.: the clap test's order at Grades 3 to 5 (rec. keep two-or-three first: the notation would give it away); play twice by itself, and no Again in the mock (rec. yes in the mock only); long tunes that differ by one note, and no wrong tune that differs in rhythm; 2nds among Grade 3's two notes (모름: is that what examiners play?); small pools (Grade 8 lower part 6, Grade 2 two notes 14); "Next" following the exam grade (rec. no); the numbers strip first on the page.
- [x] **Her 24 Dec 22:22 "추천대로"** to the four calls the Dollhouse put to her: the clap test's order at Grades 3 to 5 stays (two or three first); in a mock exam the passage is played twice by itself and there is no Again (**7bdd521**; practice keeps Again); the big "Ear training" title is on the home only (**7bdd521**; inner pages start 151 px higher on a phone); the Grade 7-8 memory tests stay played from memory. Still hers, not asked yet: long tunes that differ by one note and no wrong tune that differs in rhythm; 2nds among Grade 3's two notes; small pools; "Next" following the exam grade; the numbers strip's place; two lines of two bars for the rhythms on phones.
- [x] Small pools (her 24 Dec 23:35 "계속 추천대로"). **8163f65**: Grade 2 two notes 14 → 24 questions (12 pairs, each spelt as a 3rd or a 5th); two parts heard in A, B♭, C or D where the passage is on white keys (different hearings: Grade 6 24 → 84, Grade 7 20 → 80, Grade 8 6 → 18); the home note 16 → 64. Checked by the Dollhouse alone (the keys played and the spellings by computing; no fresh reviewer: no new page, no new words). Left, by count of different questions a step (1,500 draws each): "Which note was it?" 5, the Prelim beat test 6 tunes, Grade 1's tune shapes 6, the Grade 8 and Grade 7 memory phrases 8 and 10 (new music would have to be written), major or minor 10. The cadence steps count 6 to 12 by kind and tune, and are heard in more keys than that.
- *Her call* (the house, **f148d06**, 25 Dec): the house's room order is applied (Library window 2's `house_order_1224.py`). The placement check was NOT changed: Grade 1's six still ask "Until the bar line", the question of Sharps, flats and naturals, now a Prelim room, and Prelim's six ask nothing about sharps and flats. Rec.: apply `_workspace/dollhouse/house-order-1225/p47-placement.py` (that question to Prelim's six, "How many beats in a bar?" gives way; Grade 1's free place to Finding the key) on the day the Library can print the shelf's "Where do I start - the Handbook check.pdf" again: the paper changes from Prelim's third question on.

### Learn Pitch 2's drill, note-names level 6 (e2444dc, 25 Dec; Dollhouse window): a fresh reviewer, two passes
"Middle C, the five Cs and the octave" (`drills.html?drill=note-names&tab=drill&level=6`), asked by the Library room window on her 24 Dec 23:57 "1,2,3 추천대로". The reviewer's report and what was done: `_workspace/dollhouse/pitch2-drill-1225/review-p48.md`.
- [x] First pass, all fixed before the commit: four octaves drawn with five Cs let every name be found by a count that is false at a piano (now the page's own picture: 88 keys, a dot on each of the eight Cs); names too small; oval buttons at 320 px; the octave sentence moved the keyboard; two or three reds after an answer; a red focus ring; "higher than the red one" pulled to High C (now "above / below the red C"); Korean wording.
- [x] Second pass, fixed and then checked by the builder only: the joining lines were navy on the game's navy panel; on phones the buttons sat under the wrong dots (now fanned out round Middle C, 44 px, a line from each to its own C; the three outer dots hidden at 320 px); the big names never applied; the game's names 8 px.
- [x] Found by the reviewer in the round code, every drill: after a right answer the next question came by itself and "Next" stayed under it; pressing it swapped the unanswered question, uncounted. Fixed in e2444dc.
- *Her call.* Two of the five octave questions as two octaves ("Tap the C two octaves above the red C": the page says High C is two octaves above Middle C). Rec.: yes; not built.
- *Her call.* A tap sounds its C (after an answer too, so the five can be heard low to high). Keep, or silent? Rec.: keep. Not heard on a real device.
- *Her call (with Library window 2).* The house's room "Middle C and the octave" still lists level 3 (two octaves, both ways) as its drill, since `house.json` and the level books read the rooms' lists. Rec.: level 6 first, then level 3, on a day the Library can follow.
- [ ] From the reviewer, not done (older, every drill page): the card starts about 370 px down, so "Next" is below the first screen at 390 x 664 and 1280 x 720; in game mode a miss shows for 1.2 s.

### Prelim, Grade 1 and Grade 2 level books: three fresh reviewers, 24 Dec 2026 (Library window 2)
Each reviewer read every page picture of one book (46, 39 and 29 pages), followed every reference and worked every answer row (22, 17 and 14 rows: no wrong answer). Their points about the level books themselves are fixed in the kit (`_workspace/level-books/README.md`). What follows is about the whole books' own pages and the house's order: nothing here is fixed yet. (One reviewer compared with an old staged copy of the whole books and reported "&" counts on Handbook pp. 44, 54 and Workbook p. 37: not so, the shelf's books print "+" since 23 Dec.)

**The house's room order: asked before it is taught (her call each; a change is the Dollhouse's line in `HB_GRADE_FLOORS`, then the Handbook's "The levels" pages and the level books follow)**
- [x] (house f148d06, level books 25 Dec, pp. 9-10 25 Dec evening) *Her call: YES, 24 Dec 18:31 ("응").* Prelim, Major scales and Minor scales (Handbook pp. 75-77, Workbook pp. 73-74) use sharps, flats, naturals, tones and semitones: Workbook p. 73 ex. 1 "one note is missing its sharp. Add it", ex. 2 "Write T or S", ex. 3; p. 74 ex. 1-3 (B♭, E♭, G♯, C♯; a natural sign and two ledger lines on Handbook p. 77). Tones and semitones (Handbook p. 32, Workbook p. 18) and Sharps, flats and naturals (pp. 33-34, Workbook pp. 19-20) are Grade 1 rooms. Rec.: those two rooms into Prelim, before Major scales (6 pages; Grade 1 gets shorter). **Asked of the Dollhouse on the board, 24 Dec (`_workspace/level-books/house_order_1224.py`, prepared, not applied). Open until the house has it; the books in that order are built and read by fresh readers, and go to the shelf the day the house changes.**
- [x] (house f148d06, level books 25 Dec, pp. 9-10 25 Dec evening) *Her call: YES, 24 Dec 18:31 ("응").* Prelim, Time signatures (Handbook pp. 49-50) stands after Dotted notes and Ties, whose pages already use 3/4 and 2/4 (Workbook p. 34 ex. 2-3, p. 35 ex. 1, p. 36 ex. 2; the picture on Handbook p. 43). Beginner's Bar lines page shows three bars of 3/4 without naming the sign. Rec.: Time signatures before Dotted notes. **Asked of the Dollhouse with the line above. Time signatures' own practice page used two dotted notes (Workbook p. 45 ex. 1): redrawn without them, 37b13c2.**
- [x] (house f148d06, level books 25 Dec, pp. 9-10 25 Dec evening) *Her call: YES, 24 Dec 18:31 ("응").* Grade 1, Key signatures: Workbook p. 75 ex. 1 "Write the major key for each key signature" and Handbook p. 81 step 1 ask for what Finding the key teaches (Handbook p. 79, Workbook p. 76: Grade 2; in the Handbook's own order it stands between Key signatures and Relative minor). Workbook p. 76 ex. 3 was titled "Warm-up for Relative minor", a Grade 1 room (the Grade 2 level book prints "Looking back: which minor?" there). Rec.: Finding the key into Grade 1, between Key signatures and Relative minor (2 pages). **Asked of the Dollhouse with the two lines above.**
- [x] *Her call: YES, 24 Dec 18:31 ("응").* Grade 2, Workbook p. 50 ex. 3 "Clap and count": triplets and semiquavers counted aloud, but how to count four semiquavers ("1 e + a", her rule) is printed nowhere in the Handbook. Rec.: the count under the third pizza on Handbook p. 44, and under the bar on Workbook p. 50. **DONE 37b13c2: Handbook p. 44 prints the three counts. The bar on Workbook p. 50 is left as it is (the 24 Dec evening section above: its line could say "The counts are on Handbook p. 44").**
- [ ] *Her call.* Prelim, Workbook p. 45 ex. 2 "Beam them": beaming by the beat is Groups and beams (Grade 2, Handbook p. 54). Rec.: keep (the instruction carries the rule).
- [ ] *Her call.* Prelim's Mood words (Handbook p. 67: "Speed words say how fast; mood words say how it feels") comes a level before Speed words (Grade 1, Handbook p. 64). Swap, or accept.
- [ ] *Her call.* The floors' sentences (cover and contents of each level book, and Handbook pp. 9-10): Grade 2's "Major, minor and perfect, beams, triplets and upbeats, finding the key, ..." does not show where one topic ends. Rec.: "Major, minor and perfect intervals; beams, triplets and upbeats; finding the key; the pedals; chords in a key and the primary chords; motifs and phrases."

**For the whole Handbook (found through the level books)**
- [ ] "Extra" stands five times on four pages (10, 65, 68, 128) and is explained nowhere; the level books' How to use page now says "Extra marks something good to know that you do not need yet": the same line belongs on the Handbook's own How to use page (and her yes to its wording).
- [ ] Chef Pepe speaks on Handbook pp. 59 and 61 (Beginner, Prelim) and has no card on "Meet the cast" (p. 11); the seven cards carry no picture of their chess piece.
- [ ] The LISTEN lines end in the chapter's number inside its part ("Read & listen › Pitch › 6"), which a level book shows nowhere else (its rooms are numbered by level). The level books explain it in one sentence; the chapter's title in the line would need no explaining.
- [ ] Handbook p. 64: "the music and the room decide the rest" (the hall), on a page a level book labels ROOM 8. *Her call*: "hall".

**Prelim** (`p. N` = the level book's page; HB n / WB n or "Handbook p. n" / "Workbook p. n" = the whole book's page). Full report: `_workspace/level-books/records/review-3-prelim-findings.md`.
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B1. p. 24, ex 3 "Book every seat" (WB p. 45):** the instruction says "Draw one note or rest in the dashed seats", but the key rejects a rest in both 3/4 carriages ("in 3/4, beats 2 and 3 are not one minim rest"), a rule taught nowhere in this book. Fix: "Draw one note" for the 3/4 train (a rest only in the 4/4 train), or teach the rule on p. 22.
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B2. p. 17, ex 3 "Ode to Joy: count it" (WB p. 34):** the answer needs "+" for the quaver after the dotted crotchet ("1–2 + 3–4"), but p. 16 (HB p. 42) never shows how a dotted crotchet is counted; the count first appears one page later (p. 18 ex 3: "1 (+ 2) +"). Fix: one counted example on p. 16, or print the "+" as a worked box.
- [x] (25 Dec, fix_1225x.py / hb_1225x.py) (HALF DONE 25 Dec: Workbook p. 53 ex. 2 now says what D.C. al Fine means; left: Handbook p. 57 itself, and D.S. al Fine / al Coda on Workbook p. 51) **Should fix.** **B3. pp. 26 and 28 (WB pp. 53, 51) use "D.C. al Fine", "D.S. al Fine" and "D.S. al Coda"** (p. 26 ex 2; p. 28 ex 2 no. 3 and ex 4 nos. 2–3), but p. 25 (HB p. 57) shows D.C., D.S., Fine and coda only singly and never says what "al" means. Fix: two lines on p. 25: "D.C. al Fine: back to the beginning, play to Fine." "D.S. al Coda: back to the sign, play to 'To Coda', jump to the coda."
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B4. p. 11, ex 2 "Draw it" (WB p. 13):** "A in a space", "B on a line", "G on a line" in the bass lie below the lowest note drawn on p. 9 (bass C), and the names of the lines and spaces are taught in the next room (pp. 12–13). Fix: move the exercise to p. 15, or keep to notes that p. 9 shows.
- [x] (25 Dec, fix_1225x.py / hb_1225x.py) **Should fix.** **B5. p. 43 (HB p. 85):** the 3rd is green (the "E" disc, "3rd", "E, the 3rd"; RGB 46,157,143). House rule: green only for correct or practised. Fix: a navy outline or a coral tint.
- [x] (25 Dec, fix_1225x.py / hb_1225x.py) **Should fix.** **B6. p. 9 (HB p. 27):** "Only Middle C sits between the two staves." The picture on the same page shows B above the bass staff and D below the treble staff, and p. 11 ex 3 marks "D sits in the space just below the treble staff" as true. Fix: "Only Middle C needs a short line of its own between the two staves."
- [x] (25 Dec, fix_1225x.py / hb_1225x.py) **Should fix.** **B7. pp. 25 and 26 REMEMBER (HB p. 57, WB p. 53):** "jump back at the sign". In this room "the sign" is the segno, where nothing happens the first time; the jump is at D.C. or D.S. Fix: "At D.C. or D.S. jump back; stop at Fine, or jump to the Coda." Also the table row shows the segno 𝄋 but names it "D.S. (dal segno)"; p. 26 ex 3 asks for "a sign (𝄋)" and "D.C. or D.S." separately, so name them separately.
- [ ] **B8. p. 28 ex 4 and p. 26 ex 3 (WB pp. 51, 53):** the segno is about 2 mm high ("𝄋 B", "a sign (𝄋)") against 5.5 mm on p. 25; the answers to maps 2 and 3 depend on seeing it. The coda in "⊕ E" is a circled plus, not the sign drawn on p. 25. Fix: larger segno, the same coda drawing.
- [x] (25 Dec, fix_1225w.py) **B9. pp. 39, 42 (WB pp. 73, 74): "degrees"** ("semitones between degrees", "between each pair of degrees", "three degrees move") is never used or explained on pp. 38, 40, 41, which say "notes 3–4" and "3, 6 and 7". Fix: say "notes" (as p. 39 ex 4 does), or define the word on p. 38.
- [ ] **B10. p. 24, ex 2 "Beam them" (WB p. 45):** the quavers are printed with flags, so the child's beam lands on top of flags; nothing is worked. Fix: stems without flags, or "write the bar again underneath" with the first pair done.
- [ ] **B11. p. 12 (HB p. 28):** the letters under both staves are in a thin Times-like face, unlike the bold serif of pp. 27 and 38 and the sans of p. 9 (looks like a font that did not load), and sit 1.5–2 mm left of their notes. The bass row runs on to B, C and D (D written above Middle C's ledger line) while the treble row shows only E to F; pp. 9 and 11 put D below the treble staff.
- [ ] **B12. REMEMBER sentence colour:** navy on pp. 5, 9, 21, 30, 38; coral on pp. 12, 16, 19, 25, 27, 33, 36, 40, 43. Pick one.
- [ ] **B13. Two blues outside navy and coral:** p. 13 (HB p. 29), the letters over the space notes (F A C E, A C E G) and "they spell FACE" (RGB 91,98,200); p. 34 (HB p. 63), the "lift" arrows and words (RGB 91,111,213).
- [ ] **B14. p. 22 (HB p. 50), "Changing time signature":** a stray tick about 1 mm high to the right of the staff; the five staff lines poke past the last bar line. In the table the C sign is drawn larger than the cut C. p. 23 ex 3 (WB p. 44) types them as a text "C" and "¢", not the signs of p. 22.
- [ ] **B15. Tight gaps:** p. 14 (WB p. 14), the answer lines of ex 2's second row sit 1 mm above the REMEMBER THE STORY box; p. 7 (WB p. 132), the tick circles of ex 5 sit 1 mm above the story box; p. 14 ex 3, the fourth staff of each row is 0.5 mm off the others and runs 0.6 mm past the right margin.
- [ ] **B16. Empty foot on write pages:** p. 29 (77 mm, a quarter of the page), p. 35 (60 mm), p. 24 (56 mm), p. 8 (50 mm), p. 26 (50 mm), p. 10 (39 mm), p. 17 (37 mm), p. 31 (35 mm).
- [ ] **B17. Line breaks:** p. 37 ex 2 (WB p. 64) splits "F" / "gracefully"; p. 43 caption ends with "one." alone on a line; p. 39 ex 1 (WB p. 73) labels wrap ("the note that needs a / sharp", "semitones between / degrees") and the second is not aligned with itself.
- [x] (25 Dec, fix_1225x.py / hb_1225x.py) **B18. p. 43 (HB p. 85), left diagram:** the lines run through the words "5th", "3rd", "root".
- [ ] **B19. Uneven pictures:** p. 41 (HB p. 77) has three staves at three sizes (about 13, 16 and 9 mm high); p. 19 (HB p. 43), the "Tie" and "Slur" boxes differ in height and their staves do not line up.
- [ ] **B20. p. 19 "Tie" box (HB p. 43):** two minims tied with no bar line (a semibreve in real music), under a text that says a tie "can carry a note across the bar line". Fix: add the bar line between the tied notes.
- [ ] **B21. Titles:** p. 18 ex 3 (WB p. 35) "Try it at the piano" is a clapping task; p. 26 ex 2 (WB p. 53) "Make a map" asks for the order of a map, which is run into the sentence ("A B Fine C D D.C. al Fine") instead of the boxes used on p. 28.
- [x] (25 Dec, fix_1225w.py) **B22. p. 15, ex 3 (WB p. 15):** "Not sure? The Remember line in this room helps." It does not: "Start from a note you know: bass F, Middle C or treble G" answers none of the four statements; p. 13 does. Fix: "Not sure? Look at p. 13."
- [ ] **B23. p. 20, ex 2 (WB p. 36):** "counting the '+' inside each dotted crotchet" is unclear with no model. Fix: print the count under bar 1.
- [ ] **B24. pp. 6–7 (HB p. 130, WB p. 132): "one notch"** for 60 → 66 → 72 → 80: on a metronome dial that is two notches (60, 63, 66, 69, 72, 76, 80). p. 5 itself says "one step up". Fix: "step" throughout.
- [x] (25 Dec, fix_1225w.py) **B25. p. 7, ex 2 (WB p. 132):** "faster to fix a slip" is hard to parse. Fix: "playing faster to fix a slip".
- [x] (25 Dec, fix_1225w.py) **B26. p. 10, ex 3 (WB p. 12):** "Treble G and bass F are both note [ ] from Middle C." Fix: "are both the [ ]th note from Middle C (count Middle C as 1)".
- [x] (25 Dec, fix_1225w.py) **B27. p. 26, ex 3 (WB p. 53):** "a Coda sign" and "Fine or Coda" ask for the coda twice; most pieces at this level have no segno or coda. Fix: one coda row; allow "none".
- [ ] **B28. p. 30 (HB p. 61):** the labels in "Same notes, four touches" are about 6–7 pt ("slur: joined, no gap"); the page's text is about 11 pt against 13 pt on p. 9 (pp. 38 and 44 likewise).
- [x] (25 Dec, books_1225y.py) **B29. pp. 21, 23 REMEMBER (HB p. 49, WB p. 44): "(in simple time)"** is explained only on p. 22 and its opposite is Grade 1; in the one line to remember it raises a question this level cannot answer.
- [ ] *Her call (taste).* **B30. pp. 33–34 (HB pp. 62–63):** slurs are drawn above the stems; pp. 19 and 31 put them at the note heads (the usual place when stems go up).
- [ ] *Her call (taste).* **B31. p. 32 (WB p. 60) repeats itself:** two true/false sets, two play tasks, and a "Name the mark" with the title of p. 31 ex 1. p. 35 ex 2 (WB p. 61): every answer is "drop, lift".
- [ ] *Her call (taste).* **B32. Five write pages have no music or picture at all** (pp. 29, 32, 35, 37, 42); p. 35 ex 1 describes notation in words ("a curve over C D E") instead of showing it.
- [ ] *Her call (taste).* **B33. Staves to draw on:** spaces of 3.7 mm (p. 11), 3.9 mm (p. 39) and 3.2 mm (p. 46 ex 3, three stacked semibreves); the project's drawing rule elsewhere is about 5 mm.
- [ ] *Her call (taste).* **B34. p. 23, ex 1 (WB p. 44):** the model answer writes a time signature with a slash ("3/4").
- [ ] *Her call (taste).* **B35. p. 30 picture (HB p. 61):** the tenuto bars are drawn shorter than the legato bars though labelled "full length".
- [ ] *Her call (taste).* **B36. p. 43 left diagram (HB p. 85):** C, E, G sit on the three middle lines of a five-line stave with no clef; neither clef has them there (the picture below it, with Middle C on its short line, is the true one).
- The Workbook's answer rows, as this level's teacher copy shows them:
  - [ ] **A21. Teacher p. 48:** two rows and a note, the rest of the page empty. Tighten p. 47, or use the room for A22.
  - [ ] **A22. Teacher p. 47, no count for p. 20 ex 2 "Clap and count":** a parent cannot check it. Add: "1 (2) + 3 4 | 1 (2 3) 4 | 1 (2) + 3 (4 | 1 2 3 4), brackets = held".
  - [ ] **A23. Teacher p. 47, row p. 23:** "2/2 (4/4 also fits), 4/4": the fourth bar (four crotchets) also fits 2/2; say so, as for the third.
  - [ ] **A24. Teacher p. 47, rows p. 17 "Sums" and p. 23 "Time signatures":** two-column exercises answered row by row without saying so. Add "(row by row)".
  - [ ] **A25. Teacher p. 47, order and labels:** row p. 11 gives ex 1, ex 3, ex 2; "Story" stands first in row p. 20, mid-row in p. 39 and last elsewhere, whatever its place on the page; row p. 42 "T, F, T." has no label; row p. 17 breaks the count "1 2 3 / 4".

**Grade 1** (`p. N` = the level book's page; HB n / WB n or "Handbook p. n" / "Workbook p. n" = the whole book's page). Full report: `_workspace/level-books/records/review-3-grade1-findings.md`.
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B1.** p. 26 · Workbook p. 46 · Ex. 1 "write the count in each box": the seven boxes are 3.6 × 4.4 mm, and the music takes 104 mm of a 179 mm frame. A child cannot write a digit in them. Fix: draw the music 1.7 times larger, boxes at least 8 mm.
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B2.** p. 8 · Workbook p. 17 · Ex. 1: the model answer is "Middle C" and so is the next answer, but the boxes are 12 × 8 mm. Fix: answer lines as in p. 7 Ex. 2.
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B3.** p. 29 · Workbook p. 62 · Ex. 1: five blanks of 17 mm for "Adagio", "Andante", "Moderato", "Allegro", "Presto". Fix: blanks of about 28 mm (the row has the room) or two rows.
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B4.** p. 36 · Workbook p. 85 · Ex. 3: six blanks of 17 mm for "minor" to "diminished". Fix: allow "maj, min, dim" in the instruction (p. 35 Ex. 2 allows "dim or aug"), or widen.
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B5.** p. 38 · Workbook p. 134 · Ex. 2 "Number the checks in the order of the scan": the rows are printed in the order of the scan (key, time, first notes, rhythm, patterns, marks), so the answer is 1 to 6 down the column. Fix: shuffle the rows (rhythm, key, marks, first notes, time, patterns) and change the answer row.
- [ ] **Should fix.** **B6.** p. 12 · Handbook p. 34 · THE RULE ("only that line or space, in that octave, and only until the bar line") is words only, on a page with 75 mm of empty bands. The first music that shows it is the exercise on p. 14. Fix: a two-bar example under the rule (F♯, F, the F an octave higher, then F in the next bar), the signs in red.
- [x] (25 Dec, early_1225.py) **Should fix.** **B7.** p. 28 · Handbook p. 64 · the dial: its six words are under 2 mm high and "slow" and "fast" are 1.1 mm, the smallest type in the book. "Largo", "Adagio", "Allegro" and "Presto" touch or overlap the coloured band. Fix: larger words, set clear of the band.
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B8.** p. 20 · Workbook p. 75 · Ex. 1: the word comes before the blank ("major ___"), so the model answer reads "major G". Fix: "___ major", as on p. 23 ("___ minor").
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B9.** p. 27 · Workbook p. 47 · Ex. 5 "Try it at the piano": "Say “ba-na-na, ba-na-na” and step only on “ba”". p. 29 · Workbook p. 62 · Ex. 4 "Play it": "Walk at Andante saying 1 2 3 4, then jog at Allegro. Then clap both." Neither uses the piano. Fix: title both "Move it", or change the task ("play one key on each “ba”").
- [x] (25 Dec, fix_1225w.py) **B10.** p. 23 · Workbook p. 77 · Ex. 4: "C major and A minor share every note." The answer is T, but p. 22 has just given A minor the clue note G♯. Fix: "C major and A minor share a key signature."
- [x] (25 Dec, books_1225y.py) **B11.** p. 25 · Handbook p. 52 · the caption breaks inside the count: "“1 + a, 2 +" then "a”." on a line alone. Fix: keep the count on one line.
- [x] (25 Dec, books_1225y.py) **B12.** p. 6 · Handbook p. 31 · traps 1 and 3 are one mistake said twice: "Reading ledger lines from the wrong end: step out from the staff." and "Counting from the outside in: the first ledger line is the one nearest the staff." Fix: merge.
- [ ] **B13.** pp. 21, 22 · Handbook pp. 80, 81 · LISTEN, SEE ALSO and PRACTISE IT are printed on both pages of the room (smaller and between rules on p. 21). Every other two-page room has them once, on its second page. Fix: drop them on p. 21.
- [ ] **B14.** p. 13 · Workbook p. 19 · Ex. 3: the fourth staff of each row runs 1.7 mm past the right edge of the text area. Fix: move the rows left.
- [ ] **B15.** p. 39 · Workbook p. 135 · Ex. 3: "Cover each bar with a card as you play it." does not say what to play. Fix: "… as you play today's piece from the log."
- [ ] **B16.** p. 37 · Handbook p. 131 · "5 patterns: steps, skips, repeats, sequences". "Sequences" is explained neither in this book nor in Prelim. Fix: "the same shape a step higher or lower".
- [ ] **B17.** p. 8 · Workbook p. 17 · Ex. 4: "step down to Low C and up to High C, naming every ledger note". "Low C" and "High C" are not on pp. 5 and 6, and "every ledger note" leaves open whether the notes on the staff are named too. Fix: say which C (two ledger lines below the bass staff, two above the treble staff) and "name every note".
- [ ] **B18.** p. 27 · Workbook p. 47 · Ex. 2: bar 3 is crotchet, quaver, crotchet, quaver. Pages 24 and 25 show only three quavers or one dotted crotchet to a beat. Fix: add this pattern to "Counting 6/8" on p. 25, or print the counts 1 3 4 6 under bar 3.
- [ ] **B19.** p. 5 · Handbook p. 30 · the grey label "on the staff" stands over D (below line 1) and G (above line 5), which p. 6 calls "a note just outside the staff". In the bass picture two notes are labelled "C" and nothing says which is Middle C, though the sentence above is about Middle C. Fix: "no ledger line"; label the upper C "Middle C" in red.
- [x] (25 Dec, early_1225.py) **B20.** p. 32 · Workbook p. 63 · Ex. 2: "The music slows down in bar 1." The rall. stands over the second half of bar 1 and holds through bar 2. Fix: "The music starts to slow down in bar".
- [ ] **B21.** p. 10 · Workbook p. 18 · "T" means tone in Ex. 1 and true in Ex. 3 on the same page. Fix: "tone · semitone" written out in Ex. 1.
- [x] (25 Dec, early_1225.py) **B22.** p. 29 · Workbook p. 62 · "The fastest speed word is a squirrel that has had too much of which drink?" Fix: "is like a squirrel".
- [ ] **B23.** The Remember box on the pages to read: navy words on pp. 5, 11, 33, 37, red words on pp. 9, 15, 19, 21, 24, 28, 30. Fix: one style.
- [ ] **B24.** "Remember the story?" box: at the top on pp. 26, 29, 38; between Ex. 1 and Ex. 2 on p. 17, 1.7 mm under the "step · skip" row, where it reads as part of Ex. 1; at the foot on pp. 7 and 35, 1.3 mm under the last table rule. Fix: one place, more air.
- [ ] **B25.** p. 13 Ex. 2 and p. 23 Ex. 1 · the first answer is filled in, but the instruction does not say "The first is done." as the others do.
- [ ] **B26.** p. 27 · Workbook p. 47 · Ex. 3: "a piece in 9/8 or 12/8" with a BAR box, in "a piece you are learning or listening to". Few Grade 1 pieces are in 9/8 or 12/8, and a bar cannot be found by listening. p. 14 Ex. 4 "a sign wiped out by a bar line" is hard to point at. Fix: no BAR box for the 9/8 row; "a note that is sharp or flat in one bar and plain in the next".
- [ ] **B27.** p. 21 · Handbook p. 80 · the table heading runs to a second line for one word: "Major and relative minor (up to three sharps or flats; every key signature has a" then "pair)". Fix: "Major and relative minor, up to three sharps or flats".
- [ ] *Her call (taste).* **B28.** Colours · p. 16 "skip" and its arc, and p. 30 "accel." and its dots, are light blue (#5b6fd5). p. 33 the 3rd of every triad is teal (#2e9d8f). House rule: navy and red, green only for correct (used that way on p. 6).
- [ ] *Her call (taste).* **B29.** p. 16 · Handbook p. 36 · step and skip are marked with a curve from note to note, which reads as a slur; Prelim has just taught slurs and ties. Her October rule for the Lesson Books was a straight bracket with its word.
- [x] (25 Dec, books_1225y.py) *Her call (taste).* **B30.** p. 6 · Handbook p. 31 · "the rungs appear one by one … Those rungs are the ledger lines". She ruled out "rung" as too hard a word (11 Oct).
- [ ] *Her call (taste).* **B31.** p. 24 · Handbook p. 51 · "Compound time is a skipping rope": said once, never explained, and not one of her pictures.
- [ ] *Her call (taste).* **B32.** p. 18 · Workbook p. 22 · Ex. 3: "a 4th" above F gives B. Right by number, but it is the one harsh 4th on the white keys when the child plays it. G or C as the given note gives a plain 4th.
- [ ] *Her call (taste).* **B33.** p. 21 · Handbook p. 80 · "a minor 3rd (3 semitones)" beside "two keys between", then p. 33 "3 keys between is a major 3rd": two ways of counting meet on the number 3. Drop "(3 semitones)" or write "3 semitones, that is 2 keys between".
- [ ] *Her call (taste).* **B34.** The staves to draw on (p. 18 Ex. 3, p. 36 Ex. 1) are 3.2 mm between lines. Her rule for drawing was about 5 mm.
- [ ] *Her call (taste).* **B35.** Free space: 75 mm in three bands on p. 12, about 80 mm in four bands on pp. 16, 25 and 31, 55 mm at the foot of p. 8, and 34 to 46 mm at the foot of pp. 10, 20, 29, 39.
- [ ] *Her call (taste).* **B36.** p. 33 · Handbook p. 87 · the small keyboard carries two sets of numbers at once: 1 2 3 and 1 2 for the keys skipped, ①③⑤ for the notes played.
- [ ] *Her call (taste).* **Beginner.** I had no pages or plan for it. The 4 Beginner brackets match the room list in the brief; whether "Low C" and "High C" (B17) are taught there I cannot say.
- [ ] *Her call (taste).* **Grade 3, 4 and 5 brackets** (5 references): "The circle of fifths (Grade 3)" twice, "Listening: major or minor, finished or not (Grade 3)", "Rhythm: off the beat, Grade 4", "Irregular time (Grade 5)". No plan for those levels.
- [ ] *Her call (taste).* **Online.** Whether "Read & listen › Pitch › 6" and the rest exist under those numbers, and whether Room 12 exists online.
- [ ] *Her call (taste).* **The big books' own pages.** I saw only this book and the edits table, so I cannot tell whether a picture or a line was lost in the cut.
- [ ] *Her call (taste).* **Print.** Colour, trim and binding. On p. 38, second staff, each staff line has a slightly darker point just after the key signature (one pixel at this size); look at the PDF at 400% to see whether it prints.
- [ ] *Her call (taste).* Sound and film: not applicable.
- [ ] *Her call (taste).* **Prelim**, the same miss as A1: ../prelim/student-text.txt line 278 "your plan from page 132" (the plan is on Prelim p. 7), line 1188 "exercise 4 on page 51" (Prelim p. 28), and line 555 "on page 14", which is right only by chance (Workbook p. 14 is Prelim p. 14).
- [ ] *Her call (taste).* **Grade 2**: "sostenuto Extra" has the same unexplained "Extra" as A3; p. 15 Ex. 3 is titled "Warm-up for Relative minor", which Grade 1 has already taught (A7).
- The Workbook's answer rows, as this level's teacher copy shows them:
  - [x] (25 Dec, fix_1225x.py / hb_1225x.py) **A9.** Teacher's p. 40 · one written exercise has no answer and the footnote does not cover it: p. 10 Ex. 5 "Say it" ("Write in one sentence why E to F is a semitone even though both keys are white."). Fix: add "Say it: there is no black key between E and F; F is the very next key." The other 15 exercises without an answer are playing, clapping, tick-chart or find-it tasks, which the footnote covers: p. 8 Ex. 4; p. 10 Ex. 4; p. 14 Ex. 4; p. 17 Ex. 4; p. 20 Ex. 3; p. 23 Ex. 5; p. 26 Ex. 4; p. 27 Ex. 2, 3, 5; p. 29 Ex. 4; p. 32 Ex. 4; p. 36 Ex. 4; p. 39 Ex. 2, 3.
  - [x] (25 Dec, fix_1225x.py) **A10.** Teacher's p. 40 · the worked example is in some rows and left out of others. In: p. 7 Ex. 1 (8 answers for 8 staves), p. 10, p. 17, p. 18, p. 20 Keys, p. 26, p. 29 Order, p. 35, p. 36, p. 38, p. 39. Left out: p. 7 Ex. 2, p. 8, p. 13 Black keys, p. 14 Sharp / flat, p. 23, p. 29 Meanings, p. 32 Changing speed. A teacher marking down a column is one place off. Fix: one rule for every row (give the done one first, in brackets).
  - [x] (25 Dec, fix_1225x.py / hb_1225x.py) **A20.** Teacher's p. 40 · row p. 27: "Bar lines: 9/8 after the 3rd and 8th notes." The exercise also asks for "a final bar line at the end". Fix: add "final bar line after the 11th note."
  - [x] (25 Dec, fix_1225x.py) **A21.** Teacher's p. 40 · row p. 20 gives Ex. 2 before Ex. 1. True-or-false answers are labelled four ways: no label (p. 7), "Check it", "True or false", "T/F". Fix: number the answers by exercise, in page order.
  - [x] (25 Dec, fix_1225x.py) **A22.** Teacher's p. 40 · three answers break across a line end: "C E♭ / G" (row p. 35), "F♭ = / E (white)" (row p. 14), and "B♭." alone on a line (row p. 13). Fix: no-break spaces inside one answer.

**Grade 2** (`p. N` = the level book's page; HB n / WB n or "Handbook p. n" / "Workbook p. n" = the whole book's page). Full report: `_workspace/level-books/records/review-3-grade2-findings.md`.
- [ ] **Should fix.** **B1. p. 23 (HB 90), "The three primary chords": half the block is blank.** The heading rule and four lines of text ("I, IV and V are the strongest chords of a key … C E G, F A C, G B D …") fill only the left half; the right half, about 84 × 40 mm, holds nothing (no object in the PDF either). It looks like a picture that never arrived. Fix: put I, IV and V of C major there on a staff, the twin of the A minor staff below; or set the text full width.
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B2. p. 13 (WB 50), exercise 3 "Clap and count": "Triplets and semiquavers: tap a steady beat with your foot and clap while counting aloud."** How to count four semiquavers is taught nowhere: not on p. 10 (the pizza says only "one beat cut in 4"), not in Beginner, Prelim or Grade 1 (semiquavers are a note value there), and "1 e + a" is nowhere in the whole Handbook or Workbook (the copies I found). Fix: on p. 10 (HB 44) add the count under the third pizza ("1 e + a"), and on p. 13 print the counts under bar 2 or say "semiquavers: 1 e + a".
- [ ] **Should fix.** **B3. p. 16 (HB 68), picture "pedal down: dampers lifted".** The five dampers are raised by exactly one string, so four of them sit on the string above and only the bottom string is free. It shows dampers on strings under the words "dampers lifted". Fix: raise them half a space, clear of every string.
- [ ] **Should fix.** **B4. p. 27 (HB 116), picture "section: question + answer".** The arc over the lower row of bars is drawn through the upper row (it crosses all four blocks). Fix: move the lower row and its arc down about 3 mm.
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B5. p. 13 (WB 50), exercise 1: "Write a count in every other box."** "Every other" reads as every second box. Fix: "Write the count in each empty box."
- [x] (25 Dec, fix_1225w.py) **Should fix.** **B6. pp. 6 and 7 (WB 23, 24): 27 key-counts and no keyboard on either page.** The only keyboards are on p. 5, they run C to B, so "E up to C" (p. 7) runs off the end, and in double-sided print p. 5 is the back of p. 6. Fix: a two-octave keyboard strip at the foot of p. 6 (28 mm free) and p. 7 (49 mm free).
- [ ] **B7. p. 14 (HB 79) and p. 15 (WB 76): "key" in two senses in one line.** REMEMBER: "Last sharp, then the next key up. Second-last flat: that is the key." p. 15: "With sharps, the key is one key above the last sharp." And the Doorkeeper: "… the last one in holds the door for the key, one key below it", which can be read as the key lying below the sharp. Fix: "Last sharp, then the next note up: that is the key"; "With sharps, the last one in stands just below the key and holds the door for it."
- [ ] **B9. p. 14 (HB 79): the coral arrow beside the three-sharps staff points at blank paper;** the keyboard it leads to is below. Fix: turn it down under "last sharp: G♯", or remove it.
- [ ] **B10. p. 9 (WB 49): exercises 1 and 2 have the same answers in the same order (✓ ✗ ✓ ✗);** a child can copy the pattern. And the worked first example of exercise 1 is the two-beat beam (4 + 4 quavers), under "✗ if it hides one". Fix: reorder one set; add "(in 4/4 a beam may cover beats 1–2 or 3–4)".
- [ ] **B11. p. 7 (WB 24), exercise 2 "Bright or dark?": the same six 3rds in the same order as p. 6 exercise 2** (C–E, D–F, E–G, F–A, G–B, A–C), so the answers lie on the facing page. Fix: change the order, or use 3rds with a black key (D–F♯, E–G♯, A–C♯).
- [x] (25 Dec, fix_1225w.py) **B12. p. 19 (WB 66), exercise 2: the boxes are 12 × 8 mm and must hold "change" or "none";** the printed "down" already takes four fifths of a box's width, so a child's "change" will not fit. Fix: words to circle (down · change · none), as in exercise 1.
- [ ] **B13. Blank foot on seven write pages:** p. 21 (WB 86) 91 mm; p. 29 (WB 116) 74 mm; p. 19 (WB 66) 71 mm; p. 24 (WB 88) 61 mm; p. 11 (WB 37) 52 mm; p. 7 (WB 24) 49 mm; p. 6 (WB 23) 28 mm. Fix where it serves: keyboards on pp. 6–7 (B6); the semiquaver pizza on p. 11 (B2); the Ode to Joy staff on p. 29; larger staves on p. 21.
- [x] (25 Dec, fix_1225w.py) **B14. p. 22 (WB 87), exercise 2: "Not sure? The Remember line in this room helps."** It does not: "Build a triad on every note of the scale, and number it by the note it stands on" answers none of "I, IV and V are major", "ii is written with a capital numeral", "vii° is diminished". Fix: "The table on p. 20 helps" (a new page reference for the script).
- [ ] **B15. Titles that do not match the task:** p. 11 (WB 37) ex. 4 "Try it at the piano" is said and tapped, no piano; p. 28 (WB 115) ex. 3 "Play it" says "Sing Ode to Joy"; p. 26 (WB 114) ex. 2 "Make a motif" moves a given motif.
- [ ] **B16. Two names for one task:** "Check it" (pp. 9, 11, 15, 22, 26, 29) and "True or false?" (pp. 19, 28); "Play it" and "Try it at the piano".
- [ ] **B17. p. 26 (WB 114), exercise 4: "Play the tune in 1 slowly."** p. 13 says "the piece in exercise 1". Fix: "in exercise 1".
- [x] (25 Dec, early_1225.py) **B18. p. 11 (WB 37), exercise 1: "Colour the slices of each pizza"**; one pizza is left to colour. Fix: "of the triplet's pizza", or add the semiquaver row.
- [x] (25 Dec, fix_1225w.py) **B19. p. 13 (WB 50), exercise 4: "an upbeat (anacrusis)", "a triplet", "four semiquavers in one beat" in "a piece you are learning".** A Grade 2 piece may hold none of the three. Fix: "in any piece in your books; write 'none' if you cannot find one."
- [ ] **B20. p. 18 (WB 65) and p. 28 (WB 115): the tick circles end about 1 mm above the "Remember the story?" box.** Fix: 3 mm of air.
- [ ] **B21. p. 24 (WB 88), exercise 3: the worked "A C E" stands on a short stub of line;** the same kind of worked answer on p. 21 ("G B D") has none.
- [ ] **B22. p. 21 (WB 86), exercise 1: the "I" is filled in but the line lacks "The first is done."**
- [ ] **B23. p. 8 (HB 54): "(except in a deliberate grouping such as 3 + 3 + 2)"** is not explained and not used again. Fix: drop it at this level.
- [ ] *Her call (taste).* p. 20 (HB 89): the middle note of every triad is teal (#2e9d8f), the only colour in the book outside navy, coral and the gold stars; the house rule keeps green for "correct".
- [ ] *Her call (taste).* p. 24 (WB 88), exercise 2 title "Home, visit, walk back": a picture for I, IV, V that p. 23 never gives.
- [ ] *Her call (taste).* p. 6 (WB 23), exercise 2 carries three stars; p. 7 exercise 1, which asks more (number, keys, name), carries two.
- The Workbook's answer rows, as this level's teacher copy shows them:
  - [x] (25 Dec, fix_1225x.py) **A4. p. 30 Answers: no single rule for the worked first answer.** 16 lists include it, 10 leave it out, and nothing says which. Same page, both ways: p. 24 "I IV V: G C D · F B♭ C · D G A" (worked row C F G left out) beside "A minor: A C E · D F A · E G♯ B" (worked row in); p. 6 "Between: 3, 2, 3, 2, 6, 4" (worked 3 in) beside "Sizes: 3, 4, 6, 7, 8, 11" (worked 2 left out). A parent ticking down a list goes one out. Fix: always include it (left out today: p. 6 Sizes, p. 7 ex. 1, p. 11 Pizza, p. 18 Pedals, p. 19 both, p. 22 Count the keys, p. 24 I IV V, p. 26 Make a motif, p. 28 Phrases).
  - [ ] **A5. p. 30: p. 9 exercise 4 "Say it" ("Why do we beam quavers in beat groups and not just in long rows?") has two writing lines and no answer**, and the footnote's three kinds (playing tasks, tick charts, in your music) do not cover it. Fix: add to row p. 9: "Say it (model): so you can see at a glance where each beat begins."
  - [ ] **A7. p. 30, row p. 22: "Model answer: the keys between the notes are not always the same, because …"** The page asks no open question: it prints the sentence and two blanks ("or between ___ and ___"), already answered by "No black key between B and C." Fix: delete the model answer.
  - [ ] **A8. p. 30, row p. 26: "step"** for "Each time it starts one ___ higher." "note" is as right. Fix: "step (or note)".

### Beginner level book (Handbook + Workbook pages, room by room), fresh reviewer, 23 Dec 2026 (Library window 2)
The reviewer read all 36 pages of `Claude outputs/Books - latest/5 Level books/Beginner (new, 23 Dec)/` and worked all 16 answer rows (all right). Its points about the level book itself are fixed in `_workspace/level-books/levelbook.py` (the pages to read first are named as a range in the coral line; brackets, stars and the online parts explained on a how-to page; the cast on p. 2; one more front page so that a one-page lesson faces its practice page; the teacher's cover; one page size). **What is left comes from the whole books' own pages: fix it THERE (page numbers below are the Handbook's and the Workbook's), then cut the copies again (README in `_workspace/level-books/`). One owner: Library window 2.**

Asked before it is taught, for a child who works through the Beginner rooms in the house's order:
- [x] (25 Dec, early_1225.py) Workbook p. 29 ex. 2 "Count it": minims in 3/4. The minim comes with Notes (Handbook p. 40), one room later; Pulse and tempo (p. 39) gives the crotchet only.
- [ ] Workbook p. 30 ex. 1 "Clap and count": crotchets, a minim, a semibreve, crotchet rests and a minim rest. Notes are the next room, rests the one after.
- [x] (25 Dec, early_1225.py) Workbook p. 31 ex. 1 "Name, beats and rest": "draw the rest of the same length" for four notes. Rests are the next room (Handbook p. 41).
- [x] (25 Dec, fix_1225w.py) Workbook p. 32 ex. 1 "Draw the stems": Handbook p. 40 does not say which way a stem goes; the answer row (Workbook p. 42, row p. 32) does not either.
- [ ] Workbook p. 32 ex. 5 "Spot it in your music" and p. 131 ex. 4 "Take a short piece you know": a child at these rooms cannot read notes yet; bar numbers (p. 32) come before bars (Handbook p. 48).
- [x] (25 Dec, early_1225.py) Workbook p. 11 ex. 4 "play treble G … play bass F": Handbook pp. 25-26 never say which G and which F on the keyboard the clefs mark (that is The staff and the keyboard, Prelim).
- [x] (25 Dec, early_1225.py) Workbook p. 10 ex. 3 and p. 11 ex. 1 (treble or bass staff for a key): Handbook pp. 25-26 never say that notes above Middle C go on the treble staff and notes below on the bass staff.
- [x] (25 Dec, early_1225.py) Workbook p. 43 ex. 2 (second line) and ex. 3: a dotted minim. It appears once on Handbook p. 48, counted 1-2-3, without a name; Dotted notes is Prelim.
- [x] (25 Dec, early_1225.py) Workbook p. 33 ex. 2 "Each bar is short": needs the beats in a bar of 4/4, 3/4 and 2/4; Time signatures is Prelim (the only help is half a sentence on Handbook p. 41 and a bracket on Workbook p. 43).
- [x] (25 Dec, early_1225.py) Workbook p. 31 ex. 3 "What share of the bar?" (one star): the answers are a half, a quarter, an eighth and a sixteenth.
- [ ] Workbook p. 5 ex. 1 and p. 130 ex. 1: "index finger", "ring finger". The lessons (Handbook pp. 19, 127) number the fingers in a picture and never name them.
- [ ] Workbook p. 29 ex. 4, p. 30 ex. 1 and 3: need a metronome; no page says so beforehand.
- [ ] Lesson pages that lean on a later room: Handbook pp. 18 and 20 "opposite Middle C" (p. 24); p. 127 shows the five-finger position as music (treble clef, 4/4, crotchets, a semibreve, bar lines) and p. 128 speaks of bars, rests, a leap, a scale, C major; p. 39 has bars and bar lines in the beat picture; p. 41 "time signature", 4/4, 3/4, 2/4. *Her call (with the room order below).*

Small, on the pages:
- [x] (25 Dec, early_1225.py) Workbook p. 29 ex. 4, p. 30 ex. 2, and the answer row for p. 29 (Workbook p. 42): the crotchet inside the text is a thin stand-in glyph (Liberation Sans) with a wide gap before "=". Use the drawn crotchet.
- [x] (25 Dec, fix_1225x.py / hb_1225x.py) Handbook p. 59: the ff bar is cut off at the top of its picture (flat top, square corners; the other five bars are round).
- [x] (25 Dec, early_1225.py) Workbook p. 31 ex. 1: "The first row is done", but that row is navy, not red like every other done answer.
- [ ] Handbook p. 20: its foot differs from every other lesson page (SEE ALSO and PRACTISE IT in two columns with coral tags, a coral TRAP stamp; "THINK OF IT" in green, and green is for correct or practised).
- [x] (25 Dec, early_1225.py) Workbook p. 131 ex. 1: the right answer is the first choice in all four rows.
- [ ] Workbook pp. 7 and 8 ex. 1: the keyboard runs from A to G, so one black key is left alone at each end; on p. 8 the third F sits under a cut-off group ("three black keys: start on F" finds two Fs, the answer is three). Draw it from C to B.
- [x] (25 Dec, early_1225.py) Workbook p. 33 ex. 2, third bar: the gap is drawn between the two crotchets, so the answer "minim rest" would sit on beats 2-3 of a 4/4 bar (reviewer: fairly sure, not certain; check against Handbook p. 41 before changing). Workbook p. 33 (fourth bar) and p. 43 ex. 2 (first line): two quavers on one beat have separate flags, though Handbook p. 40 says side by side they join into a beam.
- [x] (25 Dec, fix_1225w.py) Workbook p. 6 ex. 3: "circle one thing to work on", but the WORK ON column has tick boxes.
- [ ] Handbook pp. 18, 20 and Workbook pp. 5, 6: "Feet flat on the floor" four times; a child of about 7 at the right stool height often cannot reach the floor, and no page mentions a footstool. *Her call (her teaching).*
- [ ] Workbook pp. 29 and 57: "Remember the story?" sits at the foot of the page, 3-4 pt under the last exercise; on pp. 7, 10, 33, 130 it is at the top.
- [ ] Workbook pp. 5 and 6 are 595.92 x 842.88 pt, every other page 594.96 x 841.92, and everything on them sits 0.75 pt lower (the level book crops them to the one size).
- [ ] The chess pieces' lines point to stories these pages do not tell: Workbook p. 31 "Start in the kitchen. Cook is cross.", p. 33 "Shh! It is a library.", p. 9 "The middle of MY courtyard." (the six "Remember the story?" questions of the Beginner pages CAN all be answered from their Handbook page).
- [x] (25 Dec, fix_1225x.py / hb_1225x.py) The answers (Workbook pp. 27, 42, 56, 72, 144), Beginner rows: no model answer for the three written tasks (Workbook p. 8 ex. 5, p. 131 ex. 5, p. 32 ex. 4) though p. 30 ex. 4 has one; row p. 43 gives the signs' names but not "what it tells you"; rows p. 29 and p. 31 are not in exercise order; row p. 5 opens "Before you play:" and numbers 1 to 4 where every other row uses exercise names; row p. 29 "Story: she is alive: her heart beats steadily." has two colons; the note under the Pitch answers names "listening" (the Beginner pages have no listening task).
- [x] (25 Dec, fix_1225w.py) (second reviewer, on the 37-page build) Workbook pp. 8, 9, 30, 32 ex. "Check it": "Not sure? The Remember line in this chapter helps." is mostly untrue: on pp. 8, 9 and 30 the Remember line settles one statement of the four, and pp. 8, 30 and 32 (Use pages) print no Remember line at all. Better at the source: "Not sure? Read Handbook p. N again." (the level book writes "in this room" for "in this chapter" and leaves the rest.)
- [x] (25 Dec, fix_1225x.py) (second reviewer) The answers again: Workbook p. 33 ex. 1 "Rests on the staff" has no entry either; the labels change from row to row (numbers after "Before you play:" for p. 5, "T/F" for pp. 131 and 58, "Table" for p. 31's "Name, beats and rest", answers with no label for pp. 8 and 11). One form: every row in exercise order, each answer led by its exercise number, the story last.
- [ ] (second reviewer) Chef Pepe speaks on Handbook p. 59 and is the story question on Workbook p. 57, but "Meet the cast" (Handbook p. 11) has no card for him; the cast cards carry no picture, so nothing ties the King's and the Queen's cards to the chess pieces that speak on the practice pages.
- [ ] (second reviewer) The Handbook's coral label changes size from page to page, also across facing pages of one chapter: pp. 22 / 23 are 8.6 / 11.2 pt, pp. 127 / 128 9.9 / 11.2, pp. 25 / 26 9.4 / 11.2 (the level book writes it at 8.6 pt everywhere).
- [ ] *Her call (taste).* Workbook p. 130: the title "Piano finger numbers and fingering" is 19.5 pt where the other Learn pages' titles are 26.2 pt; without "Piano" it would fit at the common size (the room's name is the house's).
- [ ] Not sure, to check against a source before touching: Handbook p. 41 "in any time signature … No other rest can do this" (4/2 may be an exception); p. 48 a double bar line for "a change of time signature or tempo" (more often said of key or time signature).
- [ ] *Her call: YES, 23 Dec 23:11 ("일단 추천대로 다 일단 가줘").* The house has Piano finger numbers and fingering as the 4th Beginner room, before the staff, the beat, notes and bar lines its pages use; the floor's own sentence lists fingering last, and finger numbers are already on Handbook p. 19 and Workbook p. 5. Move it to the end of the floor (a drills change for the Dollhouse; the level book follows by itself)? **Asked of the Dollhouse on 24 Dec with one change: just after Bar lines (9th place), not the very end. A fresh reader found that at the very end Crescendo and accents asks "Play C D E F G ..." (Workbook p. 58 ex. 4) one room before the five-finger position is shown. She is told in the 24 Dec evening report.**


### Whole books, known from the board (collected here by the books' owner, Library window 2, 23 Dec 2026)
- [x] (25 Dec, books_1225y.py) Handbook p. 49 (Time signatures) REMEMBER: "Top number: how many beats." Not true for compound time, by the book's own p. 51 ("6/8 is two big beats"; "a top number of 6, 9 or 12 means compound. Divide it by 3 to find the beats"); p. 49's own body says "how many seats (counts)". Rec. (the Director's, 21 Dec): "Top number: how many counts", as the open Time signatures sheet says. Read on the page 23 Dec; a wording for the Handbook's next change.

### House rooms, Read & listen inside the room (January plan run, 14 Dec; a fresh reviewer, confirmed by a second measurement)
Not fixed this run: drills.src.html changed by another window within 24 h (277f242). For Dollhouse.
- [x] (15 Dec, b7a14e1) The Read & listen frame never stops growing: `HbRead` sets the iframe to the reported height + 8, the read page reports its full scrollHeight (which includes the new frame height), so the frame grows about 4 px a second up to the 2600 px cap, leaving a growing blank area under the book (measured in hbr-T2 at 1024 px: 1632, 1645, 1657 ... px every 3 s). Fix: ignore changes under ~20 px or drop the +8; better, the read page reports the height of its content wrapper, not documentElement.scrollHeight.
- [x] (15 Dec, b7a14e1) 15 rooms show a part/number that differs from the Handbook shown under it (the Handbook's order, pp. 39-57, is the right one): the book has Part II · Rhythm 1-6 = T5, T1, T2, T3, T4, T11 and Part III · Bars and time: B1 = 1, T6-T10 = 2-6, B2 = 7, B3 = 8; HB_ROOMS still has 'Part II · Time' / '시간' with T6-T10 as 6-10, T11 as 11, B2 = 2, B3 = 3; Grade 4's hbr-T7 (T12, book '7') the same. Fix the part, num and Korean part fields in HB_ROOMS.
- [x] (15 Dec, b7a14e1) HB_ROOMS lists hbr-n-T8 (Irregular time) among the Grade 1 rooms, but the floor list puts it on Grade 5: move it after hbr-n-L7 so the order agrees (harmless today).
- [ ] (19 Dec, nightly run, still open: answered by her 16 Dec 15:09, 'balance the shelves'; built as the kit 9268362, NOT applied; hers to run: `bash _workspace/dollhouse/shelves-1217/apply.sh`) Her call (reviewer, 15 Dec): the Library's Reference shelf 'Time / 박자와 리듬' (REF_SHELVES) still names one shelf for what the Handbook now has as two parts (Rhythm; Bars and time): split or rename?
- [x] (19 Dec, nightly run: they did grow; fixed 37d2fda in 75 pages and the generator, f3da68d in the six-section S1 sample) For Library (15 Dec): the Learn chapter pages size their Read & listen frame with d.h + 4 (e.g. learn/t2.html); the drills room grew the same way with + 8. Check whether they grow too; the drills fix was + 2 (the frame's border) and a dead band.

### Placement test (`drills.html?print=place`, the January PDFs), January final-check read, 10 Dec (fresh reviewer)

All 24 answers right, one right option each, EN and KO match; the PDFs of 4 Dec are still identical in text to today's source.
Not fixed this run: drills.src.html was changed by another window today (rule: skip). Fix in drills.src.html, recompile,
then re-print `Claude outputs/Print - January/Placement test (EN).pdf` and `(KO).pdf`.
- [x] (11 Dec, bf199e4) Prelim Q5 (EN): 'raises its 7th a half step' -> 'raises its 7th by a semitone' (KO 반음 is right).
- [x] (11 Dec, bf199e4) Grade 2 Q4 (EN and KO): the treble clef's tail is cut off at the bottom of all three option boxes; give the staff room below.
- [x] (11 Dec, bf199e4; fixed in sskRaw for every drill: neighbouring notes on the same ledger line each get their own line with a gap of 6, a note moves right if needed; 401 pages compared old/new, changes only in the signs drills, the Grade 2/3 scales book and the key-signature options) Prelim Q4, bar 5: the crotchet C and minim C share one long ledger line and nearly touch; a ledger line each and a wider bar 5.
- [ ] Her call (reviewer, 11 Dec): answer key Grade 1 Q1 says 'on ladder 2 under the treble staff': plain 'the 2nd ledger line below the treble staff' for a teacher? Grade 1 Q4's fourth choice sits alone on a second row (2 x 2 grid?); the Grade 2 page's Q4 boxes are tall now, with empty room under Q3.
- [ ] Her call: Grade 1 Q2 colours the F right after its sharp (it only tests reading the sign); a later F in the bar would test 'the sharp lasts to the bar line'. Grade 2 Q6 ends with a single bar line; staves of Prelim Q4 and Grade 2 Q3, Q6 small for a child; 'F major' heading in a serif font.

### Note Writer Books 4 to 9 (keys spread over the series), self-audit of 26 Nov night (two fresh reviewers)

Fixed in this build (`_workspace/note-writer/`, not committed)
- [x] Key signatures ran into the clef and sharps interlocked: start further right (more after the bass clef), sharps 5.3 mm apart, flats 4.3 mm.
- [x] Tune pages: a key signature's top sign and the stems hit the instruction above; stems touched the name boxes (one staff and grand staff): room computed from every stem and sign.
- [x] Check-up tested only the last week's key: each row now in another key of the book.
- [x] Steps-and-skips first note touched the key signature or the treble clef's curl; 4/4 touched the clefs on grand staves without a key signature.
- [x] Book 8 week 8 REMEMBER ("twelve keys") came too early; Book 9 week 9 tune titled "in C"; Book 7 blurb and Book 6 week 6 REMEMBER corrected.
- [x] Name boxes sat nearer the next staff than their own: room under each row of boxes.

Her call (do not change until she answers)
- [x] Book 4 weeks 1 to 4: tunes titled "in D" (with accidentals) before D major is taught in Book 5. → Her 26 Nov 22:04: as recommended (key names dropped; both-staves tunes rotate Hot Cross Buns, Mary, Ode to Joy, Au clair; staggered rows whenever boxes would sit closer than 3 mm).
- [x] Au clair de la lune is the "both staves" tune in many weeks (5 of 9 in Book 9). Vary it? → Her 26 Nov 22:04: as recommended (key names dropped; both-staves tunes rotate Hot Cross Buns, Mary, Ode to Joy, Au clair; staggered rows whenever boxes would sit closer than 3 mm).
- [x] Hot Cross Buns quaver boxes: one row of 10 mm boxes with small gaps, or two staggered rows (both appear). → Her 26 Nov 22:04: as recommended (key names dropped; both-staves tunes rotate Hot Cross Buns, Mary, Ode to Joy, Au clair; staggered rows whenever boxes would sit closer than 3 mm).

### Note Writer Books 2, 3, 4 (65 pages each), self-audit of 26 Nov (two fresh reviewers)

Fixed in this build (`_workspace/note-writer/`, not committed)
- [x] Write it: a letter could mean two octaves on one staff: every name once per row pool (new notes first; ledger notes in Book 3); answers unambiguous.
- [x] "C needs its own little line" was wrong outside middle C: now "notes above or below the staff need their ledger lines".
- [x] Odd one out was visual only: the pair is the same name in two octaves; in Book 4 the odd one is often the same letter with another sign (F against F sharp).
- [x] Frère Jacques fingering: G A G F E C = 4 5 4 3 2 1; repeated "right hand from middle C" removed.
- [x] Grand-staff tunes: a whole-bar rest on the staff with no notes.
- [x] Book 4: step/skip notes overlapped after the key signature (three boxes a row, room for signs); signs touched the clef or the note before (notes with a sign move right; two odd-one-out boxes a row); week 4 Which key lacked the new notes F sharp and B flat; the check-up drew a grand staff for a bass-only term (now one staff, right instruction).
- [x] Treble clef clipped at the top of a staff (all books); keyboards redrawn in proportion (white key about 3.6 times as long as wide).

Her call (do not change until she answers)
- [ ] Book 3 week 7 grand staves are close (3 spaces): treble A3 and bass C4 sit at the same height. Widen?
- [ ] Staggered name boxes under dense tune lines: OK for children?
- [ ] Hot Cross Buns quavers beamed in pairs (by beat) or in fours?
- [ ] Book 4: Ode to Joy in F appears in weeks 2 and 6; the naturals week tune (Hot Cross Buns in D) has no natural.

### Note Writer Book 1 (Term 1, 65 pages), self-audit of 26 Nov (a fresh reviewer, every page)

Fixed in this build (`_workspace/note-writer/`, not committed)
- [x] Time signatures sat half a space low (old-style figures) and touched the bass clef's dots: lining figures, centred, moved clear.
- [x] Notes ran into the clef in the step/skip and odd-one-out boxes; the treble clef stuck out of the box: clef and notes moved in, room above.
- [x] Grand staff Write it: F and G could not be told apart (two of each): a small clef in the box, the answers mark the staff; no same letter side by side.
- [x] Week 9 secret words had nothing left to do: BADGE added.
- [x] No brace on the grand staves: added.
- [x] Tune name boxes touched under dense bars: they take turns on two rows when a line is too tight for 10 mm boxes.
- [x] Empty areas (grand-staff Day 4 and Day 5): twelve step/skip pairs; rows spread to the foot; nothing overflows (fit.py measures every page).
- [x] "(C = 1, B" broke across lines: no-break spaces.
- [x] Step/skip boxes on the grand staff were different heights and overlapped: one height for all.

Her call (do not change until she answers)
- [ ] Rests in the empty staff of the both-staves tunes (weeks 7 to 9)?
- [ ] Games: odd one out in weeks 1, 3, 4, 6; secret words in weeks 2, 5, 7, 8, 9. Keep that balance?
- [ ] Day 4 on the grand staff is steps and skips only (12 pairs); weeks 1 to 6 also have 20 names. OK?

### Picture lesson, Pitch and Rhythm — self-audit of 27 Nov (72 pictures: first, middle and last frame; a fresh reviewer; sound not heard)

Fixed (3c80b45)
- [x] **LP-P6-1**: ledger lines were hidden behind the note; they now stick out both sides.
- [x] **LR-T3-2**: the caption named a dotted quaver that was not drawn; it is drawn now (three quarters of a beat).
- [x] Pale-key letters (LP-O1-0, P1-2, P2-2, P4-0, P9-0, P10-1, P10-3): navy on pale keys.
- [x] **LP-P7-1**: Clara is pink; the other children coral and navy. **LP-P9-1**: bottom captions larger and off the edge. **LR-T4-2**: beat numbers larger and clear of the sparks.
- [x] Colours: Pitch and Rhythm now follow navy and coral too (green and gold were used as category colours).

Should fix (looks) — open, next build
- [x] (a968203) **LP-P5-0**: the note A and its letter sit on the "treble G" label, which is written across the staff lines. Move the label clear.
- [x] (a968203) **LP-P6-2**: "below the treble" / "above the bass" are written across the staff lines.
- [x] (a968203) **LP-P7-0** (last): the bottom caption repeats the title and only one black key is lit. End with two neighbouring keys lit; drop one line.
- [x] (a968203) **LP-P8-0** (first): "♭ = next key left" and "♯ = next key right" collide in the top-left corner.
- [x] (a968203) **LR-T2-5** (last): the earlier staff and rest labels are still faintly visible behind the new picture.
- [x] (a968203) **LR-T5-1**: the coral weight does not stay on the pendulum rod as it swings.
- [ ] **D-crotchet, D-semibreve, D-semiquaver** (old demo page only): the word label is cut off by the first circle.

Her call
- [x] (ab22689) **LP-P4-0**: "only Middle C sits between the two staves": B and D sit in that gap too. Safer: "Middle C sits on its own line between the two staves"? → Her 27 Nov: changed (picture and lesson audio).
- [x] (ab22689) **LR-T1-7**: "one beam: quavers" is paired with just "two beams". Add ": semiquavers"? → Her 27 Nov: ": semiquavers" added.
- [x] (ab22689) **LR-T12-1**: the caption says "the orange note"; elsewhere the colour is called coral. → Her 27 Nov: keep "orange".
- [x] (ab22689) **LR-T3-0 / T3-1** and **LR-T2-5 / T2-6**: each pair shows almost the same picture. Keep both? → Her 27 Nov: keep both.

### Picture lesson, Bars and time to Before you play — self-audit of 26 Nov (119 pictures: first, middle and last frame; a fresh reviewer; sound not heard)

Fixed in this build
- [x] Pale-tinted keys lost their letters (LC-H2-0, H2-1, H6-0, H7-0, H8-0, H9-0, H9-1, M1-0, M2-0, M3-1, LE-S2-1, LS-L5-0): the letter is now navy on a pale key.
- [x] LC-H10-0, LC-H9-0: keyboard moved off the right edge. LC-M6-0: caption clear of the circle. LS-O8-0: long tile text made smaller. LS-G1-1: "look at how it moves".
- [x] LC-H4-0: in the A minor part the row shows minor-key numerals (i, iv, V).

Must fix (music facts)
- [x] (3b18ee1) **LB-T10-1** (Upbeats, last frame): the last bar is counted 1, 2 but holds one crotchet; the second seat is empty. Fill it (or show a rest) so 1 + 2 = 3 works, as in LB-T10-2.
- [x] (3b18ee1) **LB-T7-0** (Compound time, last frame): the row "count: 1 · · 2 · ·" does not line up with the bananas and stops after two beats. One mark under each banana, through all four beats, or cut the row.

Should fix (looks)
- [x] (3b18ee1) **LB-T10-0 / -1 / -2**: beat numbers 1 and 3 sit on the carriage wheels. Move them below the wheels.
- [x] (3b18ee1) **LB-T6-3**: the 4/4 → 3/4 on the small stave is tiny and the lines run through the digits. Enlarge.
- [x] (3b18ee1) **LB-T7-5**: the coral ring round the 8 cuts the bottom of the 6.
- [x] (3b18ee1) **LB-B3-2**: the D.S. arrow runs through "segno (the sign)" and "D.S. al Coda". Raise the arc.
- [x] (3b18ee1) **LE-E6-0**: the train ends touching the right edge. Stop it earlier.
- [x] (3b18ee1) **LE-E9-0**: "E: above" sits on the stave. Move it clear.
- [x] (3b18ee1) **LE-E5-5**: the navy shapes look clipped (tops of circles only); the metronome marks are very small.
- [x] (3b18ee1) **LE-S6-0 / LE-S6-1**: the 6 sits on the bottom edge and has no sharp/flat sign; outside labels are small.
- [x] (3b18ee1) **LE-O4-0**: the tile "Slowing down, speeding up" fills its box edge to edge.

Her call (do not change until she answers)
- [x] (a9014ca) **Colour in the picture lesson**: green, gold and purple are used as category colours in most new pictures too (bass notes, minor chords, left hand, form letters, periods, chord flavours). Same question as "Colour" below; one answer covers both. → Her 26 Nov: "색깔은 그 전이랑 같이" — navy and coral as before. All 119 lesson pictures re-rendered; green only on ticks.
- [x] (a9014ca) **LS-L5-0**: the octave song is named "Somewhere over the Rainbow" (1939). The clip plays only the two notes C to C, not the tune. Keep the title, or pick a public-domain octave song? → Her 26 Nov: OK, keep the title.
- [x] (a9014ca) **LB-T8-3**: "five-four: from Grade 5" — check against the syllabus. → Her 26 Nov: take the grade wording out. Line removed from the picture and from the lesson audio.
- [x] (a9014ca) **LB-B3-0**: the caption says "jump back at the sign" under a D.C. al Fine map with no segno; "the sign" may be misread. → Her 26 Nov: ok. Caption now "go back · stop at Fine · or jump to the Coda".
- [x] (a9014ca) **LB-T7-4**: title "feel two beats, on 1 and 4" but the numbers under the beats are 1 and 2. → Her 26 Nov: ok. Title now "feel two big beats in the bar".
- [x] (a9014ca) **LE-E3-7**: marcato wedges are drawn under the note heads; in print they normally sit above. → Her 26 Nov: ok. Marcato wedges now sit above the notes.

### Library picture books — audit of 26 Nov (82 pictures: first, middle and last frame of each; sound not yet heard)

Must fix (music facts)
- [x] (15b67d4) **R-bars** (Bars and time): a double bar line stands between bar 3 and bar 4. It should be a single bar line; the double (final) bar line only at the end.
- [x] (15b67d4) **R-rests** (Rhythm): the semibreve rest and the minim rest are drawn with no staff line, so they look the same. Draw them on a line: the semibreve rest hangs below it, the minim rest sits on it.
- [x] (15b67d4) **S-minor** (Scales and keys): the staircase is the harmonic minor (B natural, A♭–B a tone and a half) but the label says only "C minor". Either label it "C harmonic minor" or draw the natural minor (B♭).

Should fix (looks)
- [x] (15b67d4) **E3-a / E3-l / E3-s** (The kitchen, legato): the monkey-bars frame runs over the "Chef Pepe" name under the portrait.
- [x] (15b67d4) **E5-all** (The kitchen, tempo race): at the end the fast animals have wrapped back to the start, so you cannot see who arrived first. Stop each animal at the finish line.

Her call (do not change until she answers)
- [x] (a9014ca) **Colour**: yellow and green are used as category colours in F-form (A B C), F-texture (three lines), H-inv (C E G), H-seventh (the 7th), R-dots (the dot's beat), P-semi (tone) and L-nerves (captions). The house rule is navy + coral, green only for correct. Keep if this follows the Handbook's own colour code; otherwise navy and coral tints. → Her 26 Nov: navy and coral as before. F-form, F-texture, H-inv, H-seventh, R-dots, P-semi, L-nerves recoloured.
- [x] (a9014ca) **L-ears**: the octave example is "Somewhere over the Rainbow" (1939, still in copyright). Naming the title is fine; check that the picture or its clip does not play the melody, or choose a public-domain octave song. → Her 26 Nov: OK, keep the title (the clip plays only the two notes).

## Done

(none yet)

## Note Writer Books 10-15 (minor keys), audit 2026-11-27
Fresh reviewer audited Books 10-15; fixed in the build:
- [x] G minor's raised 7th was F natural; now F sharp (minors.py).
- [x] Book 10 W9 (A minor again) now on the bass staff for variety.
- [x] Natural sign shown in names (B♮ etc.) in answers and boxes; write-it hint says to draw a sign the key signature does not give.
- [x] Quaver bars get more width; grand-staff tune stems keep room; accidental shift up to 3 mm.
- [x] Write pool and two-octave clef icons decided by name, not letter.
- [x] Cover says "Term N" (no "of 4").
All 15 books rebuilt in both editions: 0 pages over, 0 things sticking out. Shelf (6 Note Writer) and the phone page carry all 15.
Her call (optional): Book 12 p6 has a little free space under "Name them again"; staggered quaver boxes kept.

## Note Writer Books 16-17 (further ledger lines), audit 2026-11-27
Fresh reviewer: music facts all correct (ledger positions, key signatures, tunes, fingerings, answer keys). Fixed in the build:
- [x] Write it: in Books 16+ a red ▲/▼ and a number under a name says where the note goes (above/below, how many ledger lines); the answers show it too.
- [x] Answer-key clefs now follow the staff the note is written on, not its pitch (all books).
- [x] Neighbouring ledger lines keep a gap (compact staves and tunes, all books).
- [x] Stems of notes far off the staff reach the middle line (all books).
- [x] Rests under the other staff's notes in grand-staff bars (Frère Jacques bars 7-8).
- [x] Book 16 rebalanced: two new notes a week (low side four weeks), week 9 G major tune uses F♯; F major low week dropped.
- [x] Do Re Mi edition: key names converted too (Sol major, in Ti♭), all books.
- [x] Odd one out always pairs a note with its octave twin when one exists; "Tick its circle" wording; REMEMBER counting finished ("until you reach C").
Left as is: day-5 pages of 16-17 keep ~50 mm free at the foot (the copy row does not fit with 4-5 ledger lines); grand-staff warm-up pages in Books 3, 6, 7 keep ~45-55 mm free (pre-existing).
Her call: ▲/▼ cue is a new mark (only in Books 16+).
- [x] (27 Nov, her OK) Order changed: the ledger-line books stay together: 3 Ledger lines, 4 Between the staves, 5 Higher and lower; majors 6-11, minors 12-17. Books 4-5's key-signature weeks became C-major reviews (keys come in Book 6). Do Re Mi blurbs: key names converted. All 17 rebuilt, 0 over, 0 sticking out.

## Rhythm Writer Book 1 (new), audit 2026-11-27
Fresh reviewer: every bar sums correctly, counts and answers match, tune rhythms right, topics in order. Fixed:
- [x] Answer boxes under semibreves; semibreve at the start of its bar.
- [x] Crotchet rests no longer touch boxes or neighbours; boxes lower under rows with rests.
- [x] Day-6 ring inside its bar lines; every bar the same width so the wrong bar must be counted; the wrong bar's place varies.
- [x] Fill-the-gap boxes all one size (even spacing), tall enough for the stem; the done note centred.
- [x] Bars written as theory books write them: minim rest only on beat 1 (or 3 in 4/4), no bar of rests only, no two rests side by side.
- [x] Weeks 1-2: counting tasks instead of all-1 'how many beats'; week 5 fewer whole-bar semibreves; week 9 claps a mixed rhythm.
- [x] How-lines mention only what is on the page; answers readable ("(1 2)", "after note 4").
- [x] Bigger time-signature box; rests to trace easier to see.
Her call: 'walk' kept for the crotchet; no word given for the minim (counted 1 2).

## Rhythm Writer Books 1-2, audits 2026-11-27 (three passes)
- [x] Book 1 reordered (her calls): 3/4 in week 2, quavers in week 3, dotted minim in week 4; Book 2 built (ties, dotted crotchet, single quaver/quaver rest, semiquavers, 6/8).
- [x] Spacing engine: every note or group gets its drawn width; crowded rows lose a bar; tunes split into lines by what fits.
- [x] Rhythm detective: exactly one wrong bar per row, checked by an assertion in the build; ring clear of the notes.
- [x] Complete the bar: never a whole-bar gap; every bar checked full by an assertion.
- [x] Notation: no minim rest in 3/4; minim rest only on beat 1 or 3 of 4/4; dotted crotchet on beat 1 or 3 of 4/4.
- [x] Book 2 ties in reviews and check-up; 6/8 hint in the time-signature question; Full bar hunt in the week's own time.
Left: some day-5 and Well-done pages keep ~40 mm free; Hot Cross Buns lines are the tightest (readable).
Her call: 6/8 counted in quavers 1-6; the two tunes (Jingle Bells chorus, Row Row Row) checked by the reviewer.

## Rhythm Writer Book 3, audit 2026-11-28
- [x] 2/2 counts restarted at 1 in every bar (the key had run on across bars).
- [x] 2/2 Complete the bar: its own wording (crotchet = half a beat, minim = one beat).
- [x] Full bar hunt groups kept inside their boxes; check-up hint about groups of three fixed for 9/8/12/8; bar-line text names the quavers in compound time.
- [x] Week 9 reviews 2/2 and 6/8 too; no ties in Book 3's check-up; long value lists shortened; answer separators.
Her call: counting words '1 a' (dotted quaver + semiquaver), '1 trip let' (triplet), 2/2 in minim beats with + between.

## 2026-11-28 · From the Note Writer window (paper placement test review): drill bugs seen, not fixed here
- [x] (19 Dec, nightly run: already fixed in the app, seen on screen by the nightly run of 15 Dec 04:50; not opened again today) rhythm-3 level 5 ('3/8 and 9/8'): the question can say "3/8 has how many quaver beats" while the staff shows 9/8.
- [x] (19 Dec, nightly run: already fixed in the app, seen on screen by the nightly run of 15 Dec 04:50; not opened again today) dynamics level 10 ('Touch marks'): the slur example sits over four notes of the same pitch (reads as a tie or portato); give it different pitches.
- [x] (19 Dec, nightly run: already fixed in the app, seen on screen by the nightly run of 15 Dec 04:50; not opened again today) melody level 7 (KO): '올라가는 동형 진행' / '내려가는 동형 진행' overflow their boxes and overlap.
- [x] (19 Dec, nightly run: already fixed in the app, seen on screen by the nightly run of 15 Dec 04:50; not opened again today) rhythm-2 level 3 ('Triplets and duplets'): a duplet-in-6/8 question showed a triplets-in-2/4 picture.
- [x] (19 Dec, nightly run: already fixed in the app, seen on screen by the nightly run of 15 Dec 04:50; not opened again today) harmony-4 level 4: the answer label reads "ii / V" when only V is among the choices.

## 2026-12-01 · From the January-plan window
- [ ] (19 Dec, nightly run, still open: do not re-run that script; l. 35 also still says 샵) _workspace/book-v3/house-gen.py wb(): it computes Workbook pages by a formula (2i-1, 2i) that no longer matches the whole Workbook. Commit cf780d6 set every room's pages from the printed Workbook's own headers; re-running house-gen would undo that. Read the pages from the Workbook PDF instead.
- [x] (19 Dec, nightly run: the books' PDFs on the shelf, its folders one level deep, and the site's pages have none; left only in code comments that quote her (sightreading-generator) and in `_workspace/book-v3/house-gen.py` l. 35, the old generator, see the line above) 샵 -> 샤프 was replaced across drills.src.html (377 places, with particles). Other files (books, Read & listen, Workbook sources) may still say 샵.

## 2026-12-04 · January-plan window
- [ ] Her call (delete permission): `_workspace/note-writer/shelf-upload/` holds the 10 transfer parts, the joined shelf.tar and its extracted copy (about 430 MB) used to refresh the Note Writer shelf. Safe to delete.
- [x] (19 Dec, nightly run: p. 27 now says 2 B, and on p. 5 the round hand is B. The Handbook's own example on p. 19 has the pictures in another order and its answer C is right there) Workbook (book-v3 window) · WRONG ANSWER: answers p. 27, row 'p. 5', Q2 'Which hand is round?' says '2 C'; it is **B** (forearm level with the keys, knuckle bridge, curved finger, as Handbook p. 18 draws it; A is flat, C has the wrist raised). The January bundles carry a corrected copy; fix the source.
- [ ] (19 Dec, nightly run, still open: the boxes on pp. 10, 29, 33 do not say where the story is; only the reviews (pp. 70, 79) say 'in the Handbook and in Read & listen'; p. 30's pinch question is gone) Workbook · 'Remember the story?' boxes ask about stories that are not printed anywhere in the Handbook or the Level books (p. 29 'good news... hand on her heart', p. 30 'Chef Pepe... pinch of', p. 33 'a silent what?', p. 10 'what do the King's dots look like?', speech lines 'Start in the kitchen. Cook is cross', 'It is a library'). If they come from Read & listen, say so in the box ('Read & listen, story 2'); otherwise rewrite them from the Handbook page.
- [x] (19 Dec, nightly run: 'half loud' in the Handbook p. 59 and in the Workbook's answers p. 72; only the parked Level books differ) Workbook · terms: answers give mezzo-forte 'half loud'; the Level book says 'quite loud'. Pick one (Handbook p. 59's word).
- [x] (19 Dec, nightly run: all six are drawn and explained on Handbook p. 19, and p. 6's header sends the reader there) Workbook p. 6 · the six warm-ups (Rag doll, Elbow wings, ...) are named but never shown on paper; a child at home cannot do them. One line each, or a pointer to the Handbook page that shows them.
- [ ] (19 Dec, nightly run, still open: no > on Workbook p. 58 or Handbook p. 60; it is taught on Handbook p. 61) Workbook p. 58 (Crescendo and accents) asks about sfz, fp, subito p; the room's title says accents but no accent sign (>) is drawn anywhere at Beginner. Either show > on Handbook p. 60 / Workbook p. 58 or drop 'accents' from the title (her call if the title changes).
- [ ] (19 Dec, nightly run, still open: gone or reworded: p. 43 Q1 repeat sign, p. 33 Q2 dotted crotchet, p. 29 'medium beat', p. 32 stem direction, p. 9 Q2. Left: the dotted minim has no name at Beginner (p. 43 Q2 and Q3, Handbook p. 48), pp. 10 Q3 and 11 Q1 which staff, p. 31 Q3 shares of a bar) Workbook · Beginner questions taught on no Handbook or Level-book page (second reviewer, 4 Dec): p. 43 Q1 the repeat sign (Handbook p. 48 shows three signs); p. 33 Q2 bar 3 a dotted crotchet; the dotted minim named nowhere at Beginner (pp. 29, 43); p. 29 Q1 'the medium beat'; p. 32 Q1 stem direction; pp. 10 Q3 and 11 Q1 which staff a note goes on; p. 31 Q3 eighths and sixteenths of a bar; p. 9 Q2 the cut-off black-key group. Add one line to the Handbook page or drop the item.
- [ ] (19 Dec, nightly run, still open: the rows are in page order on all the answers pages looked at (27, 42, 56, 72, 81, 112, 144), and p. 6's header is right, since the warm-ups are on Handbook p. 19. Left: p. 6 has no answer row) Workbook · answer tables: the first row of each answers page is out of order (p. 40 before p. 29, p. 54 before 43, p. 70 before 57, p. 142 before 130); p. 6 has no answer row (open questions; say 'no fixed answer'). Header of p. 6 says Handbook p. 19 where the room's others say 18.
- [ ] (21 Dec, second nightly run: p. 58 left at about 2.0 mm; larger needs ex. 4 moved or the page's layout changed, her call) (p. 58 part done 17 Dec, scheduled run: the staff in two rows, about 2.0 mm between lines, the most the page holds without moving ex. 4; source wb-jan-src-1217.tgz; a fresh reviewer found no errors) Workbook p. 58 staff about 1.3 mm between lines: too small to read for a 6-year-old (rule 5: about 5 mm). p. 29 Q5 'Make your own' is a free task (rule 3).
- [x] (19 Dec, nightly run: Workbook p. 32 and Handbook p. 40 both say flag; only the parked Level books say tail) Words: 'tail' (Level book, Workbook p. 32 Q4) vs 'flag' (Handbook p. 40). Pick one.
- [x] (defcbb7, her 4 Dec 'recommended'; done as the beat, then notes and rests, then bar lines: notes are measured in beats, so the beat stays first. Workbook pp. 29-30 (the beat) still use minims and rests: cut them to crotchets, or accept, Workbook window) Her call: Beginner room order. Pulse (6) and Bar lines (7) come before Notes (8) and Rests (9) in HB_GRADE_FLOORS, the Level book and the bundle, but their Workbook pages (29, 30, 43) already use minims, dotted minims, rests and quavers. Recommended: Notes and Rests before Pulse and Bar lines (drills house, Level book and bundle move together).

## 2026-12-09 · January-plan run, Grade 2 bundle pass (child and teacher reviewers)
Fixed at the Workbook source (`wb-jan-src-1209.tgz`, scripts in `wbj/g1209/`, renderer now saved there too; the 10 Dec leftovers are in `wb-jan-src-1210.tgz`, `wbj/g1210/`: rebuild from 1210): p. 23 Q2 staves larger, one row, inside the margin; p. 37 Q1 longer answer lines, Q2 bar respaced and larger (count boxes about 8 mm), instruction 'The triplet is counted 1 & a'; p. 50 Q1/Q3 larger, no metronome, Q2 no give-away; p. 65 Q2 whole-bar rest centred; p. 76 Q1 sharps/flats order hint, Q3 'next to each', Q4 'Answer' column; p. 86 Q3 chords larger; p. 114 Q1 tune in two rows, larger; p. 116 Q4 a set question and answer, Q5 tick circles; every part's answers page in page order (the review page's row last). Checked and NOT an error: the three minor forms on p. 76 Q3 are taught at Prelim (Handbook pp. 76-77); 6/8 at Grade 1 (pp. 51-52); the order of sharps on p. 78.
- [x] (19 Dec, nightly run: beamed, 057c6b1) Handbook p. 115 (Books window): Beethoven 5 motif drawn with three flagged quavers; beam each group of three (as Handbook p. 54 teaches).
- [x] (19 Dec, nightly run: redrawn, 057c6b1) Handbook p. 69 (Books window): the 'Changing the pedal' diagram draws the pedal line along the top with hooks down; the table below and real scores put it under the notes, hooks up, ^ notches. Redraw the diagram the same way.
- [x] (10 Dec: the notes moved closer together, so the staff draws 1.4 times larger, about 2.6 mm; nothing moved off the page) WB p. 65 Q2 staff still small (about 1.9 mm between lines).
- [x] (10 Dec: semibreves closer together and the pictures cropped to the staff: about 2.3 mm; more needs Q4 moved to the Use page) WB p. 76 Q3 three scale staves still small (about 1.5 mm).
- [x] (10 Dec: beat 2 the same distance after beat 1 in bars 1-3, notes inside a beat evenly spaced) WB p. 50 Q3 (Clap and count): beats not spaced evenly in each 2/4 bar.
- [x] (10 Dec: p. 114 bar 4 as wide as the others, rows end together; p. 23 all six staves and answer rows level) Cosmetic: WB p. 114 Q1 the two rows end at different widths; p. 23 Q2 the done example's answer line sits about 1.5 mm higher.
- [ ] Empty bottoms (rule 6) on WB pp. 86, 87, 116, 24, 66: fill with a set task or leave (after January).
- [x] (19 Dec, nightly run: her 16 Dec 15:09, all four done in 057c6b1) Her call: WB p. 87 Q4 'Why three major, three minor, one diminished?' is abstract for 8-10 and has no model answer in the key (3+2 / 2+3 / 2+2 keys); WB p. 66 Q1 rows 1 and 4 both answer 'clean'; WB p. 114 Q4 plays C E D while Q1's motif is C D E; WB p. 115 Q4 'step down from G' (G again first or not?).

## 2026-12-08 · January-plan run, Grade 1 bundle pass (child and teacher reviewers)
Fixed at the Workbook source (`wb-jan-src-1208.tgz`, scripts in `wbj/g1208/`): p. 75 Q1 major key only + answers p. 81; p. 22 Q3 and p. 85 Q1 writing staves bigger (as p. 83), p. 22 done example draws E; p. 20 Q1 staff bigger; pp. 21 Q1, 22 Q1-Q2 inside the margin; p. 47 Q1 beamed 9/8 quavers, Q2 metronome optional; p. 46 Q1 hint; p. 62 crotchet glyph; p. 135 Q2 source of the daily piece.
- [x] (19 Dec, nightly run: 'The two smallest moves', 057c6b1) Handbook p. 36 (Books window): 'The two smallest intervals have everyday names. A step is a 2nd...' but the unison (p. 35) is smaller. Reword: 'The two smallest moves from one note to another...'.
- [x] (19 Dec, nightly run: Relative minor 80–81 on p. 9, Finding the key 79 on p. 10, 057c6b1) Handbook p. 9 'The levels' (Books window): Grade 1 lists 'Relative minor 79' (it is pp. 80-81; p. 79 is Finding the key, Grade 2); Grade 2 lists Finding the key as 80-81 (it is 79).
- [x] (19 Dec, nightly run: 6a885af; p. 58 (wb-e2.pdf) was the last one behind; a second dry run of `learn-print-recut-1209.py` finds 0. Run it again after every Workbook or Handbook change) Library: Learn's Workbook print PDFs were re-cut from the 4 Dec Workbook (08add5f); Workbook pp. 20-22, 46-47, 62, 75, 81, 85, 135 changed on 8 Dec. Re-cut if Learn uses them.
- [x] (21 Dec, third nightly run: all four staves of p. 22 Q2 now one size, 2.86 mm; the melodic pairs' notes closer together) Cosmetic: WB p. 22 Q2 staves 1 and 4 (wider melodic pairs) draw about 10% smaller than 2 and 3.
- [ ] Her call: WB p. 47 Q2 uses crotchet-quaver pairs in 6/8 that Handbook pp. 51-52 never show (countable, but one example would help).
- [ ] Her call: Handbook p. 64 tempo table: Allegretto 112-120 sits inside Moderato 108-120; the dial's 'slow'/'fast' labels are about 5 pt.
- [ ] Her call: WB p. 16 trick item (B on the bass top line, no ledger line) on the Ledger lines page; WB p. 19 Q2 keyboard has no letter names (one 'C' label would help); Handbook pp. 34 and 66 have large empty areas.

## 2026-12-07 · January-plan run, Prelim bundle pass (child and teacher reviewers)
Fixed at the source (`wb-jan-src-1207.tgz`): p. 13 Draw it (small staves, bass row off the page), p. 83 Draw it (small staves), p. 73 staff past its frame, p. 12 story question (no Queen in the Handbook), p. 60 T/F 'lift at the end of a slur' (taught on Handbook p. 62), answers p. 45 (no minim rest on beats 2-3 of 3/4).
- [x] (7 Dec, her 'fix the leftovers') Workbook pp. 35 Q1, 36 Q2, 45 Q1: one-line rhythm strips half the size of p. 34's (heads about 2 mm, dots hard to see); there is room at the foot of each page to grow them.
- [x] (7 Dec: one size, two a row, 3/8 beamed) Workbook p. 44 Q1: the six one-bar strips are at three sizes; the 3/8 quavers have flags where p. 45 says 'beam them'.
- [x] (7 Dec: every bundle's contents page now says what a page number means on a Handbook page and on a Workbook page) Handbook p. 61 ('sfz ... (p. 60)', 'Loud and soft p. 59') and p. 67 ('p. 64'): in the bundles a child turns to Workbook pages with those numbers. Write 'Handbook p. ...'.
- [x] (7 Dec: an engraved flat drawn in the PDFs; the Handbook source should use a font with ♭) Handbook p. 76: 'Eb, Ab and Bb' in the handwritten caption uses the letter b, not ♭.
- [x] (7 Dec, her 'fix': order kept, since Workbook p. 51 (Repeats) uses the road signs; the p. 57 trap now reads 'Repeating after a D.C.: skip the repeat signs (Repeats, p. 56) unless the music says otherwise.') Her call: Road signs (Handbook p. 57) now comes before Repeats (p. 56) in the Prelim bundle (97dbebf), but p. 57's trap 'on the way back, skip the repeats' assumes repeats are known. Swap back, or reword the trap?
- [x] (7 Dec, her 'fix': FADE starts on F line 4; Ties clap line has a tie; Name-it race counts 'in a row', p. 64 plays three ways without recording; set tasks in place of free writing on pp. 35, 52, 60, 64, 133 (Complete it, Write the road, Name the mark, Two more); answers updated) Her call: Workbook p. 15 FADE starts on F below the bass staff; p. 36 (Ties) 'Clap and count' has no tie; p. 15 'Name-it race' needs a stopwatch and p. 64 'Record it' a phone; many 'Say it / Explain it' writing tasks for a 7-year-old (pp. 35, 52, 60, 64, 133).

## 2026-12-04 evening · January bundles, Prelim / Grade 1 / Grade 2 reviewers (Workbook source, book-v3) · JANUARY BLOCKERS first
- [x] (19 Dec, nightly run: redrawn two to a row on 4 Dec, clear of each other and inside the margin; 2.0 mm between lines) **WB p. 15 Q1 'Note words' is broken**: the eight staves have squashed line spacing, clefs on top of the first notes, staves past the right margin. Redraw like p. 14.
- [ ] (21 Dec, third nightly run: pp. 22 and 83 to read (ex. 1, 2 on p. 22; ex. 1, 2, 4 on p. 83) cropped to the ink, one size: 2.0-2.25 -> 2.86 mm, row heights unchanged; source wb-jan-src-1221c.tgz, rebuild from it. The smallest now: p. 58 2.0, p. 134 2.1 (split staff, needs its own respacing), then p. 10, 14 2.2) (21 Dec, second nightly run: pp. 15 and 63 redrawn: 2.0 -> 3.6 mm (six staves, notes closer together) and 2.0 -> 3.2 mm (one line, notes closer together); p. 58 stays about 2.0 mm, its two rows already fill the room before ex. 4; source wb-jan-src-1221b.tgz, rebuild from it. The smallest now: p. 58 2.0, p. 22 2.0-2.2, p. 83 2.0-2.3, p. 134 2.1) (21 Dec, nightly run: pp. 73 and 79, the two smallest, redrawn: 1.8 -> 3.9 mm and 1.7 -> 3.6 mm; source wb-jan-src-1221.tgz, rebuild from it. The smallest now: pp. 15, 58, 63, about 2.0 mm) (19 Dec, nightly run, still open: larger than on 4 Dec, none is 5 mm. Measured today between lines, in mm: p. 10 2.2, p. 13 3.7, p. 14 2.2, p. 15 2.0, p. 20 2.7, p. 22 2.0-2.2 (the ones to write on 3.2), p. 23 2.6, p. 33 3.5, p. 58 2.0, p. 59 2.3, p. 63 2.0, p. 65 2.7, p. 73 1.8, p. 76 2.4, p. 79 1.7, p. 83 2.0-2.3 (to write on 3.2), p. 86 3.5, p. 114 2.4, p. 118 2.4, p. 134 2.1, p. 135 2.3. The smallest: pp. 79 and 73. Rhythm pages have one line, so there is nothing to measure) **Staves too small to read or write on** (about 1.3 to 2.5 mm between lines; rule 5 says about 5 mm): pp. 14, 20 Q1, 23 Q2, 35, 36 Q2, 44 (3/2 example squashed), 46, 49, 58, 63 Q2, 65 Q2, 83 'Draw it', 134, 135. Full-width staves.
- [ ] (19 Dec, nightly run, still open: gone: p. 47's 5/4 and 7/8, p. 87 Q1's D minor. Still printed: p. 74 (melodic minor, A and D harmonic), p. 44 (3/2, 4/2, 3/8), p. 35 (dotted quaver), p. 36 Q1 (tied semiquaver), p. 59 (three more marks), p. 62 Q3, p. 24 Q3. The 9 Dec check found the minor forms on p. 76 are taught at Prelim) Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, staccatissimo, marcato); p. 47 (5/4 and 7/8 at Grade 1; its 9/8 quavers not beamed in threes); p. 75 Q1 needs 'one sharp = G major' (taught on Handbook p. 80, not p. 78) and Q3 A harmonic minor; p. 76 Q3 the three minor forms at Grade 2; p. 87 Q1 the raised 7th in D minor (Handbook p. 90, next room); p. 24 Q3 'harmonic / melodic' interval (Handbook p. 35, Grade 1); p. 62 Q3 metronome maths (Handbook p. 39); p. 45 beaming and the final bar line; p. 13 'ledger line' at Prelim; p. 36 'a whole-bar rest'.
- [x] (checked 17 Dec against the 16 Dec Workbook text: all five fixed by the 4 and 7 Dec passes) Wrong page or speaker: p. 133 Q4 'your plan from page 130' (it is p. 132); p. 36 story question says Clara, Handbook p. 43 gives the line to the Butler; p. 65 'the big school hall' is not in Handbook p. 68; p. 86 story question quotes Handbook p. 90 (move to p. 88); p. 60 'lift at the end of a slur' is taught on Handbook p. 62 (move to p. 61).
- [x] (checked 17 Dec: p. 64 ex. 4 is now 'Try it at the piano', alone) Rule 4: p. 64 Q4 'Can someone guess...' needs a partner.
- [x] (21 Dec, nightly run: p. 59 'joined' clear of its box, the last point; the rest was right on 19 Dec) Engraving: up-stems drawn on the left of the head (pp. 20, 63, 134, 135); p. 134 no final bar line; p. 22 Q2 staves of different widths, the last past the margin; p. 59 'joined' touches its box.
- [x] (25 Dec, spread_1225.py: 77 pages spread to the foot; only p. 116 is still light, on purpose; answer pages stay as they are) Empty bottoms (rule 6): pp. 17, 24, 45, 52, 61, 87, 88, 116; answer pages half empty.
- [x] (19 Dec, nightly run: in page order since 9 Dec; pp. 42, 56, 72, 81, 112, 144 read today) Answer pages: the first row of each is out of order (p. 40, 54, 70, 79, 110, 142 lead their pages).
- Done on the bundle side (not the Workbook): answer pages filtered to the bundle's rows; floor order changed so the Handbook teaches before the Workbook asks (`97dbebf`): Prelim road signs before repeats, Grade 1 tones and semitones before sharps, Grade 2 triplets before upbeats. Checked and NOT an error: Grade 1 WB p. 16 Q1 fourth note is C on the second ledger line (answer C is right).
- [x] (4 Dec, January window, her 'A') **Workbook fixed at the source and rebuilt**: `_workspace/wb-jan-src-1204.tgz` holds the edited `*.pre-story.html` (and the untouched `.orig` copies), story2.py with its base/fs files, and the scripts (`wbj/apply.py`, `wbj/split.py`). **Books window: rebuild the Workbook from this tgz, not from src-2026-11-25d or older, or these fixes are lost.** The rebuild reproduced every page pixel for pixel before the edits. Changed pages (whole Workbook, part and chapter PDFs in `Books - latest/2 Workbook` replaced, page by page): p. 15 Note words (two to a row, six words, staves no longer overlap; answers BED and CAFE removed), p. 27 answer p. 5 Q2 B, p. 36 story question (the Butler), p. 59 / 63 / 65 / 119 / 135 staves grown into the free space, p. 118 and p. 134 one-line staves split into two rows (clef repeated), p. 64 Q4 done alone (record and listen back), p. 65 story question matches Handbook p. 68, p. 133 'page 132'. Still small, no room on the page without moving exercises: p. 58, 114 (one-line staves), p. 23, 25, 76, 79 (grids of small staves), p. 73, 86.
- [x] (4 Dec night, her 'fix it all') **Workbook follows the Handbook, all 144 pages.** Four auditors compared every Workbook page with its Handbook page(s) by level (`wb-jan-src-1204.tgz` keeps their lists `aud/r1-r4.json` and the level map). 67 fixes applied at the source and the Workbook rebuilt (59 pages changed): questions on what the Handbook does not teach at that level reworded or dropped (repeat signs at Beginner, 4/8, 5/4, semiquaver counts, slash chords at Grade 1, Twinkle chords and 'which chord holds it' before their room, E natural minor -> G natural minor, the 'perfect cadence' before Cadences, ...), story questions matched to the Handbook's lines, partner and 'make your own' tasks made set tasks a child does alone, answers changed with them, p. 29 and p. 33 notation simplified (no dotted notes at Beginner). Learn/Use page splits kept as they were (the paginator now honours the original breaks). Pages left with a large empty area after drops: 29, 86, 90 (fill later).
- [x] (4 Dec night) Check of the 60 changed pages: leftovers fixed (p. 53 map text, p. 90 done example 'C, 1st', p. 87 how-line, p. 108 title 'Fill in the trip', p. 129 'Find the motif', p. 112 answer order, p. 42 count kept on one line); p. 32 stems now 'add a stem' (the direction rule is not in the Handbook); p. 53 Road signs uses road signs only now that it comes before Repeats. Still open: empty bottoms on pp. 29, 37, 86, 90, 108 (rule 6); p. 43 how-line explains 2/4 itself (or add 2/4 to Handbook p. 48).

## 2026-12-21 · Nightly run, Workbook pp. 59, 73, 79 (fresh reviewer: no blocker; small points that were there before)
- [ ] Her call: WB p. 73 ex. 4 'In a major scale every letter appears once' (answer T), but the eight notes above show the key note's letter twice. Rec.: 'In a major scale every letter is used.'
- [ ] Her call: WB p. 73 'Remember the story?' still asks for the 'secret knock', which she took out of S1 on 12 Dec (13:30). Change it together with Handbook p. 75 (S1 job 2).
- [ ] Cosmetic: WB p. 79 ex. 1 prints 'major' before its line (a child writes 'major D'); WB p. 73 ex. 1's two prompts wrap.

- (28 Dec, Director) Her second yes: the 8 `Print - January/January bundle - *.pdf` files are deleted again after the 20:45 restore. Please do not restore them. The level books (`5 Level books/`) stay.
- (29 Dec, Director, for Library window 2) Her ask: the all-in-one now holds everything. Grades 3 to 8 level books and `All in one` (262 pages) are in `5 Level books/`; scripts and how-to at the end of `_workspace/level-books/README.md`. After any fix to a whole book rebuild these too. Closed the same day: Workbook pp. 145 and 146, Non-chord notes, written (`nonchord_1229.py`); the whole Workbook has 146 pages. For the Library (Learn): `learn/print` has no `wb-g1.pdf` yet; its pages are 145 and 146. For the Dollhouse: room hbr-G1 can name Workbook pp. 145–146.
- (29 Dec, Director, for Studio and Dollhouse) Her three calls on access (buy once and keep it; one by one; a free account keeps the record and opens a little more): `migrations/2026-12-29_phaseN_who-opens-what.sql` and the end of `_workspace/payments-1221/DESIGN.md`. Not run yet. Phase letter N is taken.

## 29 Dec 2026, Director -> Library: the free scale PDFs have no copyright line (Sohyun gave the fix to Library)
Text search for "©" / "rights reserved" in the committed PDFs; Director changed nothing. (It reads text only: a line drawn as outlines would not be found.)
- [ ] none found: `printables/pdf/scales.pdf` (39 pp.), `scales-major.pdf` (17), `scales-minor.pdf` (25), all of `printables/pdf/keys/scale-*.pdf`
- [ ] none found: `printables/pdf/sheets/every-scale.pdf`, `scales-and-intervals.pdf`, `scales-seven-white-keys.pdf`, and `Claude outputs/Workbook chapters/Scales and keys/workbook-s1-major-scales.pdf`
- has it: `printables/pdf/sheets/scale-fingering-chart.pdf`. The words on the other pages: "© 2026 Piano Butler. All rights reserved."

- [ ] (Library, 30 Dec, from the Director room) `printables/note-writer.html`: Note Writer Book 3 is now called **Accidentals and key signatures** (was "Sharps, flats and keys"); change its line in "Books 2 to 8" and in `_workspace/note-writer/site-page/build_page.py`.
