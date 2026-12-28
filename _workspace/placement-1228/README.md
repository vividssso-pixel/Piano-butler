# Test paper (once "Placement test") and shelf tidy, 28 Dec 2026 (Director, at her word)
- `python3 build.py <outdir>` makes both PDFs (EN, KO): one full page per Lesson book (Book 1, 2, 3), 16 questions each, one from each lesson named in the answer table, then the teacher's page. 14 to 16 right: next book; 13 or fewer: this book. It replaces the app's print (`?print=place`, Beginner to Grade 2, six a level); the online check in drills is unchanged.
- `engrave.py`: small engraver (LilyPond's Emmentaler outlines, `emmentaler-*.otf`). Needs reportlab, fonttools.
- If a lesson moves or is renumbered in the Lesson books, change the lesson number in build.py.
- `guide.py`: step 3 of the start guide. `before/` (not committed): the earlier PDFs and the shelf page.
- Shelf (`Claude outputs/Books - latest/index.html`): every cover one size, six a row, Lesson books in the family frame, one status chip.
- `python3 handbook.py <outdir>`: the test paper for the whole Handbook (English only, her 28 Dec): nine pages, one a part, 16 questions each, then three answer pages with the Handbook page and level of every question. If a Handbook page moves, change the page numbers there. The shelf links the English papers only.
- Shelf rows since 28 Dec (her word): Read (navy: Lesson books, Handbook), Write (coral: Workbook, Rhythm Writer, Note Writer, test papers), Play and keep (Scales and Chords, Music Box, Diary), then Level books.
