# Workbook pp. 15 and 63 (21 Dec 2026, second nightly rooms run)

The Workbook's source is the gitignored `_workspace/wb-jan-src-1221b.tgz` (rebuild from it; notes in its `wbj/README.md`). These are copies of its two new scripts.

- `fix_1221b.py 1.5 760 0.6`: p. 15 ex. 1 'Note words', six staves, semibreves closer together, cropped to the ink, one scale: 2.0 -> 3.6 mm between lines. p. 63 ex. 2 'Read the map', notes, ledger lines, bar lines and rall. / a tempo moved closer together (each moved whole), one line: 2.0 -> 3.2 mm. No word, note or answer changed (page text identical; pitches and words checked equal); only pp. 15 and 63 differ after a clean build, page counts unchanged. p. 58 left at about 2.0 mm (no room before ex. 4).
- `swap_1221b.py`: the two pages into 5 Workbook shelf PDFs and 4 January bundles (Prelim student and teacher: p. 15; Grade 1 student and teacher: p. 63); every other page the same, fonts embedded. The three Sale files hold older copies of these pages and were not touched.
- `learn/print/wb-p5.pdf` (p. 15) and `wb-e6.pdf` (p. 63) re-cut by `learn-print-recut-1209.py --go`; a second dry run finds 0.

The old PDFs are in `Claude outputs/_nightly-1221n/in.tgz`. Not checked: a real print.
