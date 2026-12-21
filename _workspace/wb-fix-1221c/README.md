# Workbook pp. 22 and 83 (21 Dec 2026, third nightly rooms run)

The Workbook's source is the gitignored `_workspace/wb-jan-src-1221c.tgz` (rebuild from it; notes in its `wbj/README.md`). These are copies of its two new scripts.

- `fix_1221c.py 1.2 700 390`: p. 22 ex. 1 'Interval numbers' and ex. 2 'Melodic or harmonic?'; p. 83 ex. 1 'Lines or spaces?', ex. 2 'Is it a triad?', ex. 4 'Solid or broken?'. Each staff cropped to its ink (clef top to a middle C), one scale for all: 2.25 -> 2.86 mm between lines; the wide staves (melodic pairs 2.03 mm, broken chords 1.98 mm) brought to the same 2.86 mm by moving their notes closer together, each note whole with its stem. Row heights unchanged (83 px), page counts unchanged; only pp. 22 and 83 differ after a clean build; page text identical; notehead ids, glyphs and heights equal.
- `swap_1221c.py`: the two pages into 5 Workbook shelf PDFs and 4 January bundles (Grade 1 student and teacher: p. 22; Prelim student and teacher: p. 83); every other page the same. The Sale files, the teacher pack draft and `Workbook chapters/` hold older copies and were not touched (as on 21 Dec, second run).
- `learn/print/wb-p9.pdf` (p. 22) and `wb-h1.pdf` (p. 83) re-cut by `learn-print-recut-1209.py --go`; a second dry run finds 0.
- Not done: p. 134 'Scan this' (2.06 mm; its staff is split into two rows and needs its own respacing), p. 58 (2.0 mm, no room).

The old PDFs are in `Claude outputs/_nightly-1221q/in.tgz`; pictures in `_nightly-1221q/for-her/`. Not checked: a real print.
