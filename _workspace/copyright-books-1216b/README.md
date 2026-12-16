# The copyright line in the two activity books, plain zero (nightly run, 16 Dec 2026, 14:00 Sydney)

**Use this kit, not `_workspace/copyright-books-1216` (16003f6).** Two nightly runs fired at the
same time did this job; the other committed first (16003f6, 02:58 UTC). Its PDFs print the year
as "2Ø26": Atkinson Hyperlegible's zero is slashed, the "overlap" she saw on the weekly sheet and
that 88fec4c fixed by taking the zero from Figtree. This kit takes the zero from that same file.
Its apply.sh works from the old books or from the books after 16003f6's apply.sh.

Her call of 16 Dec 00:10 (claude/decision-copyright-line-2026-12-16.md): the old
"Free for personal and classroom use. Share the link, not the file. © Piano Butler"
becomes "© 2026 Piano Butler. All rights reserved."

Files: `books/pitch-games.pdf` (6 pages, the line on all 6) and
`books/rhythm-activities-games.pdf` (26 pages, the line on pp. 10-26). Both are linked
from the live app (drills.src.html `PB_BOOKS` rg / pg), so this is a kit: she applies it.

## Her step
    bash _workspace/copyright-books-1216b/apply.sh
    git push
apply.sh stops unless both books are the old files (md5-before.txt) or 16003f6's
(013e7cad..., 242e9af0...) and clean in git; copies `out/`, checks md5-after.txt, commits the two PDFs alone, and says
"Already applied." on a second run. The local shelf copy of the rhythm book
(`Claude outputs/Books - latest/3 Activities and games/`), the same old file, is replaced
too, the old one kept as `*.bak-1216-before-copyright.pdf`. The shelf's pitch-games.pdf is a
different, older file (839ffd91...): not touched.

## How
`patch_copyright.py` (PyMuPDF 1.26) edits the existing PDFs; nothing is re-printed:
- the old words are removed by redaction (text only; no picture or line touched);
- the new line is written in the same font (Atkinson Hyperlegible Regular, from
  @fontsource), 7.875 pt, the same colour #6d6f9c, right-aligned on the old block's right
  edge, on the baseline of its last line;
- the zero of 2026 comes from Figtree (`fonts/zero-r.ttf` = `_workspace/book-v3/fonts-zero/zero-r.woff2`),
  because Atkinson's zero is slashed ("2Ø26"), as on the diaries and the weekly sheet (88fec4c);
- fonts subset; every font embedded.
Atkinson's width for the old line, measured: 273.75 pt against 273.0 on the page (same font).

## Checked
`check.py <old dir> out`: page count and size the same; no "Share the link", "not the file" or
"Free for personal" left; the new line 6 / 17 times; every page's other text word for word the
same; rendered at 200 dpi, every changed pixel lies in the foot band (y > 780 pt), on the
23 changed pages only: problems 0. qpdf --check and pdftoppm: no errors. Looked at as
pictures: `Claude outputs/_nightly-1216e/for-her/` (01 the feet before / after; 02-04 whole
pages; 05 the year in 16003f6's PDF beside this one). apply.sh tried on a scratch git copy: commits once, a second run "Already applied.",
a changed book stops it.

## Director call
No "Free to print again: thepianobutler.com/printables/<page>.html" line: these two books
have no printables page (they are opened from the app). The foot's left half already says
"More at thepianobutler.com" (rhythm pp. 10-13: "More activities, the Handbook and the
online rooms at thepianobutler.com"). Rec. keep as built, as on the 12-week diary's p. 2.

## Left
The generators still print the old words (`_workspace/book-v3/pgames.py` l. 8, `fun.py` l. 25,
`bank.py` l. 109; about 20 more under _workspace): change each at its next build, with the
Figtree zero (fonts-zero/), or a rebuild brings the old line back.
