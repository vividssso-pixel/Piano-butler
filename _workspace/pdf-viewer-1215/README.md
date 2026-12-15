# Look inside, then download (15 Dec 2026)

Her words 15 Dec: 13:25 "미니버젼은 맨 아래에"; 13:26 "이건 꼭 칠드런이 아니어도 되는데 혹시 이거 다른 페이지에 따로 넣어줄 수 있나? 그리고 다운로드 누르면 웹 창에서 보여주고 다운받는 두 단계로 하면 좋을 것 같아"; 13:27 "다른 다운로드들도 마찬가지로 웹에서 먼저 띄워주고", "나도 내용을 보고 받는 게 좋아서". Director's note 13:58.

## What changed
1. **Pocket practice diary** gets its own page, `printables/pocket-practice-diary.html` (HELD: noindex, nofollow; not in sitemap.xml). Same look as the diary page: the mini PDF's cover on top (`img/pocket-diary-cover-1240.jpg`), "Inside the diary" (cover, This week p. 8, Draw it p. 9, the certificate p. 32; 910 px pictures cut from `pdf/my-practice-diary-mini.pdf`), both PDFs. No "For children" label. `printables/practice-diary.html` loses the mini block and gains "Need something smaller?" near the bottom; the pocket page has "Need the full A4 diary?". The diary page's own `diary_download` click script is gone (its selector no longer matched; the viewer counts downloads).
2. **One viewer for every PDF**, `printables/view.html?f=<file under printables/pdf/>&from=<page>` (noindex, nofollow). Top bar: Back, title, page count, coral "Download PDF". Pages are drawn by pdf.js (pdfjs-dist 3.11.174, legacy build, Apache-2.0, self-hosted in `lib/pdfjs/`, nothing from a third-party host), one page per screen; swipe on a phone, ‹ › buttons, arrow keys, Home / End. Only files in the viewer's own list (FILES, 76 PDFs, written by build.py from the pages' links) can open; anything else says "This file is not here". If pdf.js fails, the Download button still works.
3. **Every PDF link on every tracked printables page** (`href="pdf/…"`, buttons and the page pictures) opens the viewer in the same tab (route.py): the `download` attribute and target=_blank go; data-pb-item becomes data-pb-view so the page click is not counted as a download. 76 pages (list: pages-changed.txt and the two diary pages). The 28 key pages' generator (`_workspace/scales-key-pages-1213/make-key-pages.py`) calls route() before it writes, so a re-run keeps the viewer links (the generator itself was not re-run: it needs Python 3.12 and the book sources; it parses).

## Measuring (GA4)
- `viewer_open {file, from}` when the viewer opens.
- `download {item, from_page: /printables/view.html, from: <page>}` on the viewer's Download PDF button (lib/pb-measure.js, the same item names as before; the enharmonic twin key pages share their twin's item, `from` tells them apart).
- Changed meaning: before 15 Dec a click on a page's Download button was the `download`; from now it is the viewer's button. The key pages' own `scale_print` / `scale_pdf` now fire when the viewer is opened from them. `diary_download` is retired.

## Not changed
Untracked pages not ours (colour-by-beats, rhythm games, scale-trains, spot-the-difference, …) still link their PDFs directly. Learn's print PDFs (learn/*) are not printables pages. `printables/img/practice-diary-mini.jpg` is no longer used (not deleted).

## Rebuild
From the repo root: `python3 _workspace/pdf-viewer-1215/build.py diary` then `… build.py all` (both safe to repeat; `pdfjs/` here must hold pdf.min.js, pdf.worker.min.js and LICENSE from pdfjs-dist 3.11.174 legacy/build). After a new PDF link on a printables page, run `build.py all` so the viewer knows the file.

## Checked (cloud Chromium, 15 Dec)
t-view.js: 171 routed links on 101 pages, every file in the viewer's list and on disk, no tracked page links a PDF directly; the viewer at 390 (phone, touch) and 1280 with six PDFs (32, 16 landscape, 1, 3, 39, 2 pages): title, page count, page 1 drawn, page 2 after a swipe / ›, End = last page, no sideways scroll, viewer_open sent; real downloads of practice-diary.pdf and one-key-a-day.pdf byte for byte the files, one `download` event each; an unknown file refused; practice-diary, pocket-practice-diary, one-key-a-day, scale-d-minor, scales at 390 and 1280: no page errors, no sideways scroll, no broken picture, 0 direct PDF links, the first button opens the viewer, Back returns; a page link click sends no `download`. ALL OK. Not checked: Safari, a real phone.
