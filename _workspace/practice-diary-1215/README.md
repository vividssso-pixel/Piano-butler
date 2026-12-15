# Practice diary page, 15 Dec (her 13:25 "이건 표지디자인 넣고 이걸 바로 아래 넣고"; Director's note 13:25)

PREPARED, not applied: printables/practice-diary.html could not be written from the run's shell (Permission denied on that one file; other files write normally). Her one command: `bash _workspace/practice-diary-1215/apply.sh`, then push.

- Top picture: the PDF's cover (p. 1) at 1240 x 1754 (`printables/img/practice-diary-cover-1240.jpg`, made by make-cover-1215.sh); shown 469 px wide at 1280, so sharp at 2x (938 px).
- "Inside the diary" (cover, circle of fifths, a week, draw it) moved right under the top block, before "What goes on the list". "How to use this diary" is inside the top block (right column, above the Download buttons), so it stays above the row. Phones: two by two (the page's existing rule under 760 px).
- Breadcrumb: Piano Butler › Books & Sheets › Practice diary (printables.html holds the diary's card, data-print="practice-diary", hidden; the other printables pages use the same parent). The footer still links Learn ("Learn piano theory, one card at a time"): not changed (not asked).
- Pages figure: 32 (12 weeks) = pdfinfo printables/pdf/practice-diary.pdf: 32 pages. No change.
- Still held: robots noindex, nofollow; not in sitemap.xml.
- Checked (cloud Chromium, 390 / 1280): no sideways scroll, no page errors, top picture loads 1240 px, row at 1037 px (1280) / 1763 px (390) from the top, 4 / 2 x 2 columns. Seen: the cover now shows twice (top and the row's first picture), as asked.
- patch-page-1215.py: three exact-once changes, stops on a second run.
