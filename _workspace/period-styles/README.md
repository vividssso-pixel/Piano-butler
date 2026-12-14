# Styles through time (Learn Part XI, working title): plan + Baroque 1 sample, HELD

Library, rooms run fired by the Director's note of 14 Dec 2026 18:53 (her "시작" 18:52; her 14:45 and "사실에 근거 꼭").
Nothing is public: `learn/styles-baroque-1-preview.html` is noindex, nofollow, linked from no page, not in the sitemap;
its files sit in `learn/styles/baroque-1/`. Not touched: books/read (Read & listen), learn/index.html, any other
learn/*-preview.html, learn/preview.html, _workspace/s1-fun, the January print set, the whole Handbook PDF, printables/scale-*.

## Files
- `PLAN.md`: what the diploma boards ask about period style (AMEB Manual §23, ABRSM LRSM Unit 2, Trinity diplomas, read
  from the PDFs in the repo), the eight fixed parts of an episode, the five seasons (29 episodes), the size of the series,
  "Harmony by hand" as the later candidate, four questions for the Director.
- `SOURCES.md`: every fact of Baroque 1 with its source (all opened 14 Dec 2026), and what was left out.
- `pages.py` → `baroque-1.html` (the Handbook's own head, fonts and fit script, from `_workspace/piano-story-1214/f8.html`)
  → `render.js` → `baroque-1.pdf` (A4, 2 pages) + `baroque-1-boxes.json` (block boxes for the player's page marks).
- `build_audio.py` → 7 mp3 clips + `clips.json` (the book's own `_workspace/book-v3/audio.py`: Kokoro bm_george 0.98 the
  Butler, bf_isabella 1.06 Clara, en-gb; FluidR3 piano; PocketSphinx phrase timing, as F8). Said-only spellings:
  Köthen "Kerten", Scheibe "Shyber", Magdalena "Magda layna".
- `learn_page.py` → `learn/styles-baroque-1-preview.html` (learn/f8-preview.html's head and header; its own small player:
  seven parts, the line being said with its phrase in coral, the page image with the block being read outlined; GA events
  chapter_play, chapter_done, print_click with `held: true`).
- `review-baroque-1.md`: the fresh reviewer's report (no blocker; fixes applied, below).

## Baroque 1, "The little signs: ornaments"
Fixed parts: listen first (Invention No. 1, bar 1, plain and as marked) · background (signs as shorthand; C. P. E. Bach
1753: ornaments indispensable) · composer story 1 (Friedemann's book, 22 Jan 1720, his table of ornaments) · Bach's three
signs with sound (trill D C D C D C, mordent C B C, turn D C B C) · good to know (the trill starts on the note above: Bach's
table, C. P. E. Bach 1753) → so in Bach, start a trill on the upper note · worked examples (Invention No. 1, bars 1 and 5) ·
composer story 2 (Scheibe's letter, 14 May 1737) · true or not (the Minuet in G is Petzold's) · say it in your own words ·
three viva / programme-note questions · try it.
Audio: 7 clips, 271 s (4 min 31 s): 34, 23, 39, 41, 39, 52, 43 s. Peaks ≤ 0.95.

## Fresh review: applied
Scheibe's complaint as Dirst gives it ("with his thick counterpoint, hid the beauty of the music"), "unsigned letter",
*Der critische Musicus*; the table's title "suggesting how to play"; notes written "below" the sign; "the player knew what
each sign meant" cut (no source); "Probably a few years later" in the audio; **bar 1: the C before the B is already the
upper note, so it is held on into the trill ((C) B C B, then C), on the page and in the sound** (C. P. E. Bach §30 ties
it; SOURCES row CPEB30); bar 5 "a dotted C"; the turn sign drawn as a lying S with curled ends; "Near the front" cut;
Clara's "sparkles" → "has extra notes" (no new metaphor); the Butler named on p. 2; the caption shorter; BWV Anh. 114.

## Checks
Pages: 2 A4 pages, fit 1.15 / 1.06, nothing over the foot, no page errors; both looked at. Learn page in Chromium at 412
and 1280 (range-request server): noindex, nofollow; no sideways scroll; no page errors; play, then parts 4-7 at set times:
the lit phrase is the one being said (from clips.json), the page image switches to page 2 for parts 5-7, the outline sits
on the block being read. Not checked: a real phone, Safari, listening by ear (her ear).

## For the Director
PLAN.md's four questions (series name; two pages per episode; season 5 in words; DipABRSM PDF), and: (5) the sample is
not in Read & listen (its own player on the Learn page, so no Read & listen file was touched while other runs work there).
Rec. move it into Read & listen as chapter XI-B1 when the series opens. (6) Next episode: Baroque 2, dances in a suite.
