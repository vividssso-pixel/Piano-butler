# Mini Practice Diary (A5), 11 Dec 2026, held

Board: Practice Diary line, item (a) (her 11 Dec 00:31 changes; D22).

- p. 2 "How it works": "Written by Clara Sohyun Park" once, above the copyright line ("© 2026 Piano Butler. Free to print …", as the live PDF already read).
- p. 3 "About me": the 12-week diary's new About me (no "My teacher", no "Lesson day and time"; "Pieces I would love to play one day" 4 -> 7 lines).
- Every other page byte for byte the old PDF. The html source (`practice-diary-mini-src-1201.tgz`) does not rebuild the live PDF exactly
  (p. 2 had the 4 Dec © fix applied to the PDF only; p. 7's house keys follow Read & listen, which has changed since), so the rebuilt pages 2-3
  are spliced in: mini PDF pp. 2-3, booklet sheets 2-3, spreads view page 2.

Build (cloud workspace, paths as mini.py expects): unpack the tgz into /tmp/claude-0/fun, cof.py into /tmp/claude-0/cof,
`_workspace/book-v3/level/cameo.svg` to /tmp/claude-0/eviz/, `practice-diary-src-1201.html` to /tmp/claude-0/diary/new.html,
`practice-diary-src-1211.html` to /tmp/claude-0/diary/new-1211.html, books/read/index.html at /mnt/user-data/uploads/Piano Butler/books/read/;
`python3 mini-1211.py`, `node mpdf.js`, `node bpdf.js` (and the same for spreads.html), then
`python3 splice-mini-1211.py <live mini> mini.pdf out.pdf 2,3`, `… <live booklet> booklet.pdf out.pdf 2,3`, `… <live spreads> spreads.pdf out.pdf 2`.

Checked: pixel diff against the old PDFs = only those pages (booklet sheet 3 also carries p. 30, whose hairlines differ by 1 px); 32 / 16 / 17 pages; fonts embedded.
