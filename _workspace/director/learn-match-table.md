# Learn chapter match table, in floor order (Library; generated 2026-12-06 by `_workspace/learn-match-table-1205.py`)

Board request (Director, 5 Dec; D2-D3). Rows follow the house floors in `_workspace/level-assemble/hbfloors.json`, Beginner to Grade 2. Every comparison below is made by the script from the files named; nothing is from memory. Green = the four parts agree by script: ready for her check on the hidden Learn page (after a look at any open inbox items listed for it). Amber = the parts exist but something disagrees (the Library or the Dollhouse can fix it). Red = a part is missing (no Learn card at all, no audio, no drill): needs a decision. A locked Learn card (a placeholder page) counts as amber: the parts behind it are checked, and the page itself still has to be built.

Sources: house rooms `drills.src.html` HB_ROOMS; January bundle data `_workspace/level-assemble/hbrooms.json`; Read & listen `books/read/index-preview.html` (the copy Learn embeds); Learn cards `learn/*.html` and `learn/print/*.pdf`; `Claude outputs/Books - latest/2 Workbook/The Piano Butler Workbook (whole).pdf` (page headers 'HANDBOOK P. n' and titles); `Claude outputs/Books - latest/1 Handbook/The Piano Butler Handbook (whole).pdf` (page titles); `_workspace/feedback-inbox.md` (open items, matched by room name or page number, so a few may be loose matches).

**Count:** 21 green, 24 amber, 1 red (ear training and review rooms are not Learn chapters and are left out).

**What it means (5 Dec run):**
- Green rooms are all open Learn cards whose Read & listen pages, Handbook pages, Workbook pages (with their 'HANDBOOK P.' headers), print PDFs and drill agree: The keyboard, Middle C and the octave, The staff and the clefs, Pulse and tempo, Notes, Rests, Bar lines, The staff and the keyboard, Reading the notes, Dotted notes, Ties, Time signatures, Road signs, Repeats, Ledger lines, Sharps, flats and naturals, Intervals, Compound time, Groups and beams, Triplets, Upbeats (anacrusis). They are ready for her check on the hidden Learn page, in this order.
- Learn print PDFs: on 5 Dec 17 of the 25 Workbook PDFs in learn/print were an older (3 Dec) cut, from before the 4 Dec Workbook rebuild; they were re-cut from the whole Workbook by `_workspace/learn-print-recut-1205.py`. Now every one has the same text as the whole Workbook.
- Two amber rooms are open cards whose drill differs from the house room on purpose (learn-gen DRILL_OVERRIDE): Tones and semitones (Learn: tones 1; house: minor-scales 5, harmonic minor scales) and Major, minor and perfect (Learn: intervals 11; house: intervals 10 / 9). The Dollhouse can point the rooms at the same drills (board).
- The other amber rooms have only a locked placeholder card. Since 7 Dec the generator opens one chapter on its own (OPEN_CHAPTERS in learn-gen-1203.py); each still needs its key dialogue and print PDFs before it is built for her check.
- Red: Posture and hand shape has no Learn card at all (D3 lists the Posture card as unknown): a decision.

Open inbox items: `_workspace/feedback-inbox.md` lines still marked `- [ ]` that name the room, its drill or its pages. Several 4 Dec Workbook items were fixed by the 4 Dec night rebuild (the `[x]` lines below them say which), but their own lines were never ticked; so the count shows what is written, not what is still wrong. They do not change the colour.

| # | Floor | Room | R&L | Learn card | Handbook pp. | Workbook pp. | Drill (house) | Inbox | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Beginner | Posture and hand shape (`hbr-B1`) | BP | - | 18–20 | pp. 5–6 | posture-hands 0 | 3 | 🔴 red |
| 2 | Beginner | The keyboard (`hbr-P1`) | P1 | p1.html (open) | 22–23 | pp. 7–8 | note-names 1 |  | 🟢 green |
| 3 | Beginner | Middle C and the octave (`hbr-n-P2`) | P2 | p2.html (open) | 24 | p. 9 | note-names 3 | 1 | 🟢 green |
| 4 | Beginner | Piano finger numbers and fingering (`hbr-L1`) | L1 | l1.html (locked) | 127–128 | pp. 130–131 | hand-positions 1 |  | 🟠 amber |
| 5 | Beginner | The staff and the clefs (`hbr-P2`) | P3 | p3.html (open) | 25–26 | pp. 10–11 | whole-staff 1 | 2 | 🟢 green |
| 6 | Beginner | Pulse and tempo (`hbr-T1`) | T5 | t5.html (open) | 39 | pp. 29–30 | pulse 1 / pulse 2 | 5 | 🟢 green |
| 7 | Beginner | Notes (`hbr-T2`) | T1 | t1.html (open) | 40 | pp. 31–32 | note-values 1 / note-values 2 | 2 | 🟢 green |
| 8 | Beginner | Rests (`hbr-T2-s2`) | T2 | t2.html (open) | 41 | p. 33 | note-values 3 / time-signatures 4 / time-signatures 7 | 2 | 🟢 green |
| 9 | Beginner | Bar lines (`hbr-n-B1`) | B1 | b1.html (open) | 48 | p. 43 | time-signatures 2 | 1 | 🟢 green |
| 10 | Beginner | Loud and soft (`hbr-E1`) | E1 | e1.html (locked) | 59 | p. 57 | dynamics 1 / dynamics 9 / dynamics 2 / dynamics 6 | 1 | 🟠 amber |
| 11 | Beginner | Crescendo and accents (`hbr-n-E2`) | E2 | e2.html (locked) | 60 | p. 58 | dynamics 3 / dynamics 7 | 2 | 🟠 amber |
| | Beginner | Ear training (`hbr-ear-beginner`) | | | | | | | not a Learn chapter |
| 12 | Prelim | How to practise piano (`hbr-L2`) | L2 | l2.html (locked) | 129–130 | pp. 132–133 | hb-practice 0 | 1 | 🟠 amber |
| 13 | Prelim | The staff and the keyboard (`hbr-P3`) | P4 | p4.html (open) | 27 | pp. 12–13 | whole-staff 7 | 1 | 🟢 green |
| 14 | Prelim | Reading the notes (`hbr-P4`) | P5 | p5.html (open) | 28–29 | pp. 14–15 | whole-staff 5 / reading-steps 2 | 2 | 🟢 green |
| 15 | Prelim | Dotted notes (`hbr-T3`) | T3 | t3.html (open) | 42 | pp. 34–35 | note-values 7 | 1 | 🟢 green |
| 16 | Prelim | Ties (`hbr-n-T4`) | T4 | t4.html (open) | 43 | p. 36 | time-signatures 6 | 2 | 🟢 green |
| 17 | Prelim | Time signatures (`hbr-T4`) | T6 | t6.html (open) | 49–50 | pp. 44–45 | time-signatures 1 / time-signatures 8 | 2 | 🟢 green |
| 18 | Prelim | Road signs (`hbr-n-B3`) | B3 | b3.html (open) | 57 | p. 53 | signs 4 / signs 5 |  | 🟢 green |
| 19 | Prelim | Repeats (`hbr-T8`) | B2 | b2.html (open) | 56 | pp. 51–52 | signs 2 / signs 3 | 1 | 🟢 green |
| 20 | Prelim | Touch: smooth, short, strong (`hbr-E2`) | E3 | e3.html (locked) | 61 | pp. 59–60 | dynamics 4 / dynamics 10 / dynamics 8 | 4 | 🟠 amber |
| 21 | Prelim | Slurs and phrases (`hbr-n-E4`) | E4 | e4.html (locked) | 62–63 | p. 61 | dynamics 5 | 2 | 🟠 amber |
| 22 | Prelim | Mood words (`hbr-n-E7`) | E7 | e7.html (locked) | 67 | p. 64 | terms 6 | 1 | 🟠 amber |
| 23 | Prelim | Major scales (`hbr-S1`) | S1 | s1.html (locked) | 75 | p. 73 | scales 3 |  | 🟠 amber |
| 24 | Prelim | Minor scales (`hbr-S2`) | S2 | s2.html (locked) | 76–77 | p. 74 | scales 9 | 1 | 🟠 amber |
| 25 | Prelim | Chords and triads (`hbr-H1`) | H1 | h1.html (locked) | 85–86 | pp. 82–83 | chords 1 |  | 🟠 amber |
| | Prelim | Ear training (`hbr-ear-prelim`) | | | | | | | not a Learn chapter |
| | Prelim | Review (`hbr-review-prelim`) | | | | | | | not a Learn chapter |
| 26 | Grade 1 | Ledger lines (`hbr-P5`) | P6 | p6.html (open) | 30–31 | pp. 16–17 | ledger-lines 3 | 1 | 🟢 green |
| 27 | Grade 1 | Tones and semitones (`hbr-n-P8`) | P7 | p7.html (open) | 32 | p. 18 | minor-scales 5 |  | 🟠 amber |
| 28 | Grade 1 | Sharps, flats and naturals (`hbr-P6`) | P8 | p8.html (open) | 33–34 | pp. 19–20 | accidentals 1 | 2 | 🟢 green |
| 29 | Grade 1 | Intervals (`hbr-P7`) | P9 | p9.html (open) | 35–36 | pp. 21–22 | intervals 1 | 2 | 🟢 green |
| 30 | Grade 1 | Key signatures (`hbr-S3`) | S3 | s3.html (locked) | 78 | p. 75 | key-signatures 11 / key-signatures 12 | 1 | 🟠 amber |
| 31 | Grade 1 | Relative minor (`hbr-n-S4`) | S4 | s4.html (locked) | 80–81 | p. 77 | key-signatures 16 / key-signatures 17 | 1 | 🟠 amber |
| 32 | Grade 1 | Compound time (`hbr-T5`) | T7 | t7.html (open) | 51–52 | pp. 46–47 | six-eight 1 / six-eight 3 / time-signatures 9 | 1 | 🟢 green |
| 33 | Grade 1 | Speed words (`hbr-E3`) | E5 | e5.html (locked) | 64 | p. 62 | terms 1 / tempo 4 / tempo 1 / tempo 7 | 1 | 🟠 amber |
| 34 | Grade 1 | Slowing down and speeding up (`hbr-n-E6`) | E6 | e6.html (locked) | 65–66 | p. 63 | terms 3 / tempo 9 | 1 | 🟠 amber |
| 35 | Grade 1 | Four kinds of triad (`hbr-H2`) | H2 | h2.html (locked) | 87–88 | pp. 84–85 | chords 3 |  | 🟠 amber |
| 36 | Grade 1 | Sight-reading (`hbr-L3`) | L3 | l3.html (locked) | 131 | pp. 134–135 | reading-steps 3 | 1 | 🟠 amber |
| | Grade 1 | Ear training (`hbr-ear-grade1`) | | | | | | | not a Learn chapter |
| | Grade 1 | Review (`hbr-review-grade1`) | | | | | | | not a Learn chapter |
| 37 | Grade 2 | Major, minor and perfect (`hbr-P8`) | P10 | p10.html (open) | 37 | pp. 23–24 | intervals 10 / intervals 9 | 2 | 🟠 amber |
| 38 | Grade 2 | Groups and beams (`hbr-T6`) | T9 | t9.html (open) | 54 | p. 49 | rhythm 1 |  | 🟢 green |
| 39 | Grade 2 | Triplets (`hbr-n-T11`) | T11 | t11.html (open) | 44 | p. 37 | rhythm-2 3 | 1 | 🟢 green |
| 40 | Grade 2 | Upbeats (anacrusis) (`hbr-n-T10`) | T10 | t10.html (open) | 55 | p. 50 | rhythm 5 |  | 🟢 green |
| 41 | Grade 2 | Finding the key (`hbr-S4`) | S5 | s5.html (locked) | 79 | p. 76 | key-signatures 13 / key-signatures 14 | 1 | 🟠 amber |
| 42 | Grade 2 | The pedals (`hbr-E4`) | E8 | e8.html (locked) | 68–69 | pp. 65–66 | hb-pedals 0 | 1 | 🟠 amber |
| 43 | Grade 2 | Chords in a key (`hbr-H3`) | H3 | h3.html (locked) | 89 | pp. 86–87 | harmony-3 3 | 3 | 🟠 amber |
| 44 | Grade 2 | Primary chords: I, IV and V (`hbr-n-H4`) | H4 | h4.html (locked) | 90 | p. 88 | chords 8 | 3 | 🟠 amber |
| 45 | Grade 2 | Motifs (`hbr-F1`) | F1 | f1.html (locked) | 115 | p. 114 | melody 6 |  | 🟠 amber |
| 46 | Grade 2 | Phrases: question and answer (`hbr-n-F2`) | F2 | f2.html (locked) | 116 | pp. 115–116 | melody 4 | 1 | 🟠 amber |
| | Grade 2 | Ear training (`hbr-ear-grade2`) | | | | | | | not a Learn chapter |
| | Grade 2 | Review (`hbr-review-grade2`) | | | | | | | not a Learn chapter |

## Notes per room

### Posture and hand shape (`hbr-B1`, Beginner) · 🔴 red
- Handbook page titles: Posture and hand shape / Finger numbers / EXAMPLE 2. Workbook page titles: My posture week / Posture and hand shape
- Missing: no Learn card (none in learn/)
- Open inbox item (Workbook p. 5, Handbook p. 18; section '2026-12-04 · January-plan window'): Workbook (book-v3 window) · WRONG ANSWER: answers p. 27, row 'p. 5', Q2 'Which hand is round?' says '2 C'; it is **B** (forearm level with the keys, knuckle bridge, curved finger, as Handbook p. 18 draws it; A is flat, C…
- Open inbox item (Workbook p. 6; section '2026-12-04 · January-plan window'): Workbook p. 6 · the six warm-ups (Rag doll, Elbow wings, ...) are named but never shown on paper; a child at home cannot do them. One line each, or a pointer to the Handbook page that shows them.
- Open inbox item (Workbook p. 6, Handbook p. 19; section '2026-12-04 · January-plan window'): Workbook · answer tables: the first row of each answers page is out of order (p. 40 before p. 29, p. 54 before 43, p. 70 before 57, p. 142 before 130); p. 6 has no answer row (open questions; say 'no fixed answer'). Head…

### The keyboard (`hbr-P1`, Beginner) · 🟢 green
- Handbook page titles: The keyboard / Going down: say it backwards. Workbook page titles: 1 Find them all / The keyboard
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.

### Middle C and the octave (`hbr-n-P2`, Beginner) · 🟢 green
- Handbook page titles: Middle C and the octave. Workbook page titles: Middle C and the octave
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 9; section '2026-12-04 · January-plan window'): Workbook · Beginner questions taught on no Handbook or Level-book page (second reviewer, 4 Dec): p. 43 Q1 the repeat sign (Handbook p. 48 shows three signs); p. 33 Q2 bar 3 a dotted crotchet; the dotted minim named nowhe…

### Piano finger numbers and fingering (`hbr-L1`, Beginner) · 🟠 amber
- Handbook page titles: Piano finger numbers and / Plan your fingering. Workbook page titles: 1 What do you do? / Piano finger numbers and fingering
- Disagrees: Learn card l1.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)

### The staff and the clefs (`hbr-P2`, Beginner) · 🟢 green
- Handbook page titles: The staff and the clefs / The grand staff. Workbook page titles: 1 Which staff? / The staff and the clefs
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 10; section '2026-12-04 · January-plan window'): Workbook · 'Remember the story?' boxes ask about stories that are not printed anywhere in the Handbook or the Level books (p. 29 'good news... hand on her heart', p. 30 'Chef Pepe... pinch of', p. 33 'a silent what?', p.…
- Open inbox item (Workbook p. 10; section '2026-12-04 · January-plan window'): Workbook · Beginner questions taught on no Handbook or Level-book page (second reviewer, 4 Dec): p. 43 Q1 the repeat sign (Handbook p. 48 shows three signs); p. 33 Q2 bar 3 a dotted crotchet; the dotted minim named nowhe…

### Pulse and tempo (`hbr-T1`, Beginner) · 🟢 green
- Handbook page titles: Pulse and tempo. Workbook page titles: 1 Clap and count / Pulse and tempo
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 29, 30; section '2026-12-04 · January-plan window'): Workbook · 'Remember the story?' boxes ask about stories that are not printed anywhere in the Handbook or the Level books (p. 29 'good news... hand on her heart', p. 30 'Chef Pepe... pinch of', p. 33 'a silent what?', p.…
- Open inbox item (Workbook p. 29; section '2026-12-04 · January-plan window'): Workbook · Beginner questions taught on no Handbook or Level-book page (second reviewer, 4 Dec): p. 43 Q1 the repeat sign (Handbook p. 48 shows three signs); p. 33 Q2 bar 3 a dotted crotchet; the dotted minim named nowhe…
- Open inbox item (Workbook p. 29; section '2026-12-04 · January-plan window'): Workbook · answer tables: the first row of each answers page is out of order (p. 40 before p. 29, p. 54 before 43, p. 70 before 57, p. 142 before 130); p. 6 has no answer row (open questions; say 'no fixed answer'). Head…
- Open inbox item (Workbook p. 29; section '2026-12-04 · January-plan window'): Workbook p. 58 staff about 1.3 mm between lines: too small to read for a 6-year-old (rule 5: about 5 mm). p. 29 Q5 'Make your own' is a free task (rule 3).
- Open inbox item (Handbook p. 39; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …

### Notes (`hbr-T2`, Beginner) · 🟢 green
- Handbook page titles: Notes. Workbook page titles: 1 Draw the stems / Notes
- Checked: Learn opens the room's other drill, note-values 2: fine
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 31, 32; section '2026-12-04 · January-plan window'): Workbook · Beginner questions taught on no Handbook or Level-book page (second reviewer, 4 Dec): p. 43 Q1 the repeat sign (Handbook p. 48 shows three signs); p. 33 Q2 bar 3 a dotted crotchet; the dotted minim named nowhe…
- Open inbox item (Workbook p. 32, Handbook p. 40; section '2026-12-04 · January-plan window'): Words: 'tail' (Level book, Workbook p. 32 Q4) vs 'flag' (Handbook p. 40). Pick one.

### Rests (`hbr-T2-s2`, Beginner) · 🟢 green
- Handbook page titles: Rests. Workbook page titles: Rests
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 33; section '2026-12-04 · January-plan window'): Workbook · 'Remember the story?' boxes ask about stories that are not printed anywhere in the Handbook or the Level books (p. 29 'good news... hand on her heart', p. 30 'Chef Pepe... pinch of', p. 33 'a silent what?', p.…
- Open inbox item (Workbook p. 33; section '2026-12-04 · January-plan window'): Workbook · Beginner questions taught on no Handbook or Level-book page (second reviewer, 4 Dec): p. 43 Q1 the repeat sign (Handbook p. 48 shows three signs); p. 33 Q2 bar 3 a dotted crotchet; the dotted minim named nowhe…

### Bar lines (`hbr-n-B1`, Beginner) · 🟢 green
- Handbook page titles: Bar lines. Workbook page titles: Bar lines
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 43, Handbook p. 48; section '2026-12-04 · January-plan window'): Workbook · Beginner questions taught on no Handbook or Level-book page (second reviewer, 4 Dec): p. 43 Q1 the repeat sign (Handbook p. 48 shows three signs); p. 33 Q2 bar 3 a dotted crotchet; the dotted minim named nowhe…

### Loud and soft (`hbr-E1`, Beginner) · 🟠 amber
- Handbook page titles: Loud and soft. Workbook page titles: Loud and soft
- Disagrees: Learn card e1.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Checked: Read & listen also shows the glossary, p. 141 (no clip on it): fine
- Open inbox item (Handbook p. 59; section '2026-12-04 · January-plan window'): Workbook · terms: answers give mezzo-forte 'half loud'; the Level book says 'quite loud'. Pick one (Handbook p. 59's word).

### Crescendo and accents (`hbr-n-E2`, Beginner) · 🟠 amber
- Handbook page titles: Crescendo and accents. Workbook page titles: Crescendo and accents
- Disagrees: Learn card e2.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (room name, Workbook p. 58, Handbook p. 60; section '2026-12-04 · January-plan window'): Workbook p. 58 (Crescendo and accents) asks about sfz, fp, subito p; the room's title says accents but no accent sign (>) is drawn anywhere at Beginner. Either show > on Handbook p. 60 / Workbook p. 58 or drop 'accents' …
- Open inbox item (Workbook p. 58; section '2026-12-04 · January-plan window'): Workbook p. 58 staff about 1.3 mm between lines: too small to read for a 6-year-old (rule 5: about 5 mm). p. 29 Q5 'Make your own' is a free task (rule 3).

### How to practise piano (`hbr-L2`, Prelim) · 🟠 amber
- Handbook page titles: How to practise piano / Four tools. Workbook page titles: 1 Practice log / How to practise piano
- Disagrees: Learn card l2.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (Workbook p. 132, 133; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Wrong page or speaker: p. 133 Q4 'your plan from page 130' (it is p. 132); p. 36 story question says Clara, Handbook p. 43 gives the line to the Butler; p. 65 'the big school hall' is not in Handbook p. 68; p. 86 story q…

### The staff and the keyboard (`hbr-P3`, Prelim) · 🟢 green
- Handbook page titles: The staff and the keyboard. Workbook page titles: 1 From the key to the page / The staff and the keyboard “Halt! Nobody passes Middle C.”
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 13; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …

### Reading the notes (`hbr-P4`, Prelim) · 🟢 green
- Handbook page titles: Reading the notes / Words to remember the lines and spaces. Workbook page titles: 1 Note words / Reading the notes
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 14, 15; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): **WB p. 15 Q1 'Note words' is broken**: the eight staves have squashed line spacing, clefs on top of the first notes, staves past the right margin. Redraw like p. 14.
- Open inbox item (Workbook p. 14; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): **Staves too small to read or write on** (about 1.3 to 2.5 mm between lines; rule 5 says about 5 mm): pp. 14, 20 Q1, 23 Q2, 35, 36 Q2, 44 (3/2 example squashed), 46, 49, 58, 63 Q2, 65 Q2, 83 'Draw it', 134, 135. Full-wid…

### Dotted notes (`hbr-T3`, Prelim) · 🟢 green
- Handbook page titles: Dotted notes. Workbook page titles: 1 Spot the mistake / Dotted notes
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 35; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …

### Ties (`hbr-n-T4`, Prelim) · 🟢 green
- Handbook page titles: Ties. Workbook page titles: Ties
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 36; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …
- Open inbox item (Workbook p. 36, Handbook p. 43; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Wrong page or speaker: p. 133 Q4 'your plan from page 130' (it is p. 132); p. 36 story question says Clara, Handbook p. 43 gives the line to the Butler; p. 65 'the big school hall' is not in Handbook p. 68; p. 86 story q…

### Time signatures (`hbr-T4`, Prelim) · 🟢 green
- Handbook page titles: Time signatures / Simple time: each beat divides in two. Workbook page titles: 1 Add the bar lines / Time signatures
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 44, 45; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …
- Open inbox item (Workbook p. 45; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Empty bottoms (rule 6): pp. 17, 24, 45, 52, 61, 87, 88, 116; answer pages half empty.

### Road signs (`hbr-n-B3`, Prelim) · 🟢 green
- Handbook page titles: Road signs. Workbook page titles: Road signs
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.

### Repeats (`hbr-T8`, Prelim) · 🟢 green
- Handbook page titles: Repeats. Workbook page titles: 1 Write the order / Repeats
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 52; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Empty bottoms (rule 6): pp. 17, 24, 45, 52, 61, 87, 88, 116; answer pages half empty.

### Touch: smooth, short, strong (`hbr-E2`, Prelim) · 🟠 amber
- Handbook page titles: Touch: smooth, short, strong. Workbook page titles: 1 Touch for the job / Touch: smooth, short, strong “Short and crisp, please.”
- Disagrees: Learn card e3.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (drill dynamics 10; section '2026-11-28 · From the Note Writer window (paper placement te'): dynamics level 10 ('Touch marks'): the slur example sits over four notes of the same pitch (reads as a tie or portato); give it different pitches.
- Open inbox item (Workbook p. 59; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …
- Open inbox item (Workbook p. 60; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Wrong page or speaker: p. 133 Q4 'your plan from page 130' (it is p. 132); p. 36 story question says Clara, Handbook p. 43 gives the line to the Butler; p. 65 'the big school hall' is not in Handbook p. 68; p. 86 story q…
- Open inbox item (Workbook p. 59; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Engraving: up-stems drawn on the left of the head (pp. 20, 63, 134, 135); p. 134 no final bar line; p. 22 Q2 staves of different widths, the last past the margin; p. 59 'joined' touches its box.

### Slurs and phrases (`hbr-n-E4`, Prelim) · 🟠 amber
- Handbook page titles: Slurs and phrases / Two-note slurs. Workbook page titles: Slurs and phrases
- Disagrees: Learn card e4.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (Workbook p. 61, Handbook p. 62; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Wrong page or speaker: p. 133 Q4 'your plan from page 130' (it is p. 132); p. 36 story question says Clara, Handbook p. 43 gives the line to the Butler; p. 65 'the big school hall' is not in Handbook p. 68; p. 86 story q…
- Open inbox item (Workbook p. 61; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Empty bottoms (rule 6): pp. 17, 24, 45, 52, 61, 87, 88, 116; answer pages half empty.

### Mood words (`hbr-n-E7`, Prelim) · 🟠 amber
- Handbook page titles: Mood words. Workbook page titles: Mood words
- Disagrees: Learn card e7.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Checked: Read & listen also shows the glossary, p. 141 (no clip on it): fine
- Open inbox item (Workbook p. 64; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Rule 4: p. 64 Q4 'Can someone guess...' needs a partner.

### Major scales (`hbr-S1`, Prelim) · 🟠 amber
- Handbook page titles: Major scales. Workbook page titles: Major scales
- Disagrees: Learn card s1.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)

### Minor scales (`hbr-S2`, Prelim) · 🟠 amber
- Handbook page titles: Minor scales / A minor in three forms. Workbook page titles: Minor scales
- Disagrees: Learn card s2.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (Workbook p. 74; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …

### Chords and triads (`hbr-H1`, Prelim) · 🟠 amber
- Handbook page titles: Chords and triads / All lines or all spaces. Workbook page titles: Chords and triads / R E M E M B E R T H E S TO RY ?
- Disagrees: Learn card h1.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)

### Ledger lines (`hbr-P5`, Grade 1) · 🟢 green
- Handbook page titles: Ledger lines / The four first ledger lines. Workbook page titles: 1 The four first ledger lines / Ledger lines
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 17; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Empty bottoms (rule 6): pp. 17, 24, 45, 52, 61, 87, 88, 116; answer pages half empty.

### Tones and semitones (`hbr-n-P8`, Grade 1) · 🟠 amber
- Handbook page titles: Tones and semitones. Workbook page titles: Tones and semitones
- Disagrees: drill: Learn opens tones 1 on purpose (learn-gen DRILL_OVERRIDE), the house room opens minor-scales 5: the Dollhouse could point the room at the same drill
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)

### Sharps, flats and naturals (`hbr-P6`, Grade 1) · 🟢 green
- Handbook page titles: Sharps, flats and naturals / THE RULE. Workbook page titles: 1 How long does it last? / Sharps, flats and naturals
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 20; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): **Staves too small to read or write on** (about 1.3 to 2.5 mm between lines; rule 5 says about 5 mm): pp. 14, 20 Q1, 23 Q2, 35, 36 Q2, 44 (3/2 example squashed), 46, 49, 58, 63 Q2, 65 Q2, 83 'Draw it', 134, 135. Full-wid…
- Open inbox item (Workbook p. 20; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Engraving: up-stems drawn on the left of the head (pp. 20, 63, 134, 135); p. 134 no final bar line; p. 22 Q2 staves of different widths, the last past the margin; p. 59 'joined' touches its box.

### Intervals (`hbr-P7`, Grade 1) · 🟢 green
- Handbook page titles: Intervals / Steps and skips. Workbook page titles: 1 Interval numbers / Intervals
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Handbook p. 35; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …
- Open inbox item (Workbook p. 22; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Engraving: up-stems drawn on the left of the head (pp. 20, 63, 134, 135); p. 134 no final bar line; p. 22 Q2 staves of different widths, the last past the margin; p. 59 'joined' touches its box.

### Key signatures (`hbr-S3`, Grade 1) · 🟠 amber
- Handbook page titles: Key signatures. Workbook page titles: Key signatures
- Disagrees: Learn card s3.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (Workbook p. 75; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …

### Relative minor (`hbr-n-S4`, Grade 1) · 🟠 amber
- Handbook page titles: Relative minor / Major or minor? The clue note. Workbook page titles: Relative minor
- Disagrees: Learn card s4.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (Handbook p. 80; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …

### Compound time (`hbr-T5`, Grade 1) · 🟢 green
- Handbook page titles: Compound time / Compound time signatures. Workbook page titles: 1 Add the bar lines / Compound time
- Checked: Learn opens the room's other drill, six-eight 3: fine
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (Workbook p. 47; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …

### Speed words (`hbr-E3`, Grade 1) · 🟠 amber
- Handbook page titles: Speed words. Workbook page titles: Speed words
- Disagrees: Learn card e5.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Checked: Read & listen also shows the glossary, p. 141 (no clip on it): fine
- Open inbox item (Workbook p. 62; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …

### Slowing down and speeding up (`hbr-n-E6`, Grade 1) · 🟠 amber
- Handbook page titles: Slowing down and / rit.. Workbook page titles: Slowing down and speeding up
- Disagrees: Learn card e6.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Checked: Read & listen also shows the glossary, p. 141 (no clip on it): fine
- Open inbox item (Workbook p. 63; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Engraving: up-stems drawn on the left of the head (pp. 20, 63, 134, 135); p. 134 no final bar line; p. 22 Q2 staves of different widths, the last past the margin; p. 59 'joined' touches its box.

### Four kinds of triad (`hbr-H2`, Grade 1) · 🟠 amber
- Handbook page titles: Four kinds of triad / The seven white-key triads, sorted. Workbook page titles: 1 Draw major and minor / Four kinds of triad
- Disagrees: Learn card h2.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)

### Sight-reading (`hbr-L3`, Grade 1) · 🟠 amber
- Handbook page titles: Sight-reading. Workbook page titles: 1 Scan this too / Sight-reading
- Disagrees: Learn card l3.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (Workbook p. 134, 135; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Engraving: up-stems drawn on the left of the head (pp. 20, 63, 134, 135); p. 134 no final bar line; p. 22 Q2 staves of different widths, the last past the margin; p. 59 'joined' touches its box.

### Major, minor and perfect (`hbr-P8`, Grade 2) · 🟠 amber
- Handbook page titles: Major, minor and perfect. Workbook page titles: 1 Perfect, major or minor? / Major, minor and perfect “Some intervals are simply flawless.”
- Disagrees: drill: Learn opens intervals 11 on purpose (learn-gen DRILL_OVERRIDE), the house room opens intervals 10 / intervals 9: the Dollhouse could point the room at the same drill
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- Open inbox item (Workbook p. 24; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …
- Open inbox item (Workbook p. 24; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Empty bottoms (rule 6): pp. 17, 24, 45, 52, 61, 87, 88, 116; answer pages half empty.

### Groups and beams (`hbr-T6`, Grade 2) · 🟢 green
- Handbook page titles: Groups and beams. Workbook page titles: Groups and beams
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.

### Triplets (`hbr-n-T11`, Grade 2) · 🟢 green
- Handbook page titles: Triplets. Workbook page titles: Triplets
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.
- Open inbox item (drill rhythm-2 3; section '2026-11-28 · From the Note Writer window (paper placement te'): rhythm-2 level 3 ('Triplets and duplets'): a duplet-in-6/8 question showed a triplets-in-2/4 picture.

### Upbeats (anacrusis) (`hbr-n-T10`, Grade 2) · 🟢 green
- Handbook page titles: Upbeats (anacrusis). Workbook page titles: Upbeats (anacrusis)
- Checked: Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)
- The four parts agree by script.

### Finding the key (`hbr-S4`, Grade 2) · 🟠 amber
- Handbook page titles: Finding the key. Workbook page titles: Finding the key
- Disagrees: Learn card s5.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (Workbook p. 76; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …

### The pedals (`hbr-E4`, Grade 2) · 🟠 amber
- Handbook page titles: The pedals / Changing the pedal. Workbook page titles: 1 Clean or muddy? / The pedals
- Disagrees: Learn card e8.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (Workbook p. 65, Handbook p. 68; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Wrong page or speaker: p. 133 Q4 'your plan from page 130' (it is p. 132); p. 36 story question says Clara, Handbook p. 43 gives the line to the Butler; p. 65 'the big school hall' is not in Handbook p. 68; p. 86 story q…

### Chords in a key (`hbr-H3`, Grade 2) · 🟠 amber
- Handbook page titles: Chords in a key. Workbook page titles: 1 V and vii° / Chords in a key
- Disagrees: Learn card h3.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (Workbook p. 87; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …
- Open inbox item (Workbook p. 86; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Wrong page or speaker: p. 133 Q4 'your plan from page 130' (it is p. 132); p. 36 story question says Clara, Handbook p. 43 gives the line to the Butler; p. 65 'the big school hall' is not in Handbook p. 68; p. 86 story q…
- Open inbox item (Workbook p. 87; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Empty bottoms (rule 6): pp. 17, 24, 45, 52, 61, 87, 88, 116; answer pages half empty.

### Primary chords: I, IV and V (`hbr-n-H4`, Grade 2) · 🟠 amber
- Handbook page titles: Primary chords: I, IV and V. Workbook page titles: Primary chords: I, IV and V
- Disagrees: Learn card h4.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (Handbook p. 90; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Beyond the level or taught nowhere at it: p. 74 (melodic minor, D and A harmonic, E natural at Prelim); p. 44 (3/2, 4/2, 4/8, 3/8 at Prelim); pp. 35-36 (dotted quaver as 3/4 beat, semiquaver tie); p. 59 (mezzo-staccato, …
- Open inbox item (Workbook p. 88, Handbook p. 90; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Wrong page or speaker: p. 133 Q4 'your plan from page 130' (it is p. 132); p. 36 story question says Clara, Handbook p. 43 gives the line to the Butler; p. 65 'the big school hall' is not in Handbook p. 68; p. 86 story q…
- Open inbox item (Workbook p. 88; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Empty bottoms (rule 6): pp. 17, 24, 45, 52, 61, 87, 88, 116; answer pages half empty.

### Motifs (`hbr-F1`, Grade 2) · 🟠 amber
- Handbook page titles: Motifs. Workbook page titles: Motifs
- Disagrees: Learn card f1.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)

### Phrases: question and answer (`hbr-n-F2`, Grade 2) · 🟠 amber
- Handbook page titles: Phrases: question and answer. Workbook page titles: 1 In your music / Phrases: question and answer
- Disagrees: Learn card f2.html is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; to open it on its own after her check, add its key to OPEN_CHAPTERS in learn-gen-1203.py (needs its dialogue and print PDFs)
- Open inbox item (Workbook p. 116; section '2026-12-04 evening · January bundles, Prelim / Grade 1 / Gra'): Empty bottoms (rule 6): pp. 17, 24, 45, 52, 61, 87, 88, 116; answer pages half empty.

