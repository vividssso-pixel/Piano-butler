# ABRSM Initial-G8: names and titles against the syllabus (23 Dec 2026, her 16:32 "계속가줘")

Source: `ABRSM/Syllabus/ABRSM Piano 2025 & 2026.pdf` (Practical Grades). 103 of 433 rows changed, in the data file, the page's own rows and its noscript list.
- Garbled composers (POTTLE, Henson & / JOIO, Dello / MASCHWITZ, Sherwin & ...) written in full; "Where is love?" is by Lionel Bart, not Bartók; Pinto is Octavio.
- Wrong numbers and books: Köhler Op. 300 No. 93, Andrée Op. 7, Bonis Op. 103, Berg No. 7, Gurlitt Op. 188 No. 4, Clementi Op. 36 No. 3, Heller Op. 46, Kuhlau Op. 55 No. 3 and Op. 60 No. 2, Kirchner No. 5, Görres Op. 6, Schumann "***" No. 30 (was Winterzeit No. 38), Armstrong from Safari, Sam Wedgwood from Sam Wedgwood's Project.
- Stray words of the book column taken out of titles.
- Esther Kahn: born London 1877, in Sydney from 1883 (australiancomposers.com.au): Australian, was German.
- One line on each page: the pieces may be played until 31 December 2027; the 2027 & 2028 list starts 1 January 2027 (ABRSM's 2027 & 2028 specification). TAKE IT OUT or change it when the new lists are built, and after 31 December 2027.

`abrsm_fix.py <repo> [--write]` holds the table (a one-time change: on the fixed files it reports CHECK). `abrsm_check.py <repo> <text of the PDF by pdftotext -layout>` compares every word and number of every row with the syllabus: only first names and "and" are left over.
Not found: C. Hartmann's first name (nationality and era unverified).
