# Cream covers for the Scales PDFs and the Chords book (her 12 Dec 21:08; Director's queue 12 Dec evening, item 1)

Her rule: the shelf card is the PDF cover, front and back; no "without covers" edition.

- `make_covers.py` writes one HTML page per cover: the front is printables.html's cream shelf card (`.cv.cream`: cream gradient with the
  spine shade, navy double frame, THE PIANO BUTLER, the bow tie, the title in Playfair Display 900, the coral kicker, the coral rule, the
  line under it) drawn at A4 with the same proportions (cqw units); the back is the same cream and frame with a small bow tie and
  THEPIANOBUTLER.COM, like the Practice Diary's back cover. No "Free to print" (her 19:33 on the diary covers).
  Fonts: Inter 400/800 and Playfair Display 900 from @fontsource (npm), embedded.
- `render.js` (Playwright Chromium) prints each to a one-page A4 PDF (`covers/`).
- `assemble.py` puts the front before p. 1 and the back after the last page (pikepdf); the inside pages are untouched
  (checked: every inside page renders pixel-equal to the old file).

Texts: Scales Major "Five fingers · chromatic · all 12 majors"; Scales Minor "Natural · harmonic · melodic · all 12 minors"
(both as on printables.html's cards); the whole Scales book "MAJOR AND MINOR", "All 12 majors · all 12 minors" (no card of its own);
Chords "Thirds · triads · sevenths" with no kicker, like the Scales cards.

Pages: Scales Major 15 -> 17, Minor 23 -> 25, whole 37 -> 39, Chords 47 -> 49.

Chords (held) is applied directly. The three Scales PDFs are OPEN, and their counts also sit on printables.html (changed by 77527ff
within 24 h on 12 Dec), so they are prepared here: `bash _workspace/book-covers-1212/apply_scales.sh` (checks md5s and texts first,
copies the PDFs, updates the counts on scales.html and printables.html, keeps the old shelf copies as *.bak-1212-before-cream-covers.pdf,
commits those five files). Then her look and her push.
