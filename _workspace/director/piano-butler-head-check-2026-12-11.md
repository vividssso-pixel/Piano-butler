# Queue item 7: "Piano Butler" or "The Piano Butler" on the head of the sheets (report only)

Library, nightly rooms run, 11 Dec 2026 ~21:40 Sydney. Read only: nothing was changed.
Queue (claude/next-run-2026-12-11.md, item 7): "All sheets: head reads 'Piano Butler' (not 'The Piano Butler') unless the books use 'The Piano Butler' on purpose: check the covers first and report rather than change the books."

**Method.** `pdftotext -f 1 -l 1 -layout` on page 1 of every PDF in `printables/pdf/`, `printables/pdf/sheets/` and the shelf `Claude outputs/Books - latest/*/` (no .bak files); lines containing "Butler" kept. Page titles and text of index.html, printables.html, practise.html read with grep. Measured 11 Dec 2026.

## What the files say (measured)

### Book covers: all "THE PIANO BUTLER"
| Book | Page 1 head |
|---|---|
| Handbook (whole) | THE PIANO BUTLER |
| Workbook (whole) | THE PIANO BUTLER |
| Level books, Beginner / Prelim / Grade 1 / Grade 2 (drafts) | THE PIANO BUTLER · LEVEL BOOK |
| Note Writer Books 1-10 | THE PIANO BUTLER ("Goes with the Piano Butler Workbook and the drills") |
| Music Box 1 (every song) | THE PIANO BUTLER'S MUSIC BOX 1 |
| Scales (open), Scales 1 · Major, Scales 2 · Minor | THE PIANO BUTLER · SCALES |
| Chords (held) and the draft with the opening | THE PIANO BUTLER · CHORDS |
| Practice Diary 12 weeks, mini, Year Diary | THE PIANO BUTLER (mini booklet also "THE PIANO BUTLER PRESENTS") |
| Activities and games: rhythm collection | PIANO BUTLER · DRAFT COLLECTION (the one exception, a draft) |

### Single sheets (`printables/pdf/sheets/`, 41 PDFs)
- **20 sheets carry the head "THE PIANO BUTLER"**: the four open diary sheets (one week, staff and keyboard paper, one key a day, my circle of fifths), large staff paper, grand staff paper, the scale fingering chart, Scales No. 3, the nine technical work checklists, the three diploma planners.
- **21 topic sheets (from the app's Reference; with the fingering chart they are "the 22 single sheets") carry no brand head at all**: their only mention is the foot "Free at thepianobutler.com · thepianobutler.com/printables/<page>.html".

### Games (`printables/pdf/`, 23 untracked game PDFs) and Activities
- No head; foot "© Piano Butler" (and "the Piano Butler's bow tie" as a picture name on Colour by beats).

### The site
- "Piano Butler" everywhere: page titles ("… | Piano Butler"), footers, "Piano Butler is an independent …", "Contact Piano Butler".
- © lines on sheets and the footer: "© 2026 Piano Butler" (D22).

## Reading (inference, marked as such)
"The Piano Butler" on paper is consistent and looks deliberate: every book cover from the Handbook (Oct-Nov) to Scales/Chords (Dec) uses it, and the Butler is also a character in the books and Read & listen ("the Piano Butler's bow tie", "The Piano Butler's Music Box"). "Piano Butler" without "The" is the site's and the © line's name. So the queue's condition ("unless the books use 'The Piano Butler' on purpose") appears met. The decision is hers; not measured: whether readers notice the difference.

## Question for her (via the Director), with a recommendation
**Head on sheets and books: keep "THE PIANO BUTLER" (as all books), or "PIANO BUTLER" everywhere on paper?**
- Recommendation: **keep "THE PIANO BUTLER" as the head on books and the 20 headed sheets** (one family look with the covers; changing it means rebuilding every book, including the open Scales book), and keep "Piano Butler" for the site and the © line ("© 2026 Piano Butler", D22). The 21 topic sheets and the games stay without a head.
- If she prefers "PIANO BUTLER" on paper: the 20 headed sheets are one string each in their generators (diary-line.py, make-blank*.py, diary-sheets make-sheets.py, the fingering chart source, technical checklists, planners, make-no3 PDF); the books follow at their next builds (Library; Music Box: Dollhouse).
