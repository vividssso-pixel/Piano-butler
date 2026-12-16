"""Model piece analysis, third piece (rooms run 16 Dec 2026; Director's note 13:52): F. Chopin, Nouvelle Étude No. 1 in
F minor, piece by piece, then the whole, on the recipe of MODEL.md. Notes: chopin/body.ly, typed from the Bote & Bock
edition [1880], pp. 128-129 (SOURCES.md BB), every system laid beside the scan (chopin/cmp00-12.png; chopin/ENCODING.md).
Times are crotchet beats: bar b starts at 4(b-1) (¢: two minim beats a bar = four crotchets).
Facts: SOURCES.md rows C1-C11, P1; anything read from our notes says so."""

def bb(b, beat=1):
    return 4 * (b - 1) + (beat - 1)

SLUG = 'chopin-nouvelle-etude-1-f-minor'
NOTES_FILE = 'chopin/notes.json'
BPB, PICK = 4, 0
TEMPO = 120          # crotchets a minute = 60 minims: Andantino, no number printed (#C5); our choice
SLOW = 0.6
END = 268
HEARD = [(0, END)]
PRACTICE = False
ROLL_WRITTEN = True   # the picture shows written lengths; the sound keeps the printed pedal
HOLDS = [(bb(67), 2)]   # the last chord's pause (#C8): held 2 beats longer

KEYS = {'Fm': ('F minor', '#f4d3da'), 'Db': ('D♭ major', '#dfe1f4'), 'tr': ('On the way: through several keys', '#ecebf2')}
SECTIONS = [
 ('Alone', 0, bb(9), 'Fm', 'Each hand alone'),
 ('Together', bb(9), bb(22), 'Fm', 'Both hands, three against four'),
 ('Away', bb(22), bb(41), 'tr', 'Travelling; D♭ major at bar 33'),
 ('Agitato', bb(41), bb(57), 'tr', 'Loud and restless, then calmer'),
 ('Home', bb(57), END, 'Fm', 'F minor again, softly'),
]
KEYSPANS = [(0, bb(22), 'Fm'), (bb(22), bb(33), 'tr'), (bb(33), bb(34), 'Db'), (bb(34), bb(57), 'tr'), (bb(57), END, 'Fm')]   # D♭ major named at bar 33 only (#C9; reviewer 16 Dec)
MOMENTS = [
 (bb(9), 'Both', 'Both hands together from bar 9.'),
 (bb(33), 'dolce', 'D♭ major, sweetly.'),
 (bb(41), 'f agitato', 'Loud and restless.'),
 (bb(57), 'p', 'Home: F minor again, softly.'),
]
RULER = [1, 9, 22, 41, 57, 67]

PIECES = [
 dict(id='p1', sec='Alone', title='The right hand alone', s=0, e=bb(5), bars='bars 1-4',
  words=['The right hand plays alone, softly: [dyn|p].',
         'Its notes come in threes, three in each half of the bar: [triplet3|triplets].',
         'Feel two big beats in a bar, not four: [cut|cut time].'],
  more='Bars 1-4: the right hand alone (#C7), p (#C8). ¢: two minim beats in a bar; the right hand plays crotchet triplets, three to each half-bar (#C5, #C6). [andantino|Andantino].',
  terms=['triplet3', 'cut', 'dyn', 'andantino']),
 dict(id='p2', sec='Alone', title='The left hand alone', s=bb(5), e=bb(9), bars='bars 5-8',
  words=['Now the left hand plays alone.',
         'It rolls up and down a [chord|chord]: [broken|broken chords].',
         'Four notes in each half of the bar.',
         'The words say [semprelegato|sempre legato]: always smooth.'],
  more='Bars 5-8: the left hand alone; the right hand rests after bar 5’s first beat (#C7). sempre legato, bar 5 (#C8). Quavers, four to each half-bar (#C6). The pedal is held from bar 5 to bar 9 (BB p. 128, read).',
  terms=['broken', 'semprelegato', 'ped']),
 dict(id='p3', sec='Together', title='Together: three against four', s=bb(9), e=bb(13), bars='bars 9-12',
  words=['Now both hands play together.',
         'In each half of the bar: right hand three notes, left hand four.',
         'That is [threefour|three against four]. The first notes meet; the others fall in between.'],
  more='From bar 9 both hands (#C7): three against four in each half-bar (#C6).',
  terms=['threefour']),
 dict(id='p4', sec='Together', title='As smooth as you can', s=bb(13), e=bb(17), bars='bars 13-16',
  words=['A new word: [legatissimo|sempre legatissimo]. As smooth as you can.',
         'The music grows a little louder: [cresc|cresc.]'],
  more='sempre legatissimo and cresc. in bar 13 (#C8).',
  terms=['legatissimo', 'cresc']),
 dict(id='p5', sec='Together', title='Settling on F', s=bb(17), e=bb(22), bars='bars 17-21',
  words=['For four bars the left hand starts each bar on C.',
         'It gets softer: [dim|dim.]',
         'Then the tune settles on F, softly, in bar 21.'],
  more='Left hand on C in bars 17-20, F in bar 21 (read from the notes). dim. in bar 19, p in bar 21 (#C8).',
  terms=['dim']),
 dict(id='p6', sec='Away', title='Pairs of notes', s=bb(22), e=bb(25), bars='bars 22-24',
  words=['The tune turns into pairs of notes.',
         'E♭ F, then D♭ E♭, then C D♭. Each pair steps lower.'],
  more='Bars 22-24: the tune in repeated pairs of notes, E♭ F, D♭ E♭, C D♭ (#C9).',
  terms=[]),
 dict(id='p7', sec='Away', title='The opening, higher up', s=bb(25), e=bb(29), bars='bars 25-28',
  words=['Listen: the shape of bar 1 comes back.',
         'But it starts five notes higher.',
         'Louder, then softer: [cresc|cresc.], then [dim|dim.]'],
  more='Bar 1: B C D♭ B♭ F; bar 25: F♯ G A♭ F C, the same figure a fifth higher (#C9). cresc. bar 25, dim. bar 27 (BB, read).',
  terms=['cresc']),
 dict(id='p8', sec='Away', title='Over a low C', s=bb(29), e=bb(33), bars='bars 29-32',
  words=['The left hand starts each bar on a low C.',
         'Above it, the tune steps down.'],
  more='Low C at the start of bars 29-32 in the left hand (read from the notes). p in bar 29, cresc. in bar 31 (BB, read).',
  terms=[]),
 dict(id='p9', sec='Away', title='D-flat major, sweetly', s=bb(33), e=bb(37), bars='bars 33-36',
  words=['A new colour: D♭ [major|major]. It sounds warmer.',
         '[dolce|dolce] means sweetly.'],
  more='Bar 33: D♭ major, the left hand D♭ A♭ D♭ F (#C9); dolce (#C8). dim. in bar 35 (#C8).',
  terms=['dolce', 'major']),
 dict(id='p10', sec='Away', title='Climbing', s=bb(37), e=bb(41), bars='bars 37-40',
  words=['The music grows louder again.',
         'In bar 39 the right hand reaches the highest note of the piece.'],
  more='cresc. in bar 37 (BB, read). The highest note of the study, C♭ two octaves above middle C, is in bar 39 (read from the notes).',
  terms=['cresc']),
 dict(id='p11', sec='Agitato', title='Loud and restless', s=bb(41), e=bb(47), bars='bars 41-46',
  words=['[dyn|f]: loud. [agitato|agitato]: restless, excited.',
         'Then more and more: [piu|più cresc.]'],
  more='f agitato in bar 41; più cresc. in bar 45 (#C8).',
  terms=['agitato', 'piu']),
 dict(id='p12', sec='Agitato', title='Strong notes', s=bb(47), e=bb(53), bars='bars 47-52',
  words=['A sudden push on some notes: [rf|rf].',
         'Then louder still: [piu|più f].'],
  more='rf in bar 49; più f in bar 51 (#C8).',
  terms=['rf', 'piu']),
 dict(id='p13', sec='Agitato', title='Calming down', s=bb(53), e=bb(57), bars='bars 53-56',
  words=['Now it gets calmer.',
         'It gets softer, ready to go home.'],
  more='dim. in bar 55 (#C8).',
  terms=['dim']),
 dict(id='p14', sec='Home', title='Home, softly', s=bb(57), e=bb(63), bars='bars 57-62',
  words=['F minor again, and soft: p, then pp, very soft.',
         '[rit|rit.]: slow down, little by little.'],
  more='p in bar 57, pp in bar 58, rit. in bar 62 (#C8, #C8b). The small notes in bars 57-58 are an alternative printed in the edition (#C10); the sound plays the main notes.',
  terms=['rit', 'dyn']),
 dict(id='p15', sec='Home', title='The end', s=bb(63), e=END, bars='bars 63-67',
  words=['[lento|lento]: slow. Very soft.',
         'The last chord is F [minor|minor]. Hold it: a [fermata|pause sign].'],
  more='lento and pp in bar 66, fermata in bar 67 (#C8). The last chord: F, A♭, C (read from the notes).',
  terms=['lento', 'fermata']),
]

KNOW = [
 ('Who and when', ['Frédéric Chopin wrote this music. He lived from 1810 to 1849.',
                   'He wrote it in 1839, for a big book of piano lessons.'],
  'Written in 1839 for the [methode|Méthode des méthodes de piano] of Ignaz Moscheles and François-Joseph Fétis (#C1), published in November 1840 (#C2). The 1880 edition heads it “Etudes de Perfection de la Méthode des Méthodes” (#C4).'),
 ('What it is', ['An [etude|étude] is a study: a piece that trains one skill.',
                 'This one trains [threefour|three against four] and a smooth, singing tune.'],
  'The first of Chopin’s three “Nouvelles Études”; Andantino, ¢, F minor, 67 bars (#C5); three against four (#C6).'),
 ('Its style', ['Chopin lived in the [romantic|Romantic] time of music.',
                'Its music loves long singing tunes, full of feeling.',
                'Words like dolce and agitato tell the mood.'],
  'Romantic period (#P1). Printed words: sempre legato, sempre legatissimo, dolce, f agitato, rit., lento (#C8).'),
 ('Its plan', ['First each hand alone, then both together.',
               'Then a journey away. Then loud and restless.',
               'Then home to F minor, softly, slower and slower.'],
  'Bars 1-8 each hand alone (#C7); 9-21 together; 22-40 travelling (pairs of notes, the opening a fifth higher, D♭ at 33: #C9); 41-56 f agitato (#C8); 57-67 home, p, rit., lento (#C8).'),
 ('At the piano', ['Learn it the way it begins: right hand alone, left hand alone, then together, slowly.',
                   'Join every note with your fingers.',
                   'Change the [ped|pedal] where the score shows it, so nothing smudges.'],
  'Pedal marks (Ped. and *) are printed in almost every bar (BB, read). Our playback takes Andantino as 60 minims a minute (our choice; no number is printed).'),
]

def _nt(name, kid, what, src, piece, where):
    return dict(name=name, kid=kid, what=what, src=src, piece=piece, where=where)
NEW_TERMS = {
 'chord': _nt('Chord', 'Two or more notes played at the same time, or one after another.', 'Notes built from every other note (F-A♭-C); here the left hand plays them one at a time.',
              'BB p. 128 (bars 5-8)', (bb(5), bb(7)), 'The left hand, bars 5-8'),
 'bar': _nt('Bar', 'Music is cut into small equal boxes, called bars. Here each bar has two big beats.', 'A measure: the notes between two bar lines. ¢ puts two minim beats in each bar.',
            'BB: 67 bars (source list C5)', (0, bb(2)), 'Bar 1 is the first box'),
 'major': _nt('Major', 'One of the two main kinds of key. It often sounds bright.', 'A key built on the major scale: tone, tone, semitone, tone, tone, tone, semitone.',
              'Piano Butler Learn, S1', (bb(33), bb(35)), 'D♭ major from bar 33'),
 'minor': _nt('Minor', 'One of the two main kinds of key. It often sounds sadder or more serious.', 'A key built on a minor scale; F minor has four flats.',
               'Piano Butler Learn, S2 (minor scales); source list C5', (0, bb(3)), 'F minor at the start and the end'),
 'key': _nt('Key', 'The home note of the music, and the notes that belong with it.', 'The scale a passage is built on; the music sounds settled when it lands on its first note.',
            'Piano Butler sheet “Signs” (key signature)', None, 'F minor at the start and the end'),
}
KID = {
 'triplet3': 'Three notes in the time of two. A small 3 marks them.',
 'cut': '¢ at the start: count two big beats in a bar.',
 'dyn': 'Letters for loud and soft. p is soft, pp very soft, f loud.',
 'andantino': 'At a gentle walking pace.',
 'broken': 'The notes of a chord played one after another.',
 'semprelegato': 'Always smooth: each note joined to the next.',
 'ped': 'The pedal keeps notes ringing after you lift your fingers. Ped. means press it; * means let it up.',
 'threefour': 'Two rhythms at once: one hand plays three notes while the other plays four.',
 'legatissimo': 'Always as smooth as you can.',
 'cresc': 'Get louder, little by little.',
 'dim': 'cresc.: get louder; dim.: get softer, little by little.',
 'dolce': 'Sweetly.',
 'agitato': 'Restless and excited.',
 'piu': 'più means more: più cresc., louder and louder; più f, louder still.',
 'rf': 'A sudden push on a note or a few notes.',
 'rit': 'Slow down, little by little.',
 'lento': 'Slow.',
 'fermata': 'A pause sign: hold on, wait a little, then go on.',
 'etude': 'A study: a piece that trains one skill.',
 'romantic': 'The time of Chopin: long singing tunes, full of feeling.',
 'methode': 'A big book of piano lessons from 1840. Chopin wrote three studies for it.',
}
CARD_BARS = {'triplet3': (0, bb(2)), 'cut': (0, bb(2)), 'dyn': (0, bb(2)), 'andantino': (0, bb(3)), 'broken': (bb(5), bb(7)),
             'semprelegato': (bb(5), bb(7)), 'ped': (bb(10), bb(12)), 'threefour': (bb(9), bb(10)), 'legatissimo': (bb(13), bb(15)),
             'cresc': (bb(13), bb(15)), 'dim': (bb(19), bb(21)), 'dolce': (bb(33), bb(35)), 'agitato': (bb(41), bb(43)),
             'piu': (bb(45), bb(47)), 'rf': (bb(49), bb(50)), 'rit': (bb(62), bb(64)), 'lento': (bb(66), END), 'fermata': (bb(66), END)}
CARD_WHERE = {'triplet3': 'The right hand, all through', 'cut': 'The ¢ at the start', 'dyn': 'p in bar 1, f in bar 41, pp in bars 58 and 66',
              'andantino': 'The word at the top', 'broken': 'The left hand, from bar 5', 'semprelegato': 'Bar 5', 'ped': 'Almost every bar',
              'threefour': 'From bar 9', 'legatissimo': 'Bar 13', 'cresc': 'Bar 13 and others', 'dim': 'Bars 19, 35, 55',
              'dolce': 'Bar 33', 'agitato': 'Bar 41', 'piu': 'più cresc. bar 45, più f bar 51', 'rf': 'Bar 49', 'rit': 'Bar 62',
              'lento': 'Bar 66', 'fermata': 'The last chord, bar 67'}

PAGE = dict(
 held_note='piece analysis on the model (16 Dec 2026, Director\'s note 13:52)',
 title='Chopin: Nouvelle Étude No. 1 in F minor — analysis, piece by piece, with score and sound',
 desc='Chopin’s Nouvelle Étude No. 1 in F minor, piece by piece: each part on the 1880 score, played and lit as you listen, explained in plain words, then the whole piece on one map.',
 period_term='romantic', period='Romantic', h1='Nouvelle Étude No. 1 in F minor', by='Frédéric Chopin (1810-1849)',
 lead='A singing study in three against four. Each hand plays alone first, then both together.',
 listen_sub='The Butler and Clara talk you through it, in three short parts.',
 pieces_intro='Fifteen small pieces, in order. Press ▶ to hear one. Its bars light up on the score. The picture moves with the sound.',
 whole_btn='▶ Play the whole study', home='',
 map_note='The map runs in the order you hear it: 67 bars, no repeats. The boxes 1 to 15 are the pieces above. The small numbers along the bottom are bar numbers. Grey means the music is moving through several keys. Tap a part or a box to go to its piece.',
 whole_shows='The study is shaped like a lesson. Each hand alone, then both together. Then a journey away that grows loud and restless. Then home to F minor, softer and slower. Hearing the hands apart first helps you hear them together.',
 always_cards=['etude', 'romantic', 'methode', 'key', 'bar', 'chord', 'ped'],
 qs=[('What is this study for?', ['A study trains a skill. This one trains three against four.', 'It also trains a smooth tune over a quiet left hand.', 'It even begins like a lesson: right hand alone, left hand alone, then together.']),
     ('Describe the plan with bar numbers.', ['1-8 each hand alone; 9-21 together; 22-40 away, with D♭ major at 33.', '41-56 loud and agitated; 57-67 home, softly, slowing down.']),
     ('How do you use the pedal here?', ['Ped. and * are printed in almost every bar: one pedal for each chord.', 'The fingers still join the notes. The pedal adds colour.'])],
 credit_html='''<p>The score is the public-domain Bote &amp; Bock edition (ed. Karl Klindworth, Berlin, [1880]), pp. 128-129, from the scan at IMSLP (#534803; Public Domain).</p>
<p><a href="media/chopin-nouvelle-etude-1-f-minor/score-chopin-nouvelle-etude-1-f-minor.pdf">Download the score (PDF)</a> · <a href="media/chopin-nouvelle-etude-1-f-minor/score-chopin-nouvelle-etude-1-f-minor-notes.pdf">With our bar numbers (PDF)</a></p>
<p>The sound: we typed every note of that edition ourselves, bar by bar, and laid each line of ours beside the scan to check it. The page plays those notes with our piano samples, with the pedal where the score marks it. Tempo: 60 minim beats a minute, our choice (the score says only Andantino). The Butler and Clara are computer voices.</p>''')
