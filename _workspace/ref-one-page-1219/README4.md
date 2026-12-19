# Part 4: Cadences and melody, Non-chord notes, Chromatic chords and transposition, drawn (19 Dec 2026; her 17:10 "이거 해줘", the Director's note 17:11)

All three stay HELD (noindex; cards hidden). Only these three PDFs and their six pictures changed; the web pages did not.
Build: `engrave4.py` (LilyPond 2.25.12, fonts as engrave2.py) -> `engraved4.json`; `build4.py <repo> <out>`; `print.js`; `../one-kit-1219/no-number.py`; `pages4.py <repo> <pdf dir>`.

| Sheet | filled before -> after (measure.py; bands) | drawn examples | body type |
|---|---|---|---|
| Cadences and melody | 61 % (57) -> 100 % (100) | 0 -> 14: four cadences in C major and A minor, six melody examples | 10.1 -> 10.5 pt |
| Non-chord notes | 39 % (38) -> 100 % (96) | 0 -> 9 | 10.1 -> 10.1 pt |
| Chromatic chords and transposition | 82 % (79) -> 100 % (100) | 0 -> 8: seven chords with where they go, one tune written / heard | 10.1 -> 11.3 pt |

Nothing was dropped. Words changed from the old sheets (the rest is kept): sequence "higher or lower, often by a step" (Handbook p. 117: higher or lower); question and answer "from chord V ... the key note";
"on a strong beat" for "on the beat" (accented passing note, appoggiatura); appoggiatura example F-E for A-G (a clearer clash); French / German 6th say which note is added (D, E♭);
German 6th "often goes to Ic, then V"; arrows end on the chord's numeral; the transposing steps and the clarinet line; the old A-G, C D E columns are now the drawings. New: "Find them in your piece" (Handbook p. 140).

Facts: Handbook pp. 104-106 (V of V, borrowed chord), 108-109 (cadences), 115-117 (motif, phrase, sequence), 139-140 (five of the nine non-chord notes). NOT in the Handbook: échappée, changing notes, pedal point,
accented passing note by name, Neapolitan and augmented 6ths, transposing instruments. The AMEB Manual 2026 names the Neapolitan, augmented 6ths, anticipation, appoggiatura, changing notes, suspension, accented and unaccented passing and auxiliary
notes but does not explain them, so their spelling and behaviour were checked on the web on 19 Dec: Open Music Theory (viva.pressbooks.pub/openmusictheory/chapter/embellishing-tones; pressbooks.nebraska.edu/openmusictheory, augmented 6ths),
musictheory.pugetsound.edu (NonChordTonesIntroduction), open.lib.umn.edu/musiccomposition (augmented-sixth-chords). The Neapolitan's resolution and the instrument table were checked by the reviewer's own reading only.
engrave4.py stops if a chord's notes do not match its name, if two chords make parallel 5ths or octaves, if a coral note is not outside its chord, or if the clarinet part is not a major 2nd higher throughout.

Fresh reviewer (read every note off the pictures): no wrong note; 4 wording blockers and most points fixed afterwards, NOT reviewed a second time. Left: the first chord of the cadence pictures is not part of the cadence (a line says so);
the anticipation lands on C in first inversion; short examples stand alone in wide boxes. Not checked: a real print, Safari, the site's viewer, anyone's ear.
`../printables-doors/build-inventory.py` still says HOLD "no cadence shown in notes" for the first sheet: no longer true.
