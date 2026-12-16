# The copyright line in the two activity books (nightly run, 16 Dec 2026)

**SUPERSEDED by `_workspace/copyright-books-1216b` (177b3f8)**: a second run fired at the same time did the same job with a plain zero in "2026" (Atkinson Hyperlegible draws a slashed zero; the plain zero is her earlier call, 88fec4c). This kit's apply.sh now stops at once. Use 1216b.

Her call of 16 Dec 00:10 (claude/decision-copyright-line-2026-12-16.md): the old line
"… Share the link, not the file. © Piano Butler" goes. This kit does the last two PDFs the
board listed under "The copyright line, the rest", both linked from the live app
(drills.src.html `PB_BOOKS`: `rg`, `pg`), so it is PREPARED, NOT applied.

| File | Pages | Pages with the old line | Changed |
|---|---|---|---|
| books/pitch-games.pdf | 6 | 1-6 (one line, right) | 1-6 |
| books/rhythm-activities-games.pdf | 26 | 10-13 (activity bank, two lines), 14-26 (one line, right) | 10-26 |

Pages 1-9 of the rhythm book (cover, contents, free rhythm sheets) never had the line and are
byte-for-byte untouched in their drawing.

Old: `Free for personal and classroom use. Share the link, not the file. © Piano Butler`
New: `© 2026 Piano Butler. All rights reserved.`

## Her step

    bash _workspace/copyright-books-1216/apply.sh

then push. It stops unless both books are still the files the kit was made from
(md5-before.txt) and clean in git; it copies out/ in, commits the two PDFs alone, and says
"Already applied" on a second run (tried on a scratch git copy: one commit, second run
"Already applied", a changed file stops it).

## Method

The generators (`_workspace/book-v3/pgames.py`, `fun.py`, `bank.py`) need the November cloud
pipeline (`rebuild.sh`, `/tmp/claude-0/...`), which no longer exists, so the PDFs were edited in
place by `copyright-books-1216.py`: the old line's text is redacted (text only, no fill; no
picture, rule or bow tie touched) and the new line written in the same font (Atkinson
Hyperlegible Regular from @fontsource/atkinson-hyperlegible 5.3.1, OFL; widths match the
embedded subset to 0.1 pt), size 7.875 pt, colour #6d6f9c, on the old baseline: right-aligned
to the old right edge on one-line feet, at the old left edge on the activity bank's two-line feet.
The generators still carry the old words (`git grep -i 'share the link, not the file'`);
change them at their next build.

## Checks (cloud, 16 Dec)

- No "not the file", "Share the link" or "personal and classroom" left (pdftotext and PyMuPDF,
  every page); the new line 6 / 17 times, once per changed page.
- Every other line of text on every page identical before / after; page count, A4 size and the
  rhythm book's 5 outline entries the same; pdfinfo / pdftoppm without warnings; fonts embedded.
- Pixels at 100 dpi: pages 1-9 of the rhythm book identical; on the changed pages every
  differing pixel lies in the foot (below y = 785 pt).
- Looked at: pictures in `Claude outputs/_nightly-1216d/for-her/` (01-03 whole pages,
  04-06 the feet, before above / after below).

## Not done / for the Director

- No "Free to print again: thepianobutler.com/printables/<page>.html" line: neither book has a
  printables page (they open from the app's Books shelf). Rec. the © line alone, as the 12-week
  diary; add a "Free to print again" line only when a page for them exists.
- The shelf copy `Claude outputs/Books - latest/3 Activities and games/pitch-games.pdf` is a
  different file from books/pitch-games.pdf (md5 839ffd91… vs 8dd578bd…); the rhythm book's
  shelf copy equals books/. The shelf copies were not changed.
