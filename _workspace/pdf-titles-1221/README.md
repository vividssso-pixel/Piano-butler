# Reference sheet PDFs: their own document title (Library, 21 Dec 2026)

The Director's note 21 Dec 13:14 (her 13:11 "고쳐줘"). The live Time signatures PDF opened with the tab title
"Practice Drills | Piano Butler", the title the drills app gives every PDF it prints.

## What changed
`set_titles.py . --write` gave six PDFs in `printables/pdf/sheets/` their own Title (and Author "Piano Butler"),
in the shelf's style ("Form | Piano Butler", the name on the shelf card or the sheet's printed heading):
| PDF | Title now | Page |
|---|---|---|
| time-signatures.pdf | Time signatures \| Piano Butler | time-signatures-chart.html (OPEN) |
| aural.pdf | Aural \| Piano Butler | aural-skills.html (held, noindex) |
| technique.pdf | Technique \| Piano Butler | piano-technique.html (held) |
| words-about-music.pdf | Words about music \| Piano Butler | words-about-music.html (held) |
| composers.pdf | Composers \| Piano Butler | no page links it |
| form-and-texture.pdf | Form and texture \| Piano Butler | no page links it (split into form.pdf, texture.pdf) |

Only the document information changed. The script stops unless every page's content stream bytes are equal before and after.
Checked: pdftotext identical; pages rendered at 100 dpi grey (all six) and 300 dpi colour (aural, time-signatures)
pixel-identical; the same fonts embedded (pypdf renumbers objects, so pdffonts lists other object numbers); one page each.
Files grew about 8 KB each (pypdf writes without object streams).

## Rebuilds
- Time signatures is rebuilt by `_workspace/ref-polish-1221/patch_fonts.py time …`: it now sets the title too.
- Any other rebuild through the drills app's print (drills.src.html, the Dollhouse's file, not changed here) gives
  "Practice Drills" again: run `python3 _workspace/pdf-titles-1221/set_titles.py . --write` after it (dry run without --write).

## Other PDFs looked at (git ls-files, pdfinfo; 618 PDFs)
- "Practice Drills | Piano Butler" also on 13 tracked old chapter drafts in `Claude outputs/` (Chapter-01 … Chapter-03,
  Lesson Book / Workbook drafts). Not reference or single sheets: not changed. They are in git, so they are reachable on
  the site by address (linked from nowhere seen).
- No Title at all (the browser shows the file name): 54 site PDFs: the 21 single sheets in printables/pdf/sheets
  (manuscript papers, planners, technical work, fingering chart, one key a day, …), weekly-practice, the 24 Scales key PDFs,
  scales*.pdf, chords.pdf, the practice diaries. Not "Practice Drills", so not changed; a title on them is a small next step.
- The other 20 open reference PDFs already carry their own titles.

## Finished later on 21 Dec (Library room window)
- The 21 single sheets with NO title (manuscript papers, grand staff papers, staff and keyboard paper, circle of fifths,
  one key a day, scale fingering chart, weekly practice, the nine technical work checklists, the three planners) now carry
  the sheet's own name ("Large manuscript paper (5 mm) | Piano Butler", "AMEB Grade 3 technical work checklist | Piano Butler"),
  short, as on the shelf; every PDF in the folder has Author "Piano Butler" (titles already their own kept).
- The script now writes an INCREMENTAL update: the original file bytes stay as they are (checked: each old file is a byte-equal
  prefix of the new one) and only a new info block is appended (about 0.4-0.5 KB). The six PDFs of 8f27d0b were redone this way
  from their files before 8f27d0b, so they are back to their old size (+0.5 KB) instead of +8 KB.
- Checked on all 55: text (pdftotext) identical, pages rendered at 60 dpi identical, pdfinfo shows the new Title and Author.
- Rebuilds: run `python3 _workspace/pdf-titles-1221/set_titles.py . --write` after any rebuild of a PDF in
  printables/pdf/sheets/ (the app's print, sheet-frame-1215/compose.py, the blank-paper makers, patch_fonts.py). It stops on a
  file it has no name for.

## The other folders (22 Dec 2026, Library window 2)
- `set_titles_more.py . --write`: the 30 tracked PDFs in printables/pdf/ and printables/pdf/keys/ that had no Title: the 24 Scales
  key PDFs (each key page's own h1, "G♯ Minor Scale | Piano Butler"), scales, scales-major, scales-minor, chords, and the two pocket
  diaries. Incremental, old bytes kept (+0.4 to 0.6 KB each). practice-diary.pdf and its booklet already had theirs.
- Checked: text and pages (40 dpi grey) identical to the old files, Title and Author shown by pdfinfo.
- Re-run it after any rebuild of these PDFs. Not done: learn/print/ (held with Learn).
