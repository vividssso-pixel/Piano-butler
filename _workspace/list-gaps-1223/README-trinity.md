# Trinity lists, and wrong keys on the diploma pages (23 Dec 2026, her 18:38 "계속 디깅해서 잔처리해줘 나한테 묻지말고")

## Trinity Initial-Grade 8: all 516 rows replaced
The rows of 13 May 2026 (64dede1) were not Trinity's list: invented titles ("from Recital Collection for Piano, Grade 3"), invented initials, pieces of the wrong level. Only the number of entries per grade and most surnames were right.
Now every row is from Trinity's own list, trinitycollege.com/resource?id=10125 (August 2026 update), read twice separately; number, composer and title agree in both readings.
- Change `trinity_grades.txt`, then `trinity_grades.py <repo> --write` (data file, noscript list, About paragraph, links).
- Printed slips put right: Stroller = Stoller, Janácěk = Janáček, Prokofieff / Gedike / Kawanagh in the site's usual spelling (Prokofiev, Goedicke, Cervantes).
- Nationality is empty where not known (Chris Caine, Sam Cleaver, Mark Choi, Zhenyan Li, Alexandra Skevington, Charles Tebbs ...). Focus words are empty: the old ones belonged to the invented pieces.
- `_drafts/compare/*` and `_drafts/composers/*` still hold the old titles: rebuild them from the data before anyone uses them.

## Trinity diplomas: May 2026 PDF, compared by column (`diploma_fix.py`)
Two entries had been swallowed: LTCL The Flight of the Bumblebee (306 -> 307), FTCL West Side Story and the Midsummer Night's Dream Scherzo (155 -> 157). Publisher names out of about 60 titles; the arranger or transcriber named where Trinity names one; first names that were guesses corrected or left out.

## ABRSM LRSM / FRSM
Every row matches the 2023 lists. Rows that only said "selected" now say which pieces are allowed (Well-Tempered Clavier numbers, Debussy Préludes, Scarlatti pairs, Ligeti Études ...).

## AMEB: `ameb_strict.py` (keys and numbers entry by entry), `ameb_fix.py`, `title_sync.py`
- LMusA: the page's own rows had lost every flat and sharp (Ballade No. 3 "in A major", Barcarolle "in F major"): 77 titles, about 40 wrong keys, now as the data file.
- 17 wrong keys or numbers in AMusA, LMusA, CertP, G7 and G8. Benda (G7) is No 7 in B flat (PDF p. 71): the note in CLAUDE.md, Phase 1 audit item 5 ("No 7 -> No 13"), is wrong.
- Prelim-G6 and Leisure: nothing wrong but the numbers the syllabus does not print.
