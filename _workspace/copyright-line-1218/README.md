# One copyright line everywhere (18 Dec 2026)

Her words: 18 Dec 22:08, 22:52 ("그냥 피아노 버틀러로 해줘"; "오키" to dropping the sign-up line). claude/director-queue-2026-12-18.md.
The line: **© 2026 Piano Butler. All rights reserved.** On sheets, "Free to print again: <link>" stays above it. The "not affiliated" sentences stay where they were.

| Where | Files | How |
|---|---|---|
| Open pages | 41 | `apply.sh`, NOT applied by the run (live) |
| Held pages | 41 | `patch_html.py`, committed |
| Open and held sheets' PDFs and pictures | 22 sheets (10 carried the old line) | `../sheet-frame-1215/apply.sh` (called by ours). It also puts the 22 sheets on the shared template |
| Activity books the app links | 2 | `../copyright-books-1216b/apply.sh` (called by ours) |
| Shelf PDFs (gitignored, "Books - latest") | 36 | `patch_pdfs.py` (34) and the 1216b books (2); old files kept as `*.bak-1218-copyright.pdf` |
| Read & listen's picture of Handbook p. 4 | 1 | books/read/pages/p004.webp |
| Generators | 24 | `patch_generators.py`, so a rebuild keeps the line |

"Free. No sign-up." went from 45 pages. Its second half, "Print it at home or in the studio.", went too: it told the reader nothing new under a Download button. "A4 PDF." stays on the Scales No. 3 post.
Already right before: the practice diaries in printables/ and books/ (be0c163). No notice at all, so nothing to change: the Scales and Chords books, Note Writer, Music Box, Level books, the January bundles, Learn, drills.

Checks: `check_pdfs.py` (words and pixels the same outside the notice, fonts embedded, 34 files); `t-pages.js` (82 pages at 390 and 1280: text the same apart from these lines, no new sideways scroll or errors).

Left on purpose: `Claude outputs/Sale files/` (25 Nov, to be rebuilt from the books before any sale; 18 PDFs and the zips say Clara Music Pty Ltd, and so does listings.md); seven old draft PDFs directly in `Claude outputs/` (rhythm-collection, rhythm-games, free-printables-rhythm and their twins); the untracked game pages in printables/; analysis/ (another run's).

Fresh review (18 Dec, a separate agent with its own commands): no other page text, link, robots line or script changed; no content word lost. Found and fixed: practise.html's "Free, with nothing to sign up for."; the licence sentence ("please don't sell or re-upload it ...") on the two held diary pages and printables-games.html; the old notice in book-v3/frontmatter.py and wbfront.py.
Also left, reported: gitignored draft books (books/handbook-draft*.pdf, workbook-draft*.pdf); the footers of tools/lessons/src/*.html (lesson pages not on the site today); "No login" on sight-reading.html and in the repertoire pages' descriptions (search wording, not a sign-up line: her call).
