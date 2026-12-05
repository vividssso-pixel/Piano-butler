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
import mbstory as ST
from pypdf import PdfReader
base = json.load(open('mg5.json'))
def B(r, lp='', ch='', f='', pick=0):
    d = {'r': r, 'w': ''}
    for k, v in (('ch', ch), ('lp', lp), ('f', f), ('pick', pick)):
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
bl = [[dict(B('r r E.E', f='- - 3.3'), pick=1), B('G -.E E', W['C'], 'C', '5 -.3 3'), B('G r E.G', W['C'], 'C', '5 - 3.5'), B("C' B -.A", 'C E+G F+G', 'C - G7', '4 3 -.2'), B('A G D.E', W['G7'], 'G7', '2 1 1.2')],
      [B('F D D.E', W['G7'], 'G7', '3 1 1.2'), B('F r D.F', W['G7'], 'G7', '3 - 1.3'), B('B.A G B', W['G7'], 'G7', '3.2 1 3'), B("C' r C.C", W['C'], 'C', '4 - 1.1')],
      [B("C' - A.F", W['F'], 'F', '5 - 3.1'), B('G - E.C', W['C'], 'C', '5 - 3.1'), B('F G A', 'D F+A F+G', 'Dm - G7', '1 2 3'), B('G - C.C', W['C'], 'C', '2 - 1.1')],
      [B("C' - A.F", W['F'], 'F', '5 - 3.1'), B('G - E.C', W['C'], 'C', '5 - 3.1'), B('F E D', W['G7'], 'G7', '4 3 2'), B('C - -', 'C+E+G - -', 'C', '1')]]
song('Brahms’s Lullaby', 'Seventh chords',
 'Welcome to Music Box 4. You know this lullaby from Music Box 2. One thing changes: wherever the left hand played G, it now plays <b>G7</b>. A seventh chord has <b>four</b> notes, G B D F; the new one, F, is the seventh letter counting up from G (G A B C D E F). After G7 the ear expects C.',
 ('Waltz style, in notes on the bass staff. C: C, then E and G. G7: B, then <b>F and G</b>, fingers 5, then 2 and 1. The D is left out; F and G lie next to each other. F: C, then F and A.',
  'As in Music Box 2: thumb on middle C, and the numbers show where the hand moves.'),
 'Both hands are in plain notes now, each on its own five lines, joined by a brace. Two notes on one stem are played together. The coral name above the left hand is the chord: read the name first, then check the notes against it.',
 'you can hear the difference: play bar 4 once with B, D and G in the left hand, once with B, F and G.',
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
 'Two beats in a bar, and a box is half a beat: count <b>1 and 2 and</b>. Four very quick notes can share one beat. The sharp at the start of every line makes every F an F♯. C♯ belongs to the visit to D; A♯ in bar 9 is a passing note, leaning on B.',
 'you can name the two seventh chords by ear when someone else plays the left hand.',
 [[B(r, lp, ch, f) for r, lp, ch, f in hr[i:j]] for i, j in ((0, 4), (4, 7), (7, 10), (10, 14))], 4,   # three bars a line where the sharps need room
 ['Sing it. The words are Goethe’s; any singer’s score has them.', 'Play bars 6 to 12 alone and listen for the moment the music leaves G and comes back.'],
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
 'The first piece of Schumann’s <i>Album for the Young</i>, written for his daughter Marie’s seventh birthday, and here it is <b>as he wrote it</b> (one small inner voice is left out; see the note). The left hand never stops: it is a second tune under the first. In lines 3 and 4 it circles round G, with F and F♯ close beside it.',
 ('Schumann writes the left hand high, so it has a <b>treble clef</b> too, as in Mozart’s sonata in Music Box 3. Finger 5 starts on middle C. Keep it quieter than the right hand, always.',
  'Finger 5 starts on the E in the top space. Where there are no numbers, choose your own and write them in.'),
 'Four beats in a bar; a box is half a beat. The right hand sings in long notes, the left hand moves twice as fast. Where the right hand has two notes on one stem, play them together. Lines 1 and 2 are played <b>twice</b> before you go on.',
 'the right hand sings and the left hand whispers, all the way to the last bar.',
 sm, 8, ['Play the left hand alone and sing the right hand.', 'Play the left hand of lines 3 and 4 slowly and listen to how it keeps coming back to G.'],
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
for _b in cn[-1][-1:]: _b['pd'] = 'P'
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
 'The first piece of Bach’s <i>Well-Tempered Clavier</i>, from 1722, <b>as he wrote it</b> for its first nineteen bars, with one small change in the left hand (see below). Every bar is one chord, spread out wide from the bottom to the top and played twice. Nothing else happens, and it is one of the most beautiful pieces ever written.',
 ('Two notes, held for half a bar each time: the low one with finger 5, the next with finger 3 or 2. They usually move by one step from bar to bar.',
  'Three notes, then the same three again: fingers 1, 2 and 5 most of the time; the hand changes shape with every bar, never position by much.'),
 'Eight boxes to a bar: each box is half a beat, and holds two very quick notes. The pattern is always the same: a rest, then the three right-hand notes, then all three again. Read each bar as <b>one chord</b>: find its shape, then play it twice. Bach plays the second left-hand note just after the first; here they start together.',
 'you can play the nineteen bars at an even, slow speed, changing the pedal at every barline.',
 [pb[i:i + 2] for i in range(0, 18, 2)] + [pb[18:]], 8, ['Play each bar as a Block chord first, all five notes together: it is a chord progression of 19 chords.', 'Gounod wrote a famous tune over this prelude, the Ave Maria: you will meet it in Music Box 6.'],
 'Johann Sebastian Bach, 1722 (BWV 846)', 'Mutopia Project (BWV 846, Prelude 1): bars 1 to 19 as written; checked by reading the score into MIDI',
 note='The prelude goes on for sixteen more bars. In Bach’s score the second left-hand note starts a semiquaver after the first and is held.',
 unit='e', split=2, time=[4, 4], beam=4, counts=['1', '&', '2', '&', '3', '&', '4', '&'], ped='bar', kpair=.72)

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
 ('Beat 1: the low note, finger 5. Beat 2: jump up to the chord, fingers 5 3 1 (5 3 2 1 for four notes), and hold it. The pedal holds the low note while your hand is away. Some low notes sit far below the lines: count the short lines, three below means A.',
  'Melody alone first, very slowly. The sharps at the start are F♯ and C♯; wherever a ♮ appears, play the white key instead. In bars 9 to 12 the right hand holds F♯: leave the F♯ out of the left-hand chord there.'),
 'Three beats in a bar. The first four bars are the left hand alone: count them. A rest across a whole bar is a small block hanging from the fourth line. Change the pedal on every beat 1, just after the low note sounds.',
 'the left hand can leap without looking down, and the melody floats above it, never hurried.',
 [gb[i:i + 4] for i in range(0, 36, 4)] + [gb[36:]], 3, ['Play the left hand alone for the whole piece, with the pedal: it is a piece on its own.', 'Listen to a recording and notice how slowly it really goes.'],
 'Erik Satie, 1888', 'Mutopia Project (Satie, Gymnopédie No. 1): bars 1 to 31 and the second ending, read into MIDI and compared bar by bar',
 note='Satie repeats the piece with a different ending; it is printed here once, with the final ending. Satie holds each low note through its bar; here the pedal does that. In the third-last bar the inner chords are left out. Where a chord stretches nine keys (from bar 24), leave out its lowest note if your hand cannot reach.',
 unit='q', key=2, split=2, ped='bar')

# ---------------------------------------------------------------- UNIT 3 · MINOR COLOURS (5 Dec)
# 7 Greensleeves again: the Music Box 2 tune and chords (Mutopia, soprano part). A second Mutopia edition (GreensleevesAcc) agrees
#   note for note except line 2, where it has B, G sharp, E: still on the her-ear list.
BR = {'Am': ('A,', 'C', 'E'), 'C': ('C', 'E', 'G'), 'G': ('G,', 'B,', 'D'), 'E': ('E,', 'G#,', 'B,')}
def broken(ch, n=6):
    t = ch.split(); seg = []
    for i, c in enumerate(t + ['-'] * (n - len(t))):
        if c != '-': seg.append([c, 1])
        else: seg[-1][1] += 1
    out = []
    for c, L in seg:
        a, b, c3 = BR[c]; out += ([a, b, c3, a.rstrip(',') if a.endswith(',') else a + "'", c3, b] if L == 6 else [a, b, c3])[:L]
    return ' '.join(out)
gs = [[dict(b) for b in ln] for ln in json.load(open('mf11.json'))['gig']['song_grid']]
for ln in gs:
    for b in ln:
        for k in ('l', 'lp', 'f', 'show'): b.pop(k, None)
        b['lp'] = broken(b['ch']) if b.get('ch') else 'r - - - - -'
gs[-1][-1]['lp'] = 'A,+C+E - - - - -'
gs[0][0]['f'] = '- - - - - 1'; gs[0][1]['f'] = '2 - 3 4 -.5 4'
song('Greensleeves', 'Minor colours',
 'You played this song in Music Box 2. Now listen to its <b>colours</b>. A minor sounds dark; C and G sound bright; and the E chord at the end of lines 2 and 6 is <b>major</b>, with G♯, pulling hard back to A minor. One key in the middle of a chord decides the colour.',
 ('A broken chord, bottom to top, in notes: A minor is A C E, E major is E G♯ B. Play each chord alone first as a Block chord, then spread it. Pedal at every new chord.',
  'Thumb on A for the start, then the hand stretches up to F. Choose the rest yourself and pencil them in.'),
 'Six quavers in a bar, counted in two big beats: <b>1</b> 2 3 <b>4</b> 5 6. In each chord, find the middle note: C in A minor, C♯ would make it A major. The black keys are G♯ and F♯, both leaning up towards A.',
 'you can tell, with your eyes closed, whether a chord someone plays is major or minor.',
 gs, 6, ['Play A minor, then A major (C♯ for C), and back: that is the whole difference.', 'Play the song once with E minor (G for G♯) at the line ends. Which one sounds older?'],
 'Traditional, England, 1500s', 'Mutopia Project (Greensleeves, soprano part), as in Music Box 2; a second Mutopia edition agrees except in line 2',
 unit='e', split=3, time=[6, 8], beam=3, counts=['1', '2', '3', '4', '5', '6'], ped='chord')

# 8 Tchaikovsky, Old French Song, Op. 39 No. 16 (Mutopia 16OldFrenchSong.ly, read via MIDI): the tune complete as written (A A B A, 32 bars);
#   the left hand is his bass and inner voice on one stave (where he holds a bass note under a moving inner voice, the bass is struck once)
OA = [("G A Bb C'", 'G+Bb C\' D\' C\'', 'Gm'), ("D' - - D'", 'G+Bb - - -', 'Gm'), ("C' D' Eb' C'", "Eb' - C' -", 'Cm'), ("D' - - D'", 'Bb - G -', 'Gm'),
      ("C' D' Eb' C'", "Eb' - C' -", 'Cm'), ("D' Eb'.D' C' Bb", 'Bb - G -', 'Gm'), ('A - - ~A.G', "F#+C' - D -", 'D7')]
OA = [(a, b.replace('\\', ''), c) for a, b, c in OA]
ob = lambda rows: [B(a, l, c) for a, l, c in rows]
ofs = [[B('r r r D', '', f='- - - 1', pick=1)] + ob(OA[:3]), ob(OA[3:7]) + [B('G - - D', 'G+Bb - G, -', 'Gm')], ob(OA[:4]), ob(OA[4:7]) + [B('G - - -', 'G+Bb - - -', 'Gm')],
       ob([('G - G A', "C G C' Eb'", 'Cm'), ('Bb - - Bb', "G, G C' Eb'", 'Cm'), ("C' - C' -", "C G C' Eb'", 'Cm'), ('A - - A', "D A C' F#'", 'D7')]),
       ob([("D' - - D'", "G+Bb D' G' r", 'Gm'), ("Eb' F'.Eb' D' C'", "C'+Eb'+G' - - -", 'Cm'), ('Bb - A G', "D'+G' - r r", 'Gm'), ('F#+A - - D', "D' - D -", 'D')]),
       ob(OA[:4]), ob(OA[4:6]) + [B('Eb+A - D+A -.G', 'C+G - D+F# -', 'Cm - D7 -'), B('Bb,+G - - -', 'G,+D - - -', 'Gm')]]
ofs[0][1]['f'] = '1 2 3 4'; ofs[0][2]['f'] = '5 - - 4'; ofs[0][3]['f'] = '3 4 5 3'
song('Old French Song', 'Minor colours',
 'From Tchaikovsky’s <i>Album for the Young</i>, 1878: a sad old tune in <b>G minor</b>. The left hand has a little tune of its own, Bb C D C, under the long notes of the right hand. In the middle the left hand runs up C minor and D7 in quick, light notes.',
 ('Lines 1 to 4: G and B♭ together, then the inner tune with fingers 3 2 1 2. Line 5: one chord a bar spread upwards, C G C E♭: fingers 5 2 1, then the thumb reaches up.',
  'Start on D with the thumb; in bar 1 the hand moves to G. The numbers in line 1 show the way; choose the rest yourself.'),
 'Two beats in a bar, and a box is half a beat. The song starts with one note before the first bar: count <b>2 and</b>, then play D on <b>and</b>. Two flats at the start, B♭ and E♭: the key of G minor. F♯ is the note that leans back home to G.',
 'the right hand sings and the left hand’s little tune can be heard under it.',
 ofs, 4, ['Play only the left hand of lines 1 and 2: it is a tune of its own.', 'Play the middle part, lines 5 and 6, very short and light, as Tchaikovsky asks.'],
 'Pyotr Ilyich Tchaikovsky, 1878 (Op. 39 No. 16)', 'Mutopia Project (Tchaikovsky, Op. 39 No. 16): the tune complete as written, read into MIDI; the left hand from his bass and inner voice',
 note='Tchaikovsky holds a low G under the left hand’s inner tune; here it is played once at the start of the bar.', unit='e', key=-2, split=2, time=[2, 4], beam=2, kpair=.72, counts=['1', '&', '2', '&'])

# 9 Twinkle in C minor: the tune with three flats; Mozart's own set of variations on it (K. 265) has one in C minor. The left hand is this book's own.
AL = {'Cm': 'C.G Eb.G', 'Fm': 'C.Ab F.Ab', 'G': 'B,.G D.G'}
TW = [('C C G G', 'Cm - Cm -'), ('Ab Ab G -', 'Fm - Cm -'), ('F F Eb Eb', 'Fm - Cm -'), ('D D C -', 'G - Cm -'), ('G G F F', 'Cm - Fm -'), ('Eb Eb D -', 'Cm - G -')]
tm = lambda k: B(TW[k][0], ' '.join(AL[c] for c in TW[k][1].split()[::2]), TW[k][1])
tw = [[tm(0), tm(1), tm(2), tm(3)], [tm(4), tm(5), tm(4), tm(5)], [tm(0), tm(1), tm(2), tm(3)]]
tw[2][3]['lp'] = 'B,.G D.G C+Eb+G -'
tw[0][0]['f'] = '1 1 5 5'; tw[0][1]['f'] = '5 5 4'; tw[0][2]['f'] = '4 4 3 3'
song('Twinkle in C Minor', 'Minor colours',
 'The tune from Music Box 1, in <b>C minor</b>. Two notes of the tune change: E becomes E♭ and A becomes A♭. The key signature has three flats, B♭ E♭ A♭. Mozart did the same in one of his famous variations on this tune. The left hand is the Alberti bass of Music Box 3: bottom, top, middle, top.',
 ('C minor: C G E♭ G. F minor: C A♭ F A♭. G: B G D G, and here B stays white: the G chord is <b>major</b>, so it can pull home to C minor.',
  'Thumb on C, finger 5 on G, as in Music Box 1. A♭ is the black key just left of A: reach it with finger 5, and play the G after it with finger 4.'),
 'Three flats at the start: B♭, E♭ and A♭. Whenever the left hand plays B, it carries a ♮: the white key, on purpose. Play the tune once in C major from memory, then this page: listen to the colour change.',
 'you can play Twinkle in major and in minor, one after the other, and say which is which.',
 tw, 4, ['Play the major Twinkle from Music Box 1, then this one: what changed?', 'Make another tune minor: Ode to Joy with E♭ for E.'],
 'Traditional tune; the minor version in the manner of Mozart (K. 265)', 'Traditional tune, as in Music Box 1, moved into C minor; the left hand is this book’s own', key=-3, split=3, kpair=.72)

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
    if not any(b.get('ch') for ln in s['lines'] for b in ln): g['steps'] = [STEPS[0], '<b>Left hand alone</b>, slowly, until it runs by itself.'] + STEPS[2:]
    g['barno'] = 1
    g.update(s['g'])
    json.dump(d, open(f'mh{i}.json', 'w'), ensure_ascii=False)
rows = '<tr class="u"><td colspan="4">Unit 1 · Seventh chords</td></tr>' + ''.join(f'<tr><td class="n">{i}</td><td><b>{s["title"]}</b><br>{s["composer"]}</td><td>{a}</td><td>{b}</td></tr>' for i, (s, a, b) in enumerate(zip(S4[:3],
    ('Both hands in plain notes', 'Two beats in a bar; very quick notes; sharps on the way', 'A whole piece as the composer wrote it'), ('Waltz style with G7', 'Bass and chord, with D7 and A7', 'A left hand that sings: G7 spread out')), 1))
rows += '<tr class="u"><td colspan="4">Unit 2 · Wide arpeggio and pedal</td></tr>' + ''.join(f'<tr><td class="n">{i}</td><td><b>{s["title"]}</b><br>{s["composer"]}</td><td>{a}</td><td>{b}</td></tr>' for i, (s, a, b) in enumerate(zip(S4[3:6],
    ('The pedal line', 'Eight quick notes in every bar', 'Notes far below the lines'), ('Wide: bottom, fifth, octave, fifth', 'One chord a bar, as Bach wrote it', 'A leap: low note, then the chord far above')), 4))
rows += '<tr class="u"><td colspan="4">Unit 3 · Minor colours</td></tr>' + ''.join(f'<tr><td class="n">{i}</td><td><b>{s["title"]}</b><br>{s["composer"]}</td><td>{a}</td><td>{b}</td></tr>' for i, (s, a, b) in enumerate(zip(S4[6:9],
    ('Six quavers, two big beats', 'Two flats; a note before bar 1', 'Three flats; the natural sign on purpose'), ('Broken chords: major or minor?', 'A second tune in the left hand', 'Alberti bass in C minor')), 7))
p1 = f'''<div class="kick">Start here</div><h1>Music Box 4</h1><p class="byl">Nine pieces, from Brahms to Satie</p>
<p class="ab">Normal notation in both hands, and chords with a fourth note, the <b>seventh chords</b>; then the left hand opens wide and the <b>pedal</b> joins in.</p>
<table class="ftb"><tr><th style="width:4%"></th><th style="width:36%">Song</th><th style="width:30%">What the eyes learn</th><th style="width:30%">What the left hand learns</th></tr>{rows}</table>'''
d = copy.deepcopy(base); d.update(id='mh0', title='Music Box 4', lesson=0, label='Start here', page0=0, book="THE PIANO BUTLER'S MUSIC BOX 4"); d['gig']['front'] = [p1]
for k in ('cword', 'split'): d['gig'].pop(k, None)
json.dump(d, open('mh0.json', 'w'), ensure_ascii=False)
c4 = ST.card(4, ST.INTRO, [('Seventh chords', 'C E G B♭', 'A chord with a fourth note on top: the seventh letter up from its root. It leans towards the next chord.', 'Songs 1, 2 and 3'),
                           ('Wide arpeggio', 'C G C G', 'Bottom, fifth, octave, fifth, with the pedal: the hand open to an octave.', 'Song 4'),
                           ('Spread chord', 'C E G C E', 'One chord a bar, spread from the bottom to the top across both hands, as Bach writes it.', 'Song 5'),
                           ('Leap', 'C E+G+C -', 'A low note on beat 1, the chord far above it on beat 2; the pedal joins them.', 'Song 6'),
                           ('Minor colours', 'C E♭ G', 'A broken chord whose middle note decides: E for major, E♭ for minor.', 'Songs 7, 8 and 9')])
c4 = c4.replace(' (the bass line is one example)', '').replace('one box a beat', 'one box a note').replace(ST.INTRO, 'The new left-hand patterns of this book, on one page. Play each one again, slowly, and tick it when it still feels easy.')
ST.save('mh1.json', f'mh{len(S4) + 1}', 'Pattern card', 'End of Music Box 4', [c4], P0)
print('book 4 draft:', len(S4), 'songs; card on page', P0)
