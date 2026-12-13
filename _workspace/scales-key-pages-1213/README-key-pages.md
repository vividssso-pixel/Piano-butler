# One web page per key: the template (two samples, held)

Her words 13 Dec 2026 19:14-19:15 ("혹시 스케일북을 다운받는게 아니라 웹사이트 안에서 보이게 하는 건 어때?", then "가" to the
Director's option A: one page per key, 24 pages, the PDF kept). Director's note 19:17. Built by the rooms run of 13 Dec evening.

**Held:** `printables/scale-c-major.html`, `printables/scale-d-minor.html` carry `noindex, nofollow`, are in no sitemap and no
open page links to them. She judges them before the other 22 are made.

## Files
- `make-key-pages.py`: the generator. `python3 make-key-pages.py <scbook.py> <book2.py> <book3.py> clefs.json <scales.pdf> <repo root> [slugs]`
  - `scbook.py` = `_workspace/book-v3/scbook.py`; `book2.py`, `book3.py` = `sc/` in `_workspace/scale-chord-src-2026-12-12c.tgz`
    (the Scales and Chords book generator). Fingerings are READ from them with `ast` (RH, LH, RHF, LHB, BLK; MAJF; minf;
    BMIN; NAT, HMIN, MEL), never typed here.
  - `scales.pdf` = `printables/pdf/scales.pdf` (39 pages). The print for each key is found by searching that PDF for the
    key's own heading ("C major", "D minor natural" …) on a "N · SCALES / CONTINUED" page, and cut from it unchanged with qpdf
    into `printables/pdf/keys/scale-<slug>.pdf` (C major = p. 10; D minor = pp. 23, 29, 35, one page per form).
  - `clefs.json`: the treble and bass clef outlines, taken from the 12-week Practice Diary's Draw it page
    (`_workspace/book-v3/practice-diary-src-1211.html`, the same glyphs the manuscript papers use).
  - `shot.js`: the check (Chromium 390 / 412 / 1280, sideways scroll, page errors, bytes before the embed, the embed loads
    only when scrolled near, the Scale finder inside opens on the key). Needs a local server at the repo root and React from
    npm for drills.html (the test routes cdnjs to it).
- Each page, in this order: h1 "<Key> Major/Minor Scale" + one line; the notes up (letters, T / S between them, S in coral)
  and down (minor: natural, harmonic, melodic going up, coming down = natural); key signature on a grand staff; tonic;
  relative major/minor (a link only to a page that exists, else plain text); fingering: left and right hand on keyboards
  (one octave, as the book; finger numbers, thumbs ringed, black-key names above the keys) and a "Both hands together"
  table; "Hear it and play along": a button and the Scale finder embedded
  (`drills.html?tool=scale-finder&site=1&key=<K>[&mode=minor]&from=key-<slug>`; the key preset needs no drills change), loaded
  only when scrolled within 300 px (IntersectionObserver); "Print it": this key's book page(s) and the whole book; the
  printables footer. Title "<Key> Major Scale: Piano Notes and Fingering | Piano Butler".

## To make the other 22 (after her yes)
1. Add each slug to `SAMPLES` (so relative-key links appear) and run the generator for all 24.
2. Black-key keys: majors read BLK / MAJF already, but the keyboard drawing and the slug parser were only tried on white-key
   tonics (C, D); the run must test D♭, E♭, F♯ … at 390 and 1280 before committing. Black-key minors: the natural and melodic
   fingerings are in `book3.py` section 14 (not in `minf`); the generator stops for them until that data is read in.
3. Then opening is hers: robots `index, follow`, the sitemap, and links from printables/scales.html (and the Scale finder).
