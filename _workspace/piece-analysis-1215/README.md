# Piece analysis: three free sample pages, HELD (15 Dec 2026)

Library, rooms run fired with the Director's note of 15 Dec 16:55 (her 16:53 "아 곡 분석이 낫겠다!", 16:54, 16:55 "너무 좋다.").
Plan: claude/whole-plan-2026-12-14.md ("The name and the standard"); fun rule: claude/fun-rule-2026-12-15.md.

## Pages (all HELD: robots noindex, nofollow; not in sitemap.xml; no link from any page)
- `analysis/bach-fantasia-c-minor-bwv-906.html`: Bach: Fantasia in C minor BWV 906 — analysis, background and how to play it
- `analysis/mozart-rondo-sonata-c-major-k545.html`: Mozart: Rondo from Sonata in C K. 545 — …
- `analysis/chopin-nouvelle-etude-1-f-minor.html`: Chopin: Nouvelle Étude No. 1 in F minor — …
- Media: `analysis/media/<slug>/` (three storybook clips as mp3, `clips.json` with line times, the engraved examples as navy
  SVG and their sound as mp3).

Folder: `analysis/` at the site root rather than `printables/analysis/`: these are reading-and-listening pages, not
sheets to print (the printables viewer, PDF routing and card scripts do not apply), and the short address matches the
product name, "Piece analysis", and the words people search ("<piece> analysis").

## Each page (the 'Know your piece' standard)
Listen first (the Butler and Clara, three clips, 2-3 minutes; the line being said shown under the player) · 1 who, when,
where, why, with one true story in a tinted box · 2 the period and four things you can hear · 3 the plan: a strip that
lights part by part, a table with bar numbers, engraved examples with ▶ Listen, a moving picture (Bach: the crossing
hands; Chopin: three against four on a twelve-step grid; Mozart: the rondo strip) · 4 at the piano, and why · 5 every
term and sign in the piece · three likely questions with answer outlines · "Explain it in your own words" (the five
points) · Bach: a link to Styles through time, Baroque 1 (held). No exam board, exam, grade or series named (checked by
the test). GA4: `analysis_play` {clip}, `analysis_example` {ex}, `analysis_done`, each with `piece` and `held: true` while
the page is noindex.

## Build (cloud workspace; Python 3.12+, LilyPond 2.24+ from PyPI `lilypond`, Kokoro, FluidSynth + FluidR3_GM)
1. `engrave.py out` → examples (.svg navy, .midi). Notes typed by us from the public-domain scores in SOURCES.md.
2. `build_audio.py <book-v3 dir> out <site>/analysis` → clips (the book's audio.py voices; one voice per sentence with
   the Italian and French words in the speaker's own voice).
3. `make_pages.py out <site>/analysis` → the three pages. ONE generator: add a dict to pieces.py, examples to
   engrave.py, clips to scripts.py.
4. `node serve.js <site> 8765 & node t-analysis.js` → checks at 390 and 1280.

## Checked (15 Dec)
- Facts: SOURCES.md (34 rows + periods); bar numbers counted on the cited scores (rendered in her Chrome, read only) and
  computed by LilyPond from the Mutopia files (count-bars.txt).
- Fresh reviewer: review.md (6 blockers fixed, 9 points applied).
- t-analysis.js, cloud Chromium, all three pages at 390 (2x) and 1280: robots noindex, nofollow; no sideways scroll;
  every picture loads; no page errors; no failed request; no exam word; clip 1 plays and the shown line follows the
  audio (it reaches the example line); the example ▶ Listen plays and stops; the plan strip and the moving pictures move.
  ALL OK. Not checked: a real phone, Safari, her ear (the voices, the Italian words).

## For the Director
1. Folder `analysis/` (above). Rec. keep.
2. Titles use an em dash, as in the note (“… — analysis, background and how to play it”). Rec. keep.
3. The Chopin page does not say where it was written (no source read today). Rec. add with a source when the series grows.
4. Bach's dynamics: the page says the 1890 score prints none and asks the player to choose and explain. Rec. keep.
5. Storybook audio is a page-only player (not in Read & listen). Rec. as Baroque 1: move later if the series opens.

## 16 Dec 2026 (nightly, Director's note 15 Dec 23:29; her first principle 23:29: cut the reader's time to understanding)
Still HELD (noindex, nofollow; no sitemap line; no link). What changed on all three pages:
1. **The whole score on the page.** The public-domain scans (SOURCES.md: BGA 1890, Mozarts Werke 1878, Bote & Bock
   1880; IMSLP file, scan credit, "Public Domain") shown page by page as images (`analysis/media/<slug>/score-N.webp`),
   with our layer drawn over them: a bar number on every bar, the parts of the plan (coral tags), and every sign the
   page explains circled with the number of its card. Tap a circle: its card. Downloads: `score-<slug>.pdf` (title
   page naming edition, file, credit, licence; then the pages) and `score-<slug>-notes.pdf` (the pages with our
   numbers, and a list of them).
   - How the pages were made: the IMSLP PDFs could not be fetched from the cloud workspace or the Mac's shell (no
     network); they were opened in her Chrome on the IMSLP file host (read only), drawn with pdf.js at full width and
     captured as screenshots (1228 px wide, about 150 dpi), stitched (overlap checked: mean difference 0.0-1.9 of 255),
     grey levels 40-215 stretched to 0-255 → `score-pages/*.png`. Chopin pages deskewed 0.1° and 0.4° in make_scores.py.
   - Systems and bar lines: `tools/bars.py` (vertical runs through both staves), then checked on every system by eye
     (`tools/render_check.py` draws them) and by a fresh reviewer: every bar number right. Sign boxes measured on grid
     crops (`tools/grid.py`, `tools/multi.py`). All in `scores.py`.
2. **Whatever is named lights.** A bar link in the text ({a-b|...} in pieces.py) opens the bars cut from the score,
   lit; a term opens its card with the circled sign cut from the score. While Listen plays, each line that names a
   bar or a sign (pieces.LIGHTS, line by line) shows that bit of the score under the caption, and lights it on the
   full score. Only what is said lights.
3. **Every term and name a card** (`terms.py`, 84 cards): what it is, other name, metre / tempo / where it sits, a
   short sound with the site's piano samples (or the piece's own example), and the source in words. Numbered terms
   (circles) under "Every term and sign"; the rest under "Other signs on the score, names and words".
4. **The player**: one big "▶ Listen (2:22)" plays the three parts in a row; the parts below to jump; the caption
   only while playing.
5. **Calm template** (claude/decision-chapter-template-2026-12-15.md): two box styles (navy border; coral bar); one
   heading per section; examples and the moving picture folded; "Check yourself" (no "you may be asked"); the
   five-point tiles and the dashed own-words box gone (own words folded under Check yourself).
Fixes found on the scans: Mozart legato is in bar 8 (after the repeat) and bar 60, not 9 / 61; Bach's left hand takes
the treble clef from the last beat of bar 28 (not 29); the bracketed accidentals stand under the signs. SOURCES.md
rows M6, M7, B12, B13 corrected; licence lines added to the Scores table.
Build: `python3 make_scores.py score-pages <site>/analysis` then `python3 make_pages.py - <site>/analysis`
(Python 3.10+, Pillow, reportlab). The audio and the engraved examples are unchanged (no rebuild of clips).
Checks: `node serve.js <site> 8765 & node t-score.js && node t-lights.js` (cloud Chromium 390 touch / 412 / 1280):
noindex, no sideways scroll, no exam word, every spot drawn, every term link has a card and every bar link real bars,
a circle opens its card with a picture, a card's sound plays, a bar link opens its picture, Listen shows the caption,
every lit audio line shows its picture: ALL OK. The generator from this folder rebuilds the site files byte for byte.
Fresh reviewer: review-2.md. Not checked: Safari, a real phone, her ear.

### For the Director (16 Dec)
1. Score images come from screenshots of IMSLP's PD scans at about 150 dpi (no direct download was possible from the
   run). Readable at 1280 and in the cut-outs; at 390 the page is 760 px wide in a sideways scroller ("Swipe sideways").
   Rec. keep; a sharper set (300 dpi) needs the PDFs downloaded once on her Mac (her yes for a folder or a download).
2. The hook trill card says Bach's table plays a trill with a hook from below as B C D C D C (Doppelt-Cadence, from
   CCARH's transcription of the realisation); the BGA engraving's hook reads as "from below". Rec. her eye on bar 1.
3. Not every printed mark has a circle: fingering, tenuto, accents, hairpins, slurs and ties, clef changes, sf have
   cards (Other signs) but no circles, so the score stays calm. Rec. keep.
4. The Chopin IMSLP credit is copied as IMSLP prints it (Feldmahler, 2006/2/20, beside index #534803). Rec. keep.
5. The audio still says "The loudest, most restless part" for bar 41 (the card now says "the start of"). Rec. leave the
   audio until the next re-voicing.

## 16 Dec 2026 (nightly, Director's note 16 Dec 00:37): THE MODEL, on the Mozart page
The Mozart page is rebuilt as the model piece analysis (recipe: MODEL.md; generator model_page.py + model.js +
model_mozart.py + model_audio.py; notes rondo/). Still HELD (noindex, nofollow; no sitemap line; no link).
- Piece by piece: 14 pieces, each with its bars cut from the 1878 scan, ▶ Listen (exactly those bars, lit on the score
  with a moving line), a moving note picture (right hand coral, left hand navy), Slow (60 %), plain words, More detail, chips.
- The whole: a map in the order you hear it (A A B A C A Coda; the pieces; keys as colours; Repeat, f, sfp, Pause; bar
  numbers); ▶ Play the whole Rondo (1:33) lights it and says "Home!" when the tune returns; tap to jump.
- Sound: every note typed by us from the 1878 edition (rondo/body.ly), checked bar by bar (MODEL.md §1, SOURCES M9),
  played with the site's piano samples; tempo 104 (Allegretto, no number printed).
- Storybook audio re-recorded in plain words under the fun rule (model/01-03, 3:06): the 'say home!' game, the pause,
  play it wrong then right, True or not?.
- Know your piece: five points, plain, each with a More detail fold. Cards: plain line first (chord and bar added).
- Chopin page: bar 9's grid fixed (the right hand starts with a REST: an empty dashed circle; the two halves drawn
  separately; caption and card made true). The Bach page is not changed; note: page.js's grid loop now counts the cells
  (an inert change for Bach, which has no grid), so Bach's HTML will differ by that line at its next rebuild.
- make_pages.py skips the Mozart page (MODEL_PAGES).
- Checks: t-model.js 390 (touch) / 1280 ALL OK (real playback); Chopin grid at 390 / 1280, no errors; fresh reviewer
  review-3.md (2 note readings, 1 missing cresc., 3 text errors, 7-year-old lines, whole view) all fixed.
- Not checked: Safari, a real phone, her ear (the samples, the voices).
### For the Director (16 Dec model)
1. Tempo 104 crotchets a minute for Allegretto (no number printed). Rec. keep; or 96 if it sounds hurried to her ear.
2. The storybook clips are a page player only (as before). Rec. keep.
3. The old Mozart page's numbered circles on the whole score are gone from this page (the score is shown piece by piece;
   the whole score is in the downloads). Rec. keep for the model; Bach and Chopin get the same when they follow.
4. Bar 35's last note: the 1878 score prints no accidental, so by the rule it is D♯ (we play D♯); many modern editions
   print D natural. Rec. follow the edition shown, as built.

## Clair de lune (16 Dec)
Library room, nightly rooms run fired by the Director (her yes 16 Dec 16:20-16:21, "리듬설명도 곁들면 좋을 듯. 리듬이 어렵게 보일 수
있으니"). Debussy, Clair de lune, on THE MODEL. HELD: robots noindex, nofollow; no link from any page; not in sitemap.xml; GA
events carry held: true (same events as the Mozart page, plus model_rhythm_play).
- Pages: `analysis/debussy-clair-de-lune.html`, `analysis/debussy-clair-de-lune-practice.html`; media
  `analysis/media/debussy-clair-de-lune/model/` (one webp tile per bar, the three clips, clips.json).
- Generator (NEW files; the Mozart generator is not touched, its pages rebuild byte for byte): `model_debussy.py` (the
  piece: PIECES with one goal each, PHRASES, SECTIONS, KEYSPANS, MOMENTS, RHYTHM_PARTS, KNOW, cards), `debussy_page.py`,
  `debussy.js` (engine: piano samples, sustain pedal, rubato clock; the line follows the engraving's note columns; the
  rhythm grids), `debussy_practice.py` + `debussy-practice.js` (from practice.js: phrases, joins, loop, 60/80/100 % of a
  STEADY count, with the pedal), `debussy_audio.py` (three clips, gap table GAP, respelling table RESPELL),
  `t-debussy.js`, `t-rhythm.js`, `debussy/tools/` (engrave.py + logx.ly: LilyPond logs every bar line and note column
  after line breaking, so tiles are cut at our own bar lines; pics.js; contact.py; midi_notes.py).
- Score data: `debussy/score/` = part A's folder (clair.ly, clair-fromont-breaks.ly = the Fromont system breaks the page
  uses, notes.json, pedal.json, tempo.json, tempo-steady.json, rhythm.json, counting.md, sources-*.md, pedal.md, tempo.md,
  check-*.md, scans). `debussy/prov/` = part B's provisional set (from the Mutopia encoding), used only if score/ lacks its data files.
- Build (cloud: Python 3.13, LilyPond 2.25, Kokoro, ffmpeg, Chromium):
  `python3 debussy_audio.py ../book-v3 <site>` · `python3 debussy_page.py <site>` (engraves into
  debussy/eng-score/ the first time; PB_REENGRAVE=1 to redo) · `python3 debussy_practice.py <site>` ·
  `node serve.js <site> 8765 & node t-debussy.js && node t-rhythm.js` · `node debussy/tools/pics.js <out>`.
- Rhythm layer, placed after Listen first and before the pieces (the very first piece is the floating, tied rhythm:
  the reader needs the 9/8 count before meeting it): 1 three big beats of three (bar 20), 2 the floating tune (bars 1-2),
  3 two in the time of three (bar 3), 4 the flowing arpeggios (bars 27-28); spans from rhythm.json; Slow (steady, 60 %), As
  written (steady 42), With rubato (tempo.json); a quiet tick on each big beat; the count words under the cells
  (counting.md: the Handbook's "1 & a" extended to 9/8, "and" halfway in a duplet; marked on the page as a suggestion).
### For the Director (Clair de lune)
1. Count words "1 & a, 2 & a, 3 & a" for 9/8: the Handbook prints them for 6/8 (p. 52); part A marks the 9/8 extension
   a proposal for her yes. Six-cell grids (duplets, arpeggios) show the same words on every other cell, nothing new.
2. Sections are our reading (SOURCES D8): A 1-14, A′ 15-26, B 27-42, C 43-50, A 51-65 (59-62 nearly = 9-12), coda 66-72
   (the brief's guess was A 51-58, coda 59-72). Rec. keep; a cited analysis could confirm.
3. Speed 42 big beats a minute with rubato, and the pedalling, are ours (no metronome, no pedal marks in 1905); the
   engraving marks the pedal "our suggestion". Practice plays a steady count.
4. "con sordina": the card gives the literal meaning (with the mute) and says what Debussy wanted is not known from our
   sources (many pianists use the soft pedal).

### Fresh review (review-cdl.md, 16 Dec evening): what changed
- Fixed: B1 piece 3 (bar 9: deep D♭ bass on the downbeat, the opening thirds at bar 1's height from beat 2; retitled "The first
  tune, fuller"); B2 piece 11, the card and the legend (four sharps = C♯ minor or E major; a real new key, no "only the spelling");
  P1 floating wording on piece 1 and Rhythm 2 (only the first notes start off the beat and are tied over; later ones start on a
  beat); P2 Rhythm 3 "Two in the time of three" (first note on the beat, the second halfway); P3/P4 count words per grid, the
  duplet's second note says "and" (counting.md proposal), and the page says "Suggested count (her yes pending)"; P5 duplet card
  (bars 3, 8, 13-18 ...; 19/21/23 are 6-note groups in Fromont) and piece 5/6 wording; P6 "began the set about 1890"; P7 one
  rolled chord at the end; P8 key-signature card; P9 clip 2's wrong-way demo now puts every note of bars 1-2 on a big beat, struck
  again on each beat, nothing after the excerpt, and the lines are true ("the first notes", "the beat hardly lands"); P10 tempo.json
  now has give-and-take inside every two-bar phrase (tools/make_tempo.py SWAY), so With rubato differs audibly in all four grids
  (t-rhythm.js measures up to 170-400 ms per beat); P11 legato pedalling (tools/pedal.py: lift at the new bass, down 1/12 beat
  later; pedal.md); P12 engraving: b24 slur on the right hand, b51 left-hand rests (no hidden note), b19 "peu à peu cresc. et
  animé", b42 plain "dim.", pedal label from bar 1 (A's tools/make_clair.py + build_ly.py, build_all.sh rebuilt, check_notes:
  72/72 bars, 1493 = 1493); P13 the lit bar scrolls into view while a piece plays; P14 the Analysis/Practice switch is no longer
  sticky; P15 map labels fit at 390; P16 the moving line spans the staves only (clear of the pedal bracket and label); P17 clip 1
  keeps to moonlight (Verlaine line and the invented intro gone; the soft example is now bars 51-52, ppp).
- Not changed, for the Director: P12 b72 rest and b51 right-hand rest: our engraving writes a dotted-crotchet rest where
  Fromont prints crotchet + quaver rest (same length; consistent with our bars 52-58). The clef changes at b6/b24 are placed
  by LilyPond at the left hand's next note (display only, no sound change). Taste items left: the grids at 390 start scrolled
  to the left (they follow the light once playing); Rhythm 1 draws the held bass under the chord blocks.
- Checks after the fixes: t-debussy.js ALL OK (adds: lit bar on screen, line on the staves, switch not sticky, map labels whole),
  t-rhythm.js ALL OK (adds: With rubato differs from As written), Mozart pages rebuilt byte for byte from the untouched generator.

## 19 Dec 2026, morning: every page on MODEL.md section 9
One map at the top, two pages (Hot Cross Buns one), playback by the signs, the beat you can see, words that open on the spot. New shared folder `onepage/`.
t-strip.js, t-lights.js and t-rhythm.js still apply to the long pages; the other t-*.js files look for the old map and chips: use onepage/t-long.js.
Fresh review: review-19dec.md (2 blockers, both the Rondo's loudness: fixed with rondo/dynamics.py; points 1-11 fixed, 12 left: a half bar alone on its line). Not reviewed a second time.
Left for later: the Rondo's three Butler and Clara clips were made before this loudness fix (model_audio.py needs the voices); a real phone and an ear have not checked the pages.
