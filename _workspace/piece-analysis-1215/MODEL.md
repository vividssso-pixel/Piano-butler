# The model piece analysis: piece by piece, then the whole (recipe, 16 Dec 2026)

Director's note 16 Dec 00:37; her words 15 Dec 23:30-23:35: seen AND heard ("보이고 들리게"); plain enough for a
7-year-old ("7살 아이들도 이해할 수 있게"); score + sound + picture together ("같이 있어서 이해도가 확 올라가는 거");
one piece in full detail first, then the others ("한 곡을 최대로 세세하게 ... 다른 곡에 적용"); small pieces, then the
whole ("조각조각 설명 ... 전체로 묶어서 보면 ... 곡을 바라보는 눈이"). Built first on Mozart K. 545/III:
`analysis/mozart-rondo-sonata-c-major-k545.html` (HELD). Next on this recipe (her 16 Dec 14:16-14:20, claude/decision-piece-list-and-own-sources-2026-12-16.md): Chopin's Nocturne Op. 9 No. 2 and Für Elise, famous pieces first, our own engraving and sound. Bach BWV 906 and Chopin's Nouvelle Étude 1 are NOT to be rebuilt.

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
  `terms` (each must be a link in its words: the build stops if one is not). The page builds for each piece:
  - **the score, as ONE strip** (her 16 Dec 10:42, Director's note 10:44): one tile per bar, cut at the bar lines
    (`rows_for`), every tile of a piece at the same scale, so every staff is the same height; tiles touch, in bar order,
    no bar twice; a new line only where the edition's own system breaks (`.sb`); on a phone the tiles wrap at bar
    lines and never shrink (CSS `--s`: wide = min(0.9, 680 / the piece's longest system line), phone 0.76). Rows above
    and below a system end at the emptiest scan row between it and its neighbour (`valley`), so the next line's slurs
    and the last line's 'legato' stay out; the page's title, page number and plate line are kept out by tighter pads
    at a page's first and last system. The light and the moving line start after the clefs at a system's start
    (`CLEFW`). Checked by `t-strip.js` (every piece's bars = its heading, one scale, no gaps, breaks only at system
    breaks, one lit tile while playing) at 390 / 412 / 768 / 1280;
  - **a strip holds exactly the chunk's own notes** (Director's note 16 Dec 15:03; her 13:53 "엇 다음것에 붙어있네"): where a
    chunk starts or ends inside a bar (an upbeat, a phrase that lands on beat 1), the bar is cut on the scan between
    beat 1's last notes and beat 2's first, at the emptiest column (staff lines only), so a clef change, an accidental or
    a repeat sign stays with its beat. `tools/beatx.py` → `rondo/beatx.json`: noteheads (tools/heads.py) grouped into
    columns and matched to the bar's onsets in notes.json; where they do not match, the gap nearest the middle; then
    EVERY cut bar looked at on a contact sheet (bar, cut line) and the wrong ones set by eye in OVERRIDE (Mozart: bars 5,
    29, and 64, whose beat 2 opens with the left hand's bass clef). The piece's last bar stays whole;
  - **▶ Listen** plays exactly those beats; the sounding bar lights on the score with a moving line;
  - **tap a bar on the score** and the sound plays from that bar at once, also while playing (the old sound stops, the
    light follows; touch and mouse; her 14:21 "구간 클릭하면 바로 안넘어가네");
  - **the picture** (a note roll: right hand coral, left hand navy, high is high, long is long) moves with the sound;
    on a phone a long piece's picture keeps 24 px a beat and scrolls with the moving line (`.rollw`);
  - **Slow** plays at 60 %;
  - the words, then "More detail". The beat box stands on the score (section 10).

## 3. Then the whole (SECTIONS, KEYSPANS, MOMENTS)
- **One map only, at the top, right under the title** (her 19 Dec 2026; section 9). It runs in the order you HEAR (repeats unfolded): the parts
  (A B A C A Coda) as blocks that wrap on a phone, the pieces' numbers, the keys as colours with their names, the big moments, the first bar of each piece.
  "▶ Play the whole" under it lights the part and the piece as it goes and says "Home!" when the tune returns; a tap on a letter or a number plays it in place (section 10);
  while the whole plays, a tap jumps the sound there (the repeat counted).
- At the end of the page: what the whole shows (Mozart: the tune keeps coming home; the visits make it feel like home).

- **Pauses are heard**: a fermata gets its time (`HOLDS`, beat → extra beats; model.js `W` / `Wi` warp the clock for
  every Listen, card and the whole), and the Listen labels count it. Mozart: the rest under the pause in bar 52 lasts
  3 beats. The clock also allows for the device's output delay (`ctx.outputLatency`).
- **The map's words say what each row is**: boxes = the pieces; small numbers = bar numbers of the score; say how many
  bars the score has and how many you hear (Mozart: 73 and 81, bars 1-8 twice) and show bar 1 at both starts.

## 3b. Practice mode, in PHRASES (model_practice.py + practice.js; Director's note 16 Dec 15:03)
- The practice chunks are `PHRASES` in model_<piece>.py, not the analysis's pieces: one whole phrase each, from its
  first note (an upbeat belongs to the phrase it leads into) to its cadence, read from notes.json (Mozart: 18; the
  returns of A and the coda split into their phrases; a piece's first phrase keeps the piece's id so "Practise this
  piece" links land). Strip, picture and sound hold exactly the phrase's notes (the cut above).
- A join after each phrase: one bar's worth each side, cut the same way.
- Tap a bar on the score: plays from there at once (Loop then starts again from the phrase's start).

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
failed requests. Then `t-strip.js`, `t-hold.js`, `t-practice.js` and `t-phrase.js` (every chunk's strip = its own beats, picture = its own
notes; tap to jump while stopped and while playing, practice and analysis; the whole map jumps while playing; the top map
under the title, a box goes to its piece; 390 touch / 1280 mouse). Then a fresh reviewer (review-4.md is the pass of 16 Dec): every bar against the edition, every fact against SOURCES.md, the page read as
a 7-year-old, and whether the whole view changes how the piece is seen (review-3.md).

## 7. Standing rules (her 16 Dec 19:20-20:59, run of 21:01, on Clair de lune)
- **The standard page order.** 1) title, the one map with ▶ Play the whole, ▶ Listen first; 2) Know your piece; 3) the pieces, with
  a small box "How to count" (one to three lines) at the top, no Rhythm section (section 13); 4) "What the whole shows" and a second ▶ Play the whole (it lights the top map); practice is its own page. Then Every word (folded), Check yourself, the score and
  sound fold, and **Sources** at the foot.
- **Two independent read-throughs against the source before she sees a page.** Two fresh reviewers who did not type
  the notes each read the scans bar by bar against our engraving (every bar, both hands, accidentals, ties, rests,
  markings, clef changes, 8va), one front to back, one back to front; every difference is checked on a second
  public-domain edition before it is changed. Their reports stay next to the run (Clair de lune:
  `_workspace/clair-de-lune-fixes-1216/proof-A.md`, `proof-B.md`). Example: bar 22's low octave is C (Fromont 1905
  and Schirmer agree); ours had A♭ until 16 Dec.
- **Ties: one note-on.** A tied note is struck once and held for the whole tied length; a slur never re-strikes; a
  repeated note without a tie is struck again. The picture draws a tied note as one long bar. The rule lives in the
  data (`debussy/score/tools/make_notes.py` step 2b folds tie chains read from LilyPond's own Tie grobs,
  `tools/ties.ly` + `tools/ties.py`), so every Listen, practice loop and clip gets it.
  Check: `python3 tools/tie_check.py <score.ly> <notes.json> <beat length in whole notes: Clair de lune 0.375, Mozart 0.25> [offset] [label]` lists every tie
  and fails on a second note-on (Clair de lune 115 tied notes, Mozart Rondo none: both OK).
- **Rolled chords.** Every chord with a wavy line sounds rolled, bottom to top, quickly (`ROLL_STEP` 0.04 beats a note;
  `n[5]` is the note's offset, `ON(n)` its sounding start in the page and practice engines, so its keys light one after
  another). The rolls are read from LilyPond's Arpeggio grobs (`tools/arpeggios.ly`, `tools/rolls_of.py`), never typed
  by hand, and checked against the scan (Clair de lune: bars 25-26 both hands, 55 and 57 left hand, 72 both hands).
  The term card's plain line: "A wavy line before a chord means: play its notes one after another, very fast, from
  the bottom up (arpeggiato)."
- **Counting.** Slow counts every small beat (in 9/8: 1 2 3 4 5 6 7 8 9). As written and with rubato count the big
  beats with their small ones: 1 + a 2 + a 3 + a ('+' written, said "and"; never '&'). The line on the page:
  "Slowly, count every small beat. At speed, count the three big beats."
- **Words pop up where they are read** (her 19 Dec 07:58, on L'arabesque: "용어들 누르면 팝업으로 뜨는 방식이 더 낫네"; claude/director-queue-2026-12-18.md).
  Every music word in the text is a dotted link (`W(key, text)` in content.py). A tap opens its card on the spot: the plain line, a small piece of our own score
  (`PICS`: terms whose place is one or two bars; it lights while it plays), "In this piece: bars …", ▶ Hear it in the piece. Closing changes nothing: the page has not moved.
  **One way only: no row of term chips under a piece.** `page.py` stops if a card has no word in the text that opens it, so nothing is lost with the chips.
  Since 19 Dec on every analysis page (the long pages open the card over the page). Links from a card to its Learn chapter: when that chapter is open (none is today).
- **No internal text on a page.** No row codes (M1, C8, D7 …), no "her yes", "Director", "pending", "TODO" in anything
  a reader sees, the HTML comments included. `cite.py` turns codes into short source names and stops the build on an
  unknown code; a page whose data is provisional does not build.
- **Facts from primary or scholarly sources only**: the composer's manuscript or catalogue, first editions,
  Grove/Oxford, Henle/Bärenreiter prefaces, national libraries (BnF). Wikipedia only as a pointer to them, never the
  source. The page names the real source and lists every one used under **Sources** at its foot. A fact that cannot be
  confirmed that way is left out (Mozart, 16 Dec: the catalogue entry, the date and the "for beginners" story are out,
  in the text and the clips, until read in the NMA foreword or the Köchel catalogue).

## Build
Clair de lune on the Mac: `debussy/score/tools/build_local.sh` (LilyPond 2.26, from `work/body.ly`; reproduces the
committed outputs byte for byte), then `PB_REENGRAVE=1 python3 debussy_page.py <repo>` and `python3 debussy_practice.py <repo>`.
Cloud workspace (LilyPond from PyPI `lilypond`, Kokoro + fluidsynth for the voices' chime, Pillow, ffmpeg):
`cd rondo && cat hdr.txt body.ly > rondo.ly && lilypond --png rondo.ly && lilypond midi.ly && python3 events.py midi.midi ev.json`
→ notes.json (see README §16 Dec model) · `python3 model_audio.py ../book-v3 <site>` · `python3 tools/beatx.py` · `python3 model_page.py <site>` · `python3 model_practice.py <site>` ·
`node serve.js <site> 8765 & node t-model.js`.
make_pages.py now skips the pages in MODEL_PAGES (they have their own generator).

## For the next pieces
Nocturne Op. 9 No. 2 and Für Elise (not Bach BWV 906, not the Nouvelle Étude): the same files with a new `model_<piece>.py` (PIECES, PHRASES, SECTIONS, KEYSPANS, MOMENTS, KNOW,
NEW_TERMS), a `beatx.json` for its scan (or engraving) and the notes typed from the edition the page shows, the same way (our own engraving and sound: claude/decision-piece-list-and-own-sources-2026-12-16.md); model_page.py and model.js take the slug
from that module (today they read model_mozart; make the module a parameter when the second piece starts).

## 8. Two newer kinds of page (18 Dec 2026, HELD samples)
- **Short piece** (`burgmuller/`): one note table (`score.py`) makes the engraving, the sound and the lights, so they cannot disagree; every
  notehead lights; the score re-wraps to two bars a line on a phone; since 19 Dec analysis and practice are two pages (section 9).
- **Piece in copyright, a guide** (`guide/`): no score, no melody, no rhythm or recording of the piece. The reader writes the bar numbers from their own
  book; the map and practice plan are built from them. State nothing about the piece that a listed source or her own copy does not show.
- **Longer piece on the one-page kind** (`elise/`, 19 Dec 2026, HELD): the Burgmüller generator for bars of any length, pickups, triplets, grace notes, 8va, printed pedal and
  repeats with two endings. Start the next famous pieces (Gymnopédie 1, K. 545 first movement, Nocturne) from this folder. A word opens its card on the spot. The test measures every notehead on screen.
- **Very short piece on the one-page kind** (`mozart-k2/`, 19 Dec 2026, HELD): bars counted in crotchets, a triplet, a pause that is heard (`stretch`), a repeat without a second ending.
  `notes.py` also compares every pitch with a free encoding by someone else; do that whenever one exists.

## 9. The page order, the signs and the beat you can see (her 19 Dec 2026, 07:58-08:05; claude/director-queue-2026-12-18.md)
- **The page:** Analysis | Practice switch, title, **the one map** with ▶ Listen to the whole, then Know your piece, the pieces (section 13: no Rhythm section), "What the whole shows" with a second
  ▶ Play, Check yourself, the words (folded), Sources. No second map. When the map is out of sight while the whole plays, a small bar at the top of the screen
  (`#nowbar`) shows the parts, the piece and ■ Stop.
- **Two pages for every piece**, `<slug>.html` and `<slug>-practice.html`; each piece has one link "Practise this", and practice links back to the same piece.
  Only a very short beginner song stays on one page (Hot Cross Buns: her "핫크로스번은 빼도 돼").
- **Playback follows the signs.** `onepage/signs.py` unfolds repeat signs and 1st / 2nd endings; the build stops if the typed order (HEARD) differs. A small piece plays both of its
  endings; a plain repeat sign is played in the whole only. Pauses and slowings are in `stretch` (short pages), `HOLDS` (Rondo) and the tempo map (Clair de lune), and
  they count in every Listen. Ties are struck once; rolled chords, grace notes, dots, accents and loudness come from the note table.
  **Loudness is for both hands:** a p, mf or f between the staves counts for the left hand too (`rondo/dynamics.py` after `mknotes.py`); sf and sfp are one strong note.
  D.C., D.S., Fine and Coda signs: not taught yet; `lib.py` stops on them.
- **The beat you can see**: on the score, not in a row of its own. Section 10.
- **Practice switches**, one row: Beat, Click, Count, Count-in, Loop. Beat, Click and Count-in are on at the start, the speed is slow; the choice is kept on the device
  (`pb_practice_switches`, the same for every piece). The count-in is one bar, plus the beats before a phrase that starts inside a bar.
- **Files:** short pages: `<piece>/page.py` gives words and numbers to `onepage/lib.py` (+ `engine.js`, `page.css`). Long pages: `model_page.py`, `debussy_page.py` and their practice files take the map
  from `onepage/topmap.py` and the small bar and switches from `onepage/whole.js`. Next piece: start from `mozart-k2/page.py`.
- **Checks (sync first):** `node onepage/t-onepage.js <base> <slug> <piece>/order.json` and `node onepage/t-long.js <base> <slug>`: the order heard against the signs, each cell's time against
  the scheduled notes and clicks (under 1 ms) and against the screen (under 70 ms), one map, every word opens on the spot, the switches. They replace t-model, t-practice, t-phrase, t-hold, t-debussy,
  t-arab, t-elise and t-k2, which look for the old map and chips. The old `page.js` / `page.css` in the piece folders are no longer used.

## 9b. A phrase starts on its own first note, short pages too (her 19 Dec 2026, 08:19-08:20)
- `score.py` `CUT = {bar: place}` cuts a bar where the next phrase begins (in the piece's beats; 1.5 = on the "+" of 2). The end part gets its own key, `TAIL`, its own length (`SBL`) and its own
  first count (`cstart`), and belongs to the next piece. `items()` in `elise/engrave.py` decides what is printed: up to the cut (no bar line, the staff just stops), from the cut on (like a pickup), or
  the whole bar when both parts stand side by side (the joins). The sound of the whole does not change: compare `pbLay(D.heard)` before and after.
- Count-in: one bar plus the counts before the upbeat. The second time goes back to the upbeat only if the bar with the repeat sign leaves room for it (Für Elise: ending 1 of bar 8 does, of bar 22 does not).

## 10. The box on the score, the map that plays in place, the reader's own tempo (her 19 Dec 2026, 14:52-14:55)
- **One place for the eye: the beat box.** While music plays, one orange box stands on the score over the beat that sounds; the first beat of a bar has a thicker border and a
  deeper tint. No separate count row anywhere, no bar tint and no moving line on the score while the box is on. The box is one counted number wide (a crotchet in 2/4 and 3/4, a
  quaver in 3/8; in 9/8 a big beat at speed, a small beat slowly). Practice switch Count: the word (1 + 2 +, 1-9, 1 + a) stands in a small label at the box. In the count-in the box
  waits, dashed, on the first beat. Beat off: the sounding bar is tinted instead. Code `onepage/beat.js` (`PBBox`), `beat.css`.
- **Where the beats stand** comes from the engraving, never from a guess: `onepage/beats.py edges()` reads the notes' own columns (short pages and Hot Cross Buns: the noteheads in
  the SVG; Clair de lune: `systems.json` cols). On the Rondo's scan: `rondo/beatx.json`. A beat without a note (rest, held note) stands between its neighbours.
  **Look at every bar once** with every box drawn on it: bars 15, 27 and 69 of the Rondo were one semiquaver late and two practice joins had been cut there; only the picture showed it.
- **The map plays in place.** A tap on a letter or a number plays that part; the page never scrolls. A small window (`.fw`) shows the score line that sounds, with the box, ■ Stop and
  "Read about piece N ↓". It stands at the foot of the screen while the map is taller than the screen, and at the top if it would cover the number just tapped. "↑ Map" goes back.
  The big ▶ stays "the whole"; while the whole plays, a tap jumps. Practice: a tap on a number opens it and plays it; the same window shows while the score is below the screen.
- **The reader's own tempo** (`onepage/tempo.js`): Slow / At speed, then one row: − number + (hold to run), a slider with a mark at "At speed", Tap. From 30 (Clair de lune 15) to 1.2 x the
  page's tempo; kept per piece on the device (`pb_tempo_<slug>`), shared by the analysis and the practice page. A change while it plays goes on from the same place. On analysis pages it
  sets every "Slow" button; "Listen" and the map stay at speed. Say what the number counts, and that the tempo is ours when the score prints none ("At speed", not "As written").
- **Section bands**, every page: a full-width navy band for each section and each piece, coral for Listen (`h2.band`, `h3.band`, `.hd.band` in `beat.css`; `--mp` = the page's side padding).
- **Checks:** `t-place.js` (taps never move the page; the box on the score and on the screen; every notehead that lights is inside the box; − / + / hold / slider / Tap / kept / change while
  playing), `t-onepage.js`, `t-long.js`, `t-hcb.js` (at most 30 ms late on the screen when nothing else runs; under 0.1 ms off the notes). Run two at a time at most: more make late frames.

## 11. The royal conversations (her 19 Dec 2026, 09:29-09:34 and 17:52: "재밌네 역시 스토리가있는게 좋아"): every piece page
- **Two clips a piece, about 30-40 s each, on the analysis page only.** One musical goal a clip; the goal is written in the script.
- **The ending** (her 19 Dec 2026): the last line is the punchline, or the musical point said in a fun way. Never a flat restatement after the laugh, never a stray line. The Butler says the point
  just BEFORE the last line.
- **Tight gaps, in turns** (`characters-1218/turns.py` GAPS, seconds): opening .45, ordinary answer .36, quick answer .17, a beat for a joke .40, inside one voice .18, around music .36, before the last line .28.
  `tail()` cuts the faded end of the music so that the gap is the gap she hears. Measure the finished file, not the table.
- **Cast** (claude/decision-humour-tone-2026-12-19.md): the Queen = treble, the right hand, the tune; the King = bass, the left hand; the Butler explains, the Queen or the King may have the last word.
  Clara only in beginner pieces. Two or three speakers; who leads changes with what the piece shows. No new character.
- **Funny, and the joke IS the music point** (he plays ten notes, her four are the tune). Never unrelated to the music, no baby talk, plain words that a second-language reader knows.
- **Every fact true**, counted from the piece's notes.json and score: which hand, how many notes, which bars, what the marking says. A slowing is not a stop: do not say the music stops where the score has no rest or pause.
- **Where it stands:** inside the small piece it talks about, right under its Listen / Slow row, so the score above lights note by note. If the music crosses into another small piece, give the clip its
  own score strip (`strip=`, bars from engrave.py `c-<name>`; L'arabesque clip 2).
- **The cast strip**, once, above the FIRST clip: the book's own Queen, King and Butler's oval portrait (`royal/cast.json`, from drills.src.html), one line each, only who speaks on this page. Small, not a heading.
- **The box** (`royal/royal.css`, `royal.js`): button, title, the words in a window of fixed height that follows the spoken line, so nothing on the page moves. No beat box during a clip. A clip and the page's own music stop each other.
- **How to make one:** write `royal/<piece>.py` (copy `arabesque.py`); a fresh reviewer reads the script against the notes BEFORE it is voiced (is every fact true, is it funny);
  `python3 royal/build.py <piece> <folder with audio.py + turns.py, models in /tmp/claude-0/tts> <audio/piano> royal/<piece>`; in `page.py` give `royal=[dict(piece=<index from 0>, dir=, id=, strip=), ...]`; run page.py
  (it copies the mp3s to `analysis/media/<slug>/royal/`). Commit the mp3s and clips.json.
- **Check:** `node royal/t-royal.js <base> <slug> <shots>`: every clip played through at 320 / 390 / 1280, each line lit once and in order, every note lit on time on a drawn score, nothing moves.
- Only the short-page builder (`onepage/lib.py`) knows this. The Rondo, Clair de lune (long pages) and Hot Cross Buns have their own builders: each gets it at its next polish; Hot Cross Buns with Clara.

## 12. The practice page: one block, one row of controls (her 19 Dec 2026, 17:55-17:57): every practice page
- **One block** (`.pblk`): score, keyboard, piano roll, with nothing between them: no button, no caption. Title and time stand above it. "middle C" is small text inside the keyboard.
- **One row of controls under the block** (`.cbar`): Play | Beat Click Count Count-in Loop | Both Right Left | Slow, At speed | - number + slider Tap. Thin dividers. One line from 1000 px up,
  two on a tablet, two on a phone, where the switches fold into the ... button. The row stays at the foot of the screen while the block is taller than the screen.
  Long pages add Names (the note names on the roll); there Slow and At speed leave their numbers out, because the line is full. On the smallest phones (350 px and less) the slider is left out; - + and Tap stay.
- **The section picker in one line:** `A 1 1+2 2 | B 3 3+4 4`. It wraps only at a section; on a phone one section a line.
- **Files:** `onepage/practice.css` and `onepage/practice.js`, loaded by `onepage/lib.py`, `model_practice.py` and `debussy_practice.py`. A new control goes into this row, or it does not go in.
- **Checks:** `t-onepage.js` and `t-long.js` count the rows, look for anything past the edge, open the ... menu and make sure the block has no buttons in it.
- **Where the count word stands:** settled 21 Dec, section 15.

## 13. No rhythm section; name the thing (her 21 Dec 2026; claude/decision-royal-talk-placement-2026-12-21.md)
- **No rhythm section on an analysis page.** No "Rhythm: how to count it" band, no grids, no "↑ Rhythm" links. What helps someone count stands in **one to three short lines** in the box
  "How to count" at the top of "Piece by piece" (short pages: `count_how` in `page.py`; long pages: `COUNT_HOW` in `model_mozart.py` and `model_debussy.py`). Say how many beats, how to count slowly,
  and the one or two bars where counting is hard. Counting itself lives on the practice page: the beat box, Count, Click, the reader's own tempo. `t-rhythm.js` tested the old grids and is out of use.
- **Name the thing.** Where the text describes something that has a proper name, say it in easy words first, then give the name in bold: "That is a **perfect cadence**." The reader learns the word where
  the thing happens. The name opens its card (short pages `NM(key, text)`, long pages `**[key|words]**`).
  1. Only a term that truly fits these notes. Check the notes in notes.json, then the meaning in the Handbook or one of our reference sheets. If it cannot be checked, or musicians would argue about it, leave it out.
  2. Each term is named **once** on a page, in the piece where it happens (`lib.py` stops on a second one). One or two new names a piece at most.
  3. A bar named in the count lines or beside a term is a link that jumps to it and marks it for a moment: `[[21|bar 21]]` (`onepage/barlink.js`, `barlink.css`).
  4. No exam board, grade or syllabus is named.
  5. The card says what the thing is in general, then "In this piece: …" with the bars. Nothing in this piece to play (a Picardy third in Gymnopédie No. 1): say "not here", and link the sheet that shows it.
- **A fresh reviewer** checks every name and every bar number against notes.json and the sheets before she sees the page. The list of names per page goes with the report.
- Checks: `t-onepage.js` and `t-long.js` (no rhythm section or link to one; every bar link lands on its bar; every name once).

## 14. The lighter top (her 21 Dec 2026, 00:55-01:03 and 10:21 "다 오케이"; claude/decision-royal-talk-placement-2026-12-21.md): every analysis page
- **Order at the top:** title, then the royal talks as big buttons with the cast strip (only where the piece has talks), then **one sticky line**: ▶ Whole piece, the section letters and
  piece numbers in score order (A 1 2 | B 3 4 …), Practice →. No big map at the top, no "The whole piece" / "Listen" bands, no small bar at the top, no "↑ Map".
- **One small score window** at the foot of the screen serves the line, the whole and the talks. It takes the free stretch of the screen: the foot when it fits there, else above the button
  just tapped; it never covers that button, and covers the line only if no stretch is tall enough. If still too tall, its score draws smaller. Nothing on the page moves.
- **The full map** (order heard, keys, loudness) is kept under "What the whole shows".
- **On a phone** the big buttons scroll away and the line sticks at the top (56 px): a small ▶ at its left, Practice → at its right end; the line slides sideways when it is long.
- **Talk words** appear one line at a time in the window while a talk plays; at the bars of a talk only "👑 The talk about these bars ↑" is left.
- **A piece without talks** keeps the sticky line and loses nothing else (no talks block, no links at the bars).
- **A talk whose bars run into the next piece** turns the window to that piece's score (L'arabesque, talk 2, bars 18-21).
- **Short screens** (a phone held sideways, a laptop 650 px high): both windows draw their score line smaller, step by step, until they fit the room left (never below 40 %), so the beat box,
  the button just tapped and the stuck line stay free. The bar numbers under the line count as part of it (they stand in its 18 px bottom margin), so they are never cut off. A section name longer than two letters ("Middle", "Coda") gets a wider chip.
- **Files:** `page.py` says `topline=True`; the code is `onepage/topline.py`, `topline.css`, `topline.js` (`lib.py` loads them). Short pages on it (21 Dec): Für Elise, Minuet K. 2, L'arabesque,
  Gymnopédie No. 1, Mozart K. 545 first movement. Beginner pages are NOT changed (her 21 Dec 01:00). The Rondo and Clair de lune (own builders, `model_page.py`, `debussy_page.py`, `model.js`)
  get it at their next polish.
- **Check:** `node onepage/t-line.js <base> <slug> order.json` (widths 320, 390, 768, 1100, 1280, 844 x 390, 1280 x 650; a page without talks gets the no-talks checks).

## 15. Where the count word stands (her 21 Dec 2026, 12:38: "기본은 b로 하고 자리가 없는 곡들만 ... 아래로"): every practice page
- **Between the staves by default:** with Count on, the count word stands half way between the lowest line of the top staff and the highest line of the bottom staff, in the middle of the beat.
  `beat.js` measures the drawn staff lines of the line that sounds (again when its size changes); `lib.py` gives the page `<body class="cmid">` when `page.py` says `count_at='mid'`.
- **Below the staff, for the whole piece,** where the gap has no room: one place per piece, never switching bar by bar. Without `count_at` a page keeps the word below (as before).
- **The line is drawn from measuring** (`_workspace/count-place-1219/`, `count-place-1221/`: share of beats where a 24 x 22 label touches nothing, computer / phone). On 21 Dec:
  between: Minuet K. 2 (100 / 97 %), Für Elise (92 / 84), K. 545 first movement (83 / 63), L'arabesque (76 / 67); below: Gymnopédie No. 1 (64 / 60; the beat-2 chord stem crosses the
  gap in 57 of 79 bars), Clair de lune (41 / 34), the Rondo (33 / 26). A new piece is measured the same way before it is given a place.
- **Check:** every counted beat with the label placed: the label stands inside the gap at 390 and 1280 (21 Dec: 1054 of 1054 beats on the four pieces, at each width).

## 16. One phrase, one screen: a SAMPLE, not decided (Director, 23 Dec 2026; her 20:07 "음악분석 연습기능은 너가 맡아줘", 20:11 "응" to a sample; 21:00 "1+2 조인되는걸 굳이 따로해?", 21:01 "해줘봐")
- `analysis/mozart-rondo-sonata-c-major-k545-steps.html`, HELD (noindex, nofollow; not linked; not in the sitemap). Phrases 1 and 2 only.
- One phrase on one phone screen, the same score on top, in **three** steps: **Listen, Play, Check** (the first sample had four, and a screen for the join: both gone at her word).
  Listen: one line of what to hear, then the one thing to know with its own button "Hear it" (it marks the ending's bars and plays from them).
  Always both hands, at speed, no click, no count-in; a tap on the score does nothing there.
  Play: Right, Left, Both; Slow, At speed; the practice page's switches behind "⋯" (a first visit: right hand, slow); the keyboard (Keys) shows in Play only.
  **No join screen:** from the second phrase on, Play has "This phrase" and "1 + 2 together", the pair drawn and played as one score (`PAIRS`, its own tiles `ph-p1p2-*.webp`).
  Check: record (in the page's memory only: never stored, never sent, no event), hear it, tick what went well; the phrase is drawn smaller until it fits its box.
  All ticks mark the phrase "got it", some "not yet", in the practice page's own log. **A phrase heard before opens in Play** (kept on the device, `pb_steps_<piece>`).
- Built as the practice page with a shell on top: `model_steps.py` (the words: STEPS), `steps/steps.js`, `steps/steps.css`. practice.js is unchanged: one line added at build
  time gives the shell its handle (`window.PBP`). `python3 model_steps.py <site>`; `--restyle <built page> <out>` puts the shell's files in again (the same bytes).
- Check: `node t-steps.js [shots]` (320x500, 375x553, 390x664, 1280x800; a fake microphone, tapped twice; no microphone). A fresh reviewer read the first sample's words against the notes (23 Dec);
  the three-step version was checked by the test and by eye only.
- Not in the sample: three in a row, the three-level mark, Tap, the note picture, one bar each side of a join. A computer shows the phone layout in a column. Not tried: a real phone, Safari, the sound by ear.
- If she says yes: the words for all 18 phrases (hers to read), then this becomes the phone view of the practice page, and the long analysis page stays for computers and search.
