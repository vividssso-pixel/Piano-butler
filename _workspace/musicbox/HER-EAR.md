# Music Box 1-5: her listening list (to clear before 5 Jan)

One place for every Music Box item that needs her ear or her decision. Gathered 5 Dec 2026, 21:45, from `PLAN.md`
(the lists of 30 Nov, 1 Dec, 4 Dec and 5 Dec) and checked against the current book files (`me*.json`, `mf*.json`, `mbook*.py`).
Each item: where it is, what the sources say, what the book does now, and a recommendation. Tick the box or write her answer next to it.

The rule behind the list (PLAN.md, 30 Nov): every tune is compared with two sources by script, or with the composer's own score.
A passage with only one source, or one where the book differs from its source, waits here for her ear.

## Book 1 (`music-box-1-draft.pdf`)

- [x] **Mary Had a Little Lamb, bar 4.** The book has E G G; the source has E E E.
  Recommendation: E E E, as the source (it is the tune most children know).
  **Her answer 12 Dec 14:35: E E E, as the source**, after she has heard both bars in context (the Director's note: the familiar
  tune's third "little lamb" ends E G G, so she hears both before the book changes). Two clips of line 1, read from the book's grid
  (me2.json) by `mbclip-1212.py`: `Claude outputs/_nightly-1212i/for-her/3-mary-line-1-bar-4-E-G-G-book-now.mp3` and
  `3-mary-line-1-bar-4-E-E-E-source.mp3`. The book is not changed until she says which.
  **Settled 16 Dec 19:08 ("미미미로 해도돼"): E E E.** Changed 18 Dec in mbox.py, mb2.json, me2.json, lesson-me2 and musicbox.html; the page says the full song
  goes up to G. lesson-me2.html was patched, not rebuilt (lesson.py needs songbook/early.py, off limits to runs). mbclip-1212.py still expects E G G: spent.
- [ ] **Au Clair de la Lune, the middle part (B section).** Checked against an analysis only, no second score.
  Recommendation: listen once; keep if it is the tune she teaches.
  **12 Dec 14:35: she did not know what was asked.** The part asked about is line 3, "Ma chandelle est morte, je n'ai plus de feu":
  D D D D | A A (the A below middle C) | D C B A | G. Clips read from the book's grid (me3.json) by `mbclip-1212.py`:
  `Claude outputs/_nightly-1212i/for-her/3-au-clair-B-section-as-in-the-book.mp3` (that line alone) and
  `3-au-clair-whole-song-as-in-the-book.mp3`. Her answer: 맞아 / 아니야.
- [x] **Happy Birthday, the pick-up.** **Her answer 12 Dec 14:35: as recommended.** Sung long-short (dotted); Books 1 and 2 print two even quavers (the song page says so).
  Recommendation: keep even quavers in Book 1 (no dotted rhythm yet); dotted in Book 2, where dotted notes are known.

## Book 2 (`music-box-2-draft.pdf`)

- [ ] **Long, Long Ago, line 3 (the middle part).** One source (the Tune Archive version, sung twice).
- [ ] **Jingle Bells, the verse.** One source.
- [ ] **The Blue Danube, bars 18-34.** One source (the first half was checked against two).
- [ ] **Songs with one open score only:** Daisy Bell (Nottingham Music Database), The First Noel, Greensleeves, Happy Birthday.
  (Blue Danube, Minuet in G, Für Elise and Brahms's Lullaby are the composers' scores and count as checked.)
  Recommendation for all four groups above: listen once; a passage she recognises is kept, anything that sounds wrong is cut or changed.
- [ ] **Daisy Bell: chorus only.** Add the verse (a second source is needed), or keep the chorus? Recommendation: chorus only.
- [ ] **Daisy Bell, line 4.** The book has A minor where the source has A7 (A7 would bring a new black key, C sharp).
  Recommendation: keep A minor in Book 2.
- [ ] **Für Elise, the middle part.** Beethoven's notes jump a seventh or an octave on quick notes (G to F', E to E').
  Keep them and mark the jumps, or make that passage simpler for Book 2? Recommendation: keep Beethoven's notes, mark the jumps.

## Book 3 (`music-box-3-draft.pdf`)

- [ ] **The song list as a whole** (This Old Man, Goin' Home, Mountain King, Minuet in G | Ode to Joy, Twinkle, K. 545 |
  Scotland the Brave, Canon, Twinkle Yours).
- [ ] **This Old Man.** One source.
- [ ] **Goin' Home, bars 5-12 of the score.** One source, but it is Dvořák's orchestral score itself.
- [ ] **Mozart K. 545: four bars.** Stop there, or add more later (bars 5-12 are fast scales)? Recommendation: four bars here; more in Book 5 or 6.
- [ ] **Kuhlau, Sonatina Op. 20 No. 1** (Mutopia, real Alberti, 8 bars) as an extra piece? Recommendation: not now.
- [ ] **Scotland the Brave.** Its chord table has Gm, Dm and A; bar 7 has C over Gm, as in the source.
- [ ] **Mountain King** is a full page of new things at once (A minor, signs, a hand jump). Keep it as Song 3?
- [ ] **Fingering left to the student** in Minuet lines 5-8 and Songs 8-9. Keep?

## Book 4 (`music-box-4-draft.pdf`)

- [ ] **Heidenröslein (Schubert).** One edition only. Also: should it come after the Schumann (2/4, semiquavers and
  high ledger lines arrive all at once)? Recommendation: swap the two (Schumann first).
- [ ] **Melody, Op. 68 No. 1 (Schumann).** One edition only.
- [ ] **Greensleeves, line 2 (B, G sharp, E).** A second edition (Mutopia GreensleevesAcc) agrees with ours everywhere else.
- [ ] **Gymnopédie No. 1 in Book 4,** or later? (a left-hand leap, two chords that stretch a ninth). Recommendation: keep it, with the "leave out the lowest note" line.
- [ ] **Moonlight Sonata, opening:** not in the book yet. C sharp minor as written, or moved to A minor? Recommendation: as written, later.
- [ ] **Half-empty pages** (about 8): repack once the content is settled. Recommendation: after her answers above.

## Book 5 (being rebuilt, her 5 Dec 14:36 "that's right, do it")

The first draft (six complete pieces, 61 pages) is replaced by a book about making accompaniments: each unit is one
pattern, put on known tunes in several shapes, with a 4-8 bar excerpt of a real piece that uses it, and Twinkle at the end.
- [ ] **Für Elise leaves Book 5** (it shows no accompaniment pattern; it grows in Books 2 and 4). Taken as the default; say if not.
- [ ] **The accompaniments are the book's own** (the tunes are the ones already checked in Books 1-4). She hears Unit 1 first.
- Items of the first draft (Für Elise and Air grace notes, Joplin's "Repeat 8va") fall away with it: the excerpts are 4-8 bars.

## All books

- [ ] **Font:** Atkinson Hyperlegible prints zero with a slash (10, 1500s). Keep it, or change the font? (a brand decision)
- Resting songs (taken out of Book 1, kept as pages): Lightly Row, London Bridge, Are You Sleeping?, Old MacDonald, Yankee Doodle,
  Morning. Morning's place (Book 2 or 3) is still open; Deck the Halls is on hold (its last line has one source).
