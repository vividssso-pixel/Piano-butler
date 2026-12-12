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

## Back cover (her 12 Dec 14:47, idea queue), 31 -> 32 pages
- `python3 make-diary-1212b.py ../book-v3/practice-diary-src-1212.html ../book-v3/practice-diary-src-1212b.html`, then r.js and booklet-1211b.py as above; `python3 patch-page-1212b.py printables/practice-diary.html` (Pages 32).
- p. 32 is a navy back cover matching the front: the double border, the front's bow tie at about half size, "thepianobutler.com", and one quiet line "Free to print · thepianobutler.com/printables". No other text.
- Checked: src-1212 first reprinted 8a69aab's PDF pixel for pixel (31/31); after, pp. 1-31 pixel-equal, same font set (all embedded). Booklet: only sheet 1's outside side changed (p. 32 left of the front cover); the other 15 sides pixel-equal.
- The mini diary's last page is not blank (week pages), so it is unchanged.

## No "Free to print" on the covers (her 12 Dec 19:33, idea queue; nightly rooms run 12 Dec 20:40)
- 12 weeks: `python3 make-diary-1212c.py ../book-v3/practice-diary-src-1212b.html ../book-v3/practice-diary-src-1212c.html`, then r.js and
  booklet-1211b.py as above. Front cover foot: "thepianobutler.com" alone (capitals by its style); back cover p. 32: bow tie and
  "thepianobutler.com" only, its foot line gone. p. 2 keeps "© 2026 Piano Butler. Free to print as many copies …".
  Checked: src-1212b first reprinted the shelf PDF and booklet pixel-equal (32/32, 16/16); after, only pp. 1 and 32 differ
  (booklet: only sheet 1's outside side); 11 fonts, all embedded.
- Mini (A5): `mini-cover-1212c.py` (how: in the script). Only p. 1 changes (its p. 32 is the certificate, no back cover); the cover alone
  reprints the live p. 1 pixel-equal before the change; A5 file p. 1 replaced; booklet and spreads: sheet 1's right half replaced.
- Page pictures: printables/img/practice-diary-cover.jpg and practice-diary-mini.jpg, only the foot line's box repainted from the new render.
- Shelf copies replaced, old ones as *.bak-1212-before-nofree.pdf. Pictures `Claude outputs/_nightly-1212l/for-her/7-13*`.
