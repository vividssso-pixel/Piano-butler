# Chords book: "How a chord is built" opening (rooms run, 11 Dec 2026 early morning Sydney)

Her 10 Dec 21:57 (relayed 22:52): the Chords book had no simple first explanation of how a chord is made.

**What was made (HELD for her check, nothing public):** one unnumbered page before No. 1, page 2 of the book
(the book is now 43 pages; Nos. 1-12 not renumbered). Contents on the cover gain a line "Start · How a chord is built".

- Draft PDF: `Claude outputs/Books - latest/Whole books (later)/chords-with-opening-draft-1211.pdf`
  (the shelf's `chords.pdf` is untouched: it was changed within 24 h of this run, 6d891aa).
- Pictures: `chords-opening-p2.png` (the new page), `chords-cover-p1.png` (cover with the Start line).
- Source: `_workspace/scale-chord-src-2026-12-11.tgz` = 10f + `sc/opening.py` (the page) + 9 lines in `sc/clean.py`
  (`OPENING=True`; backup `clean.py.bak-1211-before-opening`) + `sc/letter-clean.png` restored from 09h.
  **Build note:** 09i-10f lost `letter-clean.png`, so `frame.py` failed and `build.sh`'s `&&` chain skipped
  `clean.py` silently; the build then re-paged an already paged html (44 pages, wrong). build.sh now runs the four
  steps with `;` and the png is back. With OPENING=False-equivalent (10f + png) the build reproduces the shelf
  chords.pdf pixel for pixel (42/42 pages at 60 dpi).

**Words and pictures** from the Handbook, Part VI Chords 1 (pp. 85-86: chord, triad, "Play one, skip one, play one",
root / 3rd / 5th steps, solid and broken, the root names it, stacked in 3rds), Seventh chords ("Three notes make a
plain chord ... The new note is the 7th") and p. 35 ("Any distance between two notes is an interval").
Text of those pages: `handbook-sources.txt`. Keyboards: C E G (D and F shaded "skip"), D F A, G B D, right hand 1 3 5.

**Checks:** A4, 43 pages, 13 fonts all embedded; pages 3-43 equal the old pages 2-42 above the folio (only the
page numbers moved, +1); the new page looked at at 100 dpi, nothing cut off or overlapping. Fresh reviewer against
the Handbook text: 20 sentences, 3 keyboards, 2 problems + 1 optional point, all three fixed
("skips" -> "3rds" in the last line; "Stacked in 3rds, the root is at the bottom"; caption uses the Handbook's
"Play one, skip one, play one, skip one, play one").

**After her OK:** copy the draft over the shelf `chords.pdf` (keep the old as `chords.bak-1211-before-opening.pdf`),
copy to `printables/pdf/chords.pdf`, re-cut `printables/img/chords*.jpg`, and change "42 pages" on
`printables/chords.html` to 43 (that page had a window commit, 567cd54, so this run did not touch it).
Any page reference to the Chords book elsewhere (the No. 3 post quotes Chords pp. 11-14) moves by +1.
