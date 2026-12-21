# Note Writer Book 4 "Ledger lines" (letters only), 21 Dec 2026

Generator: `nw4.py` (built from `nw3.py`; `import nw1 as M`, then the week data and the
page functions replaced, the shared ones patched). Plan: claude/plan-note-writer-2026-12-19.md.

## The book
Twelve weeks: ten lesson weeks of five pages, two review weeks of three, 65 pages.

| Week | What |
|---|---|
| 1 | Treble, above: A (1st ledger line), B, C (2nd). Good to know: a 6th |
| 2 | Bass, below: F, E (1st), D, C (2nd). A 7th |
| 3 | Treble, below: middle C (1st), B, A (2nd). An octave |
| 4 | Bass, above: middle C (1st), D, E (2nd) |
| 5 | Treble high and low; single quavers with a flag, quaver rests |
| 6 | Bass low and high; the semibreve rest (hangs from the 4th line, a whole bar; 4/4 only) |
| 7, 8 | G major treble, F major bass, with ledger lines; lines end on the key note |
| 9, 10 | Every ledger line, treble / bass |
| 11, 12 | Review weeks |

Reading lines: circle every note on or beyond a ledger line. Write them: a note off the staff has
an arrow (up / down) and its number of ledger lines under its name, so every name has one place
(no arrow: on the staff); the answers carry the same marks. Intervals 2nd to octave.

## Build
```
python3 nwfit.py letters 4        # build, measure in Chrome, fit
python3 check_lines4.py           # 36 lines, 0 problems
google-chrome --headless --no-sandbox --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 \
  --print-to-pdf=nw4-letters.pdf file://$PWD/nw4-letters.html
python3 parts.py "Note Writer Book 4 (letters).pdf" <outdir> 4
python3 shelf_nw4.py "<Books - latest>/index.html" <outdir>/parts.json
```

## Her 21 Dec 22:59-23:07 notes, for every book (Books 1-4 rebuilt)
- Stems 3 spaces (were 3.5): book.py, nw1-nw4.
- Flags: an engraved, filled, curved flag (book.py, nw3, nw4).
- Ties: an engraved tie (thin ends, thick middle), clear of the heads, from note centre to note centre.
- Signs further from their note (reading lines 5.5 mm left of the head edge; other pages `gen.acc_svg` 7.1).
- Spacing: a note's room follows its length (dotted +0.5, a flagged single quaver +1.3, head at
  22 % of its room so the flag clears the next note); a bar's width follows what is in it; a name box
  never runs into its neighbour; ledger lines shorter (head + 0.9 mm) and notes needing them get room.
- Book 3: the reading lines start with "1. Find them first": colour in every note a sign changes
  (key weeks: "Colour in every B, high or low: the key signature makes each one B♭"; a sign in the bar
  counts to the bar line). The first one is coloured as the example. Answers: "coloured: N".

## Review
A fresh reviewer checked the first build: 330 names, 70 keys, 72 intervals, 72 second notes and all 36
lines right. Its blockers fixed: week 8 REMEMBER ("Low C to G"), the write pages' octave (arrows),
the dot touching the next note (spacing), the how-to page's review-week lines. Points fixed: ledger lines
running together, boxes touching, REMEMBER wording (second ledger line; weeks 11-12), the octave twice in
every interval set. Not changed: the certificate before the answers (as in Books 1-3), small pictures of
the new rests, the trace slots' ledger lines. Not reviewed again after the fixes.
