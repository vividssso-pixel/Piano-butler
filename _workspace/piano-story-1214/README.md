# The piano's story (F8): five short episodes (rebuilt 14 Dec 2026, Director's note 14:39)

Library, rooms run fired by the Director's note of 14 Dec 2026 14:39 (her approval "응"; her 14:38 "바로크 뮤직은 논레가토로 친다 뭐
이런식의 알면 좋은 상식이나 작곡가 스토리 등등 여기서 좀 나눠서 다뤘으면 좋겠다"; 14:39 "확인 안된 일화는 빼고 근데 바로크 음악은 일부로
논레가토로 치잖아 대체적으로"). The two-page chapter of 6c7fd6c is rebuilt as FIVE episodes, one page and two or three clips each.
Everything stays HELD: Read & listen is noindex and unlinked; `learn/f8-preview.html` is noindex, nofollow, linked from
nowhere, not in the sitemap. Not touched: printables/scale-*, `_workspace/scales-key-pages-1213/`, the January print set,
the whole Handbook PDF.

## The five episodes
| # | Page | Instrument (sound) | Good to know | Composer |
|---|---|---|---|---|
| 1 Pluck, push, strike | 148 | harpsichord, clavichord, the first piano (harpsichord notes; piano soft then loud) | a harpsichord player cannot make one note louder than the next, so the music was shaped by note lengths, timing and ornaments (C. P. E. Bach 1753: ordinary notes held for half their value): on today's piano Baroque music is usually played detached (non legato), legato kept for chosen places (the same notes detached, then legato) | Bach and Silbermann's pianos, Potsdam 1747, The Musical Offering |
| 2 The light Viennese piano | 149 | Stein and Walter: 61 keys, light touch, knee lever (a light, soft passage on today's piano) | keep Mozart light and clear, with only a little pedal | Mozart in Augsburg, October 1777: the letter on Stein's pianos; the concerto for three keyboards |
| 3 The piano grows | 150 | 61 → 68 → 73 keys, heavier and louder, pedals after 1810 (Mozart's top F, Beethoven's top C; three notes without and with the pedal) | Beethoven marked the pedal nearly 800 times: use it where he writes it; senza sordino | Broadwood's gift, 1817-1818, now in Budapest |
| 4 The singing piano | 151 | double escapement 1821, felt 1826, iron frame 1843, 85 keys (a fast repeated note; a legato tune with the pedal) | singing legato, rich pedal, rubato | Chopin and the Pleyel; his first Paris concert, 26 February 1832, in Pleyel's rooms |
| 5 Colours of sound | 152 | 88 keys, crossed strings, three pedals (soft notes ringing with the pedal) | the pedals change the sound, not only its length; pedal Debussy as he marks it | Debussy's Préludes, 1910 and 1913, each title at the end |

Audio: 12 clips, 519 s (about 8.7 minutes): episode 1 154 s (clips 1-3; a little over two minutes, the Director asked about
1-2), episode 2 95 s, 3 95 s, 4 83 s, 5 90 s (with the closing task). `audio-lines.md` has every line and its time.

## Files
- `pages.py` → `f8.html` (five sections, each its own data-k so the fit script never moves a block from one episode's page
  to another) → `render.js` → `f8-handbook-pages.pdf` (A4, 5 pages) + `f8-boxes.json` → `books/read/pages/p148-p152.webp`
  (1000 x 1416, as every page).
- `build_audio.py` (the book's own `audio.py`: Kokoro bm_george 0.98 / bf_isabella 1.06, en-gb; FluidR3 piano and GM
  harpsichord; PocketSphinx forced alignment for the phrase highlights, 0 lines not aligned) → `books/read/audio/F8/01-12*.mp3`
  + `f8-clips.json`.
- `insert.py` replaces 6c7fd6c's F8 entry and REG 148/149 with the new F8 and REG 148-152 in `books/read/index.html` and
  `index-preview.html`; the data blocks round-trip, so nothing else in either file changes.
- `learn_page.py` → `learn/f8-preview.html` (the five episodes named in the dialogue; "about nine minutes").
- `SOURCES.md`: every fact by episode (1.1 ... 5.7), the sources, and what was left out.
- `review-f8-episodes.md`: the fresh reviewer's report (no blocker; 12 fixes, all applied, see below).
- `t-play5.js`, `t-learn.js`: Chromium checks. The two-page build's files (`pages_old2.py`, `t-play.js`, `t-play2.js`,
  `review-f8.md`) are kept as history.

## Moving pictures (ideas for the moving-pictures job; not drawn)
1. Three strings side by side; a quill flicks past the first, a tangent rises and stays on the second, a hammer hits the
   third and drops back; the third string keeps shaking, louder or softer with the finger.
2. A Viennese key with its hammer riding on it; a knee presses a lever under the keyboard and the dampers lift off.
3. The keyboard stretches at both ends, 61 → 68 → 73 → 88 keys, in step with the bars of p. 150; a foot pedal slides in
   where the knee lever was.
4. A note repeated fast: the hammer of the double escapement catches and strikes again before the key comes all the way up;
   then a felt hammer and an iron frame drop into place.
5. Three pedals; the right one lifts every damper and the sound spreads and rings; a Préludes page turns to show its title
   at the end of the music.

## Fresh review (review-f8-episodes.md): applied
Pedal marking dated from the 1790s (not after 1810); "Chopin came to Paris as a young man" out (no source); the Pleyel
exchange asks only about the rooms; "damped very well" (the letter compares with Späth); the left pedal "on a grand" on the
page too; Clara's name question after the pianoforte line; "C. P. E. Bach, J. S. Bach's son"; "A harpsichord player cannot
make ..." on the page as in the audio; the home task without the pedal; "a singing legato tune, with the pedal"; the
escapement glossed ("lets the hammer fall straight back"); "one of the king's Silbermann pianos"; "Where is it now?" answered
with the museum first; episode 5 gains "pedal Debussy as he marks it". Not changed: the extra space under the headings on
pp. 149-151 is the Handbook fit script's own spreading (it fills the page, rule 6); a single word wraps in two table cells.

## Checks
- Pages: 5 A4 pages, every one looked at; fit scale 1.21 (p. 148) and 1.30; nothing over the foot, no page errors.
- Read & listen in Chromium (local server with range requests), `index.html#F8` at 1280 and `index-preview.html?embed=1#F8`
  at 412: 10 points in 7 clips: the caption phrase lit is the one said, the page turns to the episode's page (p. 148 ... 152,
  "n of 5"), no page errors, no sideways scroll. `learn/f8-preview.html` at 412 and 1280: noindex, nofollow, the frame
  opens on p. 148, no errors, no sideways scroll.
- Audio peaks 0.53-0.92. `check_read.py` on the Mac: see the commit's log line.

## For the Director
1. The five pages are 148-152, after the index, as a held addendum (6c7fd6c's question 1 stands: place them at the next
   Handbook rebuild with the January plan task).
2. 6c7fd6c's six old clips `books/read/audio/F8/01-the-pianos-story.mp3` … `06-try-it.mp3` are no longer used; they stay
   in the repo until her yes to delete them.
3. New sources beyond R33 (SOURCES.md table): the Met, the Berlin Musikinstrumenten-Museum guide sheets, C. P. E. Bach's
   Versuch (Wikisource) with Bilson / Traeger in *Harpsichord & fortepiano*, Mozart's letter (Projekt Gutenberg;
   fortepiano.eu for the English points), Beethoven-Haus Bonn, SJSU Beethoven Center, the Hungarian National Museum,
   the Morgan Library, Eigeldinger (Early Music), Henle prefaces. Rec. accept.
4. Episode 1 runs 2 min 34 s (three clips). Rec. keep (the Baroque good-to-know is her own point).

## Highlights, 15 Dec (Director's note 01:01; her 01:00 "이렇게 하이라이트 겹치는건 뭐지")
Cause: `lines` in f8-boxes.json come from a Range's client rects, which include the box of a block element inside the
region, so a mark held the whole block AND its lines (painted twice), and every phrase lit the whole block. Now
`words.js` reads the words of every block on the rendered pages (`f8-words.json`, one fragment per text block and line; its
re-measured `lines` equal f8-boxes.json, so the pages are the same), and `insert.py` gives each phrase (`sp`) a mark of only
the lines that say it (lines sharing two or more words and 40 % of their words with the phrase, in reading order, one run of
neighbouring lines; a heading line only when it touches that run; a table read across its cells; Clara's "Exactly." lights
her bubble; a phrase the page does not print lights nothing). Pictures keep one box. Only F8's `mk` changed in
books/read/index.html and index-preview.html (checked by parsing: every other chapter, REG and the rest of each file
identical). learn/f8-preview.html embeds index-preview.html and carries no marks itself (unchanged).
`_workspace/book-v3/check_read.py` section 9: no two rectangles of one mark overlap; on all 88 chapters it also found S3
(p. 78) and T2 (p. 41), fixed by `_workspace/read-overlaps-1215/fix.py`. `t-marks-1215.js`: real playback at 412 px, every F8
mark lit with its own boxes, none overlapping.
