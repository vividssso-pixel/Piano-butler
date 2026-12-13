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

## All 24 keys, minor pages with tabs (13 Dec night; Director's note 22:53, her 22:45-22:51 "응 효과 좋은 방법은 어떤거야? 단조페이지")
Still HELD: every page `noindex, nofollow`, no sitemap entry, no link from an open page (relative-key links go only between key pages).
- `make-key-pages.py` now builds all 24 (no slug = all; `C, D♭, D, E♭, E, F, G♭, G, A♭, A, B♭, B` major and `C, C♯, D, E♭, E, F, F♯,
  G, G♯, A, B♭, B` minor, the book's own names). Fingers read from the book's generator: majors MAJF (BLK for black keys); white-key
  minors minf in all three forms; black-key minors harmonic BMIN (book2.py, Secret 7), natural BN, melodic going up BN's 4th item with
  the natural's left hand (book3.py, Secret 14: "the left hand keeps these fingers for the melodic minor going up"). Book pages and
  printed page numbers found in printables/pdf/scales.pdf by each key's heading (majors pp. 9, 10, 12, 13; minors 22-25, 28-31, 34-37).
  The keyboard drawing was rewritten for any tonic (white keys from the one at or below the tonic to the one at or above the top note).
  The two existing key PDFs (c-major, d-minor) were not replaced.
- Minor page: "The notes" = three one-line rows (Natural; Harmonic; Melodic · going up, with "Coming down: the natural minor."); only
  the notes that change from the natural minor in coral, with ♮ / ♯ / 𝄪 as written (D harmonic C♯; D melodic B♮ C♯); T / S marks navy.
  Fingering = one section with tabs Natural | Harmonic | Melodic, **Harmonic first**; a tab switches the two keyboards (changed keys
  outlined in coral), the both-hands table and the ▶ buttons; a line under the tabs says whether the fingers are the same in all three
  forms (they differ in C♯, F♯ and G♯ minor). Tabs: click / touch, arrow keys, Home / End; the chosen tab in the address (#natural,
  #harmonic, #melodic; a link opens it); without script, and when printed, all three forms stack with their headings. GA4 `scale_tab`
  {key, form} on a user's tab change (held: true while noindex).
- Phone: right- and left-hand keyboards side by side (finger digits drawn larger); shorter lead; key signature beside its facts.
  Measured at 412 px (Chromium): D minor 3,925 px (5f0c3b7) → 1,561 px (40 %); C major 2,086 → 1,261 px.
- AMEB: the Piano Syllabus 2026 PDF does not list the scales itself; it sets technical work from Piano Technical work Level 1 and
  Level 2 (2018). From those (data_technical_ameb.js, checked 10 Dec): harmonic minor in every grade Preliminary to Grade 8; natural
  minor Preliminary to Grade 4; melodic minor Grades 2 to 6. No board is named on the pages (only the footer's not-affiliated line).
- Checks: `check-key-pages-24.js` (24 pages at 320 / 412 / 1280: no sideways scroll, no page errors, notes on one line, keyboards
  inside the screen; tabs; no-script and print; ▶ Up and down lights the keys in order) all OK; `check-fingers.py` against the open
  scale fingering chart: 71 of 72 forms equal; the one difference is G♯ melodic minor's left hand, which follows the book (p. 37
  prints 3 2 1 3 2 1 4 3) while the chart's footnote names only the natural form as different. Pictures
  `Claude outputs/_nightly-1213o/for-her/` (00 contact sheet of the 24 top sections; 01-03 D minor at 412 per tab; 04 at 1280;
  05 G♯ minor melodic at 412; 06 D♭ major at 1280).

## One keyboard per form, and four enharmonic twins (14 Dec, after midnight; Director's note 23:56, her 23:54)
Still HELD (noindex, nofollow; no sitemap; links only between key pages). 28 pages now.
- **One keyboard** (her "손가락 번호는 스케일 파인더처럼 위아래 오른손 왼손 나눠도 괜찮을텐데"): the two side-by-side keyboards are
  replaced by ONE keyboard per form: the right hand's finger numbers in a row above the keys, the left hand's in a row below, thumbs
  ringed, the note names on the keys (white keys at the foot, black keys in white), the changed minor notes outlined coral. A black
  key's number sits one step further out than a white key's, so neighbours (half a white key apart) never read as one number
  ("2 3"). ▶ lights the key and turns the playing hand's number coral (both rows for Hands together). The both-hands table is gone
  (the keyboard shows both rows). Measured (Chromium): digits about 17-20 px tall at 320 px and 24-26 px at 412 (were about 11 px);
  the smallest gap between two numbers' boxes in one row 1.7 px at 320; D minor at 412 px 1,622 px tall (was 1,561).
- **Enharmonic twins** (her "응 더해줘"): F♯ major (twin G♭ major), C♯ major (D♭ major), D♯ minor (E♭ minor), A♯ minor (B♭ minor).
  Notes spelt in code from their own tonic (`spell`), checked: each form has the seven letters once; key signatures F♯ 6 sharps,
  C♯ 7, D♯ minor 6, A♯ minor 7; relative keys F♯ ↔ D♯ minor, C♯ ↔ A♯ minor (both pages exist). Fingers = the twin's (MAJF G♭ / D♭;
  BMIN and BN E♭ / B♭). **The Scales book does not print these four** (pdftotext: no such heading), so "Print this key" links the
  twin's key PDF and says "The Scales book prints these keys as G♭ major: page 13 …". Each pair says "Same keys as …" under the lead.
  **No page for C♭ major or A♭ minor**: the AMEB technical work lists (data_technical_ameb.js) ask neither as a scale (A♭ minor only
  as an arpeggio; F♯ major and D♯ harmonic / melodic minor ARE asked as scales), and the book and the chart use B major and G♯ minor.
- Key signatures of 5-7 sharps or flats drawn a little wider apart (were crowded).
- Existing key PDFs not rewritten (the generator now cuts a key PDF only if it does not exist).
- Checks: `check-key-pages-28.js` (320 / 360 / 412 / 1280: no sideways scroll, no page errors, notes one line, keyboard inside the
  screen, no two numbers in a row touching, no table; tabs, #hash, print, no-script; ▶ lights in order and marks the right hand's
  numbers; Hands together marks both; Stop clears) 28 / 28 OK. `check-fingers.py` now reads the keyboard's rows: 56 forms, the one
  known difference (G♯ melodic LH, the book's p. 37). Pictures `Claude outputs/_nightly-1214a/for-her/`.
