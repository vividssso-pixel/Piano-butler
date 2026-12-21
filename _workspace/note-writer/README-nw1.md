# Note Writer, rebuilt: Book 1 "Around middle C" (21 Dec 2026)

Her answers of 21 Dec (claude/plan-note-writer-2026-12-19.md, "Her answers 21 Dec" and DECIDED): 8 books over 2 years,
each 12 weeks = 10 lesson weeks + 2 holiday weeks (light review, no new notes); no songs; varied rhythms in the reading
lines; intervals in three stages (step / skip, then "a step is a 2nd, a skip is a 3rd", then the others by number).
Build order: Book 1 complete, her look, then Books 2-8.

## Book 1
- Notes: treble C4-G4, bass F3-C4 (middle C on both staves). Weeks 1-3 treble, 4-6 bass, 7-10 both staves, 11-12 holiday.
- A lesson week, 5 pages: Meet the notes (trace / draw new notes, which key; review weeks: which key + a row to name),
  Name them, Write them, How far? (pairs: step or skip, from week 6 2nd or 3rd, up or down; then draw the second note),
  Read and play (three new 4-bar lines: clap and count, ring every skip / 3rd, write the names, play; week ticks).
- A holiday week, 3 pages: Name and write, How far?, Read and play.
- Rhythms met: week 1 crotchet, minim; week 2 + semibreve; week 3 + crotchet rest. Time: 4/4; 3/4 from week 8.
- Each week's first page names its Handbook and Workbook pages and the diary line ("Note Writer, week N").
- Letters edition ONLY (her 21 Dec 21:56: "도레미판은 필요없다"). No Do Re Mi edition for Book 1 or Books 2-8. nw1.py can still build one (`--names doremi`); do not make or shelve it.

## Files
- `nw1.py`: the book (imports the old `book.py` / `gen.py` drawing code, which are unchanged). `python3 nw1.py --names letters|doremi`
  -> `nw1-<names>.html`, `-answers.json`, `-lines.json`.
- `nwfit.py letters|doremi`: build, measure every page in Chrome, drop a row where a page overflows, repeat (writes `nw1-<names>-fit.json`).
- Print: `google-chrome --headless --no-sandbox --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf=nw1-<names>.pdf file://$PWD/nw1-<names>.html`
- `check_lines.py letters|doremi`: every reading line: bars add up; only notes, rhythms and time signatures met by that week; moves
  only repeats, steps or skips; the said number of skips / 3rds is right; no 6 notes in a row move like a tune in nw1.KNOWN (30 tunes);
  no line twice; every line ends on a long note.
- `parts.py`: the shelf parts and thumbnails.
- Fonts: `npm i @fontsource/atkinson-hyperlegible @fontsource/noto-music @fontsource/playfair-display @fontsource/figtree @fontsource/caveat`.

## Notes
- On the grand staff a note's other staff is left empty (no rests under it): cleaner for a beginner; a real crotchet rest is drawn on its staff.
- The known-tune list is a filter written from general knowledge, not a source; it only makes lines less like tunes.
