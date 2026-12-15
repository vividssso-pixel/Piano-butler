# Practice diaries: the new copyright line (nightly run, 16 Dec 2026 04:50 Sydney)

Her call 16 Dec 00:10 (claude/decision-copyright-line-2026-12-16.md); board, Library: "The copyright line, the rest", diary part.
The diaries are held (printables/practice-diary.html and printables/pocket-practice-diary.html are noindex, nofollow; no open page links their PDFs).

Old (p. 2 of both diaries): "© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file."

- **12 weeks (A4) p. 2:** "© 2026 Piano Butler. All rights reserved." The page already says "How to use it, step by step, and a new copy: thepianobutler.com/printables/practice-diary.html" beside its QR, so no second line was added.
- **Mini (A5) p. 2:** two lines, as the decision gives them: "Free to print again: thepianobutler.com/printables/pocket-practice-diary.html" / "© 2026 Piano Butler. All rights reserved." (the mini's p. 2 has no QR or address).

Files: printables/pdf/practice-diary.pdf (= books/practice-diary.pdf), practice-diary-booklet.pdf, my-practice-diary-mini.pdf, my-practice-diary-mini-booklet.pdf.

How (copyright-1216.py, its head says each step):
- 12 weeks: `_workspace/book-v3/practice-diary-src-1212c.html` with the one line replaced, printed by `../practice-diary-1211/r.js`, booklet by `../practice-diary-1211b/booklet-1211b.py`. The unchanged source first reprinted the live PDF pixel for pixel (32/32) and its booklet (16/16).
- Mini: the html source does not reprint the whole live mini (README-mini.md), so only p. 2 (from mini-1211.py's p. 2 alone) and booklet side 2 (p. 2 + p. 31, from mini-1211.py's booklet.html) are new; every other page is the live file's. Before the change both reprinted the live page / side pixel for pixel.

Checked: pages differing from the live PDFs at 100 dpi = only p. 2 (A4, A5) and booklet side 2 (both booklets); page counts 32 / 16 / 32 / 16 and page sizes unchanged; pdftotext: no "share the link", "as many copies" or "not the file" anywhere (no hidden text: the booklet side is a whole new page, not a clipped copy); every font embedded; pages looked at as pictures (`Claude outputs/_nightly-1216n/for-her/`).
Not changed: the diary pages (HTML), their pictures (Inside the diary shows pp. 1, 8, 9, 32), the cover lines.
Left on the board: books/pitch-games.pdf, books/rhythm-activities-games.pdf ("Free for personal and classroom use. Share the link, not the file. © Piano Butler" on every page), and the generators under _workspace.
