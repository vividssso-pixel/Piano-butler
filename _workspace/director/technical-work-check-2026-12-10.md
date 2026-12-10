# Technical work data checked against the AMEB source (nightly run, 10 Dec 2026)

For Part B item 2 of claude/printables-marketing-2026-12-10.md (technical work checklists, Preliminary to Grade 8): before any sheet is generated from `data_technical_ameb.js`, every row was compared with the AMEB source. Read only; no product file changed.

## Source
- `AMEB Syllabus/Piano Syllabus 2026.pdf` does not list the scales itself: for every grade it says "All technical work requirements are set out in the AMEB publication Piano Technical work Level 1 (2018)" (Level 2 from Grade 5). So the rows were compared with the requirement pages of those books, as scanned on the Mac:
  - `AMEB Syllabus/technical pre-4 list.pdf` (5 pages: Technical work Level 1, one page per level, Preliminary to Grade 4)
  - `AMEB Syllabus/technical 5-8 list.pdf` (4 pages: Technical work Level 2, Grades 5 to 8; printed page numbers 13, 25, 42, 61)
- The scans have no text layer: read by OCR (tesseract, `--psm 4`), then every row the OCR could not match was read by eye on the page picture (150-200 dpi).

## Method
1. `_workspace/technical-work-check-1210.js <data_technical_ameb.js> <folder of OCR .txt files>`: for each level, every exercise purpose, every exercise piece name and every scale/arpeggio/chord row is looked for on that level's page (case, punctuation and the ♭/♯ signs normalised). It also compares the number of rows with the page's own numbering range (e.g. "SCALES, CHORDS and ARPEGGIOS (6.1 - 6.23)").
2. The rows not found by OCR were checked by eye; then all levels were read side by side with the data (section titles and order too).

## Result
| Level | Rows (scales etc.) | Page's range | Exercises |
|---|---|---|---|
| Preliminary | 8 | P.1-P.8 | PA-PB |
| Grade 1 | 11 | 1.1-1.11 | 1A-1C |
| Grade 2 | 12 | 2.1-2.12 | 2A-2C |
| Grade 3 | 13 | 3.1-3.13 | 3A-3C |
| Grade 4 | 20 | 4.1-4.20 | 4A-4C |
| Grade 5 | 18 | 5.1-5.18 | 5A-5C |
| Grade 6 | 23 | 6.1-6.23 | 6A-6C |
| Grade 7 | 22 | 7.1-7.22 | 7A-7C |
| Grade 8 | 27 | 8.1-8.27 | 8A-8C |

- **219 rows compared** (154 scale/arpeggio/chord rows + 26 exercise purposes + 39 piece names): **0 differ.** 182 matched the OCR text directly; the other 37 were OCR misreads of ♭ (read as "P", ">", "?", "}") or a missing space ("Bminor", "Amajor"), and each of the 37 reads correctly on the page picture. Section titles and order also match (e.g. Grade 6 "Dominant 7th arpeggios" without "(root position and inversions)"; Grades 7 and 8 with it).
- Not in the data file, so not checked: the speeds (tempo specifications) and the general rules printed above each list ("All scales must be presented from memory"; "Candidates may read from the music when presenting technical exercises"). If the checklists should show speeds, they need their own source (the Technical work books' tempo pages), checked the same way.

## For the build of the nine checklists
- Name the source on each sheet as the AMEB Piano Syllabus 2026 with its Technical work books (Level 1 / Level 2, 2018), keep the site's not-affiliated line, and do not print the exercise music (copyright): names and purposes only, as in the data file.
- Nothing here needs her decision.
