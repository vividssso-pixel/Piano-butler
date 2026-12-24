# Findings: The Piano Butler: Grade 2 (level book)

Fresh review, 24 Dec 2026. Page numbers are this book's. (HB n) = whole Handbook page, (WB n) = whole Workbook page, from plan.txt.

## What I checked, and how

- Looked at all 29 student pictures and the 4 teacher pictures. For small print I also rendered the same build's PDFs (out5, Grade 2 student and teacher) at 220 dpi; the pictures stayed the reference.
- For "taught before?" I read the Prelim and Grade 1 texts in review3, the Beginner PDF in out5, and the room list in/hbrooms.json for Grades 3 to 5. For "is this the big book's own page?" I compared every body page with the whole Handbook and Workbook PDFs found under "Claude outputs/Books - latest". I did not read the scripts or any earlier findings; from out5 I read only the Grade 2 check file and searched the edit log for "&" (B8).
- **References followed: 83, all right.** PRACTISE IT 10; SEE ALSO 20 targets (5 page numbers, 15 level brackets); in a sentence 4 (p. 13 to p. 10, p. 16 to p. 17, p. 15 to Key signatures in Grade 1, p. 17 to the Handbook's glossary); READ FIRST labels 14; contents 20 numbers plus the teacher's "Answers 30"; answer rows 14 page labels.
- **Level brackets: 17, all in the right level.** 12 point back (Grade 1 ×7, Prelim ×3, Beginner ×2), checked in those books' own pages; 4 point forward (Grade 3 ×2, Grade 4, Grade 5), checked against the room list only; 1 is (Handbook).
- **edits-table.txt: 57 lines read on their pages** (25 labels, 10 see also, 10 practise it, 11 sentences, 1 moved down). All fit, none overlaps or leaves the text area, nothing of the old words is left on the page or in the PDF's text. No "chapter", "Workbook ·", "Handbook p." or "PART" remains.
- **Answers: 14 rows, 41 answers (37 exercises, 4 story questions) worked by hand: all right, all under the right page.** 19 exercises have no answer (list in A).
- **Counting:** every count on the 29 pages and on p. 30 is written with "+" (p. 8, p. 10, p. 11, p. 30); the only "&" is in the name "Read & listen". British note names throughout.
- **Order:** 56 exercises checked against this book so far and the three earlier levels. One break (B2) and one backward title (A1).
- **Body pages:** apart from the lines in edits-table.txt, the 25 body pages match the big books' pages (differences are sub-pixel), with one exception noted in B8.
- **Layout:** every page looked at for text over text, clipped words, cut labels and empty areas. Nothing wrong in the parts the script wrote. The faults found are in the big books' pictures and pages (B1, B3, B4, B9, B13).

**Could not check:** anything online (the LISTEN paths, Room 11); real print (paper, colour, binding); the Grade 3 to 5 brackets against printed books; whether "Books - latest" holds the current big books.

---

## A. About the level book itself (numbering, references, front pages, answers page, the rewritten lines)

### BLOCKER
None.

### SHOULD FIX

- **A1. p. 15 (WB 76), exercise 3 title: "Warm-up for Relative minor: which minor?"** In this series Relative minor is a Grade 1 room, finished a level ago, and the next room here is The pedals. The title is left from the Workbook's own order. Fix: a rewrite rule for this line, e.g. "Looking back: which minor?" (the task itself is fine: minor forms are Prelim).
- **A2. pp. 5 to 29, double-sided print: in 4 of 10 rooms the page to "read first" is the back of the page to write on.** With p. 1 a right-hand page: Room 1 read p. 5 / write p. 6 (same leaf); Room 8 p. 23 / p. 24; Room 9 p. 25 / p. 26; Room 10 p. 27 / p. 28. So p. 24 (Primary chords, write) faces p. 25 (Motifs, read), p. 26 (Motifs, write) faces p. 27 (Phrases, read), and p. 28 exercise 3 "Sing Ode to Joy bars 1–4" has its music on the other side of the sheet. Rooms 2, 3, 4, 5, 7 face each other; Room 6 is two clean spreads. Fix: one extra page after p. 22 (for example "My notes", or a half-way check of Rooms 1 to 7) puts Rooms 8, 9 and 10 face to face with their read pages and brings the student's copy from 29 pages to 30. Room 1 stays as it is (write pp. 6–7 as a spread). If the book is printed one side only, ignore.
- **A3. p. 3 student "Ask your teacher for the link." / p. 3 teacher: the sentence is simply left out.** Neither copy prints an address anywhere (no URL in the 30 pages). A teacher who is not the author cannot answer the child. Fix: print the address on the teacher's p. 3 (which address is her call).
- **A4. p. 30 Answers: no single rule for the worked first answer.** 16 lists include it, 10 leave it out, and nothing says which. Same page, both ways: p. 24 "I IV V: G C D · F B♭ C · D G A" (worked row C F G left out) beside "A minor: A C E · D F A · E G♯ B" (worked row in); p. 6 "Between: 3, 2, 3, 2, 6, 4" (worked 3 in) beside "Sizes: 3, 4, 6, 7, 8, 11" (worked 2 left out). A parent ticking down a list goes one out. Fix: always include it (left out today: p. 6 Sizes, p. 7 ex. 1, p. 11 Pizza, p. 18 Pedals, p. 19 both, p. 22 Count the keys, p. 24 I IV V, p. 26 Make a motif, p. 28 Phrases).
- **A5. p. 30: p. 9 exercise 4 "Say it" ("Why do we beam quavers in beat groups and not just in long rows?") has two writing lines and no answer**, and the footnote's three kinds (playing tasks, tick charts, in your music) do not cover it. Fix: add to row p. 9: "Say it (model): so you can see at a glance where each beat begins."

### SMALL

- **A6. p. 30 footnote: "Spot it in your music".** This book never uses that title; its four tasks are called "In your music" (pp. 7, 13, 15, 29). Fix: "In your music".
- **A7. p. 30, row p. 22: "Model answer: the keys between the notes are not always the same, because …"** The page asks no open question: it prints the sentence and two blanks ("or between ___ and ___"), already answered by "No black key between B and C." Fix: delete the model answer.
- **A8. p. 30, row p. 26: "step"** for "Each time it starts one ___ higher." "note" is as right. Fix: "step (or note)".
- **A9. pp. 5, 8, 10, 12, 14, 17, 20, 23, 25, 27, the LISTEN lines: "Read & listen › Pitch › 10", "› Bars and time › 5", "› Rhythm › 6", "› Bars and time › 6", "› Scales and keys › 4", "› Expression › 8", "› Chords › 3", "› Chords › 4", "› Shape and style › 1", "› 2".** The last number is the Handbook's chapter number; this book replaced that number with ROOM 1 to 10 and never explains it, so Room 1 says "10" and Rooms 3 and 4 both say "6". Fix: one sentence on p. 3 ("the number at the end is the chapter's number online"), or put the room's title in the path. I could not open the online page.
- **A10. p. 3: "You will need a pencil, a metronome …"** No page of this book asks for a metronome (pp. 11 and 13 say "a steady tap", "tap a steady beat with your foot"). Fix: drop "a metronome" in this level, or add "(to keep a steady beat)" if it is meant as optional.
- **A11. p. 3 does not explain "Extra"; p. 16 (HB 68) prints "sostenuto Extra"** in the pedal table. It reads as part of the pedal's name. Fix: one line on p. 3 ("Extra: good to know, not needed yet"), or take the tag off in the level book. The whole Handbook (the copy I found) does not explain it either.
- **A12. p. 2 "Meet the cast" has four; p. 14 (HB 79) is spoken by "THE DOORKEEPER".** p. 3 says the story line comes from "Clara or another of the cast". Fix: add him to p. 2 in one line, or sign the p. 14 line with one of the four.
- **A13. p. 3: "the red line at the top of each one names the pages to read first."** The line at the top of every page is the navy double rule; the red thing is a row of words. Fix: "the red words at the top".
- **A14. p. 25 foot, SEE ALSO: "Phrases: question and answer p. 27 · Repetition, sequence and imitation" then "(Grade 3)" alone on a second line, at the left margin under the label.** It fits (line 1 ends at 849 of 920 px, the four foot lines are evenly spaced, PRACTISE IT moved down cleanly, clear of the page number), but the bracket is cut from its title. Fix: break at the dot, so line 2 reads "Repetition, sequence and imitation (Grade 3)", set under "Phrases".
- **A15. p. 20 foot: "Primary chords: I, IV and V p. 23"** reads "V p. 23". Fix: a comma, "I, IV and V, p. 23" (only this title ends in a numeral).
- **A16. p. 15, the two lines under "Name the major key": "… flats B E A D" / "(Key signatures, Grade 1). The first is done."** Reads well, fits (line 1 ends about 22 mm short because the break is kept before the bracket), nothing of "(Handbook p. 78)" is left, and Grade 1's Key signatures page does give both orders. Only the bracket's shape differs from p. 3's rule ("a name in brackets, such as (Grade 3), is the level"). Fix, if wanted: "… flats B E A D: see Key signatures (Grade 1)."
- **A17. p. 1 and p. 4 blurb: "Major, minor and perfect, beams, triplets and upbeats, finding the key, …"** A parent cannot tell where one topic ends, or what is major, minor and perfect. Fix: "Major, minor and perfect intervals; beams, triplets and upbeats; finding the key; the pedals; chords in a key and the primary chords; motifs and phrases."
- **A18. p. 30, row p. 28: "Answer: G F E" / "D C."** The five notes of one answer break over two lines. Fix: keep "G F E D C" together.

### HER CALL

- Level names: the standing note of 1 Nov names the floors Level 0, Level ½, Level 1 to 8, with "Grade" for the teacher only; this book's title, p. 3 and every bracket say Beginner, Prelim, Grade 2. If the 23 Dec level-book plan settled this, ignore.
- Running head, right side: it shows the Handbook part (PITCH, BARS AND TIME, RHYTHM, BARS AND TIME, …), which this book never explains and which jumps back and forth on pp. 8 to 13. The room's name would serve the reader.
- Room 11, Ear training, has a line in the contents and no page. A closing page saying what the child will do online would also show the parent where the book ends (today it stops after p. 29's tick circles).
- p. 17: "More words: Glossary (Handbook)." True (p. 3 explains the bracket), but it sends a child to a book they may not own.
- "Room" is never said to mean a chapter (cover: "ROOM BY ROOM"). A parent new to the series meets it cold.

### Exercises with no answer on p. 30 (19 of 56)

- Needs one: p. 9 ex. 4 Say it (A5).
- Would help a parent: p. 13 ex. 3 Clap and count (the counts: 1 + a 2 | 1 e + a 2 | 1 + a 2 + | 1 2; see B2).
- Playing tasks and tick charts (13 more): p. 7 ex. 4; p. 11 ex. 4; p. 13 ex. 2; p. 18 ex. 4; p. 19 ex. 4; p. 22 ex. 3; p. 24 ex. 2, 4; p. 26 ex. 4; p. 28 ex. 3; p. 29 ex. 2, 4, 5.
- In your music (4): p. 7 ex. 3; p. 13 ex. 4; p. 15 ex. 4; p. 29 ex. 1.

### "How to use this book", statement by statement

True for this book: read first then write (14 of 14 write pages carry READ … FIRST); Learn then Use (4 rooms have both, 6 only Learn; all 4 Use pages have something to play); the first one is done (25 exercises, and p. 28 ex. 4 gives the last note instead); stars (all 56 exercises carry 1 to 3 gold stars); Remember the story (4 boxes: the Queen p. 6, the Butler p. 13, Clara pp. 18 and 28); names in brackets; LISTEN (10 lines); the teacher's "Answers are at the back". Not true or not complete: the metronome (A10), the link (A3), "Extra" (A11), the cast (A12). "Every room starts with the pages that explain it" does not hold for Room 11, which the Online paragraph covers.

---

## B. About the big books' own pages (content, exercises, answers, pictures)

### BLOCKER
None. No wrong music fact and no wrong answer found.

### SHOULD FIX

- **B1. p. 23 (HB 90), "The three primary chords": half the block is blank.** The heading rule and four lines of text ("I, IV and V are the strongest chords of a key … C E G, F A C, G B D …") fill only the left half; the right half, about 84 × 40 mm, holds nothing (no object in the PDF either). It looks like a picture that never arrived. Fix: put I, IV and V of C major there on a staff, the twin of the A minor staff below; or set the text full width.
- **B2. p. 13 (WB 50), exercise 3 "Clap and count": "Triplets and semiquavers: tap a steady beat with your foot and clap while counting aloud."** How to count four semiquavers is taught nowhere: not on p. 10 (the pizza says only "one beat cut in 4"), not in Beginner, Prelim or Grade 1 (semiquavers are a note value there), and "1 e + a" is nowhere in the whole Handbook or Workbook (the copies I found). Fix: on p. 10 (HB 44) add the count under the third pizza ("1 e + a"), and on p. 13 print the counts under bar 2 or say "semiquavers: 1 e + a".
- **B3. p. 16 (HB 68), picture "pedal down: dampers lifted".** The five dampers are raised by exactly one string, so four of them sit on the string above and only the bottom string is free. It shows dampers on strings under the words "dampers lifted". Fix: raise them half a space, clear of every string.
- **B4. p. 27 (HB 116), picture "section: question + answer".** The arc over the lower row of bars is drawn through the upper row (it crosses all four blocks). Fix: move the lower row and its arc down about 3 mm.
- **B5. p. 13 (WB 50), exercise 1: "Write a count in every other box."** "Every other" reads as every second box. Fix: "Write the count in each empty box."
- **B6. pp. 6 and 7 (WB 23, 24): 27 key-counts and no keyboard on either page.** The only keyboards are on p. 5, they run C to B, so "E up to C" (p. 7) runs off the end, and in double-sided print p. 5 is the back of p. 6. Fix: a two-octave keyboard strip at the foot of p. 6 (28 mm free) and p. 7 (49 mm free).

### SMALL

- **B7. p. 14 (HB 79) and p. 15 (WB 76): "key" in two senses in one line.** REMEMBER: "Last sharp, then the next key up. Second-last flat: that is the key." p. 15: "With sharps, the key is one key above the last sharp." And the Doorkeeper: "… the last one in holds the door for the key, one key below it", which can be read as the key lying below the sharp. Fix: "Last sharp, then the next note up: that is the key"; "With sharps, the last one in stands just below the key and holds the door for it."
- **B8. For the shelf, not this book:** the whole Handbook and Workbook PDFs in "Claude outputs/Books - latest" (dated 23 Dec 21:42) still print "&" where this book prints "+": Handbook p. 54 ("1 & 2 & 3 & 4 &", three pictures), p. 44 ("1 & a 2 &"); Workbook p. 37 ("1 &", "counted 1 & a"). This book's own check file reports 0 pixels of difference from its source outside the rewritten lines, so the source has "+" and that folder looks like an older copy. Fix: refresh the shelf copy.
- **B9. p. 14 (HB 79): the coral arrow beside the three-sharps staff points at blank paper;** the keyboard it leads to is below. Fix: turn it down under "last sharp: G♯", or remove it.
- **B10. p. 9 (WB 49): exercises 1 and 2 have the same answers in the same order (✓ ✗ ✓ ✗);** a child can copy the pattern. And the worked first example of exercise 1 is the two-beat beam (4 + 4 quavers), under "✗ if it hides one". Fix: reorder one set; add "(in 4/4 a beam may cover beats 1–2 or 3–4)".
- **B11. p. 7 (WB 24), exercise 2 "Bright or dark?": the same six 3rds in the same order as p. 6 exercise 2** (C–E, D–F, E–G, F–A, G–B, A–C), so the answers lie on the facing page. Fix: change the order, or use 3rds with a black key (D–F♯, E–G♯, A–C♯).
- **B12. p. 19 (WB 66), exercise 2: the boxes are 12 × 8 mm and must hold "change" or "none";** the printed "down" already takes four fifths of a box's width, so a child's "change" will not fit. Fix: words to circle (down · change · none), as in exercise 1.
- **B13. Blank foot on seven write pages:** p. 21 (WB 86) 91 mm; p. 29 (WB 116) 74 mm; p. 19 (WB 66) 71 mm; p. 24 (WB 88) 61 mm; p. 11 (WB 37) 52 mm; p. 7 (WB 24) 49 mm; p. 6 (WB 23) 28 mm. Fix where it serves: keyboards on pp. 6–7 (B6); the semiquaver pizza on p. 11 (B2); the Ode to Joy staff on p. 29; larger staves on p. 21.
- **B14. p. 22 (WB 87), exercise 2: "Not sure? The Remember line in this room helps."** It does not: "Build a triad on every note of the scale, and number it by the note it stands on" answers none of "I, IV and V are major", "ii is written with a capital numeral", "vii° is diminished". Fix: "The table on p. 20 helps" (a new page reference for the script).
- **B15. Titles that do not match the task:** p. 11 (WB 37) ex. 4 "Try it at the piano" is said and tapped, no piano; p. 28 (WB 115) ex. 3 "Play it" says "Sing Ode to Joy"; p. 26 (WB 114) ex. 2 "Make a motif" moves a given motif.
- **B16. Two names for one task:** "Check it" (pp. 9, 11, 15, 22, 26, 29) and "True or false?" (pp. 19, 28); "Play it" and "Try it at the piano".
- **B17. p. 26 (WB 114), exercise 4: "Play the tune in 1 slowly."** p. 13 says "the piece in exercise 1". Fix: "in exercise 1".
- **B18. p. 11 (WB 37), exercise 1: "Colour the slices of each pizza"**; one pizza is left to colour. Fix: "of the triplet's pizza", or add the semiquaver row.
- **B19. p. 13 (WB 50), exercise 4: "an upbeat (anacrusis)", "a triplet", "four semiquavers in one beat" in "a piece you are learning".** A Grade 2 piece may hold none of the three. Fix: "in any piece in your books; write 'none' if you cannot find one."
- **B20. p. 18 (WB 65) and p. 28 (WB 115): the tick circles end about 1 mm above the "Remember the story?" box.** Fix: 3 mm of air.
- **B21. p. 24 (WB 88), exercise 3: the worked "A C E" stands on a short stub of line;** the same kind of worked answer on p. 21 ("G B D") has none.
- **B22. p. 21 (WB 86), exercise 1: the "I" is filled in but the line lacks "The first is done."**
- **B23. p. 8 (HB 54): "(except in a deliberate grouping such as 3 + 3 + 2)"** is not explained and not used again. Fix: drop it at this level.

### HER CALL

- p. 20 (HB 89): the middle note of every triad is teal (#2e9d8f), the only colour in the book outside navy, coral and the gold stars; the house rule keeps green for "correct".
- p. 24 (WB 88), exercise 2 title "Home, visit, walk back": a picture for I, IV, V that p. 23 never gives.
- p. 6 (WB 23), exercise 2 carries three stars; p. 7 exercise 1, which asks more (number, keys, name), carries two.
