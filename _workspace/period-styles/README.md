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

## 15 Dec 17:06: version B, the bold version (Director's note 17:06; her 17:05 "좀 더 재밌었으면 좋겠는데 어떻게 하면 좋을까?", 17:06 "B")
HELD like A. The structure changes, not only the jokes (claude/fun-rule-2026-12-15.md):
- A riddle opens the episode ("In 1737, someone wrote in a magazine that Bach's music hid its own beauty ... someone who wrote a
  letter to his own magazine, without signing it") and is answered in the last clip (Scheibe).
- More sound than talk: 24 sound examples (A: 10), short lines; 11 clips, 25-59 s, 468 s (about 8 minutes; A 332 s).
- 'Play it wrong', each then right, said only against Bach's table: the trill from its main note, the mordent upside down, the
  turn backwards, bar 1 under a held pedal ("It sounds like soup!").
- Guess games with a count (which one had extra notes; Friedemann's age; up or down; right or wrong; true or not).
- Characters: Clara cheeky, literal, honest ("That's not a trill. That's a yawn!", "I'm basically Bach"); the Butler's dramatic
  pause spoilt ("Thirteen! I counted.", "I had not reached one.") until the riddle's answer ("That was a good pause." "Thank you,
  Clara."); cliffhanger: "Petzold's minuet came from a suite." "What's a suite?" "That is episode two."
- Every term said by the Butler in his own voice (onevoice.py); dance names are not said.
Files: `clips_b.txt` (the script), `build_audio_b.py` (= build_audio.py with the B script) → `learn/styles/baroque-1/b/*.mp3`,
`clips-b.json`, `clips-b-wordtimes.json`, `audio-lines-b.md`; `../readalong-moments-1215/build_b1b.py` → `b1b-read.json` (marks and
11 moment cards, one a roll with the pedal line); `learn_page.py` with two more arguments writes both versions into the page
with a small "Version A / B" switch above the player, B by default (GA events carry version; a switch sends version_pick).
A's files are untouched; with A's five arguments learn_page.py still writes the old page byte for byte (checked).
Build: `python3 build_audio_b.py ../book-v3 ../../learn/styles/baroque-1/b clips-b.json`;
`(cd ../readalong-moments-1215 && python3 build_b1b.py ../period-styles b1b-read.json)`;
`python3 learn_page.py ../../learn clips.json baroque-1-boxes.json ../readalong-moments-1215/b1-read.json ../readalong-moments-1215/moments.js clips-b.json ../readalong-moments-1215/b1b-read.json`.
Checks: t-play-ab.js (t-play-1215.js + VER=A presses the A switch) real playback of every clip at 412 and 1280 (B) and 412 (A
through the switch); fresh reviewer: first pass 4 / 4.5 (listen / facts), fixes applied, second pass 4.5 / 5, its two wording nits
applied ("famous" and "the wrong way" off the pedal demo). Not checked: a real phone, Safari, her ear.
For the Director: (1) "Bar five" (27 s) and "True or not?" (25 s) are under the 30 s the note asked; kept apart (one idea
each). (2) The printed pages are A's (they still say "thick counterpoint" and "famous"); B's audio does not. (3) A second
pause in the cliffhanger right after the payoff: kept as the closing joke (reviewer: optional cut).

## 15 Dec 23:08: the bars as music, sharper signs, no examiner (Director's note 23:08)
Her words, listening to version B: "이게 바 5 이렇게 하는데 어딜 봐야 하는지 예제가 없네 악보를 넣던지 해야 할 듯. 그리고 트릴 더 뾰족하게
다시 그려야 할 듯. 아 그리고 시험관이 이렇게 물어볼거야 이건 빼줘." HELD as before.
- **Bars 1 and 5 engraved** (`engrave_bars.py` → `bars/bar1.svg`, `bars/bar5.svg`, LilyPond 2.24, grand staff, bar number shown,
  the sign and its note in coral). Notes read from the Bach-Gesellschaft edition, vol. 3 (Leipzig: Breitkopf und Härtel, 1853),
  p. 1 (IMSLP #00747, read in her Chrome 15 Dec 2026, read only), and checked against the Mutopia Project encoding of the same
  edition (SOURCES row MUT): bar 1 RH r16 C4 D E F D E C G4 C5 B4 (short trill) C5, LH r2 r16 C3 D E F D E C; bar 5 RH A4 D4
  C5. (mordent) D5 B4 A4 G4 F#4 E4 G4 F#4 A4, LH C4 (tied from bar 4) D3 E F# G E F# D G3 B2 C3 D3. Every pitch, rhythm and sign the same in both.
  On p. 2 under the worked-examples table (ids sc1, sc5), with a caption naming the edition.
- **Read along**: every line read from a worked example (cue ex1 / ex5) lights its engraved bar on p. 2 the whole line long
  (A and B); every moment card about bar 1 or bar 5 shows the engraved bar above its notes (moments.js `L.sc`), and B's
  "Bar five" card now starts at "Bar five." (was "I said:"), so the bar is in front of her the moment the Butler names it.
- **The signs**: the soft waves are replaced by the engraved music-font shapes (LilyPond's Feta scripts.prallprall for the
  trill, scripts.mordent, scripts.turn; `bars/feta-ornaments.json`), pointed zigzags like the signs in Bach's table; the same
  shapes on p. 1, in the moment cards and in the engraved bars. books/read/moments.js (F8) is not touched (it draws no signs).
- **No examiner**: "An examiner might ask" is out of p. 2 and the Learn page; the Butler's examiner sentence is cut out of A
  clip 7 (11.84 s) and B clip 10 (12.17 s) by `cut_examiner.py` at its word times (no re-voicing; the pause before the cut kept,
  10 ms crossfade); later times moved up; A 332 → 320 s, B 468 → 455 s. The questions are kept in `viva-questions.md`.
  "Say it in your own words" stays.
- Rebuilt: pages (fit 1.15 / 1.12), page-1/2.webp, both PDFs, b1-parts.json, b1-words.json, b1-read.json, b1b-read.json, the page.
  One rule changed with the new line breaks: "He meant Bach" → "He meant" (the words now break after "meant").
- Checks: t-play-ab.js real playback, B at 412 and 1280, A at 412 (rate 2): ALL OK (878 / 881 / 623 samples; every moment seen;
  one short mark each in B clip 8 and A clip 5 skipped by the sampling, as before); no page errors, no sideways scroll; the
  bar 5 moment and the trill card looked at (412, 1280). Not checked: a real phone, Safari, her ear at the two joins.
