# Review 3: the fixes, and the numbers

Pixels are on the 170 dpi pictures in rv/. Notes were read on 170 and 300 dpi pictures and compared with the engraving source.

## (a) BLOCKERS

None. The three old blockers are gone, and no change brought a wrong note, cut text or overlap.
1. chords, A minor: G sharp is drawn in III+, V and vii°. V = E G# B, vii° = G# B D. Labels, table and text agree.
2. texture, polyphonic bar 1: left hand C | F E | A | G F. Beats are octave, 10th, 10th, 12th; the 7th after beat 1 passes.
3. texture, homophonic: C E G for three beats, G B D on beat 4, then C.

Texture, all seven: every bar adds up to 4/4; no unresolved clash on a beat. Chordal: no parallel 5ths or octaves between any two of the four parts.
Inversions: Ic = G + G C E, V = G + G B D, I = C + E G C, right on both staves. The coral root is right in all 20 chords. All eight figured-bass chords match figures and letters.
Form: the three-voice fugue plan and the sonata strip are right and readable.

## (b) POINTS STILL WORTH FIXING

New, or seen now:
1. texture, polyphonic bar 2: ends on V (D over G) at a final bar line, so it sounds unfinished (old point 5 was the same fault, now fixed in the Alberti example). Fix: right hand E D crotchets, C minim; left hand C E quavers, G crotchet, C minim.
2. chords, table heading "IN AM" (x 1171, y 1005): the capitals turn Am into AM, on a sheet where capital means major. Fix: keep the small m ("IN Am").
3. form, footnote "Navy: the first idea; the other colours: something new": not true of the second chorus, the returning B's, or ground bass. There "new 1" and "new 4" are both coral, yet different music. Fix: "In each plan, the same colour is the same music", and another fill for "new 4" (for example white with a coral border).
4. form, sonata strip: "2nd subject" in the exposition touches both ends of its block (x 351-467, y 1464). Fix: smaller type or a wider block.
5. intervals, "A semitone is the very next key, a tone two semitones: that is the keys in between, plus one." "That" has nothing to point to. Fix: "To count semitones: the keys in between, plus one."
6. periods, Modern: pedal is still said twice. Fix: "pedal and time as marked; touch for colour in Debussy and Ravel; ...".

Old points not done (numbers of review2.md):
- 29 chord symbols: the double flat in NOTES (x 1212, y 1368) is still heavier and lower than its neighbours.
- 30, 31: scale patterns and texture still leave the right third of most rows empty.
- 32 keys: eight rows against seven, staves of different lengths.
- 33 intervals: the ledger lines of the two unison Cs still nearly join; the augmented unison and 2nd still sit higher than their neighbours.
- 34 inversions: the last figured-bass row is still five short lines; "2)" stands alone.
- 35-38, 41 lone last words: form "episodes", "changes", "again"; kinds of pieces "movements", "upbeat", "beat", "accents"; periods "noises"; chords "key.", "scale."; ornaments "forth", "fast"; rhythm "two", "bar"; staff "them."
- 39 signs: tremolo names two kinds, one is drawn.
- 45: the page box "1" on single sheets.

Optional: inversions, cadential 6-4: B falls to G in the middle of the last chord. Allowed in an inner part; G C E in the right hand would let B rise to C.

## (c) NUMBERS IN counts.md

Wrong or misleading:
1. Instrument ranges: "22 ranges" -> **23** (keyboards 4, strings 6, woodwind 5, brass 4, voices 4), before and after.
2. Periods and composers: "28 -> 36 composers" counts only the old Composers sheet. The old Periods p. 1 named 8 more (Tallis, Palestrina, Byrd, Vivaldi, Clara Schumann, Joplin, Cage, Reich), and this row merges both sheets. Right: **36 -> 36 composers; with dates 28 -> 36**. No composer is new.
3. Notes, rests and rhythm: the total 26 is right, the explanation is not: "13 cards / words" gives 25. Right: **12 values + 14 rhythm words (12 cards, one of them holding two words, + rubato)**.

Right, recounted:
- Pages: before 21 sheets, 28 pages (7 sheets of two pages); after 26 sheets, 26 pages (21 new + 5 unchanged).
- Entries: staff 12; old notes 14, old rhythm 11; signs 86 -> 40 + 46 = 86; ornaments 10 -> 12; keys 15; scales 7; intervals 13 -> 27; every scale 30; triads 7 -> 14; figures 8, old lines 5, panels 4; chord symbols 11; words 119 -> 51 + 68 = 119; forms 9 -> 18 + sonata form, 9 parts; textures 7; pieces 15 -> 23 + 16 dances; styles 10; instruments 5 + 6; technique 11, aural 11, words about music 13.
- Drawn: staff 5; notes 26 -> 37; ornaments 24; keys 17; scales 7; intervals 27; triads 7 -> 14; inversions 20; symbols 11; words 1 (the fermata); form 19; texture 7; timeline 1. "86 drawn" for signs includes signs that are only words (rit., con Ped.): call them "signs shown".
- Filled: measure.py run again gives the same measure.json, and the table copies it correctly. Checked by eye with the page heights: chords p. 1 (94), composers (35), rhythm (41), ornaments (47), kinds of pieces (54), periods p. 1 (51), notes p. 2 (56), all within 1; after: form, texture, keys, staff full to the foot.

What "filled" does not say: it is the lowest ink, so empty space at the side does not count (scale patterns and texture read 100 and 99 with the right third of most rows empty). Texture's 99 is a rounding effect: its footnote lies below the measured area.
Not checked: cadences, non-chord notes, chromatic chords (music), web addresses, QR codes.
