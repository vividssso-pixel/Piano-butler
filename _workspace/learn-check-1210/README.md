# Learn Part IV, chapters E1-E8: prepared for her check (Library, nightly rooms run, 10 Dec 2026)

Board request: "Prepare locked Learn chapters for her check (7 Dec). E1-E8 have dialogues ready; recommendation: E1-E8 first."
Nothing is public: learn/index.html and learn/e1-e8.html are unchanged (still locked cards); the new print PDFs are linked from nowhere.

- `review-e1-e8.html`: her review page (headline, key dialogue, level, Handbook/Workbook pages, drill, notes, the print pages as pictures; Good / Change and "Copy my notes"). Also published as a private claude.ai artifact.
- `make-review.py`: builds it (python3 make-review.py <folder holding learn-check-1210/png>; reads learn-dialog-part4-1204.py and learn-review-tpl-1204.html from the current folder).
- `cut-print-e1-e8.py`: cut `learn/print/hb-e1..e8.pdf` and `wb-e1..e8.pdf` from the whole Handbook (7 Dec) and Workbook (10 Dec 04:53 UTC). Page ranges from the match table. Later book changes: `learn-print-recut-1209.py` keeps them in step.
- `rl-e1-e8.txt`: the Read & listen script of E1-E8 (from books/read/index-preview.html), the source the reviewer used.

Checks
- Fresh reviewer, every headline and dialogue line against rl-e1-e8.txt and Handbook pp. 59-69: 49 statements, 0 wrong. Fixed in `_workspace/learn-dialog-part4-1204.py`: E3 (Butler turn of 3 sentences; Clara's doorbell joke given back to her), E5 (Clara's "walk to it" joke given back; "Six of the nine"; Andante is not slow), E8 (headline "two main pedals", not three; Butler turn of 3 sentences). Not changed (optional): E6 Clara's first line could start "It sounded like...".
- Print PDFs: 16 files, A4, fonts embedded, printed page numbers asserted, every page looked at.
- Drills (Read & listen nx.dr): dynamics 1/3/4/5, terms 1/3/6, hb-pedals 0; each opens at Question 1/10 at 390 and 1280 px, 0 errors, no sideways scroll (drills.html of 10 Dec 05:09 UTC, run locally). Found: terms 3 also asks riten., not taught in E6 (board, Dollhouse).

After her Good on a chapter: merge HEAD_LINES_4 / DIALOG_4 into the generator's inputs, add the key to OPEN_CHAPTERS in learn-gen-1203.py, build (held), check, open on her yes; add learn/<k>.html to learn-sitemap-block-1204.xml.
