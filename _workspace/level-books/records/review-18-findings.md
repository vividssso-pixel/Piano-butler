# Secret word: review of new18/wb.pdf (built 25 Dec, 20:03:31)

All 57 blocks solved from the page. Every answer key is right, every word matches the answers row, and every word has as many letters as boxes.

## BLOCKER

**B1. Answers pages: 114 stray coral discs.** Old discs without a number were left behind when the rows were set again. Many cover answers.
- Count by page: p. 27: 10 · p. 28: 20 · p. 42: 2 · p. 56: 2 · p. 72: 3 · p. 81: 7 · p. 113: 36 · p. 129: 30 · p. 144: 4. Only p. 112 is clean.
- They sit on words such as KEYS (p. 8 row), BEAT, DOTS, BEAM, BACK, JOIN, LAST, GEM, ONE, LOG and EAR. They cover the "St" of "Story" (p. 28 row p. 16; p. 113 row p. 97) and run over the closing note on p. 113.
- Fix: in `X.answers` (kit/fix_1225x.py, line 147 onwards), remove every old disc before drawing the new ones, or set these pages from the copy that has no discs yet. Then check that each page has as many discs as white numbers.

**B2. Workbook p. 4 does not explain the game.** There is no "Secret word" line on the page. Nothing anywhere says what the boxes are for.
- The PDF is older than the script: `secret_1225.py` was changed at 20:04:19 to add the line. That script now stops with an error, because the line ends at x = 578.9 and the limit is 553. No PDF is written.
- Fix: **"Secret word.** Circle the letter under TRUE or FALSE, read down, and write the word in the boxes." It ends at x = 518.7 and fits on one line at y = 330. Rebuild.

## SHOULD FIX

**S1. The instruction on all 57 blocks never says to write the word.** "Circle the letter. Read down." leaves the empty boxes unexplained for someone who skipped p. 4.
- Fix: "True or false? Circle the letter. Read down. Write the word."
- Where a page reference follows, replace "Not sure? Read Handbook p. X." with "Handbook p. X." The longest line (p. 100) then ends at x = 473.9, clear of TRUE at 497.

**S2. Statements with two defensible answers.** Each fix keeps the same key and letter.

| Page | Statement | Why it is doubtful | Fix |
|---|---|---|---|
| 105, ex. 2, line 4 | C and G live in two of the three chords. | Together, C and G are only in chord I, so FALSE is fair. | C and G each live in two of the three chords. |
| 109, ex. 2, line 4 | The blues is eight bars long. | Eight-bar blues exist. | The basic blues pattern is eight bars long. |
| 76, ex. 2, line 3 | One flat on its own is F major. | It can be D minor. The block sends the child to Handbook p. 80, which says every key signature belongs to two keys. | The major key with one flat is F major. |
| 76, ex. 2, line 1 | With sharps, the key is one key above the last sharp. | Same reason: true only of the major key. | With sharps, the major key is one key above the last sharp. |
| 68, ex. 3, line 3 | The main note still lands on time. | Line 1 says a turn starts on the beat, and a turn starts on the note above (Handbook p. 72), so its main note comes after the beat. The Handbook p. 70 REMEMBER line has the same clash. | An ornament uses next-door notes. |
| 124, ex. 2, line 3 | Ternary has only two sections. | A B A has two different sections, A and B. | Ternary form is A B. |

## SMALL

- **p. 51, ex. 3, line 2**, "After a D.C., you play the repeats again.": Handbook p. 57 adds "unless the music says otherwise". Fix: "After a D.C., you always play the repeats again." (still FALSE).
- **p. 134, ex. 3, line 1**, "Stop and fix every wrong note.": false only when sight-reading. Fix: "When sight-reading, stop and fix every wrong note."
- **p. 63 RIT, p. 66 PED, p. 124 ABA** are not words, so a child who is right may think they are wrong. Fix: in the answers rows write "RIT (rit.)", "PED (Ped.)" and "ABA (the form A B A)".

## Checked, no fault found

- **Letters:** I listed every mix of letters in all 57 blocks. None is unsuitable for children. One wrong mix is a dictionary word: CLEW on p. 11, if only the last line is wrong. It is rare enough to leave.
- **Words:** apart from the three above, each word suits its page.
- **Layout of the 57 blocks:** boxes, stars, TRUE/FALSE heads and letters are aligned; nothing is clipped or touching.
- **Reviews (pp. 25, 40, 54, 70, 79, 110, 127, 142):** they render the same as in new17 and still use T and F. Their answers rows have the right keys, but stray discs touch the rows for pp. 79, 110 and 127 (B1).
