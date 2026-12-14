# Content of the three reference sheets rebuilt on 14 Dec 2026 (Library; Director's note 00:39, her 00:07 "응").
# Every meaning is the Handbook's own wording (The Piano Butler Handbook, whole PDF, page numbers below are the printed ones),
# or, where the Handbook has no entry, the wording the app's Reference tables (ref42, drills.src.html) already print.
# Source tag per line: "HB p. N" = Handbook page; "ref42" = kept from the app's Reference sheet as printed on 10 Dec.

# ---------------------------------------------------------------- Signs (two pages)
# (id, glyph, name, meaning, source). glyph None = the app's own drawing for that id (src/signs.html); a string = text drawn
# in the app's italic serif, like its pp / D.C. cards.
# 14 Dec 13:31 (Director; her 13:29 "유용하게 쓰일 수 있는 건 추가해도 좋으니 ... 많이 나오는 기호들 ... 밸런스 맞게"): 16 signs added
# that the AMEB, ABRSM and Trinity theory syllabuses list for Grades 1-5 and the Handbook explains (README, "Signs: more signs,
# balanced"); groups reordered so the two pages carry about the same. New drawings: new_signs.py.
SIGNS = [
  [  # page 1
    ('Staff and clefs', [
      ('staff', None, 'staff (stave)', 'five lines and four spaces: higher on the staff, higher in pitch', 'HB p. 25'),
      ('treble', None, 'treble clef (G clef)', 'curls round line 2: that line is the G above middle C', 'HB p. 25'),
      ('bass', None, 'bass clef (F clef)', 'its two dots hug line 4: that line is the F below middle C', 'HB p. 25'),
      ('brace', None, 'brace', 'joins the treble and bass staves: the grand staff', 'HB p. 26'),
      ('ledger', None, 'ledger lines', 'short lines for notes above or below the staff', 'HB p. 30'),
    ]),
    ('Hands', [
      ('finger', None, 'finger numbers', 'the same in both hands: the thumb is 1, the little finger 5', 'HB p. 19'),
      ('rhlh', None, 'r.h. · l.h.', 'right hand · left hand', 'HB p. 144 (glossary)'),
      ('mdms', None, 'm.d. · m.s.', 'right hand · left hand (French: M.D. · M.G.)', 'HB p. 143 (glossary); AMEB Theory of Music Gr. 3 (M.D., M.G.)'),
    ]),
    ('Time', [
      ('timesig', None, 'time signature', 'top: how many counts in a bar; bottom: which note gets one count (4 = crotchet)', 'HB p. 49'),
      ('common', None, 'common time', 'the same as 4/4: four crotchets in a bar', 'HB p. 50'),
      ('cut', None, 'cut common time (alla breve)', 'the same as 2/2: two minims in a bar', 'HB p. 50'),
      ('triplet', None, 'triplet', 'three equal notes in the time of two, marked 3', 'HB p. 44'),
    ]),
    ('Bars and repeats', [
      ('bar', None, 'bar line', 'divides the music into bars', 'HB p. 48'),
      ('dbar', None, 'double bar line', 'the end of a section, or a change of key, time signature or tempo', 'HB p. 48 (and a change of key: review 14 Dec)'),
      ('fbar', None, 'final bar line', 'the end of the piece', 'HB p. 48'),
      ('repeat', None, 'repeat signs', 'play the bars between them twice; with only the end sign, go back to the start', 'HB p. 56'),
      ('volta', None, '1st and 2nd time bars', 'first time, play the 1st-time bar; after the repeat, skip it and play the 2nd-time bar', 'HB p. 56'),
      ('multirest', None, 'multi-bar rest', 'rest for the number of bars written above it', 'our words; ABRSM Music Theory Qual. Spec. v1.2 p. 18 (multiple-bar rests)'),
    ]),
    ('Sharps and flats', [
      ('sharp', None, 'sharp', 'one key to the right (a semitone higher)', 'HB p. 33'),
      ('flat', None, 'flat', 'one key to the left (a semitone lower)', 'HB p. 33'),
      ('natural', None, 'natural', 'cancels a sharp or flat', 'HB p. 33'),
      ('dsharp', None, 'double sharp', 'two semitones higher', 'ref42'),
      ('dflat', None, 'double flat', 'two semitones lower', 'ref42'),
      ('keysig', None, 'key signature', 'the sharps or flats at the start of every line: they hold until the key signature changes', 'HB p. 78'),
    ]),
    ('Loud and soft', [
      ('ppp', 'ppp', 'pianississimo', 'as soft as possible', 'HB p. 145 (glossary)'),
      ('pp', None, 'pianissimo', 'very soft', 'HB p. 59'),
      ('p', None, 'piano', 'soft', 'HB p. 59'),
      ('mp', None, 'mezzo-piano', 'half soft', 'HB p. 59'),
      ('mf', None, 'mezzo-forte', 'half loud', 'HB p. 59'),
      ('f', None, 'forte', 'loud', 'HB p. 59'),
      ('ff', None, 'fortissimo', 'very loud', 'HB p. 59'),
      ('fff', 'fff', 'fortississimo', 'as loud as possible', 'HB p. 142 (glossary)'),
      ('cresc', None, 'crescendo (cresc.)', 'getting louder, little by little', 'HB p. 60'),
      ('dim', None, 'diminuendo (dim.)', 'getting softer, little by little', 'HB p. 60'),
      ('sf', None, 'sforzando (sfz, sf)', 'one note made suddenly strong', 'HB p. 60'),
      ('sfp', 'sfp', 'sforzando-piano', 'a strong accent, then soft at once', 'HB p. 145 (glossary)'),
      ('fp', None, 'forte-piano', 'loud, then soft at once', 'HB p. 60'),
      ('rfz', 'rfz', 'rinforzando (rfz, rf)', 'a sudden stress on a note or a short group', 'HB p. 144 (glossary)'),
      ('subp', 'subito p', 'subito p', 'suddenly soft', 'HB p. 60'),
    ]),
  ],
  [  # page 2
    ('Touch', [
      ('slur', None, 'slur (legato)', 'join the notes smoothly, no gap', 'HB p. 61'),
      ('phrase', None, 'phrase mark', 'a long slur over a line of tune: one musical sentence', 'HB p. 62'),
      ('tie', None, 'tie', 'joins two notes of the same pitch: one longer sound', 'HB p. 145 (glossary)'),
      ('stacc', None, 'staccato', 'short and detached: let go early', 'HB p. 61'),
      ('staccatissimo', None, 'staccatissimo', 'very short: a wedge, shorter than a dot', 'HB p. 61'),
      ('ten', None, 'tenuto', 'hold the full length, leaning a little', 'HB p. 61'),
      ('mezzostacc', None, 'mezzo-staccato (portato)', 'dots under a slur: a little detached, gently', 'HB p. 61'),
      ('accent', None, 'accent', 'a stronger start to the note', 'HB p. 61'),
      ('marcato', None, 'marcato', 'stronger than an accent, and a little detached', 'HB p. 61'),
      ('arp', None, 'spread chord (arpeggiando)', 'play its notes quickly from the bottom up', 'HB p. 145 (glossary)'),
      ('gliss', None, 'glissando (gliss.)', 'slide quickly over the keys', 'HB p. 142 (glossary)'),
      ('tremolo', None, 'tremolo', 'one note repeated, or two notes taking turns, very quickly', 'HB p. 145 (glossary)'),
    ]),
    ('Ornaments', [
      ('trill', None, 'trill', 'the note and the one above, back and forth', 'HB p. 71'),
      ('mord', None, 'upper mordent', 'note, above, note: one flick', 'HB p. 71'),
      ('lmord', None, 'lower mordent', 'note, below, note', 'HB p. 72'),
      ('turn', None, 'turn', 'above, note, below, note', 'HB p. 72'),
      ('iturn', None, 'inverted turn', 'below, note, above, note', 'HB p. 143 (glossary)'),
      ('acc', None, 'acciaccatura', 'slash: crushed in, as fast as you can', 'HB p. 73'),
      ('app', None, 'appoggiatura', 'no slash: it leans, taking about half the time', 'HB p. 73'),
    ]),
    ('Finding your way', [
      ('dc', None, 'D.C. (da capo)', '“from the head”: go back to the very beginning', 'HB p. 57'),
      ('dcfine', None, 'D.C. al Fine', 'go back to the beginning, then stop at Fine', 'HB p. 57'),
      ('ds', None, 'D.S. (dal segno)', '“from the sign”: go back to the segno', 'HB p. 57'),
      ('dscoda', None, 'D.S. al Coda', 'go back to the segno; at To Coda, jump to the coda', 'HB p. 57'),
      ('segno', None, 'segno', 'the sign D.S. sends you back to', 'ref42 (“the sign”); HB p. 57'),
      ('fine', None, 'Fine', '“the end”: after a D.C. or D.S., stop here', 'HB p. 57'),
      ('tocoda', 'To Coda', 'To Coda', 'after a D.C. or D.S., jump to the coda sign and play the ending', 'HB p. 57'),
      ('coda', None, 'coda', 'the sign where the ending starts: To Coda jumps here', 'HB p. 57'),
      ('8va', None, '8va', 'an octave higher', 'ref42'),
      ('8vb', None, '8vb', 'an octave lower', 'ref42'),
      ('15ma', None, '15ma', 'two octaves higher', 'ref42'),
      ('loco', 'loco', 'loco', 'at the normal pitch again (after 8va)', 'HB p. 143 (glossary)'),
      ('breath', None, 'breath mark', 'a small break', 'ref42'),
      ('caesura', None, 'caesura', 'a full stop in the sound', 'ref42'),
    ]),
    ('Speed', [
      ('rit', 'rit.', 'rit. (ritardando)', 'gradually slower', 'HB p. 65'),
      ('rall', 'rall.', 'rall. (rallentando)', 'gradually slower', 'HB p. 65'),
      ('accel', 'accel.', 'accel. (accelerando)', 'gradually faster', 'HB p. 65'),
      ('atempo', 'a tempo', 'a tempo', 'back to the speed before', 'HB p. 65'),
      ('fermata', None, 'fermata (pause)', 'hold longer than written, then go on', 'HB p. 65'),
      ('metro', None, 'metronome mark (M.M.)', 'beats a minute: here 60 crotchets a minute', 'HB p. 64; AMEB Theory of Music Gr. 3 (MM.)'),
    ]),
    ('Pedals', [
      ('ped', None, 'Ped. … ✱', 'sustain pedal: down at Ped., up at the star', 'HB pp. 68-69'),
      ('pedline', None, 'pedal line', 'down where it starts, a notch for each change, up where it ends', 'HB p. 69'),
      ('conped', 'con Ped.', 'con Ped.', 'with the pedal (you choose the changes)', 'HB p. 69'),
      ('senzaped', 'senza Ped.', 'senza Ped.', 'without the pedal', 'HB p. 69'),
      ('simile', 'Ped. simile', 'Ped. simile', 'go on pedalling the same way', 'HB p. 69'),
      ('unacorda', None, 'una corda (u.c.)', 'the left, soft pedal: a softer, gentler sound', 'HB p. 68'),
      ('trecorde', None, 'tre corde (t.c.)', 'lift the soft pedal', 'HB p. 68'),
      ('sost', None, 'sostenuto pedal', 'the middle pedal: holds only the notes already down', 'HB p. 68'),
    ]),
  ],
]

# ---------------------------------------------------------------- Words for how to play (Italian words in the Handbook only)
# (word, meaning, HB page). Pronunciation guides are kept from the 10 Dec sheet (ref42) where it had one for the word.
WORDS = [
  [  # page 1
    ('Speed, slow to fast', [
      ('Grave', 'very slow and solemn', 64), ('Largo', 'very slow and broad', 64),
      ('Lento', 'slow', 64), ('Larghetto', 'rather slow: a little faster than Largo', 64),
      ('Adagio', 'slow, at ease', 64), ('Adagietto', 'a little faster than Adagio', 64),
      ('Andante', 'at a walking pace', 64), ('Andantino', 'a little faster than Andante', 64),
      ('Moderato', 'at a moderate speed', 64), ('Allegretto', 'fairly fast, a little slower than Allegro', 64),
      ('Allegro moderato', 'moderately quick', 64), ('Allegro', 'fast and lively', 64),
      ('Vivace', 'lively and brisk', 64), ('Vivo', 'lively and quick', 64),
      ('Presto', 'very fast', 64), ('Prestissimo', 'as fast as possible', 64),
    ]),
    ('Changing speed', [
      ('accelerando (accel.)', 'gradually faster', 65), ('stringendo (string.)', 'pressing on: getting faster', 65),
      ('ritardando (rit.)', 'gradually slower', 65), ('rallentando (rall.)', 'gradually slower', 65),
      ('ritenuto (riten.)', 'held back: slower at once', 65), ('allargando (allarg.)', 'broadening: slower, and often louder', 65),
      ('più mosso', 'faster', 65), ('meno mosso', 'slower', 65),
      ('a tempo', 'back to the speed before', 65), ('Tempo primo (Tempo I)', 'back to the first speed', 65),
      ('l’istesso tempo', 'the same speed: the beat stays when the time signature changes', 65),
      ('Tempo giusto', 'in strict time, at a suitable speed', 64),
      ('fermata', 'a pause: hold the note longer than written', 65),
      ('rubato', 'time stretched and given back, for expression', 46),
    ]),
    ('Loud and soft', [
      ('pianississimo (ppp)', 'as soft as possible', 59), ('pianissimo (pp)', 'very soft', 59),
      ('piano (p)', 'soft', 59), ('mezzo-piano (mp)', 'half soft', 59),
      ('mezzo-forte (mf)', 'half loud', 59), ('forte (f)', 'loud', 59),
      ('fortissimo (ff)', 'very loud', 59), ('fortississimo (fff)', 'as loud as possible', 59),
      ('crescendo (cresc.)', 'getting louder, little by little', 60), ('diminuendo (dim.)', 'getting softer, little by little', 60),
      ('decrescendo (decresc.)', 'gradually softer: the same as diminuendo', 60),
      ('sforzando (sfz, sf)', 'one note made suddenly strong', 60), ('sforzando-piano (sfp)', 'a strong accent, then soft at once', 60),
      ('forte-piano (fp)', 'loud, then soft at once', 60), ('rinforzando (rfz, rf)', 'reinforced: a sudden stress on a note or a short group', 60),
      ('mezza voce', 'at half voice: softly', 59), ('sotto voce', 'in an undertone: very quietly', 59),
      ('calando', 'getting softer and slower', 65), ('morendo', 'dying away: softer and slower', 65),
      ('smorzando (smorz.)', 'fading away', 65), ('perdendosi', 'losing itself: dying away to nothing', 65),
    ]),
  ],
  [  # page 2
    ('Touch', [
      ('legato', 'smoothly joined', 61), ('legatissimo', 'very smoothly', 67),
      ('staccato', 'short and detached', 61), ('staccatissimo', 'very short', 61),
      ('mezzo-staccato (portato)', 'a little detached, gently', 61), ('tenuto', 'hold the note its full length', 61),
      ('marcato', 'stronger than an accent, a little detached', 61), ('non-legato', 'slightly separated, not short', 61),
    ]),
    ('Mood and character', [
      ('affettuoso', 'with affection, tenderly', 67), ('agitato', 'agitated, restless', 67),
      ('alla marcia', 'in the style of a march', 67), ('amabile', 'lovingly, sweetly', 67),
      ('animato', 'lively, animated', 67), ('appassionato', 'passionately', 67),
      ('brillante', 'brilliantly', 67), ('calmato', 'calm, calmed', 67),
      ('cantabile', 'in a singing style', 67), ('cantando', 'singing', 67),
      ('con anima', 'with feeling, with soul', 67), ('con brio', 'with spirit', 67),
      ('con fuoco', 'with fire', 67), ('con grazia', 'with grace', 67),
      ('con moto', 'with movement', 67), ('deciso', 'decisively, firmly', 67),
      ('delicato', 'delicately', 67), ('dolce', 'sweetly', 67),
      ('dolcissimo', 'very sweetly', 67), ('dolente', 'sorrowfully', 67),
      ('energico', 'with energy', 67), ('espressivo (espress.)', 'with feeling', 67),
      ('giocoso', 'playfully', 67), ('grazioso', 'gracefully', 67),
      ('lamentoso', 'mournfully', 67), ('largamente', 'broadly', 67),
      ('leggiero', 'lightly', 67), ('maestoso', 'majestically', 67),
      ('marziale', 'in a military style', 67), ('mesto', 'sadly', 67),
      ('misterioso', 'mysteriously', 67), ('pastorale', 'in a calm, country style', 67),
      ('pesante', 'heavily', 67), ('risoluto', 'resolutely, boldly', 67),
      ('scherzando', 'jokingly, playfully', 67), ('semplice', 'simply', 67),
      ('sonoro', 'with a full, rich tone', 67), ('sostenuto', 'sustained', 67),
      ('spiritoso', 'with spirit', 67), ('teneramente', 'tenderly', 67),
      ('tranquillo', 'calmly', 67),
    ]),
    ('Little words', [
      ('assai', 'very', 66), ('ben', 'well (ben marcato: well marked)', 66),
      ('come prima', 'as at first', 66), ('molto', 'very', 65),
      ('poco', 'a little', 65), ('poco a poco', 'little by little', 65),
      ('più', 'more', 65), ('meno', 'less', 65),
      ('non troppo', 'not too much', 66), ('poi', 'then', 66),
      ('quasi', 'almost, as if', 66), ('sempre', 'always', 66),
      ('subito', '“suddenly”: subito p, suddenly soft', 60),
    ]),
    ('In the score', [
      ('attacca', 'go straight on to the next part', None), ('segue', 'go on in the same way', None),
      ('tutti', 'all', None), ('volti subito (V.S.)', 'turn the page quickly', None),
      ('m.d. (mano destra)', 'right hand', None), ('m.s. (mano sinistra)', 'left hand', None),
    ]),
  ],
]

# ---------------------------------------------------------------- Pronunciation guides for EVERY word above (her 14 Dec 13:32 "발음 표시 전부")
# Style as the 10 Dec sheet: English-reader spelling, the stressed syllable in capitals, a double consonant written
# twice across the syllables (stahk-KAH-toh); a word with an abbreviation gets the guide for the full word(s).
# Stress checked against the Italian IPA of Wiktionary (it) and DiPI (Canepari), see README "Every word said aloud".
# Changed from the 10 Dec guides: Allegro ah-LEH-groh -> ahl-LEH-groh (the double l, as Allegretto, Allargando);
# mezzo MET-tsoh -> MED-dzoh (mèzzo "half" has a voiced z in Italian: /ˈmɛddzo/); grazia, grazioso GRAHT-tsyah, graht-TSYOH-zoh
# (z between vowels is double, /ˈɡrat.t͡sja/); sostenuto soh-steh-NOO-toh (s + consonant starts the syllable, as eh-spres-SEE-voh).
SAY = {
  # Speed, slow to fast
  'Grave': 'GRAH-veh', 'Largo': 'LAR-goh', 'Lento': 'LEN-toh', 'Larghetto': 'lar-GET-toh',
  'Adagio': 'ah-DAH-joh', 'Adagietto': 'ah-dah-JET-toh', 'Andante': 'ahn-DAHN-teh', 'Andantino': 'ahn-dahn-TEE-noh',
  'Moderato': 'moh-deh-RAH-toh', 'Allegretto': 'ahl-leh-GRET-toh', 'Allegro moderato': 'ahl-LEH-groh moh-deh-RAH-toh',
  'Allegro': 'ahl-LEH-groh', 'Vivace': 'vee-VAH-cheh', 'Vivo': 'VEE-voh', 'Presto': 'PREH-stoh',
  'Prestissimo': 'preh-STEES-see-moh',
  # Changing speed
  'accelerando (accel.)': 'aht-cheh-leh-RAHN-doh', 'stringendo (string.)': 'streen-JEN-doh',
  'ritardando (rit.)': 'ree-tar-DAHN-doh', 'rallentando (rall.)': 'rahl-len-TAHN-doh',
  'ritenuto (riten.)': 'ree-teh-NOO-toh', 'allargando (allarg.)': 'ahl-lar-GAHN-doh',
  'più mosso': 'pyoo MOHS-soh', 'meno mosso': 'MEH-noh MOHS-soh', 'a tempo': 'ah TEM-poh',
  'Tempo primo (Tempo I)': 'TEM-poh PREE-moh', 'l’istesso tempo': 'lee-STES-soh TEM-poh',
  'Tempo giusto': 'TEM-poh JOO-stoh', 'fermata': 'fer-MAH-tah', 'rubato': 'roo-BAH-toh',
  # Loud and soft
  'pianississimo (ppp)': 'pyah-nees-SEES-see-moh', 'pianissimo (pp)': 'pyah-NEES-see-moh', 'piano (p)': 'PYAH-noh',
  'mezzo-piano (mp)': 'MED-dzoh PYAH-noh', 'mezzo-forte (mf)': 'MED-dzoh FOR-teh', 'forte (f)': 'FOR-teh',
  'fortissimo (ff)': 'for-TEES-see-moh', 'fortississimo (fff)': 'for-tees-SEES-see-moh',
  'crescendo (cresc.)': 'kreh-SHEN-doh', 'diminuendo (dim.)': 'dee-mee-noo-EN-doh',
  'decrescendo (decresc.)': 'deh-kreh-SHEN-doh', 'sforzando (sfz, sf)': 'sfor-TSAHN-doh',
  'sforzando-piano (sfp)': 'sfor-TSAHN-doh PYAH-noh', 'forte-piano (fp)': 'FOR-teh PYAH-noh',
  'rinforzando (rfz, rf)': 'reen-for-TSAHN-doh', 'mezza voce': 'MED-dzah VOH-cheh', 'sotto voce': 'SOT-toh VOH-cheh',
  'calando': 'kah-LAHN-doh', 'morendo': 'moh-REN-doh', 'smorzando (smorz.)': 'smor-TSAHN-doh',
  'perdendosi': 'per-DEN-doh-see',
  # Touch
  'legato': 'leh-GAH-toh', 'legatissimo': 'leh-gah-TEES-see-moh', 'staccato': 'stahk-KAH-toh',
  'staccatissimo': 'stahk-kah-TEES-see-moh', 'mezzo-staccato (portato)': 'MED-dzoh stahk-KAH-toh · por-TAH-toh',
  'tenuto': 'teh-NOO-toh', 'marcato': 'mar-KAH-toh', 'non-legato': 'nohn leh-GAH-toh',
  # Mood and character
  'affettuoso': 'ahf-fet-too-OH-zoh', 'agitato': 'ah-jee-TAH-toh', 'alla marcia': 'AHL-lah MAR-chah',
  'amabile': 'ah-MAH-bee-leh', 'animato': 'ah-nee-MAH-toh', 'appassionato': 'ahp-pahs-syoh-NAH-toh',
  'brillante': 'breel-LAHN-teh', 'calmato': 'kahl-MAH-toh', 'cantabile': 'kahn-TAH-bee-leh',
  'cantando': 'kahn-TAHN-doh', 'con anima': 'kohn AH-nee-mah', 'con brio': 'kohn BREE-oh',
  'con fuoco': 'kohn FWOH-koh', 'con grazia': 'kohn GRAHT-tsyah', 'con moto': 'kohn MOH-toh',
  'deciso': 'deh-CHEE-zoh', 'delicato': 'deh-lee-KAH-toh', 'dolce': 'DOHL-cheh', 'dolcissimo': 'dohl-CHEES-see-moh',
  'dolente': 'doh-LEN-teh', 'energico': 'eh-NER-jee-koh', 'espressivo (espress.)': 'eh-spres-SEE-voh',
  'giocoso': 'joh-KOH-zoh', 'grazioso': 'graht-TSYOH-zoh', 'lamentoso': 'lah-men-TOH-zoh',
  'largamente': 'lar-gah-MEN-teh', 'leggiero': 'led-JEH-roh', 'maestoso': 'mah-eh-STOH-zoh',
  'marziale': 'mar-TSYAH-leh', 'mesto': 'MEH-stoh', 'misterioso': 'mee-steh-RYOH-zoh',
  'pastorale': 'pah-stoh-RAH-leh', 'pesante': 'peh-ZAHN-teh', 'risoluto': 'ree-zoh-LOO-toh',
  'scherzando': 'skair-TSAHN-doh', 'semplice': 'SEM-plee-cheh', 'sonoro': 'soh-NOH-roh',
  'sostenuto': 'soh-steh-NOO-toh', 'spiritoso': 'spee-ree-TOH-zoh', 'teneramente': 'teh-neh-rah-MEN-teh',
  'tranquillo': 'trahn-KWEEL-loh',
  # Little words
  'assai': 'ahs-SAH-ee', 'ben': 'BEN', 'come prima': 'KOH-meh PREE-mah', 'molto': 'MOHL-toh', 'poco': 'POH-koh',
  'poco a poco': 'POH-koh ah POH-koh', 'più': 'PYOO', 'meno': 'MEH-noh', 'non troppo': 'nohn TROP-poh',
  'poi': 'POY', 'quasi': 'KWAH-zee', 'sempre': 'SEM-preh', 'subito': 'SOO-bee-toh',
  # In the score
  'attacca': 'aht-TAHK-kah', 'segue': 'SEH-gweh', 'tutti': 'TOOT-tee', 'volti subito (V.S.)': 'VOHL-tee SOO-bee-toh',
  'm.d. (mano destra)': 'MAH-noh DEH-strah', 'm.s. (mano sinistra)': 'MAH-noh see-NEE-strah',
}
