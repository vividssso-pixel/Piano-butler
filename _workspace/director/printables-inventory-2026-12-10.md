# Printables inventory (Library, 10 Dec 2026)

Every item on `printables.html`, generated from `_workspace/printables-doors/inventory.json` by `make-inventory-md.py`. Nothing here is a guess: each column names where it was read.

- **Address, title, description, share image, held or public, download event:** read from the page files on the Mac on 10 Dec. "Held" = the page has `noindex` and its card on printables.html is `hidden`. "download: yes" = the page loads `lib/pb-measure.js` and its button carries `data-pb-item`, checked in Chromium (one `download` {item, from_page, from} per click, `check-pages.js`).
- **Grades (AMEB only):** GK = *2026 AMEB Manual of Syllabuses (Music)*, "23. General Knowledge Test Requirements", p. xii (comprehensive practical exams). TW = `data_technical_ameb.js` (Piano Syllabus 2026, Technical Work, pp. 13-61).
- **ABRSM and Trinity: unknown.** Their syllabus requirements were not read for this table (only their repertoire lists are on the Mac under ABRSM/ and Trinity/, plus a Syllabus folder not yet checked), so no ABRSM or Trinity grade is claimed.
- A sheet "serves" a grade only where the source names its topic. "none" = no line found in GK or TW; it is not a judgement of the sheet.

## Single pages (22)

| Item | Ready? | Address | State | download | Title | Share image | AMEB grades it serves | Source of the grades | Leads to |
|---|---|---|---|---|---|---|---|---|---|
| All 24 scales: the fingers | READY | `/printables/scale-fingering-chart.html` | held | yes (`sheet-scale-fingering-chart`) | Piano Scale Fingering Chart: All 24 Major and Minor Scales (Free PDF) | `/printables/img/sheets/scale-fingering-chart-page-1.jpg` | Prelim, G1, G2, G3, G4, G5, G6, G7, G8 | TW: every grade from Preliminary to Grade 8 sets scales (similar motion to Grade 6; other formats in Grades 7 and 8) | scales |
| The staff and notes | READY | `/printables/staff-clefs-and-note-values.html` | held | yes (`sheet-staff-and-notes`) | Staff, Clefs and Note Values: Free Printable Piano Chart | `/printables/img/sheets/staff-clefs-and-note-values-page-1.jpg` | Prelim, G1, G2, G3, G4, G5, G6, G7, G8, CertP | GK item 1, every grade: "name and/or explain any notes, rests" | the shelf |
| Rhythm | READY | `/printables/rhythm-terms.html` | held | yes (`sheet-rhythm`) | Rhythm Terms: Dots, Ties, Triplets and Syncopation (Free Printable) | `/printables/img/sheets/rhythm-terms-page-1.jpg` | Prelim, G1, G2, G3, G4, G5, G6, G7, G8, CertP | GK item 1, every grade: "notes, rests, signs, terms" | the shelf |
| Time signatures | READY | `/printables/time-signatures-chart.html` | held | yes (`sheet-time-signatures`) | Time Signatures Chart: Simple, Compound and Irregular Time (Free Printable) | `/printables/img/sheets/time-signatures-chart-page-1.jpg` | Prelim, G1, G2, G3, G4, G5, G6, G7, G8, CertP | GK item 1, every grade: "signs" | the shelf |
| Signs | HOLD: gliss. printed over its line; caesura drawn through the whole staff | `/printables/music-signs-and-symbols.html` | held | yes (`sheet-signs`) | Music Signs and Symbols for Piano: Free Printable Chart | `/printables/img/sheets/music-signs-and-symbols-page-1.jpg` | Prelim, G1, G2, G3, G4, G5, G6, G7, G8, CertP, AMusA, LMusA | GK item 1, every grade: "signs"; diplomas: "the meaning of all markings contained in the score" | the shelf |
| Ornaments | READY | `/printables/ornaments-chart.html` | held | yes (`sheet-ornaments`) | Piano Ornaments Chart: Trill, Mordent, Turn, Appoggiatura (Free Printable) | `/printables/img/sheets/ornaments-chart-page-1.jpg` | Prelim, G1, G2, G3, G4, G5, G6, G7, G8, CertP, AMusA, LMusA | GK item 1, every grade: "signs"; diplomas: "all markings contained in the score" | the shelf |
| Keys and key signatures | READY | `/printables/key-signatures-chart.html` | held | yes (`sheet-keys`) | Key Signatures Chart: All Major and Minor Keys (Free Printable) | `/printables/img/sheets/key-signatures-chart-page-1.jpg` | Prelim, G1, G2, G3, G4, G5, G6, G7, G8, CertP | GK item 1, every grade: "its key/tonality"; TW: scales in every grade | scales |
| Related keys and modes | READY | `/printables/related-keys-and-modes.html` | held | yes (`sheet-related-keys-and-modes`) | Related Keys, Modulation and the Seven Modes (Free Printable) | `/printables/img/sheets/related-keys-and-modes-page-1.jpg` | G2, G3, G4, G5, G6, G7, G8, CertP, AMusA, LMusA | GK item 2, Grades 2 and up: "identify key changes"; diplomas: "structure: ... keys" | the shelf |
| Scales and intervals | READY | `/printables/scales-and-intervals-chart.html` | held | yes (`sheet-scales-and-intervals`) | Scale Patterns and Intervals Chart: Tones, Semitones and Interval Qualities (Free Printable) | `/printables/img/sheets/scales-and-intervals-chart-page-1.jpg` | Prelim, G1, G2, G3, G4, G5, G6, G7, G8 | TW: scales in every grade from Preliminary to Grade 8 (intervals: no practical-exam source found) | scales |
| Chords | READY | `/printables/chords-chart.html` | held | yes (`sheet-chords`) | Piano Chords Chart: Triads, Inversions, Figured Bass and Chord Symbols (Free Printable) | `/printables/img/sheets/chords-chart-page-1.jpg` | G6, G7, G8 | TW: chord progressions and dominant and diminished 7th arpeggios in Grades 6, 7 and 8 | chords |
| Cadences and melody | HOLD: a leftover row ("a longer verse"); no cadence shown in notes | `/printables/cadences-and-melody.html` | held | yes (`sheet-cadences-and-melody`) | The Four Cadences and How a Melody Is Built (Free Printable) | `/printables/img/sheets/cadences-and-melody-page-1.jpg` | none | none found in GK or TW | the shelf |
| Non-chord notes | READY | `/printables/non-chord-notes.html` | held | yes (`sheet-non-chord-notes`) | Non-Chord Notes: Passing Notes, Suspensions and Appoggiaturas (Free Printable) | `/printables/img/sheets/non-chord-notes-page-1.jpg` | none | none found in GK or TW | the shelf |
| Chromatic chords and transposition | READY | `/printables/chromatic-chords-and-transposition.html` | held | yes (`sheet-chromatic-and-transposition`) | Chromatic Chords and Transposing Instruments (Free Printable) | `/printables/img/sheets/chromatic-chords-and-transposition-page-1.jpg` | none | none found in GK or TW | the shelf |
| Words for how to play | READY | `/printables/italian-music-terms.html` | held | yes (`sheet-how-to-play`) | Italian Music Terms for Piano: Tempo, Dynamics and Expression Words (Free Printable) | `/printables/img/sheets/italian-music-terms-page-1.jpg` | Prelim, G1, G2, G3, G4, G5, G6, G7, G8, CertP, AMusA, LMusA | GK item 1, every grade: "terms"; diplomas: "terminology" | the shelf |
| Words about music | HOLD: one thin page left after its empty first page was dropped | `/printables/words-about-music.html` | held | yes (`sheet-words-about-music`) | Words About Music: Voices, Score, Repertoire and More (Free Printable) | `/printables/img/sheets/words-about-music-page-1.jpg` | none | none found in GK or TW | the shelf |
| Form and texture | READY | `/printables/form-and-texture.html` | held | yes (`sheet-form-and-texture`) | Musical Form and Texture: Binary, Ternary, Rondo, Sonata Form (Free Printable) | `/printables/img/sheets/form-and-texture-page-1.jpg` | G5, G6, G7, G8, CertP, AMusA, LMusA | GK item 3, Grades 5 and up: "explain form" (binary, ternary, rondo, variations, sonata, fugue, minuet and trio, through composed); diplomas: "structure" | the shelf |
| Kinds of pieces | READY | `/printables/kinds-of-pieces.html` | held | yes (`sheet-kinds-of-pieces`) | Sonata, Nocturne, Étude: Kinds of Piano Pieces Explained (Free Printable) | `/printables/img/sheets/kinds-of-pieces-page-1.jpg` | Prelim, G1, G2, G3, G4, G5, G6, G7, G8, CertP, AMusA, LMusA | GK item 1, every grade: "its title"; diplomas: "the significance of titles" | the shelf |
| Periods | HOLD: page 2 heading does not fit its list; "Today now" | `/printables/periods-of-music.html` | held | yes (`sheet-periods`) | Periods of Music History: Baroque, Classical, Romantic and Modern (Free Printable) | `/printables/img/sheets/periods-of-music-page-1.jpg` | G5, G6, G7, G8, CertP, AMusA, LMusA | GK items 4 and 5, Grades 5 and up: "name the period ... and state the time frame", "discuss style"; diplomas: "historical and stylistic context" | the shelf |
| Composers | HOLD: Rachmaninoff is Modern here and Late Romantic on the Periods sheet | `/printables/composers-by-period.html` | held | yes (`sheet-composers`) | Piano Composers by Period, with Dates (Free Printable) | `/printables/img/sheets/composers-by-period-page-1.jpg` | G7, G8, CertP, AMusA, LMusA | GK: "In Grade 7 and beyond, candidates are asked about the composer"; diplomas: "composers" | the shelf |
| Instruments | HOLD: Tuba in F; names differ between the two pages; note numbers hard to read | `/printables/instruments-of-the-orchestra.html` | held | yes (`sheet-instruments`) | Instruments of the Orchestra: Families, Clefs and Ranges (Free Printable) | `/printables/img/sheets/instruments-of-the-orchestra-page-1.jpg` | none | none found in GK or TW | the shelf |
| Technique | READY | `/printables/piano-technique.html` | held | yes (`sheet-technique`) | Piano Technique Basics: Posture, Hand Shape and Touch (Free Printable) | `/printables/img/sheets/piano-technique-page-1.jpg` | none | not mapped: the piano syllabus objectives were not read line by line | the shelf |
| Aural | HOLD: two rows say the same; ear training is not yet checked by her | `/printables/aural-skills.html` | held | yes (`sheet-aural`) | Aural Skills for Piano Students: What the Ear Learns, Step by Step (Free Printable) | `/printables/img/sheets/aural-skills-page-1.jpg` | none | none claimed: the sheet itself says it is not an exam board’s list | the shelf |

Descriptions (meta description = the page's sentences):

- **All 24 scales: the fingers:** Every major and harmonic minor scale on one page, with the fingers for the right hand and the left hand. Keep it on the piano and colour a circle each time a scale comes out clean.
- **The staff and notes:** The first page of reading music: the clefs, every white key written on the grand staff, the lines and spaces, and how long each note and rest lasts.
- **Rhythm:** The rhythm words a pianist meets, each explained in one line: from the dot and the tie to hemiola and rubato.
- **Time signatures:** What the two numbers mean, and every common time signature sorted into simple, compound and irregular time.
- **Signs:** The signs printed on a page of piano music, each drawn with its name and what to do: bar lines, sharps and flats, dynamics, touch, ornaments, pedals and the signs that tell you where to go.
- **Ornaments:** Each ornament with its sign, what to play, and the notes written out on C.
- **Keys and key signatures:** Every key signature on one page, sharps on one side and flats on the other, each major key next to its relative minor.
- **Related keys and modes:** Which keys are close to which, how to spot a piece moving to a new key, and the seven modes with their steps.
- **Scales and intervals:** Every scale form as a pattern of tones and semitones, every interval by number and quality, and the notes of every major and minor scale.
- **Chords:** The chord on every note of the scale, the inversions, the numbers of figured bass, and every kind of chord with its symbol, shown on C.
- **Cadences and melody:** The four cadences with their chords, and the words for how a tune is put together: phrase, motif, sequence and more.
- **Non-chord notes:** The notes in a tune that do not belong to the chord, each with its name, what it does and an example over a C major chord.
- **Chromatic chords and transposition:** The chords that borrow a note from outside the key, shown in C, and how to move a tune to a new key or read a transposing instrument.
- **Words for how to play:** The words printed above and between the staves, sorted by what they tell you: how fast, how loud, what touch and what mood. Many have a guide to saying them aloud.
- **Words about music:** The four voices with their ranges, and a few words musicians use about music, each in one line.
- **Form and texture:** How a piece is built, with a letter plan for each form, and the words for how many lines are sounding at once.
- **Kinds of pieces:** What the title of a piece tells you, in one line each: from sonata and sonatina to nocturne, étude and scherzo.
- **Periods:** A timeline from the Renaissance to today, with the dates of each period, what to listen for and a few of its composers. A second page has the styles in between.
- **Composers:** A few of the composers pianists meet most, sorted by period and in order of birth, each with their dates.
- **Instruments:** The families of the orchestra, how each one makes its sound and which clef it reads, the order of an orchestral score, and the range of each instrument and voice.
- **Technique:** The words a teacher uses about how to play, each with one line on what to do: from finger numbers and posture to pedalling.
- **Aural:** What the ear learns, in order: from clapping the beat to naming cadences by ear. It follows my own order of skills, not any exam board’s list.

## Books (4 cards, 3 pages)

| Item | Ready? | Address | State | download | Title | Share image | AMEB grades | Source |
|---|---|---|---|---|---|---|---|
| Scales 1 · Major | `/printables/scales.html` | PUBLIC | yes | Scales: a Free Printable Piano Scale Book | `/printables/img/scales.jpg` | Prelim, G1, G2, G3, G4, G5, G6, G7, G8 | TW: scales in every grade |
| Scales 2 · Minor | `/printables/scales.html` | PUBLIC | yes | Scales: a Free Printable Piano Scale Book | `/printables/img/scales.jpg` | Prelim, G1, G2, G3, G4, G5, G6, G7, G8 | TW: scales in every grade |
| Chords | `/printables/chords.html` | held | yes | Chords: a Free Printable Piano Chord Book | `/printables/img/chords.jpg` | G6, G7, G8 | TW: chord progressions and 7th arpeggios in Grades 6 to 8 |
| Practice Diary | `/printables/practice-diary.html` | held | yes | Free Printable Piano Practice Diary (12 weeks) | `/printables/img/practice-diary.jpg` | none | not tied to a grade |

## Which single pages serve each AMEB list (for the bands, step 6)

| List | Single pages |
|---|---|
| Prelim | All 24 scales: the fingers; The staff and notes; Rhythm; Time signatures; Signs; Ornaments; Keys and key signatures; Scales and intervals; Words for how to play; Kinds of pieces |
| G1 | All 24 scales: the fingers; The staff and notes; Rhythm; Time signatures; Signs; Ornaments; Keys and key signatures; Scales and intervals; Words for how to play; Kinds of pieces |
| G2 | All 24 scales: the fingers; The staff and notes; Rhythm; Time signatures; Signs; Ornaments; Keys and key signatures; Related keys and modes; Scales and intervals; Words for how to play; Kinds of pieces |
| G3 | All 24 scales: the fingers; The staff and notes; Rhythm; Time signatures; Signs; Ornaments; Keys and key signatures; Related keys and modes; Scales and intervals; Words for how to play; Kinds of pieces |
| G4 | All 24 scales: the fingers; The staff and notes; Rhythm; Time signatures; Signs; Ornaments; Keys and key signatures; Related keys and modes; Scales and intervals; Words for how to play; Kinds of pieces |
| G5 | All 24 scales: the fingers; The staff and notes; Rhythm; Time signatures; Signs; Ornaments; Keys and key signatures; Related keys and modes; Scales and intervals; Words for how to play; Form and texture; Kinds of pieces; Periods |
| G6 | All 24 scales: the fingers; The staff and notes; Rhythm; Time signatures; Signs; Ornaments; Keys and key signatures; Related keys and modes; Scales and intervals; Chords; Words for how to play; Form and texture; Kinds of pieces; Periods |
| G7 | All 24 scales: the fingers; The staff and notes; Rhythm; Time signatures; Signs; Ornaments; Keys and key signatures; Related keys and modes; Scales and intervals; Chords; Words for how to play; Form and texture; Kinds of pieces; Periods; Composers |
| G8 | All 24 scales: the fingers; The staff and notes; Rhythm; Time signatures; Signs; Ornaments; Keys and key signatures; Related keys and modes; Scales and intervals; Chords; Words for how to play; Form and texture; Kinds of pieces; Periods; Composers |
| CertP | The staff and notes; Rhythm; Time signatures; Signs; Ornaments; Keys and key signatures; Related keys and modes; Words for how to play; Form and texture; Kinds of pieces; Periods; Composers |
| AMusA | Signs; Ornaments; Related keys and modes; Words for how to play; Form and texture; Kinds of pieces; Periods; Composers |
| LMusA | Signs; Ornaments; Related keys and modes; Words for how to play; Form and texture; Kinds of pieces; Periods; Composers |

ABRSM and Trinity lists (grades and diplomas): no band can be justified yet; their requirements have not been read.

## Checked by three fresh reviewers (10 Dec evening)

Every page of every sheet was read as a picture by a reviewer who did not make it (31 pages). Fixed the same evening: the staff sheet split in two (its table was cut off), the cut-off time signature cards, the trill example, "On G, G7", the accented passing note example (E D C), "Au mouvement" (former speed), "They share all, or all but one, of its notes", "by year of birth", "Five of the seven white-key majors" on the fingering chart, the app-only lines. "Tempo giusto: at a consistent speed" was kept: it is the AMEB Manual's own wording.
READY = no definite or likely error left. HOLD = the reason is in the table; these stay closed until fixed and checked.
Left as they are on READY sheets (taste or convention, her call): a heading printed twice on some tables; half-empty pages; pronunciation guides on only some terms; the speed list not strictly slow to fast in its third column; "Italian/French/German 6th" wording.
