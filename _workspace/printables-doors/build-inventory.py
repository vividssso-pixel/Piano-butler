# Writes inventory.json: the one list every printables page, PDF footer and band is generated from (Library, 10 Dec 2026).
# Grades: AMEB only. GK = 2026 AMEB Manual of Syllabuses (Music), "23. General Knowledge Test Requirements" (p. xii).
# TW = data_technical_ameb.js (Piano Syllabus 2026, Technical Work, pp. 13-61). ABRSM and Trinity: not read, so not claimed.
import json
ALL=['Prelim','G1','G2','G3','G4','G5','G6','G7','G8','CertP']; DIP=['AMusA','LMusA']
G2UP=ALL[2:]; G5UP=ALL[5:]; G7UP=ALL[7:]; TWALL=ALL[:9]
def S(slug,page,ref,card,h1,seo,text,grades,why,book=None):
    # ref: Reference page numbers, or a string of section ids for ?secs= (a bar starts a new page)
    return dict(kind='SINGLE',item='sheet-'+slug,slug=slug,page=page,ref_pages=ref,card=card,h1=h1,title=seo,text=text,grades=grades,grades_source=why,book=book)
# ref: None = not printed from the app any more. The fifteen one-page sheets of 19 Dec 2026 (her 16:16-16:19) are built by
# _workspace/ref-one-page-1219/, so make-sheet-pdfs.js leaves their PDFs alone.
singles=[
S('scale-fingering-chart','scale-fingering-chart',None,'All 24 scales: the fingers','Piano scale fingering chart','Piano Scale Fingering Chart: All 24 Major and Minor Scales (Free PDF)',
  'Every major and harmonic minor scale on one page, with the fingers for the right hand and the left hand. Keep it on the piano and colour a circle each time a scale comes out clean.',
  TWALL,'TW: every grade from Preliminary to Grade 8 sets scales (similar motion to Grade 6; other formats in Grades 7 and 8)','scales'),
S('staff-and-notes','staff-and-clefs',None,'The staff and the clefs','The staff and the clefs','The Staff and the Clefs: Free Printable Piano Chart',
  'The first page of reading music: every white key written on the grand staff, the four clefs, the lines and spaces with a rhyme for each, and the octave signs.',
  ALL,'GK item 1, every grade: "name and/or explain any notes, rests"'),
S('rhythm','notes-rests-and-rhythm',None,'Notes, rests and rhythm','Notes, rests and rhythm','Notes, Rests and Rhythm: Note Values Chart with Ties, Triplets and Syncopation (Free Printable)',
  'Every note and rest from the breve to the hemidemisemiquaver with its beats, then the rhythm words a pianist meets, each with a small drawn example.',
  ALL,'GK item 1, every grade: "notes, rests, signs, terms"'),
S('time-signatures','time-signatures-chart',[3],'Time signatures','Time signatures','Time Signatures Chart: Simple, Compound and Irregular Time (Free Printable)',
  'What the two numbers mean, and every common time signature sorted into simple, compound and irregular time.',
  ALL,'GK item 1, every grade: "signs"'),
S('signs','music-signs-and-symbols',None,'Signs: bars, repeats, sharps and flats','Music signs and symbols: bars, repeats, sharps and flats','Music Signs and Symbols for Piano: Repeats, D.C., D.S., Sharps and Flats (Free Printable)',
  'The signs that tell you what to play and where to go, each one drawn with its name: bar lines and repeats, D.C. and D.S., sharps and flats, and three short roads through a score with the bars in the order you play them.',
  ALL+DIP,'GK item 1, every grade: "signs"; diplomas: "the meaning of all markings contained in the score"'),
S('signs-loud-soft-touch','music-signs-dynamics-touch-pedals',None,'Signs: loud, soft, touch, pedals','Music signs and symbols: loud, soft, touch and pedals','Music Signs for Dynamics, Touch and Pedals (Free Printable Piano Chart)',
  'The signs that tell you how to play, each one drawn with its name: from ppp to fff, staccato, tenuto and accents, finger numbers, pauses, and the pedal marks.',
  ALL+DIP,'GK item 1, every grade: "signs"; diplomas: "the meaning of all markings contained in the score"'),
S('ornaments','ornaments-chart',None,'Ornaments','Ornaments and how to play them','Piano Ornaments Chart: Trill, Mordent, Turn, Appoggiatura (Free Printable)',
  'Each ornament drawn as it looks in the score, with its name, and beside it the notes it stands for, written out on the staff.',
  ALL+DIP,'GK item 1, every grade: "signs"; diplomas: "all markings contained in the score"'),
S('keys','key-signatures-chart',None,'Keys and key signatures','Key signatures chart','Key Signatures Chart: All Major and Minor Keys (Free Printable)',
  'Every key signature drawn on one page: the major key, its sharps or flats on the staff, and its relative minor side by side.',
  ALL,'GK item 1, every grade: "its key/tonality"; TW: scales in every grade','scales'),
S('related-keys-and-modes','related-keys-and-modes',None,'Related keys and transposition','Related keys, modulation and transposition','Related Keys, Modulation, Transposing and the Seven Modes (Free Printable)',
  'Which keys are close to which, how to spot a piece moving to a new key, how to move a tune to another key, and the seven modes with their steps.',
  G2UP+DIP,'GK item 2, Grades 2 and up: "identify key changes"; diplomas: "structure: ... keys"'),
S('scales-and-intervals','scale-patterns',None,'Scale patterns','Scale patterns: tones and semitones','Scale Patterns Chart: Tones and Semitones for Major, Minor, Chromatic and Pentatonic (Free Printable)',
  'The steps of seven scales as tones and semitones, each one also drawn on the staff: major, the three minors, chromatic, pentatonic and whole-tone.',
  TWALL,'TW: scales in every grade from Preliminary to Grade 8','scales'),
S('intervals','intervals-chart',None,'Intervals','Intervals chart','Intervals Chart: Perfect, Major, Minor, Augmented and Diminished (Free Printable)',
  'Every interval from the unison to the octave, in each of its qualities, drawn on the staff from C with its number of semitones.',
  [],'no practical-exam source found'),
S('every-scale','notes-of-every-scale',None,'Every scale: the notes','Every scale: the notes','Notes of Every Major and Minor Scale (Free Printable Chart)',
  'The notes of all the major scales and all the minor scales on one page, with the notes the harmonic and melodic minors change.',
  TWALL,'TW: scales in every grade from Preliminary to Grade 8','scales'),
S('chords','chords-chart',None,'Chords in a key','Chords in a key','Chords in a Key: Triads of the Major and Minor Scale with Roman Numerals (Free Printable)',
  'The triad on every note of a major and a minor key, drawn on the staff with its Roman numeral, its name and its kind.',
  ['G6','G7','G8'],'TW: chord progressions and dominant and diminished 7th arpeggios in Grades 6, 7 and 8','chords'),
S('inversions','inversions-and-figured-bass',None,'Inversions and figured bass','Chord inversions and figured bass','Chord Inversions and Figured Bass Chart (Free Printable)',
  'The inversions of a triad and of V7, what an inversion is for, how V7 goes home, and every common figure of figured bass, each drawn on the staff.',
  ['G6','G7','G8'],'TW: chord progressions in Grades 6, 7 and 8','chords'),
S('kinds-of-chords','kinds-of-chords',None,'Chord symbols','Chord symbols: the main kinds on C','Chord Symbols Chart: Major, Minor, Diminished, Augmented and Seventh Chords (Free Printable)',
  'Eleven kinds of chord drawn on C, each with its name, its symbol, the intervals it is built from and its notes.',
  ['G6','G7','G8'],'TW: dominant and diminished 7th arpeggios in Grades 6, 7 and 8','chords'),
S('cadences-and-non-chord-notes','cadences-and-non-chord-notes',None,'Cadences and non-chord notes','Cadences and non-chord notes','Cadences and Non-Chord Notes: Perfect, Plagal, Phrygian, Passing Notes, Suspensions (Free Printable)',
  'Seven cadences with their chords and their other names, and nine kinds of note that do not belong to the chord, each one drawn on the staff.',
  [],'none found in GK or TW'),
S('chromatic-chords','chromatic-chords',None,'Chromatic chords','Chromatic chords','Chromatic Chords: Secondary Dominants, Borrowed Chords, Neapolitan and Augmented 6ths (Free Printable)',
  'Twelve chords with a note from outside the key, each one drawn in C major with the chord it leads to.',
  [],'none found in GK or TW'),
S('how-to-play','italian-music-terms',None,'Words for speed and loudness','Italian music terms: speed and loudness','Italian Music Terms for Piano: Tempo and Dynamics Words (Free Printable)',
  'The words that tell you how fast and how loud, from Grave to Prestissimo and from pianississimo to fortississimo. Every word has a guide to saying it aloud.',
  ALL+DIP,'GK item 1, every grade: "terms"; diplomas: "terminology"'),
S('words-touch-mood','italian-words-for-touch-and-mood',None,'Words for touch and mood','Italian music terms: touch and mood','Italian Music Terms for Touch, Mood and Character (Free Printable)',
  'The words that tell you what touch and what mood, from legato to scherzando, with the little words such as poco and molto. Every word has a guide to saying it aloud.',
  ALL+DIP,'GK item 1, every grade: "terms"; diplomas: "terminology"'),
S('form','musical-form',None,'Form','Musical form','Musical Form Chart: Binary, Ternary, Rondo, Sonata Form and More (Free Printable)',
  'How a piece is built: eighteen forms drawn in blocks, sonata form in detail, the words for a tune, and the names for the parts of a piece.',
  G5UP+DIP,'GK item 3, Grades 5 and up: "explain form" (binary, ternary, rondo, theme and variations, sonata, fugue, minuet / scherzo and trio, through composed); diplomas: "structure"'),
S('texture','musical-texture',None,'Texture','Musical texture','Musical Texture: Monophonic, Homophonic, Polyphonic with Examples (Free Printable)',
  'How many lines sound at once and how they fit together: seven textures, each with a short example on the staff.',
  G5UP+DIP,'GK, Grades 5 and up: "style" includes texture'),
S('kinds-of-pieces','kinds-of-pieces',None,'Kinds of pieces','Kinds of pieces and dances','Sonata, Nocturne, Étude: Kinds of Piano Pieces and Dances Explained (Free Printable)',
  'What the title of a piece tells you: twenty-three kinds of piece, each in one line with the plan it usually has, and sixteen dances with their time signatures.',
  ALL+DIP,'GK item 1, every grade: "its title"; diplomas: "the significance of titles"'),
S('periods','periods-of-music',None,'Periods and composers','The periods of music and their composers','Periods of Music History and Their Composers: Renaissance to Today (Free Printable)',
  'A timeline of the periods and the keyboards of each time, then for each period its sound, how to play it at the piano and the composers pianists meet most, with their dates.',
  G5UP+DIP,'GK items 4 and 5, Grades 5 and up: "name the period ... and state the time frame", "discuss style"; Grade 7 and beyond: "the composer"; diplomas: "historical and stylistic context"'),
S('styles-in-between','movements-and-styles',None,'Styles in between','Movements and styles in music','Styles of Music History: Impressionism, Jazz, Minimalism and More (Free Printable)',
  'The styles between and inside the big periods, from plainchant to minimalism, each with its dates, its sound in one line and a few of its composers with their dates.',
  G5UP+DIP,'GK item 5, Grades 5 and up: "discuss style"; diplomas: "historical and stylistic context"'),
S('instruments','instruments-of-the-orchestra',None,'Instruments and their ranges','Instruments of the orchestra and their ranges','Instruments of the Orchestra: Clefs and Ranges, with Hertz (Free Printable)',
  'Every instrument and voice in score order: how it makes its sound, the clef it reads, its range in notes and in hertz, and how the transposing instruments sound.',
  [],'none found in GK or TW'),
]
# WITHDRAWN on her 19 Dec 2026 calls (16:34 Words about music: "이건 빼자"; 16:39 Technique, Aural). Off the shelf, every card, group and
# "More single pages" list. Their pages (noindex) and PDFs stay on disk; to bring one back, move its entry up into singles.
# (Words about music had one page only, its first having been empty since 10 Dec: the page she asked to drop was the whole sheet.)
withdrawn=[
# 19 Dec 2026, the shelf batch (17:34): two sheets became one; the tune words went to Form; transposing a tune went to Related keys, transposing instruments to Instruments.
# The old addresses move on; the old PDFs and pictures stay on disk.
S('cadences-and-melody','cadences-and-melody',[12],'Cadences and melody','Cadences and melody words','The Four Cadences and How a Melody Is Built (Free Printable)',
  'The four cadences with their chords, and the words for how a tune is put together: phrase, motif, sequence and more.',
  [],'none found in GK or TW'),
S('non-chord-notes','non-chord-notes',[14],'Non-chord notes','Non-chord notes','Non-Chord Notes: Passing Notes, Suspensions and Appoggiaturas (Free Printable)',
  'The notes in a tune that do not belong to the chord, each with its name, what it does and an example over a C major chord.',
  [],'none found in GK or TW'),
S('chromatic-and-transposition','chromatic-chords-and-transposition',[15],'Chromatic chords and transposition','Chromatic chords and transposition','Chromatic Chords and Transposing Instruments (Free Printable)',
  'The chords that borrow a note from outside the key, shown in C, and how to move a tune to a new key or read a transposing instrument.',
  [],'none found in GK or TW'),
# 19 Dec 2026, her 17:11 "겹치는 거 없이": every instrument stood on two sheets; its range is on Instruments now, and the old address moves there.
S('instrument-ranges','instrument-ranges',None,'Instrument ranges','The range of each instrument and voice','Instrument Ranges Chart: Lowest and Highest Notes, with Hertz (Free Printable)',
  'The lowest and highest note of each keyboard, string, woodwind and brass instrument and each voice, with the pitch in hertz.',
  [],'none found in GK or TW'),
S('technique','piano-technique',[28],'Technique','Piano technique words','Piano Technique Basics: Posture, Hand Shape and Touch (Free Printable)',
  'The words a teacher uses about how to play, each with one line on what to do: from finger numbers and posture to pedalling.',
  [],'not mapped: the piano syllabus objectives were not read line by line'),
S('aural','aural-skills',[29],'Aural','Aural skills, step by step','Aural Skills for Piano Students: What the Ear Learns, Step by Step (Free Printable)',
  'What the ear learns, in order: from clapping the beat to naming cadences by ear. It follows my own order of skills, not any exam board’s list.',
  [],'none claimed: the sheet itself says it is not an exam board’s list'),
S('words-about-music','words-about-music',[20],'Words about music','Words about music','Words About Music: Voices, Score, Repertoire and More (Free Printable)',
  'The four voices with their ranges, and a few words musicians use about music, each in one line.',
  [],'none found in GK or TW'),
]
books=[
 dict(kind='BOOK',item='scales-major',page='scales',card='Scales 1 · Major',public=True,grades=TWALL,grades_source='TW: scales in every grade'),
 dict(kind='BOOK',item='scales-minor',page='scales',card='Scales 2 · Minor',public=True,grades=TWALL,grades_source='TW: scales in every grade'),
 dict(kind='BOOK',item='chords',page='chords',card='Chords',public=False,grades=['G6','G7','G8'],grades_source='TW: chord progressions and 7th arpeggios in Grades 6 to 8'),
 dict(kind='BOOK',item='practice-diary',page='practice-diary',card='Practice Diary',public=False,grades=[],grades_source='not tied to a grade'),
]
BOOKLINE={'scales':('Scales','the free book of every major and minor scale, drawn on the keyboard with the fingers for both hands'),
          'chords':('Chords','the free book of chords, drawn on the keyboard with their notes and fingers')}
# extras.json: what is on each page, one way to use it, short answers taken from the sheet itself, and the AMEB line (sources as above)
X=json.load(open('extras.json'))
for s_ in singles: s_.update(X.get(s_['slug'],{}))
HOLD={}   # 19 Dec 2026: the four notes of 10 Dec are solved (cadences drawn, Today now, tuba, instrument names)
for s_ in singles:
    if s_['slug'] in HOLD: s_['hold']=HOLD[s_['slug']]
json.dump(dict(withdrawn=[w['page'] for w in withdrawn],singles=singles,books=books,booklines=BOOKLINE),open('inventory.json','w'),ensure_ascii=False,indent=1)
print(len(singles),'singles')
