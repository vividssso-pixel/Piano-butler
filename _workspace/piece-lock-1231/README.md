# Paid by default: the lock on a piece page (Director room, 31 Dec 2026)
Her words, 31 Dec: 20:53 "링크만 보낼 수있는데 다른사람한테는 유료로 보이게"; 20:54 a gift of value for a student whose mother gives her so much; 20:55 "다 유료 기본으로 하는게 나을 것 같아. 로그인 기능생기면서".
- `lib/pb-lock.js`, one line at the end of the page's <head>: `<script src="/lib/pb-lock.js?v=1231" data-id="piece/mozart-k485" data-price="A$15"></script>`. On both K. 485 pages. **A rebuild of the pages (`page.py`) loses the line: put it back** (after `</style>`, before `</head>`).
- Visitor: the story and piece 1, then the price ("not on sale yet"). A student's link (`page.html#k=<token>`): everything, and "A gift for <name>, from your teacher". She, signed in to the dashboard in the same browser: everything, and a box to copy a student's link.
- The database answers (`pb_can_open`); needs migration P. A link switched off in the dashboard closes the page at the next visit online; without internet it stays open 30 days.
- No struck-out price: it has never been sold at A$15.
- Honest limit: the files are public (site and repository). It keeps out a visitor, not somebody who reads the code.
- Tests: `python3 _workspace/piece-lock-1231/t-lock.py .` (46), `node _workspace/sql-tests/phaseP-sqltest.mjs` (7). Not tested: Safari, a real phone, the real database.
- Next: the same line on the other piece pages (their markup differs: test each); buying (a product row + `pb_opens`).
