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

## Revised 13 Dec 22:20-23:00 (Director's note 22:20; her 22:18 "너무 번잡하지 않게 대신 유용하고 효율적으로 이해하기 쉽게! Cdefgabc 이건 한줄에 보이는게 좋겠다")
- **The notes on one line**: eight equal cells, each T / S mark small above the gap after its note (`letters()`); one line at
  320, 360, 390, 412 and 1280 px for C major and all three D minor forms; "Coming down" one line (nowrap).
- **No Scale finder embed** (it repeated the site menu and the fingering). Each form now has two buttons over its keyboards,
  "▶ Up and down" (right hand) and "▶ Hands together" (both, an octave apart); a playing button turns into "■ Stop".
  The page's own player (PLAY_JS, inline, ~3 KB; no drills change): the site's piano samples `audio/piano/*.mp3` (the files
  the Scale finder uses), fetched only on the first press, the nearest sample pitch-shifted as drills does, a limiter like
  pbOut, one note every 0.5 s; the key being played lit on the page's keyboards (each key carries `data-a`). Melodic minor:
  up as drawn, down natural (the down keys light even where no finger is drawn). One quiet link "Open the Scale finder on
  <key> →" under the fingering.
- **One page number**: `book_pages()` returns the PDF page and the number PRINTED at that page's foot (read from the page);
  the text names the printed number ("Page 9 of the Scales book"; D minor 22, 28 and 34), the cut uses the PDF pages
  (10; 23, 29, 35). The whole book's page count is read from the PDF.
- **Right hand first**, then left hand. Shorter lead, legend and print text.
- Check: `check-key-pages.js` (needs `python3 -m http.server 8765` at the repo root): one line per row, no mark overlapping
  or outside, no sideways scroll at 320/360/390/412/1280, no page errors, no audio fetched before a press; at 412/1280 the
  keys lit in order (C: 0 2 4 5 7 9 11 12; D natural 2 4 5 7 9 10 12 14; melodic up 2 4 5 7 9 11 13 14, down 12 10 9 7 5 4 2),
  Stop clears; 30 sample sources and no synth fallback for Hands together on C.

## Measuring (13 Dec night run; claude/scale-pages-measurement-2026-12-13.md item 3, her 19:16 "측정할 수 있는건 다 해보자")
GA4 events written by the generator into every key page (the page's own script, after `PLAY_JS`'s buttons; silent without gtag):
- `scale_play` {key, form, hands}: a ▶ press that starts sound (not the press that stops it). key = the page's slug
  (`c-major`, `d-minor`), form = `major` | `natural` | `harmonic` | `melodic`, hands = `right` (Up and down) | `together`.
- `scale_print` {key}: "Print this key". `scale_pdf` {key}: "The whole Scales book". `scale_finder_open` {key}: the Scale
  finder link (which also carries `from=key-<slug>` into drills.html).
- Every event carries `held: true` while the page's robots meta says noindex, so her and the runs' taps before opening can be
  told apart from visitors' after it. The site-wide `download` event of lib/pb-measure.js still fires on both PDF links
  (item `scale-<slug>` / `scales`), so plan item 4 (download before / after) stays comparable.
- Checked (Chromium 320 / 390 / 1280, both pages): the six events with the right parameters (dataLayer), the Stop press sends
  nothing, no page errors, no sideways scroll, full-page screenshots pixel-identical to 5f0c3b7's; check-key-pages.js as before.
  The generator reproduced 5f0c3b7's two pages byte for byte before the change.
- In GA4, `key`, `form`, `hands`, `held` need custom dimensions (Admin > Custom definitions, event scope) to show in reports:
  hers, in her GA account.
