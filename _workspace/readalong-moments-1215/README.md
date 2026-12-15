# Read along + moments: The piano's story (F8) and Baroque 1 (15 Dec 2026)

Library, rooms run fired by the Director's note of 15 Dec 2026 10:47 (her "응" 10:47). The request (her 10:44), with a
screenshot of F8 p. 148: "하이라이트가 같이 읽어주는 느낌이면 더 좋을 것 같아 그때그때 필요한거 예제로 보여주는 것도 좋고".
Seen in that screenshot: the whole three-instrument picture was lit while only the harpsichord was spoken of, and the lit box
sat too low (the strings at the top were outside it). Everything stays HELD (Read & listen is noindex and unlinked;
learn/styles-baroque-1-preview.html is noindex, nofollow, linked from nowhere, not in the sitemap).

## Why the box sat too low
Read & listen draws a text mark ('hi') as a highlighter stroke: transparent over the top 30 % of the box. For a line of text that
looks right; for a picture it leaves the top third (the strings) unlit. Picture parts now use the framed box ('blk') that Read &
listen already draws for pictures, so nothing in the engine's mark drawing changed.

## (a) Read along
- `parts.js` measures each picture's parts on the rendered page (`f8.html`, `baroque-1.html`): every drawn SVG element goes
  to the part its own box centre falls in; a part's box is the union of its elements plus 7 viewBox units (strokes,
  arrowheads). `f8-parts.json`: p. 148 harpsichord / clavichord / piano; p. 150 the four key bars; p. 152 left / middle / right
  pedal. `b1-parts.json`: trill / mordent / turn in Bach's table.
- Text phrases: the rule of `_workspace/piano-story-1214/insert.py` (876ef5c), copied unchanged into `marks_lib.py`; on the
  current F8 data it reproduces every mark exactly (checked before any change). `words.js` is the F8 one, run on
  baroque-1.html too (`b1-words.json`); its F8 output is byte for byte `f8-words.json`.
- Added: the episode headings light when the Butler says "Episode three: the piano grows."; a phrase about a picture lights the
  one part it names; a piano line lights the part that sounds (harpsichord notes, the piano's soft / loud, Mozart's then
  Beethoven's top note, the right pedal); the fresh review's corrections (OVR in build_f8.py / build_b1.py: "The king gave him
  a theme", "no pedals yet", Clara's "What does the left one do?", "B, C, B, then on to C.", "Not true.", the B1 headings said
  aloud; three phrases that are not printed on the page now light nothing instead of a wrong line).
- Baroque 1's own player lost its coral outline round the whole block; it draws the same marks as Read & listen (marker for
  lines, framed box for a sign of the table), without vertical padding so neighbouring lines never paint twice.

## (b) Moments (`moments.js`)
A small card (cream, coral border, navy drawing) at the moment a phrase names something that can be shown, drawn every frame
from audio.currentTime, in time with the clip's OWN sound (nothing new is played; the audio files are unchanged). One idea per
card; the labels are the page's or the line's own words. Placed once per card, top or bottom of the page, away from the lines
lit during the moment and the block being read (`av`, from the data); made narrower if the space is small.

| Where | From (s) | Card | In time with |
|---|---|---|---|
| F8 clip 1 | 20.48 | Harpsichord · a quill plucks: the jack rises, the quill plucks, the string shakes; "gently or hard: much the same" | the 4 harpsichord notes |
| F8 clip 1 | 33.62 | Clavichord · a tangent pushes and stays: up against the string while the key is held; "very quiet" | "presses up ... stays there while you hold the key" |
| F8 clip 1 | 42.68 | Piano · a hammer strikes, falls back: soft / loud as said, then as heard | "soft.", "loud.", the two G4s (pp, ff) |
| F8 clip 2 | 36.48 | The same notes: detached, then legato (bars, low to high) | the 9 + 9 notes |
| F8 clip 6 | 16.53 | The top note of each keyboard: 88 keys, 61 keys: Mozart, 73 keys: Beethoven's Broadwood | F6, then C7 |
| F8 clip 6 | 44.59 | Three short notes: without the pedal, then with it (one time scale) | the 3 + 3 notes, pedal |
| F8 clip 8 | 9.8 | Double escapement: the same note repeated fast (hammer) | the 8 G4s |
| F8 clip 8 | 50.41 | A singing legato tune, with the pedal (pedal changes where the sound changes it) | the 10 notes |
| F8 clip 10 | 32.63 | With the right pedal down, notes ring on together | the 5 notes, pedal |
| B1 clip 1 | 11.33 | Bar 1: plain, then as Bach marked it (staff, letters, keys) | 11 + 13 notes |
| B1 clip 4 | 3.99 / 11.99 / 18.35 | The trill / mordent / turn: the sign on C, arrow, the notes | D C D C D C; C B C; D C B C |
| B1 clip 5 | 17.29 / 27.11 | Bar 1 plain, then with the trill; Bar 5: C, B, C quickly, then hold the C | the notes |
| B1 clip 7 | 28.89 | A trill on C: starting on D (with the sign), then on C (no sign) | 6 + 5 notes |

A note's letter appears only when it sounds. prefers-reduced-motion: the cards change state without moving.

## Files changed
- `books/read/index.html`, `books/read/index-preview.html`: F8's entry (mk and lens only) and the engine hook `drawMo`
  (two insertions). `prove_same.py`: every other chapter, REG and the rest of each file identical; F8's audio, words and times
  identical.
- `books/read/moments.js` (new; = this folder's moments.js).
- `learn/styles-baroque-1-preview.html` by `_workspace/period-styles/learn_page.py` (new optional arguments read.json and
  moments.js; without them it still writes the old page byte for byte).
- learn/f8-preview.html: unchanged (it embeds index-preview.html, so it shows all of this).

## Build
    node parts.js ../piano-story-1214/f8.html f8-parts.json; node parts.js ../period-styles/baroque-1.html b1-parts.json
    node words.js ../period-styles/baroque-1.html b1-words.json
    python3 build_f8.py ../../books/read --write; cp moments.js ../../books/read/moments.js   (stops if drawMo is already there)
    python3 build_b1.py ../period-styles b1-read.json
    (cd ../period-styles && python3 learn_page.py ../../learn clips.json baroque-1-boxes.json ../readalong-moments-1215/b1-read.json ../readalong-moments-1215/moments.js)

## Checks
`t-play-1215.js` (real playback, every clip of both, muted, rate 2, sampled every 0.2 s, at 412 and 1280): the lit boxes are the
ones the data asks for (F8 also their place), none overlapping, the card there exactly while its moment runs and named as the
data says, inside the page and not over a lit box; no page errors, no sideways scroll. `_workspace/book-v3/check_read.py` on the
Mac (all 88 chapters, sections 8 and 9). Screenshots looked at. A fresh reviewer read the data, code and 31 screenshots: no
blocker in sound or notes; its timing, placement, wrong-line and wording points applied (see the commit).
Not checked: a real phone, Safari, her ear.

## For the Director
1. In F8 the old coral frame and grey veil still mark the whole block being read (Read & listen's cue frame, all chapters),
   beside the new part box. Rec. keep for now (it is every chapter's look); or take it off for F8 alone.
2. The keyboard card draws an 88-key keyboard with the 61- and 73-key ranges (F1-F6, C1-C7, from the page's own bars); the
   low ends are not said aloud. Rec. keep.

## 15 Dec 13:17: the fun rewrite, one voice per sentence, versioned URLs (Director's note 13:17)
Her words: 13:15 "논레가토 레가토 발음할 때 사람이 바껴서 되게 어색한데 ... 버틀러랑 나눠져 있어"; 13:16 "유머는 어딨어??"; 13:17
"전체적으로 유머, 재미가 있어야해 교육적이지만 계속 듣고싶게". The model for claude/fun-rule-2026-12-15.md. All HELD.
- **Scripts** (`../piano-story-1214/build_audio.py`, `../period-styles/build_audio.py`, CLIPS): the same facts, told with
  banter (Clara cheeky or literal, the Butler dry with the last word), sound jokes (the harpsichord played gently and as hard
  as he dares: the same; the fast repeated note "Is it stuck?"), 'True or not?' as a game (Mozart and Cristofori's piano; the
  Minuet in G), the Scheibe story as a riddle (who wrote the unsigned letter? Scheibe, in his own magazine), running jokes
  (knees; "He did say always"), a hook in the first seconds of every clip. Every added line checked in SOURCES.md (F8: a
  table of the fun lines; Baroque 1: rows 15-17). Page text unchanged (pages stay as printed and balanced; Director question).
- **One voice** (`../piano-story-1214/onevoice.py`): non legato, legato, pianoforte, senza sordino, sostenuto, rubato,
  una corda are said by the speaker in his or her own voice with an Italian pronunciation in phonemes; no switch to the
  Italian voice inside a sentence. audio.py itself is unchanged (other chapters are not rebuilt).
- **Times**: F8 12 clips 662 s (11 min; was 519 s), Baroque 1 7 clips 332 s (5.5 min; was 271 s). PocketSphinx aligned
  every line (0 not aligned). `audio-lines.md` in both folders lists every line and time.
- **Highlights and moments**: build_f8.py / build_b1.py now name every rule by (clip, the start of the line's text) and take
  times from the clips and from the word times build_audio.py writes (`*-wordtimes.json`), so a new recording keeps them.
  build_f8.py may run again on a built index.html (the drawMo hook is checked, not added twice).
- **Cache**: every audio URL carries its file's md5 (`?v=` 8 hex; insert.py, period-styles/learn_page.py); learn/f8-preview.html's
  frame is `index-preview.html?embed=1&v=<md5 of index-preview.html>#F8` (learn_page.py computes it). moments.js unchanged (v=1215).
- **Fresh review** (scores and fixes in the commit's log line): 14 points; applied all but four lines that are also printed on
  the pages ("grew stronger", "pedal Debussy as he marks it", "a kind of shorthand", "famous"), kept to match the page.
- **Checks**: t-play-1215.js at 412 (rate 2): F8 1335 samples, B1 656, ALL OK, every moment seen; the five short marks the
  sampling skipped lit when played slowly from just before (seek check); prove_same: only F8 differs in both Read & listen
  files, REG and the rest identical; learn_page.py reproduced the old Baroque page byte for byte apart from the new ?v=;
  f8-preview and the Baroque page at 412 / 1280: no page errors, no sideways scroll. check_read.py on the Mac.
  Not checked: a real phone, Safari, her ear (the Italian vowels are written for the voice; she hears whether they land).
