# The ONE kit that opens the whole reference shelf

Her 19 Dec 17:38 ("그냥 지금은 다 올리고"), after the Director's check (note of 20 Dec 20:03). PREPARED, NOT applied. Her step:
`cd ~/Desktop/Piano\ Butler && bash _workspace/open-shelf-1220/apply.sh && git push`

- It does what `ref-shelf-1219/apply.sh` does (REFERENCE 01 to 03 on the three open sheets, the six groups on Books & Sheets) and opens the other 21 sheets with `open-sheets-1219/open.py`: noindex out, sitemap lines, cards shown, "More single pages" only between open pages. Do not run those two kits first.
- It looks at 127 files (md5-before.txt) and stops, changing nothing, if one differs. All is made in a temporary folder and compared with the tested result (md5-after.txt; only the day in the new sitemap lines is free) before 35 files are copied back. One commit. A second run says "Already applied."
- If a file of the shelf is changed on purpose before she runs it: `python3 kit.py lists <root> <empty folder>` writes both lists again; then test again.
- Tried on a scratch git copy: a changed page, a changed sitemap and something staged each stop it; then one commit of 35 files; second run "Already applied.".
- On that copy: the 24 pages and Books & Sheets at 320 / 390 / 1280: no noindex, no sideways scroll, no page errors, 170 addresses alive, no visible link to a held page; t-pages.js (ALL_OPEN=1) with the viewer at 390 / 1280; 24 PDFs, one A4 page each, REFERENCE 01 to 24 in order; sitemap 105 addresses, none twice.
- 21 Dec: lists written again after Reference 09 Keys changed (keys.pdf and its two pictures; the Director's note of 21 Dec 00:26), and everything above tested again with the same result.
- Not checked: Safari, a real phone, a real print. The free-sheet bands on the repertoire lists stay a step of their own (`list-bands-1210/make-bands.py . --write`).
- To take it back after a push: `git revert <the commit>`; pages already found by search engines and PDFs already downloaded cannot be taken back.
