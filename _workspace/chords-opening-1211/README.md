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

## Update, same night (rooms run fired from the Director room, D21)
- The cover page now ends with "Written by Clara Sohyun Park" and "© 2026 Clara Sohyun Park · Piano Butler. Free to print … not affiliated with AMEB, ABRSM or Trinity College London." Pages 2-43 identical to the first draft; 14 fonts embedded.
- **Use `_workspace/scale-chord-src-2026-12-11b.tgz`**, not 11: the 11 tgz was packed without `letter-clean.png` (removed with the page pictures before packing). 11b has it, and build.sh now runs book2/book3/frame/clean one per line so `set -e` stops on a missing file.

## Set aside, 11 Dec 2026 (her 21:41-21:43; Director's note 22:16, job 6)
The 43-page draft with "How a chord is built" is **set aside, not deleted**: `Claude outputs/Books - latest/Whole books (later)/chords-with-opening-draft-1211.pdf` stays where it is, unused.
Her reasons: the page repeats the Handbook pp. 85-86, and the free books are plain reference ("스케일 북은 말 그대로 번호 운지만"; D23 "무료책 참고용 좋다. 배우는 건 런에서만"). **The shelf's 42-page `chords.pdf` stands**, and p. 11's "Why these notes?" stays (her 21:45 "최소 설명은 필요하지").
The explanation lives in one place, the Learn chords chapter; when that chapter opens, the Chords book gains one line and a QR to it. Nothing public moved.
The D22 cover question for this draft is moot with it.
