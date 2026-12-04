# Music Box 4, first draft (her 4 Dec 21:05: 'let us make it and see'). PLAN.md, "Books 4-6: candidate song lists".
# Seventh chords -> wide arpeggio and pedal -> Minor colours, in normal notation: two staves, no letters, chords in both hands.
# So far: UNIT 1, Seventh chords (ids mh0..mh3). Units 2 and 3 follow.
#   1 Brahms's Lullaby again   Music Box 2 Song 3 (Mutopia, Op. 49 No. 4); the left hand now has G7 and is written in notes
#   2 Heidenröslein            NEW: Mutopia, Schubert D 257 (Breitkopf edition): the voice part complete; chords and bass from the piano part
#   3 Melody, Op. 68 No. 1     NEW: Mutopia, Schumann Op. 68 No. 1, both hands as written; where the right hand has two notes on beats they are
#                              printed, the short inner voice in bars 8 and 16 is left out
# ONE source each for 2 and 3 (an edition of the score itself): her-ear list.
# Needs lesson.py of 4 Dec (chords on one stem; 'lhrow'). Run mball.sh, mbook2.py, mbook3.py first; then this; build mh0..mh3 twice.
import json, copy, os
from pypdf import PdfReader
base = json.load(open('mg5.json'))
def B(r, lp='', ch='', f=''):
    d = {'r': r, 'w': ''}
    for k, v in (('ch', ch), ('lp', lp), ('f', f)):
        if v: d[k] = v
    return d
S4 = []
TICKS = ['Left hand alone', 'Right hand alone', 'Hands together', 'Three times through']
STEPS = ['<b>Clap the rhythm</b> of the right hand, line by line, counting out loud.', '<b>Left hand alone.</b> Say the name of each chord as it arrives.', '<b>Right hand alone</b>; pencil in the fingers you choose.',
         '<b>Hands together</b>, two bars at a time, so slowly that you never have to stop.', 'All the way through. Then once more, listening only to the left hand.']
def song(title, today, job, hands, how, ready, lines, beats, ways, composer, src, note='', **g):
    S4.append(dict(title=title, today=today, job=job, hands=hands, how=how, ready=ready, lines=lines, beats=beats, ways=ways, composer=composer, src=src, note=note, g=g))

# ---------------------------------------------------------------- UNIT 1 · SEVENTH CHORDS
W = {'C': 'C E+G E+G', 'G7': 'B, F+G F+G', 'F': 'C F+A F+A'}
bl = [[B('r r E.E', f='- - 3.3'), B('G -.E E', W['C'], 'C', '5 -.3 3'), B('G r E.G', W['C'], 'C', '5 - 3.5'), B("C' B -.A", 'C E+G F+G', 'C - G7', '4 3 -.2'), B('A G D.E', W['G7'], 'G7', '2 1 1.2')],
      [B('F D D.E', W['G7'], 'G7', '3 1 1.2'), B('F r D.F', W['G7'], 'G7', '3 - 1.3'), B('B.A G B', W['G7'], 'G7', '3.2 1 3'), B("C' r C.C", W['C'], 'C', '4 - 1.1')],
      [B("C' - A.F", W['F'], 'F', '5 - 3.1'), B('G - E.C', W['C'], 'C', '5 - 3.1'), B('F G A', 'D F+A F+G', 'Dm - G7', '1 2 3'), B('G - C.C', W['C'], 'C', '2 - 1.1')],
      [B("C' - A.F", W['F'], 'F', '5 - 3.1'), B('G - E.C', W['C'], 'C', '5 - 3.1'), B('F E D', W['G7'], 'G7', '4 3 2'), B('C - -', 'C+E+G - -', 'C', '1')]]
song('Brahms’s Lullaby', 'Seventh chords',
 'Welcome to Music Box 4. You know this lullaby from Music Box 2. One thing changes: wherever the left hand played G, it now plays <b>G7</b>. A seventh chord has <b>four</b> notes, G B D F; the new one, F, is seven letters up from G. After G7 the ear expects C.',
 ('Waltz style, in notes on the bass staff. C: C, then E and G. G7: B, then <b>F and G</b>, fingers 5, then 2 and 1. The D is left out; F and G lie next to each other. F: C, then F and A.',
  'As in Music Box 2: thumb on middle C, and the numbers show where the hand moves.'),
 'Both hands are in plain notes now, each on its own five lines, joined by a brace. Two notes on one stem are played together. The coral name above the left hand is the chord: read the name first, then check the notes against it.',
 'you can hear the difference: play bar 4 once with D and G, once with F and G.',
 bl, 3, ['Play every G7 as a Block chord, B F G together, and listen to it lean.', 'Sing the tune and play only the left hand.'],
 'Johannes Brahms, 1868', 'Mutopia Project (Brahms, Op. 49 No. 4), as in Music Box 2; the seventh chords are Brahms’s own harmony', split=2)

hr = [("B B B B", "G B+D' G B+D'", 'G', '3 3 3 3'), ("D'.C' C'.B A -", "G A+C' G A+C'", 'Am', '5.4 4.3 2'), ("A A B C'", "F# C'+D' C F#+A", 'D7', '2 2 3 4'), ("D' - G' r", "B D'+G' G B+D'", 'G', '5 - 5'),
      ("B B B B", "G B+D' G B+D'", 'G', ''), ("D'.C#' C#'.B A -", "G A+C#' G A+C#'", 'A7', ''), ("D' D' E' -.D'", "F# A+D' G B+E'", 'D - Em -', ''), ("C#'.D' E'.F#' D' -", "A C#'+G' B D'+F#'", 'A7 - Bm -', ''),
      ("D'.F#' E'.D' C#'.B A#.B", "F# A+D' G B+E'", 'D - Em -', ''), ("G' -.C#' D' -", "A C#'+G' D F#+D'", 'A7 - D -', ''), ("A A B C'", "D F#+A C F#+A", 'D - D7 -', ''), ("D' E'.F#' G' -", "B D'+G' G B+D'", 'G', ''),
      ("E' G' C' E'", "C E+G E G+C'", 'C', ''), ("G B.A G -", "D F#+C' G+B+D' -", 'D7 - G -', '')]
song('Heidenröslein', 'Seventh chords',
 'A song by Schubert, written when he was eighteen: a boy, a wild rose, and a thorn. It has two seventh chords. <b>D7</b> (D F♯ A C) leads home to G. <b>A7</b> (A C♯ E G) leads to D, a short visit to another key in the middle of the song.',
 ('Schubert’s own bass, with his chords tucked in after it: a low note <b>on</b> the beat, two notes together <b>after</b> the beat. In bars 2 and 6 the bass stays on G while the chord above it changes.',
  'Start with finger 3 on B. Four bars have finger numbers; after that, choose your own and write them in.'),
 'Two beats in a bar, and a box is half a beat: count <b>1 and 2 and</b>. Four very quick notes can share one beat. The sharp at the start of every line makes every F an F♯. C♯ and A♯ appear with their own signs: they belong to the visit to D.',
 'you can name the two seventh chords by ear when someone else plays the left hand.',
 [[B(r, lp, ch, f) for r, lp, ch, f in hr[i:j]] for i, j in ((0, 4), (4, 7), (7, 10), (10, 14))], 4,   # three bars a line where the sharps need room
 ['Sing it. The words are Goethe’s; any singer’s score has them.', 'Play bars 7 to 10 alone and listen for the moment the music leaves G and comes back.'],
 'Franz Schubert, 1815 (D 257)', 'Mutopia Project (Schubert, D 257, after the Breitkopf &amp; Härtel edition): the voice part complete, the bass and chords from the piano part',
 note='In the song the piano adds two bars of its own after each verse.', unit='e', key=1, split=2, time=[2, 4], beam=2, counts=['1', '&', '2', '&'])

R1 = ("E' - D' - C' - B -", "A C' B D' C' - G -"); L1 = ('C G F G E G C E', 'F D G F E F E D')
R5 = ("D' - C' - B - r r", "F' - E' - D' - r r", "A' - G' - F' - E' -", "D' F' E' G' F' - - D'"); L5 = ('F G E G D G F# G', 'D G C G B, G F# G', 'F G E G D G C G', 'B, G C C# D - G -')
R9 = ("C'+E' - D' - C' - B -", R1[1], "A' - G' - B+F' - C'+E' -"); L9 = (L1[0], 'F D G F E F E C', "F C' E C' D G C G")
sm = [[B(R1[0], L1[0], f='5 - 4 - 3 - 2'), B(R1[1], L1[1], f='1 3 2 4 3 - 1')], [B("G' - F' - E' - C' -", 'E G D G C G E G', f='5 - 4 - 3 - 1'), B("B - F#+A - G - r r", 'D G C D B, D G, -', f='1 - 2 - 1')],
      [B(R5[0], L5[0], f='3 - 2 - 1'), B(R5[1], L5[1], f='3 - 2 - 1')], [B(R5[2], L5[2], f='5 - 4 - 3 - 2'), B(R5[3], L5[3], f='1 3 2 4 3 - - 1')],
      [B(R9[0], L9[0]), B(R9[1], L9[1])], [B(R9[2], L9[2], f='5 - 4'), B("D' F' B D' C' - r r", 'F A G F E G C E', f='3 5 1 3 2')],
      [B(R5[0], L5[0]), B(R5[1], L5[1])], [B(R5[2], L5[2]), B(R5[3], L5[3])],
      [B(R9[0], L9[0]), B(R9[1], L9[1])], [B(R9[2], L9[2]), B("D' F' B D' C' - r r", 'F A G F E G C -')]]
song('Melody', 'Seventh chords',
 'The first piece of Schumann’s <i>Album for the Young</i>, written for his daughter Marie’s seventh birthday, and here it is <b>exactly as he wrote it</b>. The left hand never stops: it is a second tune under the first. In lines 3 and 4 it rocks between F and G, and D and G: that is G7, spread out over a bar.',
 ('Schumann writes the left hand high, so it has a <b>treble clef</b> too, as in Mozart’s sonata in Music Box 3. Finger 5 starts on middle C. Keep it quieter than the right hand, always.',
  'Finger 5 starts on the E in the top space. The numbers are Schumann’s own; where there are none, choose and write them in.'),
 'Four beats in a bar; a box is half a beat. The right hand sings in long notes, the left hand moves twice as fast. Where the right hand has two notes on one stem, play them together. Lines 1 and 2 are played <b>twice</b> before you go on.',
 'the right hand sings and the left hand whispers, all the way to the last bar.',
 sm, 8, ['Play the left hand alone and sing the right hand.', 'Find every bar where the left hand plays F and G close together: each one is G7.'],
 'Robert Schumann, 1848 (Op. 68 No. 1)', 'Mutopia Project (Schumann, Op. 68 No. 1): both hands as written',
 note='Lines 1 and 2 are played twice. In bars 8 and 16 Schumann adds a short inner voice under the long note; it is left out here.',
 unit='e', split=3, time=[4, 4], beam=4, counts=['1', '&', '2', '&', '3', '&', '4', '&'], lclef='treble')

# ---------------------------------------------------------------- UNIT 2 · WIDE ARPEGGIO AND PEDAL (5 Dec)
# Notes read from the scores by compiling them with LilyPond to MIDI (scratchpad ly2notes.py), not by eye.
# 4 Canon again: the Music Box 3 tune at half speed (each crotchet a minim), so every chord gets a whole spread-out bar half.
WD = {'C': "C.G C'.G", 'G': 'G,.D G.D', 'Am': 'A,.E A.E', 'Em': 'E,.B, E.B,', 'F': 'F,.C F.C'}
def slow(t): return ' '.join({'-': '- -'}.get(x, (x.replace('.', ' ') if '.' in x else x + ' -')) for x in t.split())
cn = []
for ln in json.load(open('mg9.json'))['gig']['song_grid']:
    row = []
    for b in ln:
        c = b.get('ch', '').split()
        if len(c) == 1: row.append(B(b['r'], "C+G+C' - - -", c[0])); continue
        R = slow(b['r']).split()
        for h in (0, 1):
            cc = c[2 * h:2 * h + 2]
            row.append(B(' '.join(R[4 * h:4 * h + 4]), ' '.join(WD[x] for x in cc), f'{cc[0]} - {cc[1]} -'))
    cn.append(row)
cn = [cn[0], cn[1], cn[2], cn[3][:2], cn[3][2:]]
cn[0][0]['f'] = '5 - 4 -'; cn[0][1]['f'] = '3 - 2 -'
song('Canon', 'Wide arpeggio and pedal',
 'Pachelbel’s eight chords again, this time slowly, so each chord fills half a bar. The left hand <b>opens wide</b>: bottom, fifth, the octave above, fifth. And a new partner for it: the <b>sustaining pedal</b>, the right-hand pedal under the piano, which keeps every note ringing after your fingers leave.',
 ('C: C G C G, fingers 5 2 1 2, the hand stretched to an octave. The other chords keep the same shape, moved: G (G D G D), A minor (A E A E), E minor (E B E B), F (F C F C).',
  'Start with finger 5 on the E in the top space and walk down. Choose your own fingers after that and write them in.'),
 'The line under the left hand is the <b>pedal</b>. Press it with the right foot where the line starts. At each notch, <b>lift and press again</b>, quickly, just after the new chord sounds: the old chord goes, the new one rings. Two notes on one beam are quick: two to a beat.',
 'the pedal changes cleanly at every chord, with no blur and no gap.',
 cn, 4, ['Play it with Block chords and pedal, then with the wide arpeggio: which sounds bigger?', 'Play the left hand alone, eyes closed, and listen to the pedal.'],
 'Johann Pachelbel, about 1680', 'As in Music Box 3 (Mutopia Project), at half speed; the wide left hand is this book’s own', split=2, ped='chord')

# 5 Bach, Prelude in C, BWV 846, bars 1-19 (Mutopia wtk1-prelude1.ly, read via MIDI)
PR = [('G', "C'", "E'", "C'", "E'"), ('A', "D'", "F'", "C'", "D'"), ('G', "D'", "F'", 'B', "D'"), ('G', "C'", "E'", "C'", "E'"), ('A', "E'", "A'", "C'", "E'"),
      ('F#', 'A', "D'", "C'", "D'"), ('G', "D'", "G'", 'B', "D'"), ('E', 'G', "C'", 'B', "C'"), ('E', 'G', "C'", 'A', "C'"), ('D', 'F#', "C'", 'D', 'A'),
      ('D', 'G', 'B', 'G', 'B'), ('E', 'G', "C#'", 'G', 'Bb'), ('D', 'A', "D'", 'F', 'A'), ('D', 'F', 'B', 'F', 'Ab'), ('C', 'G', "C'", 'E', 'G'),
      ('A,', 'C', 'F', 'E', 'F'), ('A,', 'C', 'F', 'D', 'F'), ('G,', 'B,', 'F', 'G,', 'D'), ('G,', 'C', 'E', 'C', 'E')]
pb = [B(f'r {a}.{b} {c}.{a} {b}.{c} r {a}.{b} {c}.{a} {b}.{c}', f'{x}+{y} - - - {x}+{y} - - -') for a, b, c, x, y in PR]
pb[0]['f'] = '- 1.2 5.1 2.5 - 1.2 5.1 2.5'
song('Prelude in C', 'Wide arpeggio and pedal',
 'The first piece of Bach’s <i>Well-Tempered Clavier</i>, from 1722, <b>exactly as he wrote it</b> for its first nineteen bars. Every bar is one chord, spread out wide from the bottom to the top and played twice. Nothing else happens, and it is one of the most beautiful pieces ever written.',
 ('Two notes, held for half a bar each time: the low one with finger 5, the next with finger 3 or 2. They move one step at a time from bar to bar.',
  'Three notes, then the same three again: fingers 1, 2 and 5 most of the time; the hand changes shape with every bar, never position by much.'),
 'Eight boxes to a bar: each box is half a beat, and holds two very quick notes. The pattern is always the same: a rest, then the three right-hand notes, then the first one again. Read each bar as <b>one chord</b>: find its shape, then play it twice. Bach plays the second left-hand note just after the first; here they start together.',
 'you can play the nineteen bars at an even, slow speed, changing the pedal at every barline.',
 [pb[i:i + 2] for i in range(0, 18, 2)] + [pb[18:]], 8, ['Play each bar as a Block chord first, all five notes together: it is a chord progression of 19 chords.', 'Gounod wrote a famous tune over this prelude, the Ave Maria: you will meet it in Music Box 6.'],
 'Johann Sebastian Bach, 1722 (BWV 846)', 'Mutopia Project (BWV 846, Prelude 1): bars 1 to 19 as written; checked by reading the score into MIDI',
 note='The prelude goes on for sixteen more bars. In Bach’s score the second left-hand note starts a semiquaver after the first and is held.',
 unit='e', split=2, time=[4, 4], beam=4, counts=['1', '&', '2', '&', '3', '&', '4', '&'], ped='bar')

# 6 Satie, Gymnopédie No. 1 (Mutopia gymnopedie_1.ly, read via MIDI): bars 1-31 and the second ending, printed once without the repeat
GM = ['r - -'] * 4 + ["r F#' A'", "G' F#' C#'", "B C#' D'", 'A - -', 'F# - -', '~F# - -', '~F# - -', '~F# - -',
      "r F#' A'", "G' F#' C#'", "B C#' D'", 'A - -', "C#' - -", "F#' - -", 'E - -', '~E - -', '~E - -',
      "A B C'", "E' D' B", "D' C' B", "D' - -", "~D' - D'", "E' F' G'", "A' C' D'", "E' D' B", "D' - -", "~D' - D'",
      "G' - -", "F' - -", "B C' F'", "E' D' C'", "E' D' C'", 'F - -', "C+E+A+C' - -", "D+F+A+D' - -"]
X1, X2 = "B+D'+F#' -", "A+C#'+F#' -"
GL = [f'G, {X1}', f'D, {X2}'] * 8 + [f'F#, {X2}', f'B,, {X1}', 'E, G+B -', "E, B+D'+G' -", "D, F+A+D' -", "A,, A+C'+E' -", "D, G+B+E' -",
      "D, D+G+B+E' -", "D, C+E+A+D' -", "D, C+F#+A+D' -", "D, A+C'+F' -", "D, A+C'+E' -", "D, D+G+B+E' -", "D, C+E+A+D' -", "D, C+F#+A+D' -",
      "E, B+E'+G' -", "E, A+D'+F'+A' -", "E, A+C'+F' -", "E, C'+E'+A' -", "E, A+C'+F'+A' -", 'E, B, E', 'A,+G - -', 'D,+A,+D - -']
assert len(GM) == len(GL) == 39
gb = [B(r, l) for r, l in zip(GM, GL)]
gb[4]['f'] = '- 3 5'; gb[5]['f'] = '4 3 1'; gb[6]['f'] = '1 2 3'; gb[7]['f'] = '1'
song('Gymnopédie No. 1', 'Wide arpeggio and pedal',
 'Erik Satie, Paris, 1888: slow, cool and strange, and one of the most played piano pieces in the world. The left hand <b>leaps</b>: a low note on beat 1, then a chord far above it on beat 2. Only the pedal joins them. Satie’s marking: <i>Lent et douloureux</i>, slow and sorrowful.',
 ('Beat 1: the low note, finger 5. Beat 2: jump up to the chord, fingers 5 3 1, and hold it. The pedal holds the low note while your hand is away. Some low notes sit far below the lines: count the short lines, three below means A.',
  'Melody alone first, very slowly. The sharps at the start are F♯ and C♯; a ♮ in bars 22, 27 and 33 makes one of them white again.'),
 'Three beats in a bar. The first four bars are the left hand alone: count them. A rest across a whole bar is a small block hanging from the fourth line. Change the pedal on every beat 1, just after the low note sounds.',
 'the left hand can leap without looking down, and the melody floats above it, never hurried.',
 [gb[i:i + 4] for i in range(0, 36, 4)] + [gb[36:]], 3, ['Play the left hand alone for the whole piece, with the pedal: it is a piece on its own.', 'Listen to a recording and notice how slowly it really goes.'],
 'Erik Satie, 1888', 'Mutopia Project (Satie, Gymnopédie No. 1): bars 1 to 31 and the second ending, read into MIDI and compared bar by bar',
 note='Satie repeats the piece with a different ending; it is printed here once, with the final ending. In the low note of each bar the score holds it through the bar: the pedal does that here. In the third-last bar the inner chords are left out. Where a chord stretches nine keys (lines 7 and 8), leave out its lowest note if your hand cannot reach.',
 unit='q', key=2, split=2, ped='bar')

P0 = 1
pages = lambda i: len(PdfReader(f'lesson-mh{i}.pdf').pages) if os.path.exists(f'lesson-mh{i}.pdf') else None
for i, s in enumerate(S4, 1):
    d = copy.deepcopy(base); g = d['gig']
    d.update(id=f'mh{i}', title=s['title'], lesson=i, beats=s['beats'], book="THE PIANO BUTLER'S MUSIC BOX 4", label=f'Song {i}')
    d['composer'] = {'name': s['composer'], 'years': '', 'stamp': ''}
    d['page0'] = P0; P0 += pages(i) or 3
    for k in ('shapes', 'ways', 'ways2', 'lkb_from', 'cword', 'counts', 'ready_label', 'ways_ex', 'today', 'extra', 'steps', 'song_note', 'time', 'beam', 'lclef', 'rfing', 'show_once', 'key', 'unit', 'split'): g.pop(k, None)
    g.update(mb2='grand', lhrow=1, unit='q', key=0, split=3, job=s['job'], song_how=s['how'], ready=s['ready'], song_grid=s['lines'], ways_txt=s['ways'], ticks=TICKS, simple=1, grid=1, nokb=1,
             song_title=s['title'], src=s['src'], today=s['today'], steps=STEPS,
             extra=['Where your hands go', f'<p><b>Left hand.</b> {s["hands"][0]}</p><p style="margin-top:6px"><b>Right hand.</b> {s["hands"][1]}</p>'])
    if s['note']: g['song_note'] = s['note']
    g.update(s['g'])
    json.dump(d, open(f'mh{i}.json', 'w'), ensure_ascii=False)
rows = '<tr class="u"><td colspan="4">Unit 1 · Seventh chords</td></tr>' + ''.join(f'<tr><td class="n">{i}</td><td><b>{s["title"]}</b><br>{s["composer"]}</td><td>{a}</td><td>{b}</td></tr>' for i, (s, a, b) in enumerate(zip(S4[:3],
    ('Both hands in plain notes', 'Two beats in a bar; very quick notes; sharps on the way', 'A whole piece as the composer wrote it'), ('Waltz style with G7', 'Bass and chord, with D7 and A7', 'A left hand that sings: G7 spread out')), 1))
rows += '<tr class="u"><td colspan="4">Unit 2 · Wide arpeggio and pedal</td></tr>' + ''.join(f'<tr><td class="n">{i}</td><td><b>{s["title"]}</b><br>{s["composer"]}</td><td>{a}</td><td>{b}</td></tr>' for i, (s, a, b) in enumerate(zip(S4[3:6],
    ('The pedal line', 'Eight quick notes in every bar', 'Notes far below the lines'), ('Wide: bottom, fifth, octave, fifth', 'One chord a bar, as Bach wrote it', 'A leap: low note, then the chord far above')), 4))
rows += '<tr class="u"><td colspan="4">Unit 3 · Minor colours (to come)</td></tr>'
p1 = f'''<div class="kick">Start here</div><h1>Music Box 4</h1><p class="byl">A first draft: Units 1 and 2 of three</p>
<p class="ab">Normal notation in both hands, and chords with a fourth note, the <b>seventh chords</b>; then the left hand opens wide and the <b>pedal</b> joins in.</p>
<table class="ftb"><tr><th style="width:4%"></th><th style="width:36%">Song</th><th style="width:30%">What the eyes learn</th><th style="width:30%">What the left hand learns</th></tr>{rows}</table>'''
d = copy.deepcopy(base); d.update(id='mh0', title='Music Box 4', lesson=0, label='Start here', page0=0, book="THE PIANO BUTLER'S MUSIC BOX 4"); d['gig']['front'] = [p1]
for k in ('cword', 'split'): d['gig'].pop(k, None)
json.dump(d, open('mh0.json', 'w'), ensure_ascii=False)
print('book 4 draft:', len(S4), 'songs; next page', P0 + 1)
