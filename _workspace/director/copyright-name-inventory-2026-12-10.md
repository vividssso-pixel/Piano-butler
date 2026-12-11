# Her name on the copyright line: inventory and state (rooms run fired from the Director room, 11 Dec 2026 00:00-01:00 Sydney)

## D22 (her 11 Dec 14:44-14:45) replaces D21: read this first; the plan below is superseded where it differs
- Sheets people print and hand out (single sheets, technical checklists, planners, weekly sheet, Practice Diary and mini, blank-paper sheets, game pages) and the site footer: **"© 2026 Piano Butler" alone**. Book covers: Piano Butler. Inside a book, once: "Written by Clara Sohyun Park". Posts and the About page: byline "By Clara Sohyun Park".
- Done 11 Dec (Library, rooms run fired from the Director room): the 13 held sheet pages of f80ea51 and their three generators back to "© 2026 Piano Butler"; the two posts' and the About draft's footer © line back to "© 2026 Piano Butler" (bylines kept; generators changed); Practice Diary (a5e2e89): © line Piano Butler, cover without her name, "Written by Clara Sohyun Park" once on p. 2.
- **Cancelled:** the footer-name job (`_workspace/footer-name-1211/apply.sh` and `apply.py` now stop at their first line; never run them).
- Kept: "Written by Clara Sohyun Park" inside the Chords draft (cover line to be checked against "Book covers: Piano Butler" at the Chords swap). Sheet PDFs: no name. Scales book: only the inside line at its next change. Handbook/Workbook front matter ("© 2026 Sohyun Park"): the January plan's, left until she decides.

Decision D21 (her 10 Dec 23:57, Director's record claude/decisions-2026-12-10-evening.md): "© 2026 Clara Sohyun Park · Piano Butler" on books, sheets and the site footer, use terms and the not-affiliated line kept; books and sheets also "Written by Clara Sohyun Park" once inside; covers keep Piano Butler as the sign; never her email; no Clara Music. D21 says: applied going forward, not in one sweep (what is being rebuilt now first; the rest at each item's next build).

The exact new line for the site pages: `© 2026 Clara Sohyun Park · Piano Butler. Made for everyone learning the piano, by a practising piano teacher. Free for personal practice and teaching; please share a link to the page rather than the files. Piano Butler is independent and is not affiliated with AMEB, ABRSM or Trinity College London.`
The exact new line for PDFs (sheets, books): `© 2026 Clara Sohyun Park · Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file.` (+ the not-affiliated line where the item has one), and once inside: `Written by Clara Sohyun Park`.

## Done tonight (committed, all held, nothing public changed)
| Item | Commit |
|---|---|
| Scales No. 3 post and "the whole path": byline "By Clara Sohyun Park", © line, `author` in ld+json (generators `_workspace/scales-pieces/`) | f209ee5 |
| 13 held sheet pages: nine technical work checklists, three diploma planners, weekly practice sheet: © line only, via their generators | f80ea51 |
| Chords book draft (43 pp.): "Written by Clara Sohyun Park" and the © line under the cover's reading notes | draft PDF only (gitignored): `Claude outputs/Books - latest/Whole books (later)/chords-with-opening-draft-1211.pdf`; source `_workspace/scale-chord-src-2026-12-11b.tgz` |
| About page draft `about.html` (noindex, linked from nowhere, blanks for her facts) | this commit |

## Next build (not touched tonight), with the owner
| Where | What it says now | Why not tonight | Owner, when |
|---|---|---|---|
| Site footer template `_workspace/printables-doors/make-pages.py` and the 28 pages it changed in 567cd54 (22 single sheet pages, chords.html, scales.html, printables.html, practise.html, …) | "© 2026 Piano Butler. Made for everyone …" | window commit 567cd54 (10 Dec 17:10 Sydney) within 24 h | Library, after 11 Dec 17:10 Sydney: change the template's note line, regenerate, check one line per page |
| printables/scales.html (public) and printables/practise.html, printables.html (public) | same | same (567cd54); public pages change only this line | Library, same build |
| printables/practice-diary.html; `_workspace/book-v3/diary.py`, `diary-line.py`, `practice-diary-src-1201.html`; PDFs practice-diary, mini, weekly-practice (foot line) | "© 2026 Piano Butler. Free to print …" | the Diary is held for her check; diary PDFs need a rebuild | Library, at the Diary's next build (D21: diaries at their next build) |
| `_workspace/scale-fingering-chart-src-1210.html` -> printables/pdf/sheets/scale-fingering-chart.pdf | "© 2026 Piano Butler …" | opens as item 4; her R · L · Both circles change is due anyway | Library, with that change |
| Game PDFs (rhythm-*, key-riddles, …, 22 files): `_workspace/book-v3/bank.py`, `fun.py`, `pgames.py`, `gen.py`, `printables-gen.py` | "© Piano Butler" | not being rebuilt | Library, at their next build |
| Handbook and Workbook front matter `_workspace/book-v3/frontmatter.py`, `wbfront.py` | "© 2026 Sohyun Park. All rights reserved." | January plan task's books | January plan task, next Handbook/Workbook build: `© 2026 Clara Sohyun Park · Piano Butler. All rights reserved.` + "Written by Clara Sohyun Park" |
| Level books, January bundles, Note Writer, Rhythm Writer | (check at build) | January plan task | D21: the January print set does not need it |
| Scales book PDFs (public) | no © line in the PDF (0 found) | public; D21: at its next change | Library, next Scales change: add "Written by …" and the © line on the cover page as in Chords |
| The 22 single sheet PDFs | no © line (head "Free printable · thepianobutler.com") | D21: as each opens | Library, as each opens |
| drills.src.html (app, printed books, Reference sheets) | no © found | — | nothing to change today |
| index.html, home-preview.html, the 35 list pages | no © line | D21 says add nothing where no © line exists | — |
| Music Box | (check at build) | Dollhouse's | Dollhouse, next build |
