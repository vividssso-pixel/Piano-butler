# Bach, Fantasia in C minor BWV 906: encoding notes (16 Dec 2026)

Source: Bach-Gesellschaft edition, vol. 36 (Breitkopf & Härtel, 1890), pp. 145-147 (`score-pages/bach-1..3.png`).
40 bars, C (4/4), three flats. Repeat signs as printed: `:|` at the end of bar 16, `|:` at bar 17, `:|` at bar 40.

## Files (all in this folder)
| file | what it is |
|---|---|
| `hdr.txt` | header: paper, key/time, staff-change macros `\toU`/`\toD`, ornament macros, `\T` (16th triplets by the quaver), `\ornAcc` (bracketed accidental over an ornament) |
| `body.ly` | `rh = {...}`, `lh = {...}`, absolute pitches, one source line per bar, a `% bars` comment and `\break` every 2 bars as in BGA (20 systems), `|` bar checks on every bar, then the layout `\score` |
| `bach.ly` | `cat hdr.txt body.ly` (engraving) → `bach-page1..5.png` |
| `mkmidi.py` → `midi.ly` | playback copy, generated from hdr.txt + body.ly (see "Playback" below); `\include "articulate.ly"`, `\articulate`, crotchet = 66 |
| `midi.midi` → `events.py` → `ev.json` → `mknotes.py` → **`notes.json`** | `[beat, length, midi, loudness 0-1, hand 0 RH / 1 LH]`, beats in crotchets, bar n starts at 4*(n-1), no repeats unfolded |
| `mkcmp.py` → `cmp00..cmp19.png` | each BGA system above our engraving of the same two bars |
| `checkbars.py` | checks that every bar of every hand, and each branch of every two-voice passage, lasts exactly 4 crotchets |
| `reading.txt`, `corrections.txt`, `zoom/`, `zoom.py`, `crop.py`, `heads_bach.py` | working readings, the zoom tool (crop + enlarge with a pitch ruler of the staff positions), the notehead reader adapted to Bach |

Build: `cat hdr.txt body.ly > bach.ly && lilypond --png -dresolution=110 bach.ly && python3 mkcmp.py && python3 mkmidi.py && lilypond midi.ly && python3 events.py midi.midi ev.json && python3 mknotes.py ev.json notes.json && python3 checkbars.py`

## How it was done
1. Every bar read from the scan by zooming (3-11x) with a ruler of pitch names drawn at every staff position and ledger line; ledger-line notes and accidentals read by eye; `heads_bach.py` (the automatic notehead reader) used only as a cross-check.
2. Typed into `body.ly`, engraved, and every one of the 20 systems compared by eye with the scan (`cmpNN.png`), bar by bar and beat by beat (pitch, octave, accidental, rhythm, hand). Doubtful places re-zoomed.
3. Second, independent pass: the notehead reader's pitches (letter + octave per notehead, bars 1-40) compared by program with the printed notes in our MIDI, bar by bar; each bar where the reader found a pitch we lack was re-read on the scan by eye (bars 1-3, 6, 8, 17, 18, 21-24, 25, 26, 28, 37, 38). Every flag was a reader artefact (ornament signs, ties, 32nd beams, chord clusters; the treble clef on the lower staff in bars 29-32) except the ones listed under corrections. Note: this pass re-read the flagged bars, not every bar a second time.

## Corrections found by the comparison and re-reading
1. Bar 6, beat 2: third note is **d♭''** (the flat of the d♭''16 on beat 1 lasts to the bar line), not d''; the line is chromatic c'' d♭'' d♮'' e♭'' e♮''. (Found by the side-by-side, cmp02.)
2. Bar 14, beat 1.5: second triplet note is **b♭'**, not c''/b' (first reading uncertain; settled at 9x).
3. Bar 28, beat 3: a mid-run re-reading (RH c'8 + triplet e♭' a♭' c'') was wrong; the spacing shows triplet c' e♭' a♭' then c''8 under the upper voice's (r) g' a♭' group. The first reading was kept.
4. Bar 4 LH: BGA's courtesy flat on a♭ added (print only).
5. Playback (not notation): bar 38→39 tie c→c and the bar-37 chord trill were being realised wrongly by `articulate.ly`; fixed in `mkmidi.py` (below).

## Uncertain readings (bar, beat: what we chose, why)
- **Bar 17, beats 2.5-3** and **bar 34/1 analogues**: the top note of the chords at 2.5 and 3 sits on/above the first ledger line; read **b♭''** (G-minor tonic chord <d'' g'' b♭''>), not c'''. The reader said C6; the eye and the harmony (bar 1 pattern: tonic, tonic, dominant) say b♭''.
- **Bar 18, beats 3 and 3.5**: chords read <d'' g'' c'''> and <d'' g'' b♮''> (4-3 suspension over G); heads are clustered, the natural on b'' is printed. Moderately sure.
- **Bar 18, beat 4**: d''8. (trill) c♯''32 d''32 read exactly as bar 17 (the c♯ is printed); musically one might expect f''-e''-f'' here, but the print shows d''/c♯''.
- **Bar 23→24**: the arc from a♭''4 (bar 23) to the first a♭'' of bar 24 taken as a **tie** (same pitch, as all similar arcs in bars 19-24), not a slur.
- **Bar 37, LH beat 1.5→2**: the arc from g (beat 2) to the next g taken as a tie (lower voice); the upper voice's g at beat 2 shares the notehead with the lower g and is encoded once (upper voice starts with a crotchet rest instead of quaver rest + g).
- **Bar 38→39, LH**: the arc from the last chord <c e♭> to the c that begins bar 39 taken as a tie on c.
- **Bar 31, LH beat 1.5**: a♭'' (high, in the LH on the treble-clef lower staff) as printed; also g'' at beat 3.5.
- **Bar 36, LH beat 4**: triplet f g, a♮, (f then a drop to g,) as printed.
- **Bar 8, RH**: the bracketed accidental over the long trill read as (♮) (upper note f♮, i.e. the scale note anyway).
- **Bar 33**: the first two groups carry no printed "3"; read as triplets (the bar only adds up so).
- **Bars 25-27**: groups of three 16ths without "3" read as triplets (8 groups per bar).

## Editorial choices
- **Accidentals**: BGA's courtesy accidentals are kept where LilyPond would not print them (`!`), e.g. bar 3 e♭'', bar 5 a♭', bar 6 b♭' and e♭'', bar 11 c'♮, bar 15 c♮ and e♭'', bar 19 f♮'' and f♮', bar 23 d♭', bar 25 e♭'' and a♭', bar 26 g♮' and g♮, bar 27 f♮, bar 32 d♮' and e♭', bar 33 e♭' a♭', bar 36 a♭'', bar 37 b♭' and b♭, bar 38 e♭' c♮' e♭ a♭, bar 39 f♮' d♮ a♭ b♭. Some others (e.g. bar 7 d♮'', bar 10 LH d♮, bar 3 b♮ on the chords) are not reproduced; they change nothing in pitch.
- **Ornaments as printed**: hooked trill (curve + zigzag, bars 1, 2, 17, 18, 34, 35, 37) printed as `\downprall`; long zigzag (bar 8) as `\prallprall`; mordent (bars 1, 2, 4, 5, 34, 35, 37 LH/RH as printed) `\mordent`; short trill (bars 5, 6 LH, 13, 15) `\prall`; turn (bar 37) `\turn`. Bracketed accidentals over ornaments (bars 1, 2, 4, 8, 34, 35, 37) printed with `\ornAcc`. In bars 34-35 BGA puts the mordent itself in brackets too; ours prints it without brackets.
- **Voicing**: RH chords whose lowest note has its own stem (bars 1, 17, 18, 34) are written as plain chords; same sound. Tuplet numbers are printed on every group (BGA prints them only on the first groups).
- **Hands / staves**: bar 13 beats 2.5-3: a♭, g, b♭ printed on the lower staff but beamed with the RH: written in `rh` with `\toD`/`\toU`, so they count as **right hand** in notes.json. Bars 25-27: the LH's upper-voice triplets cross into the RH register on the lower staff (LH, as printed). Bar 28 beat 3.5: the dashed line from RH c'' to LH c' (voice passes between hands) kept as printed: c'' RH, c' LH. Bars 28 (beat 4)-32: lower staff in treble clef as printed; the LH there is high (up to a♭'' in bar 31).
- Text: BGA's footnote on p. 145 (about the unfinished fugue) is not part of the music and is not encoded. No dynamics, slurs other than the short two-note slurs of bars 5, 6, 13, 37, 38, fermatas or words are printed in this Fantasia.

## Playback (midi.ly, generated by mkmidi.py)
- **Tempo: crotchet = 66 — an assumption** (BGA gives no tempo). No dynamics in the print, so every note has the same loudness (0.709).
- `articulate.ly` realises trills (upper-note start, 32nds at this tempo), pralls and mordents from the key's notes. Changes made for playback only:
  - mordents with a bracketed accidental written out: bars 1 and 34 LH g32 **f♯**32 g16; bars 2 and 35 LH f32 **e♮**32 f16; bar 37 c''32 **b♮'**32 c''8 (the delayed turn of bar 37 is not played);
  - hooked trill and long trill → `\trill`;
  - bar 37 chord trill played on b♮' only (leading note, resolving to c''), d'' held;
  - bar 38→39 tie on c (one note of a chord) rewritten so articulate keeps it;
  - staff changes switched off, so every note stays on its hand's MIDI track (hand 0 = rh, hand 1 = lh).

## Sanity checks (all run on the final files)
- LilyPond compile logs (`log.txt` engraving, `midilog.txt` playback): **0 warnings, 0 errors, no bar-check failures**.
- `checkbars.py`: every bar of both hands, and every branch of every two-voice passage, = exactly 4 crotchets (2 × 40 bars, 0 problems; the checker was shown to catch a deliberately shortened bar 16).
- notes.json: **1382 notes** as played (RH and LH by track; ornaments realised); **1275 printed noteheads** (same music without ornament notes, tied notes counted once). Last note ends at beat 159.44 (< 160 = end of bar 40); every bar has notes in both hands.
- Lowest note **C2** (MIDI 36, bars 1, 34, 40 LH c,); highest **C6** (MIDI 84, c''' in bars 1, 18, 22-23, 34).
- Notes per bar in notes.json (played): 1:40 2:40 3:37 4:31 5:34 6:34 7:34 8:47 9:37 10:38 11:32 12:32 13:32 14:30 15:37 16:24 17:39 18:40 19:29 20:28 21:30 22:30 23:29 24:33 25:39 26:35 27:32 28:33 29:30 30:30 31:32 32:32 33:37 34:40 35:40 36:31 37:45 38:38 39:43 40:28.
