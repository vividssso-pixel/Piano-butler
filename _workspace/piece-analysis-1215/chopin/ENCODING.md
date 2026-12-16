# Chopin, Nouvelle Étude No. 1 in F minor: the LilyPond encoding (16 Dec 2026)

Source: Bote & Bock edition [c. 1880], pp. 128-129 (`score-pages/chopin-1.png`, `chopin-2.png`). 67 bars, 13 systems.
Printed: ¢ (alla breve, 2/2), key signature 4 flats (F minor), "Andantino." Right hand in crotchet triplets
(6 to the bar; the "3" is printed only in bars 1-4 and 9-10), left hand in quavers (8 to the bar): 3 against 4 throughout.

## Files
- `hdr.txt`, `body.ly`: the notes (absolute pitches, `rh`/`lh`, one source line per system of the edition with a `% bars`
  comment and `\break` where the edition breaks; bar checks `|` at every bar line).
- `midi-score.txt`: the `\articulate` score block; `build.sh` writes `chopin.ly` (hdr + body + layout score) and
  `midi.ly` (`\include "articulate.ly"` + hdr + body + midi-score), compiles both, then `events.py midi.midi ev.json`
  and `mknotes.py ev.json notes.json`.
- `notes.json`: `[beat, length, midi, loudness 0-1, hand 0 right / 1 left]`, beats in crotchets, bar n starts at 4(n-1).
- `chopin-page1..5.png` (our engraving), `cmp00.png`…`cmp12.png` (scan system above ours), `mkcmp.py`.
- Check tools: `crop.py`, `zoom.py`, `uz.py`, `uzb.py` (crops with pitch labels / pixel zooms, output in `crops/`),
  `heads_c.py` + `heads_out.txt` (the automatic notehead reader run on this piece), `perbar.py`/`perbar.txt`
  (notes.json per bar), `strict.py` (notes.json against the reader, key signature applied).

## Playback choices
- **Tempo**: the edition prints only "Andantino." (no metronome number). MIDI uses minim = 60 (crotchet = 120).
  ASSUMPTION; crotchet = 72 (the default) would make the alla-breve bar last 3.3 s, about half the usual speed.
  notes.json is in beats, so this number does not change notes.json; the page sets the speed.
- **Dynamics for both hands**: `Dynamic_performer` moved from Voice to Score in the MIDI block, so the dynamics and
  hairpins printed between the staves also shape the left hand (otherwise the LH would stay at one loudness).
  "rf" (bar 49) is given 0.86 and "più f" (bar 51) 0.90 by a small volume function (LilyPond has no value for them).
- **Pedal**: articulate does not carry the sustain pedal into note lengths, so `mknotes.py` lengthens every left-hand
  note that starts inside a printed Ped. … * span to the end of that span (460 LH notes). Spans as printed: bar 5 Ped.
  held through bar 9 (no marks in bars 6-8, * at the end of bar 9); then Ped. at each bar's start and * under its last
  quaver in bars 10-61, taken as release at the bar line; bar 62 Ped., * at the start of bar 63. No pedal in 64-67.
  Right-hand notes are not lengthened (they are all slurred legato already).
- The final fermata (bar 67) is not lengthened in notes.json (left for the page's HOLDS, as with Mozart).

## Editorial choices
- Slurs: printed long phrase slurs encoded start note → end note. Where a slur crosses a system break the edition draws
  two open arcs; I joined them into one slur (bars 15-17, 22-25, 27-29, 30-33, 33-37, 41-45, 45-49, 52-54, 55-57).
  Bars 37-40: the arc over 37-39 and the one starting at bar 40 are kept as two slurs (37 n2-39 end; 40 n1-41 n1).
  Inner slurs over bars 1-4 approximated (outer phrase slur bar 1-5 as a phrasing slur). Bar 19: outer arc as
  phrasing slur, two inner arcs as slurs. Bars 66-67: the arcs over the repeated chords read as slurs (chords re-struck),
  not ties.
- The "- - -" marks between the staves are the continuation dashes of cresc./dim./più cresc. (encoded as text
  crescendo spanners: cresc. 13-19, cresc. 25, dim. 27-29, cresc. 31-33, dim. 35, cresc. 37-41, più cresc. 45-49,
  dim. 55-57, dim. 62-65), not tenuto marks.
- Bar 25: the small "<" before "cresc." is folded into the cresc. (one span dynamic at a time).
- Bars 38-39: the long ">" signs over single notes (38: C♭5 and F5; 39: C♭6) encoded as accents.
- Courtesy accidentals printed in the edition forced with `!` (e.g. bars 22, 30, 58 E♭/B♭; 46, 48, 55 G♮; 49 LH E♭;
  51 A♭; 62 G♮).
- Words kept: Andantino., p sempre legato (5), sempre legatissimo (13), cresc./dim. as above, dolce (33), f agitato (41),
  più cresc. (45), rf (49), più f (51), p (57), pp (58), rit. with dashes (62-65), lento (66), pp (66), fermata (67).
- Fingerings not encoded.
- Ossia: under bars 57-58 the edition prints a small cue staff (small notes, dotted bar lines) with an alternative for
  the second half of the left hand. Not encoded (main text only).
- Bar 23 LH: a dot after the last quaver (D♭3) is read as a print speck, not an augmentation dot (the bar adds up without it).

## Uncertain readings (all re-checked at 7-8x pixel zoom; final choice and reason)
| Bar | Hand, note | Chosen | Why |
|---|---|---|---|
| 14 | LH n4-n6 | D♭4 E♭4 D♭4 | n4/n6 sit on the C4 ledger, n5 has a ledger through it (E4); reader said E4/C4 |
| 22 | LH n5 | E♭4 | ledger through the head plus C4 ledger below |
| 23 | LH n5 | D♭4 (not C4) | head sits above the C4 ledger, no line through it; reader said C4; D♭ chord |
| 24 | LH n5 | C4 | ledger through the head |
| 29-32 | LH n1 | C2 | two ledgers, the lower through the head; reader said D2 in bar 29 |
| 30 | LH | C2 G2 C3 E♭3 G3 E♭3 C3 G2 | n5 is G3 (not C4 as in bar 29); last two confirmed C3 G2 |
| 34-36, 38, 40, 42, 44 | RH C♭ | C♭5 / C♭4 | flat sign on the C space/ledger; reader sees C (no accidentals) |
| 39 | RH n3, n4 | C♭6, B♭5 | n3 has the C6 ledger through it, n4 sits on the A5 ledger; reader said C6 C6 |
| 39 | LH n1 | B♭1 | hangs below the C2 ledger (two ledgers above it) |
| 49 | RH n2, n3 | E♮4, F4 | E on the bottom line with natural, F in the first space |
| 50, 55 | LH n5 | C4 | ledger through the head; reader said B♭3 |
| 60 | RH n1 | C♭5 | flat on the C5 space (beyond the key signature) |
| 63 | RH n6 | B♭3 | hangs below the C4 ledger |
| 64 | RH chord | G3 C4 E♮4 (after D♭4 minim) | three open heads clustered; natural at E4; G3 below the A3 ledger |
| 65 | RH chord | A♭3 C4 F4 | three open heads; F minor |
| 66-67 | upper staff (bass clef) | F3 A♭3 | clef change to bass at the end of bar 65 |

## Checks
- Compile log (`compile.log`, `compile-midi.log`): no warnings, no bar-check failures.
- Total notes 821 (right hand 351, left hand 470). Lowest F1 (bar 65), highest C♭6 = MIDI 83 (bar 39).
- Notes per bar: 1:5 2:6 3:6 4:6 5:9 6-8:8 9:13 10-20:14 21:9 22-28:14 29:9 30-56:14 57:9 58-61:14 62:10 63:6 64:6
  65:5 66:8 67:4.
- First pass: every system compared by eye in cmp00-cmp12, bar by bar (pitch, octave, accidental, rhythm, hand):
  0 disagreements found at that stage (the readings had been taken from labelled zooms of every bar first; the only
  fixes before the first compile were three missing explicit durations after whole-bar notes/rests, bars 22, 30, 58,
  and a hairpin start in bar 3).
- Second pass: notes.json printed per bar (`perbar.txt`) and compared with the automatic notehead reader for all 67
  bars, key signature applied (`strict.py`). Every disagreement was either a printed accidental (the reader does not
  read accidentals), an open notehead (the reader misses minims and semibreves, bars 57, 64-67), or one of the ledger
  spots in the table above; each ledger spot was re-read from the scan alone at 7-8x zoom (bars 11, 14, 23, 29, 30,
  39, 50, 55, 63). All confirmed what notes.json has; 0 corrections.
