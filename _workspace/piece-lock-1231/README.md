# Paid by default: the lock on a piece page (Director room, 31 Dec 2026)
Her words, 31 Dec: 20:53 "링크만 보낼 수있는데 다른사람한테는 유료로 보이게"; 20:54 a gift of value for a student whose mother gives her so much; 20:55 "다 유료 기본으로 하는게 나을 것 같아. 로그인 기능생기면서".
- `lib/pb-lock.js`, one line at the end of the page's <head>: `<script src="/lib/pb-lock.js?v=1231" data-id="piece/mozart-k485" data-price="A$15"></script>`. On both K. 485 pages. **A rebuild of the pages (`page.py`) loses the line: put it back** (after `</style>`, before `</head>`).
- Visitor: the story and piece 1, then the price ("not on sale yet"). A student's link (`page.html#k=<token>`): everything, and "Hi <name>!" with one line from the teacher (her 2 Jan 2027 20:38; no price there, her 14:16). She, signed in to the dashboard in the same browser: everything, and a box to copy a student's link.
- The database answers (`pb_can_open`); needs migration P. A link switched off in the dashboard closes the page at the next visit online; without internet it stays open 30 days.
- No struck-out price: it has never been sold at A$15.
- Honest limit: the files are public (site and repository). It keeps out a visitor, not somebody who reads the code.
- Tests: `python3 _workspace/piece-lock-1231/t-lock.py .` (46), `node _workspace/sql-tests/phaseP-sqltest.mjs` (7). Not tested: Safari, a real phone, the real database.
- 31 Dec 21:19, her "응 그렇게 하자": on all eight pieces of this frame (`pages.py <site root>` puts the line in; run it again after a rebuild). `t-all.py`: every piece, visitor and student.
- NOT locked: the older frame (Rondo K. 545 third movement, Clair de lune, Bach BWV 906, Chopin étude), the beginner songs, previews and the Villa-Lobos guide. They are held and unlinked.
- Next: buying (a product row + `pb_opens`).
- **2 Jan 2027, her 20:50 "응": a bigger taste.** A visitor can hear the whole piece with its score in the small window, and gets the first pieces whole: 1 (up to 8 small pieces), 2 (9 to 18) or 3 (19 or more), in Analysis and Practice. The number is `data-free` on the lock tag (written by onepage/lib.py; `pages.py` does not write it). In a sealed shell an analysis page therefore keeps every note and the engraved score; the words, the check questions and the other pieces' practice stay out. Nothing was opened: still noindex and unlinked.
