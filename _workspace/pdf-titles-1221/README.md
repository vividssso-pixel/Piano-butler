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
