# Part 5: the reference shelf batch (Director's note 19 Dec 17:34)

Order and numbers: `sheets.py` (SHELF, ORDER, NUM). Run, in this folder:
`python3 engrave5.py` (LilyPond; `engraved5.json`), then `build.py`, `build2.py`, `build3.py`, `build5.py` `<root> <html dir>`, `node print.js <html dir> <pdf dir> ../reference-sheets-1214/fonts-fontsource.css`,
`python3 head5.py <the app's time-signatures.pdf> <pdf dir>/time-signatures.pdf <out.pdf>` (only the header label changes; give it the print without a number), `python3 pages5.py <root> <pdf dir>`.
`build4.py`, `pages.py`, `pages3.py`, `pages4.py` are history: do not run them after this. The three open sheets are in the kit `../ref-shelf-1219/`.

Checks: `node t-pages.js <url>` (ALL_OPEN=1 after the shelf is opened), `measure.py`, `audit.py`; engrave5.py asserts the notes of each chord, no parallel 5ths or octaves, the transposition and the whole copy of the canon. 24 of 24 QR codes decode to their own page.
A second reader (a fresh agent) read every note of the nine sheets changed: no wrong note; one wrong sentence (the natural in figured bass) and the misleading ones were corrected. Left, for her or a later run: Time signatures prints its title and big numbers in a fallback font (an old fault of the app's print); its "top number" line does not explain compound time; organ pedals C1 supposes a 16-foot stop.

Sources: Handbook p. 108 (the cadences and their other names), pp. 104-107 (secondary dominants, borrowed iv, ♭VI, ♭VII), pp. 115-119 (motif, phrase, sequence, imitation); AMEB Manual of Syllabuses 2026 (iv6 - V Phrygian cadence, Tierce de Picardie, cadential Ic, secondary dominants).
From the web, 19 Dec 2026 (not in the Handbook): Phrygian cadence sfcm.edu/node/26073; Picardy third fiveable.me; vii°7/V pressbooks.pub/harmonyandmusicianshipwithsolfege, musictheory.pugetsound.edu; transposing instruments teoria.com/en/articles/transposing/01.php, 8notes.com, mymusictheory.com.
From general knowledge, not looked up: the fugue's second entry is the answer, usually in the dominant; a tenor written in the treble clef sounds an octave lower.
