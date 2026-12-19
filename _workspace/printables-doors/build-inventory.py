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
S('signs','music-signs-and-symbols',None,'Signs: staff, repeats, ornaments','Music signs and symbols: staff, repeats and ornaments','Music Signs and Symbols for Piano: Clefs, Repeats and Ornaments (Free Printable)',
  'The signs that tell you what to play and where to go, each one drawn with its name: clefs, octave signs, time signatures, bar lines and repeats, D.C. and D.S., sharps and flats, and ornaments.',
  ALL+DIP,'GK item 1, every grade: "signs"; diplomas: "the meaning of all markings contained in the score"'),
S('signs-loud-soft-touch','music-signs-dynamics-touch-pedals',None,'Signs: loud, soft, touch, pedals','Music signs and symbols: loud, soft, touch and pedals','Music Signs for Dynamics, Touch and Pedals (Free Printable Piano Chart)',
  'The signs that tell you how to play, each one drawn with its name: from ppp to fff, staccato, tenuto and accents, finger numbers, speed changes and pauses, and the pedal marks.',
  ALL+DIP,'GK item 1, every grade: "signs"; diplomas: "the meaning of all markings contained in the score"'),
S('ornaments','ornaments-chart',None,'Ornaments','Ornaments and how to play them','Piano Ornaments Chart: Trill, Mordent, Turn, Appoggiatura (Free Printable)',
  'Each ornament drawn as it looks in the score, with its name, and beside it the notes it stands for, written out on the staff.',
  ALL+DIP,'GK item 1, every grade: "signs"; diplomas: "all markings contained in the score"'),
S('keys','key-signatures-chart',[7],'Keys and key signatures','Key signatures chart','Key Signatures Chart: All Major and Minor Keys (Free Printable)',
  'Every key signature on one page, sharps on one side and flats on the other, each major key next to its relative minor.',
  ALL,'GK item 1, every grade: "its key/tonality"; TW: scales in every grade','scales'),
S('related-keys-and-modes','related-keys-and-modes',[8],'Related keys and modes','Related keys, modulation and the modes','Related Keys, Modulation and the Seven Modes (Free Printable)',
  'Which keys are close to which, how to spot a piece moving to a new key, and the seven modes with their steps.',
  G2UP+DIP,'GK item 2, Grades 2 and up: "identify key changes"; diplomas: "structure: ... keys"'),
S('scales-and-intervals','scales-and-intervals-chart',None,'Scale patterns and intervals','Scale patterns and intervals','Scale Patterns and Intervals Chart: Tones, Semitones and Interval Qualities (Free Printable)',
  'Every scale form as a pattern of tones and semitones, and every interval by number and quality, counted in semitones.',
  TWALL,'TW: scales in every grade from Preliminary to Grade 8 (intervals: no practical-exam source found)','scales'),
S('every-scale','notes-of-every-scale',None,'Every scale, note by note','Every scale, note by note','Notes of Every Major and Minor Scale (Free Printable Chart)',
  'The notes of all the major scales and all the minor scales on one page, with the notes the harmonic and melodic minors change.',
  TWALL,'TW: scales in every grade from Preliminary to Grade 8','scales'),
S('chords','chords-chart',None,'Chords','Chords: triads, inversions and figured bass','Piano Chords Chart: Triads, Inversions and Figured Bass (Free Printable)',
  'The chord on every note of the scale with its name, the inversions, and what the numbers of figured bass mean.',
  ['G6','G7','G8'],'TW: chord progressions and dominant and diminished 7th arpeggios in Grades 6, 7 and 8','chords'),
S('kinds-of-chords','kinds-of-chords',None,'Kinds of chords','Kinds of chords and their symbols','Chord Symbols Chart: Major, Minor, Diminished, Augmented and Seventh Chords (Free Printable)',
  'Every kind of chord with its symbol, the intervals it is built from and its notes on C, so you can build it on any root.',
  ['G6','G7','G8'],'TW: dominant and diminished 7th arpeggios in Grades 6, 7 and 8','chords'),
S('cadences-and-melody','cadences-and-melody',[12],'Cadences and melody','Cadences and melody words','The Four Cadences and How a Melody Is Built (Free Printable)',
  'The four cadences with their chords, and the words for how a tune is put together: phrase, motif, sequence and more.',
  [],'none found in GK or TW'),
S('non-chord-notes','non-chord-notes',[14],'Non-chord notes','Non-chord notes','Non-Chord Notes: Passing Notes, Suspensions and Appoggiaturas (Free Printable)',
  'The notes in a tune that do not belong to the chord, each with its name, what it does and an example over a C major chord.',
  [],'none found in GK or TW'),
S('chromatic-and-transposition','chromatic-chords-and-transposition',[15],'Chromatic chords and transposition','Chromatic chords and transposition','Chromatic Chords and Transposing Instruments (Free Printable)',
  'The chords that borrow a note from outside the key, shown in C, and how to move a tune to a new key or read a transposing instrument.',
  [],'none found in GK or TW'),
S('how-to-play','italian-music-terms',None,'Words for speed and loudness','Italian music terms: speed and loudness','Italian Music Terms for Piano: Tempo and Dynamics Words (Free Printable)',
  'The words that tell you how fast and how loud, from Grave to Prestissimo and from pianississimo to fortississimo. Every word has a guide to saying it aloud.',
  ALL+DIP,'GK item 1, every grade: "terms"; diplomas: "terminology"'),
S('words-touch-mood','italian-words-for-touch-and-mood',None,'Words for touch and mood','Italian music terms: touch and mood','Italian Music Terms for Touch, Mood and Character (Free Printable)',
  'The words that tell you what touch and what mood, from legato to scherzando, with the little words such as poco and molto. Every word has a guide to saying it aloud.',
  ALL+DIP,'GK item 1, every grade: "terms"; diplomas: "terminology"'),
S('words-about-music','words-about-music',[20],'Words about music','Words about music','Words About Music: Voices, Score, Repertoire and More (Free Printable)',
  'The four voices with their ranges, and a few words musicians use about music, each in one line.',
  [],'none found in GK or TW'),
S('form-and-texture','form-and-texture',[21],'Form and texture','Musical form and texture','Musical Form and Texture: Binary, Ternary, Rondo, Sonata Form (Free Printable)',
  'How a piece is built, with a letter plan for each form, and the words for how many lines are sounding at once.',
  G5UP+DIP,'GK item 3, Grades 5 and up: "explain form" (binary, ternary, rondo, variations, sonata, fugue, minuet and trio, through composed); diplomas: "structure"'),
S('kinds-of-pieces','kinds-of-pieces',[22],'Kinds of pieces','Kinds of pieces','Sonata, Nocturne, Étude: Kinds of Piano Pieces Explained (Free Printable)',
  'What the title of a piece tells you, in one line each: from sonata and sonatina to nocturne, étude and scherzo.',
  ALL+DIP,'GK item 1, every grade: "its title"; diplomas: "the significance of titles"'),
S('periods','periods-of-music',None,'Periods','The periods of music','Periods of Music History: Baroque, Classical, Romantic and Modern (Free Printable)',
  'A timeline from the Renaissance to today, with the dates of each period, what to listen for and a few of its composers.',
  G5UP+DIP,'GK items 4 and 5, Grades 5 and up: "name the period ... and state the time frame", "discuss style"; diplomas: "historical and stylistic context"'),
S('styles-in-between','movements-and-styles',None,'Movements and styles','Movements and styles in music','Styles of Music History: Impressionism, Ragtime, Minimalism and More (Free Printable)',
  'The styles between and inside the big periods, from plainchant to minimalism, each with its dates, its sound in one line and a few of its composers.',
  G5UP+DIP,'GK item 5, Grades 5 and up: "discuss style"; diplomas: "historical and stylistic context"'),
S('composers','composers-by-period',[25],'Composers','Composers by period','Piano Composers by Period, with Dates (Free Printable)',
  'A few of the composers pianists meet most, sorted by period and in order of birth, each with their dates.',
  G7UP+DIP,'GK: "In Grade 7 and beyond, candidates are asked about the composer"; diplomas: "composers"'),
S('instruments','instruments-of-the-orchestra',None,'Instruments','Instruments of the orchestra','Instruments of the Orchestra: Families and Clefs (Free Printable)',
  'The families of the orchestra, how each one makes its sound and which clef it reads, and the order of an orchestral score.',
  [],'none found in GK or TW'),
S('instrument-ranges','instrument-ranges',None,'Instrument ranges','The range of each instrument and voice','Instrument Ranges Chart: Lowest and Highest Notes, with Hertz (Free Printable)',
  'The lowest and highest note of each keyboard, string, woodwind and brass instrument and each voice, with the pitch in hertz.',
  [],'none found in GK or TW'),
S('technique','piano-technique',[28],'Technique','Piano technique words','Piano Technique Basics: Posture, Hand Shape and Touch (Free Printable)',
  'The words a teacher uses about how to play, each with one line on what to do: from finger numbers and posture to pedalling.',
  [],'not mapped: the piano syllabus objectives were not read line by line'),
S('aural','aural-skills',[29],'Aural','Aural skills, step by step','Aural Skills for Piano Students: What the Ear Learns, Step by Step (Free Printable)',
  'What the ear learns, in order: from clapping the beat to naming cadences by ear. It follows my own order of skills, not any exam board’s list.',
  [],'none claimed: the sheet itself says it is not an exam board’s list'),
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
HOLD={'cadences-and-melody':'a leftover row ("a longer verse"); no cadence shown in notes','styles-in-between':'"Today now"','composers':'Rachmaninoff is Modern here and Late Romantic on the Periods sheet','instruments':'Tuba in F; names differ from the ranges sheet','instrument-ranges':'names differ from the instruments sheet','aural':'two rows say the same; ear training is not yet checked by her','words-about-music':'one thin page left after its empty first page was dropped'}
for s_ in singles:
    if s_['slug'] in HOLD: s_['hold']=HOLD[s_['slug']]
json.dump(dict(singles=singles,books=books,booklines=BOOKLINE),open('inventory.json','w'),ensure_ascii=False,indent=1)
print(len(singles),'singles')
