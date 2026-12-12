# Practice Diary (12 weeks), her 12 Dec 13:53-13:55 (idea queue), held

- `python3 make-diary-1212.py ../book-v3/practice-diary-src-1211b.html ../book-v3/practice-diary-src-1212.html`
- `node ../practice-diary-1211/r.js $PWD/../book-v3/practice-diary-src-1212.html practice-diary.pdf` (Chromium page.pdf, A4)
- `python3 ../practice-diary-1211b/booklet-1211b.py practice-diary.pdf practice-diary-booklet.pdf` (A4 landscape, two A5 pages a side, saddle order)
- `python3 patch-page-1212.py printables/practice-diary.html` (already applied; asserts each change once)

What changed (32 -> 31 pages; every "This week" still on an even page with its "Draw it" facing):
- p. 6 My pieces on ONE page: Piece · Composer · Started · Keep going ○ · Done ○ · Memorised ○; 26 rows at the old row height (table ends 54 px above the page number). "Learned", "Played for someone" and "My pieces · continued" gone. New lead: "Write the day you start each piece, then colour its circles as it grows."
- p. 7 My circle of fifths, back at the front (was p. 32); only its page number differs.
- Every other page pixel-equal to d165874's PDF (100 dpi); same fonts, all embedded.
- New: the 12-week diary as an A5 booklet (8 A4 sheets; the 32nd side, the outside back cover, is blank), offered on the page as "A5 booklet" beside the A4 download.
