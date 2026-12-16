"""Model piece analysis, second piece (rooms run 16 Dec 2026; Director's note 13:52, her 13:51 "이 기반으로 다른 곡들 더
만들자"): J. S. Bach, Fantasia in C minor BWV 906, piece by piece, then the whole, on the recipe of MODEL.md.
Notes: bach/body.ly, typed from the Bach-Gesellschaft edition, vol. 36 (1890), pp. 145-147 (SOURCES.md BGA), every system
laid beside the scan (bach/cmp00-19.png; bach/ENCODING.md). Times are crotchet beats of the score: bar b starts at 4(b-1).
Facts: SOURCES.md rows B1-B16, P1; anything read from our notes says so ('read from the notes')."""

def bb(b, beat=1):
    return 4 * (b - 1) + (beat - 1)

SLUG = 'bach-fantasia-c-minor-bwv-906'
NOTES_FILE = 'bach/notes.json'
BPB, PICK = 4, 0
TEMPO = 66           # crotchets a minute: no tempo word or number in the score (#B14); Forkel: "rather the Allegro of a Sonata" (#B5)
SLOW = 0.6
END = 160
HEARD = [(0, 64), (0, 64), (64, 160), (64, 160)]   # both halves repeated (#B8)
PRACTICE = False     # the practice mode follows when the Mozart one has been tried (note for later)

KEYS = {'Cm': ('C minor', '#f4d3da'), 'tr': ('On the way: through several keys', '#ecebf2')}
SECTIONS = [
 ('A', 0, bb(17), 'Cm', 'First half: the falling shape, in C minor'),
 ('B', bb(17), bb(34), 'tr', 'Second half: from G, travelling'),
 ('A', bb(34), END, 'Cm', 'The opening comes home'),
]
# Only keys we can name for sure are coloured: C minor at the start (bars 1-8: C minor chords and its leading-note chord on
# every first beat, read from the notes) and from the return at bar 34 (#B11). Bars 9-33 are grey: the music moves.
KEYSPANS = [(0, bb(9), 'Cm'), (bb(9), bb(34), 'tr'), (bb(34), END, 'Cm')]
MOMENTS = [
 (bb(17), 'Repeat', 'The first half again, then the second half from G.'),
 (bb(34), 'Home', 'The opening comes back in C minor.', 'all'),
]
RULER = [1, 9, 17, 34]
HOLDS = []

PIECES = [
 dict(id='p1', sec='A', title='The falling shape, three times', s=0, e=bb(4), bars='bars 1-3',
  words=['Bar 1 starts high and tumbles down fast.',
         'Bars 2 and 3 do the same, each time on a new [chord|chord].',
         'The fast notes come in threes. Each three is a [triplet|triplet].',
         'The wiggly signs are [ornament|ornaments]: quick shakes and flicks.'],
  more='The right hand opens each of bars 1, 2 and 3 with the same falling shape: C G E♭, C G E♭, C; then B♭ G E♮, C G E♮, C; then A♭ F D, B♮ F D, B♮ (#B9). The chords change under it: C minor, then C with B♭ and E♮, then B♮ D F A♭ (read from the notes). [common|Common time], [cminor|C minor] (#B8). Bach wrote no louds and softs and no speed word (#B14).',
  terms=['triplet', 'ornament', 'hooktrill', 'mordent', 'cminor', 'common']),
 dict(id='p2', sec='A', title='Running on', s=bb(4), e=bb(7), bars='bars 4-6',
  words=['Now the fast notes keep running.',
         'The left hand climbs a fast [broken|broken chord].',
         'Look at all the small signs before the notes: [acc|sharps, flats and naturals].',
         'Each one changes a note a little.'],
  more='In bar 5 the left hand spans two octaves, from low C to middle C (read from the notes). The many accidentals are a mark of the piece: Schulenberg calls it highly chromatic (#B6).',
  terms=['acc', 'broken', 'ledger']),
 dict(id='p3', sec='A', title='A fall, then a long shake', s=bb(7), e=bb(9), bars='bars 7-8',
  words=['Bar 7 runs on, in both hands.',
         'In bar 8 the right hand shakes one note: a long [trill|trill].',
         'At the same time it plays a C again and again, lower down. Tricky!'],
  more='The small natural in brackets over the bar-8 trill is the 1890 editor’s hint for the trill’s other note (#B13 explains these brackets; this one read on BGA p. 145).',
  terms=['trill', 'bracket']),
 dict(id='p4', sec='A', title='Crossing hands', s=bb(9), e=bb(13), bars='bars 9-12',
  words=['The right hand runs on and on.',
         'The left hand plays a low note. Then it jumps over to play the [chord|chords] on top.',
         'This is [crossing|crossing hands]. Look where you will land before you jump!'],
  more='Quaver chords written on top of the treble staff over running semiquavers, with single bass notes below: the hand-crossing figure (#B10). Triplets and hand crossings were features of his sons’ music (#B4); Schulenberg also names the hand-crossing figures (#B6).',
  terms=['crossing']),
 dict(id='p5', sec='A', title='The first half lands on G', s=bb(13), e=bb(17), bars='bars 13-16',
  words=['One more crossing in bar 13. Then the hands run again.',
         'The first half ends on a G [chord|chord]. It sounds like a question.',
         'Then the [repeat|repeat sign]: play the whole first half again.'],
  more='Bar 16 ends on G: right hand G, left hand G with B♮ and D, a G major chord, the chord that leads home to C minor (#B8). The repeat signs stand at the end of bar 16 (#B8).',
  terms=['repeat', 'cadence']),
 dict(id='p6', sec='B', title='The falling shape, from G', s=bb(17), e=bb(19), bars='bars 17-18',
  words=['The second half starts like the first: the same falling shape.',
         'But now it starts from G, not from C.'],
  more='Bar 17: G D B♭, G D B♭, G, the opening shape on a G minor chord (#B11). The trills of bars 1-2 return with it (#B13).',
  terms=['hooktrill']),
 dict(id='p7', sec='B', title='The hands take turns', s=bb(19), e=bb(23), bars='bars 19-22',
  words=['One hand holds a long note while the other runs.',
         'Then they swap.',
         'The curved lines join notes of the same sound: [tie|ties].'],
  more='Long notes tied over into the next beat in one hand while the other runs in triplets and semiquavers (BGA p. 146, read). In bars 19-20 the left hand runs up as high as G above middle C (read from the notes).',
  terms=['tie']),
 dict(id='p8', sec='B', title='More long notes and runs', s=bb(23), e=bb(25), bars='bars 23-24',
  words=['The game of long notes and runs goes on.',
         'The sound keeps moving through new [key|keys].'],
  more='Read on BGA p. 146: tied notes over the bar line (23-24) and running triplets; the accidentals change from beat to beat (#B6).',
  terms=['tie', 'acc']),
 dict(id='p9', sec='B', title='Chords on top, running below', s=bb(25), e=bb(28), bars='bars 25-27',
  words=['Now the right hand plays [chord|chords] on top.',
         'The running notes move down to the left hand.'],
  more='Bars 25-26: quaver chords in the right hand over semiquavers in the left hand (BGA p. 146, read).',
  terms=[]),
 dict(id='p10', sec='B', title='Both hands up high', s=bb(28), e=bb(31), bars='bars 28-30',
  words=['Here both hands play high: both use the [trebleclef|treble clef].',
         'Both hands run in short bursts.'],
  more='From the last beat of bar 28 to the end of bar 32 both staves are in the treble clef (#B12).',
  terms=['trebleclef']),
 dict(id='p11', sec='B', title='A hop, a climb, a stop', s=bb(31), e=bb(34), bars='bars 31-33',
  words=['In bar 32 the notes hop, with tiny rests between them.',
         'Bar 33 climbs in both hands, then falls.',
         'Then everything stops for a moment. What comes next?'],
  more='The left hand goes back to the bass clef at the end of bar 32 (#B12). Bar 33 ends with a quaver rest in the right hand while the left hand runs down to the return (BGA p. 147, read).',
  terms=[]),
 dict(id='p12', sec='A', title='The opening comes home', s=bb(34), e=bb(36), bars='bars 34-35',
  words=['Here is the falling shape again, in [cminor|C minor].',
         'It sounds just like bar 1. We are home.'],
  more='Bars 34-35 are bars 1-2 again (#B11). A first half that leaves home, a second half that travels and a return of the opening: Schulenberg hears it as a three-part sonata form (#B6), and Forkel called it “rather the Allegro of a Sonata” (#B5).',
  terms=['cminor']),
 dict(id='p13', sec='A', title='Shakes and a turn', s=bb(36), e=bb(38), bars='bars 36-37',
  words=['Bar 36 falls, climbs and falls again.',
         'Bar 37 has two signs side by side: a [mordent|mordent] and a [turn|turn], ∽.'],
  more='Bar 37: a mordent and a turn sign, each with a small accidental in brackets (BGA p. 147, read; #B13 lists the bar-37 signs). Bach’s own table shows how to play them (#B15).',
  terms=['mordent', 'turn', 'bracket']),
 dict(id='p14', sec='A', title='The ending', s=bb(38), e=END, bars='bars 38-40',
  words=['The right hand plays notes in smooth pairs: [slur|slurs].',
         'The last bar lands on C, home.',
         'Then the [repeat|repeat sign]: the second half again.'],
  more='The second repeat sign stands at the end of bar 40 (#B8). The last left-hand notes end on C (read from the notes).',
  terms=['slur', 'repeat']),
]

KNOW = [
 ('Who and when', ['Johann Sebastian Bach wrote this music. He lived from 1685 to 1750.',
                   'He wrote it in [leipzig|Leipzig], between about 1726 and 1731.'],
  'One copy in Bach’s own hand is headed “Fantasia per il Cembalo” (#B1). A second copy in his hand, from about 1738, adds a [fugue|fugue], which stops unfinished in the middle of a page (#B2, #B3). Bach worked in Leipzig from 1723 (#B7).'),
 ('What it is', ['A [fantasia|fantasia] is a piece that sounds made up as you play.',
                 'Bach wrote it for the [harpsichord|harpsichord], not the piano.'],
  'The heading “per il Cembalo”: for the harpsichord (#B1). On a harpsichord, pressing harder does not make a note louder (#B16).'),
 ('Its style', ['Bach lived in the [baroque|Baroque] time of music.',
                'This piece runs in threes and crosses hands.',
                'His sons wrote music like that.'],
  'Without the two copies in his own hand, it might have been credited to C. P. E. or W. F. Bach: triplets and hand crossings were features of the sons’ music (#B4). Baroque: about 1600-1750 (#P1).'),
 ('Its plan', ['Two halves, each played twice.',
               'The first half starts with a falling shape in C minor.',
               'The second half starts it from G, travels, and brings it home.'],
  'Repeat signs at the end of bars 16 and 40; the second half starts at bar 17 (#B8). Bar 17: the opening shape from G; bar 34: the opening back in C minor (#B11).'),
 ('At the piano', ['Bach wrote no louds and softs. You choose them.',
                   'Keep the threes even and clear.',
                   'Our advice: little or no [ped|pedal], so the fast notes stay clean.'],
  'No dynamics and no tempo word in the score (#B14). In Bach’s own table the trill starts on the note above (#B15). Lively, but only as fast as the triplets stay clear: our playback takes 66 crotchets a minute (our choice).'),
]

def _nt(name, kid, what, src, piece, where):
    return dict(name=name, kid=kid, what=what, src=src, piece=piece, where=where)
NEW_TERMS = {
 'chord': _nt('Chord', 'Two or more notes played at the same time.', 'Notes sounded together, or one after another as here, built from every other note (C-E♭-G).',
              'BGA p. 145 (bars 1-3; source list B9)', (0, bb(4)), 'Bars 1-3: a new chord under the same shape'),
 'bar': _nt('Bar', 'Music is cut into small equal boxes, called bars. Here each bar has four beats.', 'A measure: the notes between two bar lines. C (common time) puts four crotchet beats in each bar.',
            'BGA: 40 bars (source list B8)', (0, bb(2)), 'Bar 1 is the first box'),
 'cadence': _nt('Cadence', 'The way a phrase lands at its end, like a full stop or a question mark.', 'The chords that close a phrase. Stopping on the G chord (the chord before home) sounds open, like a question.',
                'BGA bar 16 (source list B8)', (bb(15), bb(17)), 'Bar 16: the first half lands on G'),
 'key': _nt('Key', 'The home note of the music, and the notes that belong with it.', 'The scale a passage is built on; the music sounds settled when it lands on its first note.',
            'Piano Butler sheet “Signs” (key signature)', None, 'C minor at the start and at bar 34'),
}
KID = {
 'triplet': 'Three quick notes in the time of two. A small 3 marks them.',
 'trill': 'A quick shake between two notes next to each other.',
 'hooktrill': 'A trill whose sign starts with a little hook: begin from the note below.',
 'cminor': 'The home key of this piece. It has three flats.',
 'common': 'C at the start means four beats in a bar.',
 'acc': '♯ makes a note a little higher, ♭ a little lower, ♮ takes the change away.',
 'ledger': 'Short extra lines for notes above or below the staff.',
 'bracket': 'A small sign in brackets: a hint from the editor, not from Bach.',
 'crossing': 'One hand passes over the other to play on the far side.',
 'repeat': 'Two dots by a thick line: go back and play it again.',
 'tie': 'A curved line joining two notes of the same sound: hold them as one long note.',
 'trebleclef': 'The treble clef: the sign for high notes.',
 'turn': 'A curly sign: play the note above, the note, the note below, the note.',
 'slur': 'A curved line over different notes: play them smoothly, joined.',
 'fantasia': 'A piece that sounds as if it is made up while you play.',
 'harpsichord': 'An old keyboard: a quill plucks each string. Pressing harder does not make it louder.',
 'fugue': 'A piece where one tune comes in again and again, in each voice in turn.',
 'baroque': 'The time of Bach, about 1600 to 1750: several tunes at once, many little shakes.',
 'leipzig': 'A city in Germany. Bach worked there from 1723.',
 'ped': 'The pedal keeps notes ringing after you lift your fingers.',
 'mordent': 'A quick flick: the note, the note below, the note.',
 'ornament': 'Small signs that add quick notes to decorate a note.',
 'broken': 'The notes of a chord played one after another.',
 'key': 'The home note of the music, and the notes that belong with it.',
}
CARD_BARS = {'triplet': (0, 2), 'trill': (bb(8), bb(9)), 'mordent': (0, bb(2)), 'ornament': (0, bb(2)), 'broken': (bb(5), bb(6)), 'hooktrill': (0, bb(2)), 'cminor': (0, bb(4)), 'common': (0, bb(2)),
             'acc': (bb(4), bb(5)), 'ledger': (0, bb(2)), 'bracket': (0, bb(3)), 'crossing': (bb(9), bb(11)), 'repeat': (bb(15), bb(17)),
             'tie': (bb(19), bb(21)), 'trebleclef': (bb(29), bb(31)), 'turn': (bb(37), bb(38)), 'slur': (bb(38), bb(39))}
CARD_WHERE = {'triplet': 'From bar 1', 'trill': 'The long one in bar 8', 'hooktrill': 'Bars 1, 2, 17, 18, 34, 35, 37',
              'cminor': 'The start, and from bar 34', 'common': 'The C at the start', 'acc': 'Everywhere; bar 4 has many',
              'ledger': 'Bar 1: the high C and the low C', 'bracket': 'Under the left-hand signs in bars 1, 2, 4 and bar 37; above the trill in bar 8', 'crossing': 'Bars 9-13',
              'repeat': 'End of bar 16 and of bar 40', 'tie': 'Bars 19-24', 'trebleclef': 'Left hand, bars 28-32', 'turn': 'Bar 37',
              'slur': 'Bar 38', 'mordent': 'Left hand, bars 1-2; bar 37', 'ornament': 'Bars 1 and 2', 'broken': 'Bar 5, left hand'}

PAGE = dict(
 held_note='piece analysis on the model (16 Dec 2026, Director\'s note 13:52)',
 title='Bach: Fantasia in C minor BWV 906 — analysis, piece by piece, with score and sound',
 desc='Bach’s Fantasia in C minor BWV 906, piece by piece: each part on the 1890 score, played and lit as you listen, explained in plain words, then the whole piece on one map.',
 period_term='baroque', period='Baroque', h1='Fantasia in C minor, BWV 906', by='Johann Sebastian Bach (1685-1750)',
 lead='A harpsichord piece that tumbles, runs and crosses hands.',
 listen_sub='The Butler and Clara talk you through it, in three short parts.',
 pieces_intro='Fourteen small pieces, in order. Press ▶ to hear one. Its bars light up on the score. The picture moves with the sound.',
 whole_btn='▶ Play the whole Fantasia', home='',
 glance='This is the whole piece. We’ll go through it piece by piece, then put it back together.',
 map_note='The map runs in the order you hear it. The boxes 1 to 14 are the pieces above. The small numbers are bar numbers. The score has 40 bars, but you hear 80. Each half is played twice. Grey means the music is moving through several keys. Tap a box to go to its piece.',
 whole_shows='One falling shape holds the plan together. It starts the piece in C minor. It starts the second half from G. At bar 34 it brings the music home to C minor. Each half is played twice, so you hear the way home twice.',
 always_cards=['fantasia', 'harpsichord', 'baroque', 'fugue', 'leipzig', 'key', 'ped', 'bar', 'chord', 'cadence'],
 qs=[('Why is it called a fantasia? Is it really free?', ['A fantasia sounds made up as you play.', 'But it has a clear plan. Two halves, each played twice. The opening comes home at bar 34.']),
     ('It was written for the harpsichord. What changes on the piano?', ['Bach’s heading says “per il Cembalo”: for the harpsichord.', 'On the piano you can play louder and softer by touch. Bach wrote none, so you choose them by the plan.']),
     ('Where do the hands cross?', ['Bars 9-13: the left hand jumps over the right to play the chords on top.'])],
 credit_html='''<p>The score is the public-domain Bach-Gesellschaft edition, vol. 36 (ed. Ernst Naumann; Breitkopf &amp; Härtel, 1890), pp. 145-147, from the scan at IMSLP (#03273; Public Domain).</p>
<p><a href="media/bach-fantasia-c-minor-bwv-906/score-bach-fantasia-c-minor-bwv-906.pdf">Download the score (PDF)</a> · <a href="media/bach-fantasia-c-minor-bwv-906/score-bach-fantasia-c-minor-bwv-906-notes.pdf">With our bar numbers (PDF)</a></p>
<p>The sound: we typed every note of that edition ourselves, bar by bar, and laid each line of ours beside the scan to check it. The page plays those notes with our piano samples. Ornaments are played simply, written out by our notation program. Tempo: 66 beats a minute, our choice (the score has no speed word). The Butler and Clara are computer voices.</p>''')
