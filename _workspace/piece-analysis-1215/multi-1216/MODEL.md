# The model piece analysis: piece by piece, then the whole (recipe, 16 Dec 2026)

Director's note 16 Dec 00:37; her words 15 Dec 23:30-23:35: seen AND heard ("보이고 들리게"); plain enough for a
7-year-old ("7살 아이들도 이해할 수 있게"); score + sound + picture together ("같이 있어서 이해도가 확 올라가는 거");
one piece in full detail first, then the others ("한 곡을 최대로 세세하게 ... 다른 곡에 적용"); small pieces, then the
whole ("조각조각 설명 ... 전체로 묶어서 보면 ... 곡을 바라보는 눈이"). Built first on Mozart K. 545/III:
`analysis/mozart-rondo-sonata-c-major-k545.html` (HELD). Bach BWV 906 and Chopin's Nouvelle Étude 1 follow this recipe next.

## 0. The whole at a glance, at the top (her 16 Dec 13:51, Director's note 13:52)
Right under the title and the one-line lead: one line ("This is the whole piece. We'll go through it piece by piece,
then put it back together."), a compact copy of the map (sections and piece boxes only: no keys row, no markers, no bar
numbers), and "▶ Listen to the whole piece first (m:ss)", which plays the whole and lights both maps. A tap on a box
goes to its piece. The big map (keys, markers, bar numbers, "What the whole shows") stays at the END: the payoff.
Order of the page: the whole at a glance → Listen with the Butler and Clara → Know your piece → the pieces → the whole
with new eyes. The storybook button is "▶ Listen with the Butler and Clara", so the two buttons are not both "first".

## 1. Type the notes from the edition the page shows (the sound is ours, checked bar by bar)
1. Write the whole piece in LilyPond, absolute pitches, `rondo/body.ly` (one line per system of the edition, with
   `\break` where the edition breaks, so the two can be laid side by side). Dynamics, slurs and staccato dots as printed:
   they become the playback's loudness and note lengths (`\articulate`).
2. Check it: `rondo/mkcmp.py` puts each system of the scan above our engraving of the same bars (`cmp00.png` …); go
   through every system by eye, zoom where unsure (score-pages + scores.py bar lines). An automatic notehead reader
   (the run's `/tmp/heads2.py`, kept as `tools/heads.py`) lists pitches per bar to cross-check; ledger-line notes and
   accidentals it gets wrong, so the eye and a fresh reviewer decide. Mozart: 4 readings fixed by the run, 3 by the
   reviewer (bar 29 left hand B-D; bar 35 D♯; bar 44 G♯), cresc. in bar 51 added.
3. `midi.ly` (with `\articulate`) → MIDI → `rondo/notes.json`: `[beat, length, midi, loudness 0-1, hand 0 right / 1 left]`,
   beats counted in the score's own beats (no repeats). The page and the audio both play this file with the site's
   piano samples (`audio/piano`), so every Listen sounds the same.

## 2. Cut the piece into small pieces (model_mozart.py PIECES)
- In order, each a phrase or a section (Mozart: 14), never more than about 16 beats unless the music is one gesture.
- For each: `s`, `e` (score beats), a plain title, `bars`, 2-4 `words` (plain), `more` (the adult fold, with source rows),
  `terms` (its chips). The page builds for each piece:
  - **the score, as ONE strip** (her 16 Dec 10:42, Director's note 10:44): one tile per bar, cut at the bar lines
    (`rows_for`), every tile of a piece at the same scale, so every staff is the same height; tiles touch, in bar order,
    no bar twice; a new line only where the edition's own system breaks (`.sb`); on a phone the tiles wrap at bar
    lines and never shrink (CSS `--s`: wide = min(0.9, 680 / the piece's longest system line), phone 0.76). Rows above
    and below a system end at the emptiest scan row between it and its neighbour (`valley`), so the next line's slurs
    and the last line's 'legato' stay out; the page's title, page number and plate line are kept out by tighter pads
    at a page's first and last system. The light and the moving line start after the clefs at a system's start
    (`CLEFW`). Checked by `t-strip.js` (every piece's bars = its heading, one scale, no gaps, breaks only at system
    breaks, one lit tile while playing) at 390 / 412 / 768 / 1280;
  - **▶ Listen** plays exactly those beats; the sounding bar lights on the score with a moving line;
  - **the picture** (a note roll: right hand coral, left hand navy, high is high, long is long) moves with the sound;
    on a phone a long piece's picture keeps 24 px a beat and scrolls with the moving line (`.rollw`);
  - **Slow** plays at 60 %;
  - the words, then "More detail", then the term chips.

## 3. Then the whole (SECTIONS, KEYSPANS, MOMENTS)
- One map, in the order you HEAR it (repeats unfolded): sections (A B A C A Coda), the pieces' numbers, the keys as
  colours, the big moments, bar numbers. "▶ Play the whole" lights the section and the piece as it goes and says "Home!"
  when the tune returns; a tap on the map jumps to that piece.
- One coral-bar line under it: what the whole shows (Mozart: the tune keeps coming home; the visits make it feel like home).

- **Pauses are heard**: a fermata gets its time (`HOLDS`, beat → extra beats; model.js `W` / `Wi` warp the clock for
  every Listen, card and the whole), and the Listen labels count it. Mozart: the rest under the pause in bar 52 lasts
  3 beats. The clock also allows for the device's output delay (`ctx.outputLatency`).
- **The map's words say what each row is**: boxes = the pieces; small numbers = bar numbers of the score; say how many
  bars the score has and how many you hear (Mozart: 73 and 81, bars 1-8 twice) and show bar 1 at both starts.

## 4. Plain words (claude/fun-rule-2026-12-15.md)
About 12 words a sentence, everyday words, one idea each; every music word a card on first use (chord and bar too); few
numbers; no new metaphors; the adult wording in the folds. Card = plain line first, "In this piece: bars …", "▶ Hear it
in the piece" (plays those bars), then the fuller line and the source under "More detail".

## 5. The audio (model_audio.py)
Three clips, ~1 minute each, Butler and Clara (book voices); the fun lives here: a hook, a guess game ("say home!"),
the pause before the return, 'play it wrong, then right' (all legato; left hand too loud), True or not?. Music inside the
clips is `notes.json` rendered with the same samples.

## 6. Checks before anyone sees it
`t-model.js` (Chromium 390 touch / 1280, real playback): noindex; no sideways scroll; no exam word; every excerpt
loads; each piece lights one bar and moves the picture; Stop; Slow is slower; the whole lights the parts and the repeat;
the map jumps; a card opens and plays its bars; every term has a card; Listen first shows its lines; no page errors or
failed requests. Then `t-strip.js` and `t-hold.js`. Then a fresh reviewer (review-4.md is the pass of 16 Dec): every bar against the edition, every fact against SOURCES.md, the page read as
a 7-year-old, and whether the whole view changes how the piece is seen (review-3.md).

## Build
Cloud workspace (LilyPond from PyPI `lilypond`, Kokoro + fluidsynth for the voices' chime, Pillow, ffmpeg):
`cd rondo && cat hdr.txt body.ly > rondo.ly && lilypond --png rondo.ly && lilypond midi.ly && python3 events.py midi.midi ev.json`
→ notes.json (see README §16 Dec model) · `python3 model_audio.py ../book-v3 <site>` · `python3 model_page.py <site>` ·
`node serve.js <site> 8765 & node t-model.js`.
make_pages.py now skips the pages in MODEL_PAGES (they have their own generator).

## For the next pieces (16 Dec: done for Bach and Chopin)
One module per piece: `model_mozart.py`, `model_bach.py`, `model_chopin.py`; `python3 model_page.py <site> model_<piece>`.
A module gives: SLUG, NOTES_FILE, BPB (crotchet beats a bar), PICK (beats before bar 1), TEMPO, SLOW, END, HEARD (the
score-beat segments in the order you hear them: repeats unfolded, e.g. Bach [(0,64),(0,64),(64,160),(64,160)]), HOLDS,
KEYS, SECTIONS, KEYSPANS (colour only keys a source or the notes name for sure; grey 'on the way' otherwise), MOMENTS
(a 4th field 'all' marks every heard occurrence), RULER (bar numbers), PIECES, KNOW, NEW_TERMS, KID / CARD_BARS /
CARD_WHERE (the cards' plain line, bars and place), PAGE (title, lead, button and map texts, questions, credit),
PRACTICE (the practice mode exists only for Mozart so far), ROLL_WRITTEN (draw written lengths when the sound is
pedalled, Chopin). The notes: `<piece>/body.ly` typed from the edition shown, every system laid beside the scan
(`<piece>/cmp*.png`), `<piece>/ENCODING.md` listing every uncertain reading; then a fresh reviewer per page
(review-bach-6.md, review-chopin-6.md).
**Own sources (her 16 Dec 14:16-14:20, claude/decision-piece-list-and-own-sources-2026-12-16.md):** new pieces get
score strips cut from OUR engraving (`<piece>/body.ly` → LilyPond SVG/PNG), checked against two public-domain sources,
not scans of an edition; the three model pages move to our engraving at their next polish.
