# The piano's story (F8): a new Handbook chapter, its Read & listen audio and a held Learn preview

Library, rooms run fired by the Director's note of 14 Dec 2026 13:57 (her 13:54-13:55: "음악역사 피아노역사 잘 정돈해서
재밌게 설명하는 거? 내 말은 핸드북 오디오 말하는 건데", "만들면 되는 거 아닌가"). Everything is HELD: Read & listen is
noindex and unlinked; `learn/f8-preview.html` is noindex, nofollow, linked from nowhere, not in the sitemap. The January
print set and the whole Handbook PDF are not touched.

## What was made
- **Two Handbook pages, 148 and 149**, in the Handbook's own look: the head (CSS and fonts) and the fit script are the
  Part VIII source's own (`_workspace/src-2026-11-25d.tgz`: `hr/shape-pilot.pre-rooms.html`), the room tag as on p. 124.
  p. 148: the keyboard family (plucks / pushes / strikes), a picture and a table, the first piano (Cristofori, Florence,
  about 1700; pianoforte = a harpsichord with soft and loud; three survive). p. 149: how the piano grew (keys 61 → 85 → 88,
  hand stop → knee lever → pedals, double escapement, felt, iron frame), why it matters for Mozart, a trap, links.
  `pages.py` writes `f8.html`; `render.js` prints `f8-handbook-pages.pdf` (A4) and measures every block for the marks;
  `pdftoppm -scale-to-x 1000 -scale-to-y 1416` gives `books/read/pages/p148.webp`, `p149.webp` (the size of every page).
- **Read & listen chapter F8** (6 clips, about 4 min: the piano's story, the first piano, an example with a pause, how the
  piano grew, why it matters, try it), storybook style: Clara's one mistake (Mozart and Cristofori's piano), "Your little
  task for next time". `build_audio.py` uses the book's own `_workspace/book-v3/audio.py` (Kokoro: the Butler bm_george
  0.98, Clara bf_isabella 1.06, en-gb; render()'s opening chime, 0.55 s between lines; FluidSynth FluidR3 piano). Sounds:
  a harpsichord (FluidR3 GM program 6), a piano note soft then loud, three short notes without and with the pedal, a fast
  repeated note. Phrase highlights (`sp`) by forced alignment as `_workspace/readalong-1212` (PocketSphinx; first phrase
  from the line's start, later ones 0.08 s before the word): 40 phrase starts, 39 start on a silence-to-speech edge, one
  ("The harpsichord plucks:") 0.15 s before its word. Page marks (`mk`) and regions (`REG` 148, 149) from the measured
  boxes. `insert.py` puts F8 after F7 in `books/read/index.html` and `index-preview.html`; it checks that the files'
  data round-trip and that nothing else changes (checked: everything but F8 and REG 148/149 byte-identical).
- **Learn preview** `learn/f8-preview.html` (`learn_page.py`): made from `learn/s1-preview.html`'s own head, header and
  script, because the Learn generator's inputs are not in the repo (see the 14 Dec log); the dialogue, then the chapter
  in `index-preview.html?embed=1#F8`. No locked card `learn/f8.html`, no entry on `learn/index.html`.

## Facts
Every fact with its source: `SOURCES.md`. Facts from research33-2-piano.md where it has them; the keyboard family, the
first piano's year and name come from The Met (marked NEW SOURCE). Left out: "the singing tone" (no source in R33).

## Checks
- `check_read.py` (on the Mac, the whole folder): see the commit's log line.
- Fresh reviewer (`review-f8.md`): no blocker; 6 fixes, all applied (1700 → about 1700 with the note's year credited;
  "by Mozart's time"; the clavichord "presses", not "strikes"; one Clara mistake only; Clara's line tied to the lead;
  room tag size and the gap above "Why it matters"), and notes applied (Germany on the knee lever; the task wording;
  the Trap line).
- Chromium (`t-play2.js`, `t-learn.js`; a local server with range requests): index.html#F8 at 1280 and
  index-preview.html?embed=1#F8 at 390, clips 1, 2, 4, 5 sampled: the caption phrase lit is the one being said, the page
  turns to p. 149 for clips 4-5, no page errors, no sideways scroll; learn/f8-preview.html at 390 / 1280: robots
  noindex, nofollow, the frame opens on p. 148, no errors, no sideways scroll.
- Audio: peaks ≤ 0.98 (clip 1 scaled 0.92 for one TTS peak); the pedal example rings about 2.5 s, the dry one stops.

## For the Director
1. **Where the chapter goes in the book.** Put right after F7 (p. 125), it would move every page from p. 126 on (Part IX,
   Part X, the glossary and index; their Read & listen page images; Learn's print PDFs; the January print set). So the
   two pages carry the numbers 148-149, after the index, as a held addendum, with the kicker "Part VIII · 8". Rec.: keep
   so; place them for real at the next Handbook rebuild, agreed with the January plan task (with pp. 9, 36, 75).
2. **F7's last clip says "And that is the end of Part Eight"**, and the Part VIII opener (p. 114, O8) lists seven
   chapters. Rec.: change both only at that rebuild.
3. **New sources** beyond research33-2 (The Met: the Cristofori essay, the clavichord object, "Inventing the piano").
   Rec.: accept (the same museum R33 already uses).
4. **Room tag "The Attic"** (where The Piano's Story lives in the app). Rec.: keep.
5. **No Workbook page and no "Practise it" line.** Rec.: none until she has looked.
