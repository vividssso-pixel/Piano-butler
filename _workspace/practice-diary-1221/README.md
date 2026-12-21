# Practice Diary fixes (Library room window, 21 Dec 2026; her 20:56-21:04)

1. **Circle of fifths, option B** (diary p. 7 and the open sheet): the centre legend reads "Majors outside" / "minors inside"
   (two lines: one line does not fit the inner circle at the legend's 9 px), navy; the seven sharp counts navy too.
   No coral is left anywhere in the circle (0 coral pixels on the sheet at 100 dpi).
2. **p. 2**: "Written by Clara Sohyun Park" removed; "© 2026 Piano Butler. All rights reserved." stays.
3. **Cover**: the subtitle is "12 weeks".

## How
- `edit_diary.py ../book-v3/practice-diary-src-1212c.html ../book-v3/practice-diary-src-1221.html` (exact counts),
  printed with `node ../practice-diary-1211/r.js <abs html> <pdf>` (NODE_PATH = global node_modules with playwright),
  booklet with `python3 ../practice-diary-1211b/booklet-1211b.py <diary.pdf> <booklet.pdf>`; Title / Author set
  ("Practice Diary | Piano Butler", "Practice Diary, A5 booklet | Piano Butler").
  Control first: the unchanged 1212c source printed the live PDF pixel for pixel (32 / 32 pages at 60 dpi), and its booklet
  the live booklet (16 / 16). After: only pp. 1, 2, 7 differ, and booklet sides 1, 2, 7.
- `circle_sheet.py <live sheet> <diary.pdf> <out>`: the open sheet's content is the diary's p. 7 placed by sheet-frame-1215
  (form Fm4, clip = its BBox, offset = its Matrix). The script takes p. 7 alone, redacts everything outside the clip
  (no hidden words), removes the old form (Do and resource) and shows the new p. 7 with the same clip and offset; the frame,
  the patched Playfair title and the Title metadata are the live sheet's own. Control: run on the OLD diary it gives the
  live sheet (same text; at 100 dpi 1513 pixels differ by at most 19 / 255, antialiasing). After: only the legend words
  change in the text (MAJOR, MINOR -> Majors outside, minors inside).
- Pictures: practice-diary-cover-1240.jpg (p. 1, 1240 px), practice-diary-cover.jpg and practice-diary-scales.jpg (pp. 1 and 7,
  910 x 1288; the scales picture is p. 7, matched by comparison), circle-of-fifths-to-colour-page-1.jpg (909 x 1287) and .jpg (606 x 858).
- Copies: books/practice-diary.pdf (= printables copy); the shelf `Claude outputs/Books - latest/7 Practice diary/`
  practice-diary.pdf and the booklet (old ones kept as *.bak-1221-before-circle.pdf).
