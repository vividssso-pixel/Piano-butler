# Music Box 3, rebuilt on the plan (4 Dec; PLAN.md "The six books"): Zigzag -> Alberti bass -> choosing a pattern.
# A new version beside the old Book 3 (md*.json, folk songs on the old plan): ids mg0..mg11. Nothing in md*.json changes.
# Reading ladder: one letter a bar (where Music Box 2 stopped) -> plain notes -> the bass staff -> both hands as the composer wrote them -> lead sheet.
# One new thing in each song: while a left-hand pattern is new the reading stays; when the reading steps up the left hand is known.
# Songs and where their notes come from:
#   1 This Old Man          Music Box 1 (old order) Song 17, folktunefinder 3787                      ONE source: her-ear list
#   2 Goin' Home            Music Box 1 (old order) Song 16, two transcriptions of the Largo theme
#   3 Mountain King         old Book 2 (Mutopia, Grieg Op. 46 No. 4)
#   4 Minuet in G           Book 2 Song 8 (Mutopia, BWV Anh. 114), now with the left hand on the bass staff
#   5 Ode to Joy            Music Box 1 Songs 5 and 20
#   6 Twinkle               Music Box 1 Song 7; the chords are Music Box 3's (old) Twinkle, Yours
#   7 Sonata in C, K. 545   NEW: Mutopia (K545-1.ly) and the Humdrum edition (craigsapp/mozart-piano-sonatas, sonata15-1.krn) agree note for note, bars 1-4
#   8 Scotland the Brave    old Book 3 Song 7 (conv.py, Nottingham)
#   9 Canon                 old Book 2 (Mutopia, Canon per 3 violini e basso)
#  10 Twinkle, Yours        old Book 3
# Run mball.sh first (mc*.json, md*.json, mb*.json), then this, then build mg0..mg11 twice (page numbers come from the build).
import json, copy, os, re
from pypdf import PdfReader
import mbstory as ST
NS = {}
src = open('mbox2.py').read(); cut = src.index("for i, s in enumerate(S, 1):\n    ex = [")
exec(src[:cut], NS)
OLDS = {s['title']: s for s in NS['S']}
base = json.load(open('mc1.json'))
def B(r, ch='', lp='', f='', show='', pick=0):
    d = {'r': r, 'w': ''}
    for k, v in (('ch', ch), ('lp', lp), ('f', f), ('show', show), ('pick', pick)):
        if v: d[k] = v
    return d
# three keys of each chord, bottom to top: as letters (left hand in letters, tables) and as notes on the bass staff
VL = {'C': 'C E G', 'F': 'C F A', 'G': 'B D G', 'Am': 'A C E', 'Em': 'G B E', 'Dm': 'D F A'}
VB = {'C': ['C', 'E', 'G'], 'F': ['C', 'F', 'A'], 'G': ['B,', 'D', 'G']}
def alberti(ch, n, last=False):
    """Left hand for a bar of n boxes from its chord row: bottom, top, middle, top, starting again at each new chord."""
    t = ch.split()
    if len(t) == 1: t += ['-'] * (n - 1)
    seg = []
    for i, c in enumerate(t):
        if c != '-': seg.append([i, 1, c])
        else: seg[-1][1] += 1
    out = ['-'] * n
    for s0, L, c in seg:
        v = VB[c]; cyc = [v[0], v[2], v[1], v[2]]
        out[s0:s0 + L] = ['+'.join(v)] + ['-'] * (L - 1) if last else [cyc[k % 4] for k in range(L)]
    return ' '.join(out)
def quick(tok):   # a bar in crotchet boxes -> the same bar in quaver boxes
    return ' '.join(x for t in tok.split() for x in (t, '-'))

S3 = []
TICKS = ['Left hand alone', 'Right hand alone', 'Hands together', 'Three times through']
LT = ['Tune alone', 'Chords alone', 'My first way', 'A second way']
def song(title, stage, today, job, hands, how, ready, lines, beats, ways, composer, src, unit='q', key=0, split=4, group=None, steps=None, ticks=None, note='', extra=None, **g):
    S3.append(dict(title=title, stage=stage, today=today, job=job, hands=hands, how=how, ready=ready, lines=lines, beats=beats, ways=ways, composer=composer, src=src,
                   unit=unit, key=key, split=split, group=group, steps=steps, ticks=ticks or TICKS, note=note, extra=extra, g=g))

# ---------------------------------------------------------------- UNIT 1 · ZIGZAG
Z = {'C': 'C G C G', 'F': 'C A C A', 'G': 'B G B G'}   # review 4 Dec: bottom and top of the chord as the hand holds it (C F A, B D G), so 'low, high' is true in every bar
om = [[B('G E G -', 'C', Z['C'], '5 3 5', 'G'), B('G E G -', 'C', Z['C'], '', 'G'), B('A G F E', 'F', Z['F'], '5 4 3 2', 'A'), B('D E F E.F', 'G', Z['G'], '1 2 3 2.3', 'D')],
      [B('G C C.C C', 'C', Z['C'], '4 1 1.1 1', 'G'), B('C.D E.F G -', 'C', Z['C'], '1.2 3.4 5', 'C'), B('G D D F', 'G', Z['G'], '5 2 2 4', 'G'), B('E D C -', 'C', 'C - - -', '3 2 1', 'E')]]
song('This Old Man', 'bare', 'Zigzag',
 'Welcome to Music Box 3. A new left hand to begin with: the <b>Zigzag</b>. Only two keys of each chord, the bottom one and the top one, rocking: low, high, low, high. No middle key at all, and it still sounds complete.',
 ('C chord (C E G): C then G. F chord (C F A): C then A. G chord (B D G): B then G. Fingers 5 and 1 every time; each moves one key between chords, and the hand stays where it is.',
  'Thumb on middle C, finger 5 on G. In bar 3 the hand moves up one key for A, and by bar 5 the thumb is back on C. The numbers show every move.'),
 'As at the end of Music Box 2: only the <b>first note of each bar</b> has its letter. Read the others by their shape, step or skip, up or down. Two notes joined by a beam share one box.',
 'the left hand keeps rocking, low, high, low, high, while you count out loud.',
 om, 4, ['Sing it with the numbers: one is <i>thumb</i>, two is <i>shoe</i>, three is <i>knee</i>, four is <i>door</i>.', 'Right hand eight keys higher, like a music box.'],
 'Traditional, England', 'A traditional counting song; one open transcription (folktunefinder), as in Music Box 1', show_once=1)

gh = [[B('E -.G G -', 'C', 'C - G -', '3 -.5 5'), B('E -.D C -', 'C', 'C - G -', '3 -.2 1'), B('D -.E G -.E', 'G', 'B - G -', '2 -.3 5 -.3'), B('D - - -', 'G', 'B - G -', '2')],
      [B('E -.G G -', 'C', 'C - G -', '3 -.5 5'), B('E -.D C -', 'C', 'C - G -', '3 -.2 1'), B('D E D -.C', 'G', 'B - G -', '2 3 2 -.1'), B('C - - -', 'C', 'C - G -', '1')]]
# Her 4 Dec 17:12: whole melodies. The cor anglais theme complete: twelve bars of the score (Mutopia, Dvořák Op. 95, Mvt2_Largo, woods.notesL.ily,
# written in D flat for the instrument), each written here as two bars, moved to C. Bars 1-8 here are the score's 1-4, as before.
_G = lambda r, c, lp, f='': B(r, c, lp, f)
_mid = lambda: [_G("A -.C' C' -", 'Am', 'C - A -', '2 -.4 4'), _G('B G A -', 'G - Am -', 'B - C -', '3 1 2'), _G("A C' B G", 'Am - G -', 'C - B -', '2 4 3 1'), _G('A - - -', 'Am', 'C - A -', '2')]
gh += [_mid(), _mid(),
       [B('E -.G G -', 'C', 'C - G -', '3 -.5 5'), B('E D C -', 'C', 'C - G -', '3 2 1'), B('D -.E G -.E', 'G', 'B - G -', '2 -.3 5 -.3'), B('D - - -', 'G', 'B - G -', '2')],
       [B('E -.G G -', 'C', 'C - G -', '3 -.5 5'), B("C' -.D' E' -", 'C', 'C - G -', '2 -.3 4'), B("D' -.C' D' A", 'G', 'B - G -', '3 -.2 3 1'), B("C' - - -", 'C', 'C - - -', '2')]]
song('Goin’ Home', 'plain', 'Zigzag',
 'From this page on, <b>no letters in the notes</b>. You read them the way every pianist does: by where they sit on the five lines. The left hand is the Zigzag again, twice as slow, so your eyes have time: low on beat 1, high on beat 3.',
 ('C: C on beat 1, G on beat 3. G: B, then G. A minor (lines 3 and 4): C, then A. Fingers 5 and 1; each moves one key between chords.',
  'Lines 1, 2 and 5: thumb on middle C, one finger for each key. Lines 3 and 4: thumb on G, so finger 4 reaches the C above. In the last line the hand climbs: follow the numbers.'),
 'Two landmarks. The curl of the clef wraps round the <b>G</b> line. Middle <b>C</b> sits on a short line of its own, under the five lines. Lines 1 and 2 use only C, D, E and G: find them once, then read by shape. The last line climbs to the top space, E. A note with a <b>dot</b> lasts half as long again, and the short note after it comes late.',
 'you can point at any note of line 2 and name it before you play it.',
 gh, 4, ['Play it very softly, as if from far away.', 'Play the left hand and hum the tune.'],
 'Antonín Dvořák, 1893 (the Largo of the New World Symphony)', 'Mutopia Project (Dvořák, Op. 95, second movement, the cor anglais part): the whole theme, moved to C', split=3)

mk = copy.deepcopy(OLDS['In the Hall of the Mountain King'])
for ln in mk['lines'][2:4]:   # review 4 Dec: the answer had no finger numbers
    assert ln[0]['r'] == 'E.F# G#.A B.G# B' and ln[1]['r'].startswith("C'.G# C' B"); ln[0]['f'] = '1.2 3.4 5.3 5'; ln[1]['f'] = '5.2 5 4.2 4' if ln[1]['r'].endswith('B.G# B') else '5.2 5 4'
mk['src'] = mk['src'].replace('its answer a fifth higher', 'its answer (Grieg’s is an octave higher than printed here)'); assert 'octave higher than printed' in mk['src']
song('In the Hall of the Mountain King', 'plain', 'Zigzag',
 'A troll tune that tiptoes, in a darker home: <b>A minor</b>. The Zigzag is how Grieg himself wrote the bass: two keys rocking, A E A E.',
 (mk['lcap'], 'Lines 1 and 2: thumb on A; in bar 2 D♯ (finger 4) and B♭ (finger 2) are black. Lines 3 and 4: thumb on E, with F♯ and G♯ under fingers 2 and 3. A <b>♯</b> is the black key just to the right, a <b>♭</b> the one just to the left; a <b>♮</b> means the white key again. A sign lasts to the end of its bar.'),
 'Short and light, like footsteps. Lines 1 and 2 are the troll theme. Lines 3 and 4 answer it from a new place, starting on E, with two new black keys, F♯ and G♯. Then the theme comes back. Start as quiet as you can and grow a little louder and faster each time.',
 'bar 2 comes out with the right black keys three times in a row.',
 [[{k: v for k, v in b.items() if k != 'show' and v is not None} for b in ln] for ln in mk['lines']], 4,
 ['Start so slowly that you could count the troll’s steps. Each time through, a little faster.', 'Left hand alone, eyes closed.'],
 mk['composer'], mk['src'], split=3)

# 4 Minuet in G: the same notes as Music Box 2, with the left hand on its own five lines
MLH = ["G+B+D' - A", 'B - -', "C' - -", 'B - -', 'A - -', 'G - -', "D' B G", "D' D.C' B.A", 'B - A', 'G B G', "C' - -", "B C'.B A.G", 'A - F#', 'G - B', "C' D' D", 'G - G,',
       'G - -', 'F# - -', 'E G E', 'A - A,', 'A - -', "B D' C#'", "D' F# A", "D' D C'", "B D' B", "C' E' C'", 'B A G', "D' - r", 'D - F#', 'E G F#', 'G B, D', 'G D G,']
# the left hand as notes: G A B sit below middle C, C' and D' above it; written out from the Mutopia score, because Music Box 2's letters do not say which D is meant
mn = copy.deepcopy(OLDS['Minuet in G']); ml = []; k = 0
for ln in mn['lines']:
    row = []
    for b in ln:
        old = (b.get('lp') or b['l']).replace('↓', '').replace("'", ''); assert old.replace('+', ' ').replace('.', ' ').split() == MLH[k].replace("'", '').replace(',', '').replace('+', ' ').replace('.', ' ').split(), (k, old, MLH[k])
        row.append(B(b['r'], '', MLH[k], b.get('f') or '')); k += 1
    ml.append(row)
song('Minuet in G', 'grand', 'A bass line',
 'You know this piece from Music Box 2. Today the left hand gets <b>its own five lines</b>. The sign at the front is the <b>bass clef</b>, the King: its two dots sit either side of the <b>F</b> line. The notes are the ones your left hand already knows.',
 ('Fingers 5 4 3 2 1 on G A B C D, as before. The first note is the G chord, three notes stacked. Middle C sits on a short line of its own <i>above</i> the left-hand lines; the D next to it floats just over that line. In lines 5 to 8 pencil in your own fingers, in both hands, as in Music Box 2.',
  'Start with finger 5 on high D, thumb on G. In bar 3 the thumb moves up to C; in bar 4 it reaches back down to G.'),
 'Play the left hand of line 1 from memory while you watch the page: see how each note you play looks. Up on the page is up on the keys, in both hands. The two sets of lines meet at <b>middle C</b>.',
 'you can play the left hand of lines 1 and 2 from the notes, without the help of your memory.',
 ml, 3, ['Play the left hand and sing the right hand.', 'Right hand loud, left hand soft. Then swap.'],
 mn['composer'], mn['src'], key=1, split=3)

# ---------------------------------------------------------------- UNIT 2 · ALBERTI BASS
O1 = [('E E F G', 'C', '3 3 4 5'), ('G F E D', 'G', '5 4 3 2'), ('C C D E', 'C', '1 1 2 3')]
A_ = lambda end, ch: [B(r, c, alberti(c, 4), f) for r, c, f in O1] + [B(end, ch, alberti(ch, 4), '3 -.2 2' if end[0] == 'E' else '2 -.1 1')]
ode = [A_('E -.D D -', 'C - G -'), A_('D -.C C -', 'G - C -'),
       [B('D D E C', 'G - C -', alberti('G - C -', 4), '2 2 3 1'), B('D E.F E C', 'G - C -', alberti('G - C -', 4), '2 3.4 3 1'), B('D E.F E D', 'G - C -', alberti('G - C -', 4), '2 3.4 3 2'), B('C D r r', 'C - G -', 'C G G -', '1 2')],
       A_('D -.C C -', 'G - C -')]
ode[3][3]['lp'] = alberti('G - C -', 4, last=True)
song('Ode to Joy', 'grand', 'Alberti bass',
 'The most famous left hand of Mozart’s time: the <b>Alberti bass</b>. The three keys of the chord in a new order: <b>bottom, top, middle, top</b>. Here it goes slowly, one key on each beat, under a tune you have known since Music Box 1.',
 ('C: C G E G (5 1 3 1). G: B G D G (5 1 3 1). When a chord lasts two beats you play its bottom and top only. In the last bar of line 3 the left hand plays the tune’s low G and holds it.',
  'Thumb on middle C, one finger for each key. The hand never moves.'),
 'The left hand is in notes now. Before you play, name the three notes of the C chord in bar 1, bottom to top: C, E, G. Then watch them come in the Alberti order. The coral letter above still names the chord.',
 'the left hand can play bottom, top, middle, top without you saying it.',
 ode, 4, [], 'Ludwig van Beethoven, 1824 (Ninth Symphony)', 'The theme as in Music Box 1; the chords are this book’s own', split=2)

TA = [('C C G G', 'C', '1 - - - 4'), ('A A G -', 'F - C -', '5 - - - 4'), ('F F E E', 'F - C -', '4 - - - 3'), ('D D C -', 'G - C -', '2 - - - 1')]
TM = [('G G F F', 'C - F -', '5 - - - 4'), ('E E D -', 'C - G -', '3 - - - 2')]
tw = [[B(quick(r), quick(c) if ' ' in c else c, alberti(quick(c) if ' ' in c else c, 8), f) for r, c, f in X] for X in (TA[:2], TA[2:], TM, TM, TA[:2], TA[2:])]
tw[5][1]['lp'] = 'B, G D G C - - -'   # the last note: C alone, held
song('Twinkle, Twinkle, Little Star', 'grand', 'Alberti bass',
 'Now the Alberti bass at its real speed: <b>two keys to every beat</b>. Mozart wrote a famous set of variations on this very tune, and this is the kind of left hand he gave it.',
 ('C: C G E G. F: C A F A. G: B G D G. Fingers 5 1 3 1 every time; the hand stays, fingers 5 and 1 move one key between chords.',
  'Thumb on middle C. Line 1: G with finger 4, A with finger 5. In lines 3 and 4 finger 5 plays G.'),
 'In this song a box is half a beat: count <b>1 and 2 and 3 and 4 and</b>. A black note without a tail lasts a whole beat, two boxes. The left-hand notes with a beam are quick, one in each box, four to a beam.',
 'the left hand runs evenly by itself while the right hand sings above it.',
 tw, 8, [], 'Traditional, France, 1700s (Ah! vous dirai-je, maman)', 'Traditional tune, as in Music Box 1', unit='e', split=3,
 time=[4, 4], beam=4, counts=['1', '&', '2', '&', '3', '&', '4', '&'])

k545 = [[B("C' - - - E' - G' -", 'C', 'C G E G C G E G', '1 - - - 3 - 5'), B("B - - C'.D' C' - r r", 'G7 - - - C - - -', 'D G F G C G E G', '1 - - 2.3 2')],
        [B("A' - - - G' - C'' -", 'F - - - C - - -', 'C A F A C G E G', '3 - - - 2 - 5'), B("G' - F' E'.F' E' - r r", 'G - - - C - - -', 'B, G D G C G E G', '3 - 2 1.2 1')]]
song('Sonata in C, K. 545', 'grand', 'Alberti bass',
 'The opening of Mozart’s <i>Sonata facile</i>, <b>exactly as he wrote it</b>: the tune above, the Alberti bass below. Every pianist plays these four bars sooner or later. Today it is your turn.',
 ('Thumb on G, finger 5 on middle C: C G E G. In bar 2 fingers 4, 1, 2 play D G F; in bar 3 the thumb reaches up to A; in bar 4 finger 5 steps down to B.',
  'Thumb on the C above middle C. In bar 2 the thumb steps down to B. In bar 3 start on A with finger 3 and stretch to the high C with finger 5.'),
 'Mozart writes the left hand high, next to the right hand, so <b>both hands have a treble clef</b>: read the left hand just as you read the right. A box is half a beat, as in Twinkle. In bars 2 and 4 two very quick notes share one box. The chord <b>G7</b> in bar 2 is G with an F added; Music Box 4 explains it.',
 'you can play the four bars three times in a row, and the left hand never gets louder than the tune.',
 k545, 8, [], 'Wolfgang Amadeus Mozart, 1788', 'Mutopia Project (K. 545, first movement) and the Humdrum edition of the sonatas: bars 1 to 4, as written',
 unit='e', split=4, time=[4, 4], beam=4, counts=['1', '&', '2', '&', '3', '&', '4', '&'], lclef='treble',
 note='Mozart goes on from here with fast scales. Stop on the E of bar 4, or go round again.')

# ---------------------------------------------------------------- UNIT 3 · CHOOSING A PATTERN
MENU = ('<ol class="stp"><li><b>Roots</b>: one key, the letter in the chord’s name, held.</li><li><b>Block chord</b>: all three keys together.</li><li><b>Broken chord</b>: bottom, middle, top, middle.</li>'
        '<li><b>Zigzag</b>: bottom and top, rocking.</li><li><b>Alberti bass</b>: bottom, top, middle, top.</li><li><b>Waltz style</b>: bottom, then the top two together.</li></ol>')
def table(used):
    return '<table class="ftb"><tr><th>Chord</th><th>Keys, bottom to top</th></tr>' + ''.join(f'<tr><td class="n" style="width:60px">{c}</td><td>{VL[c]}</td></tr>' for c in used) + '</table>'
def menu(tb): return ['Your left hand: the chords, and six ways to play them', '<div style="display:grid;grid-template-columns:1fr 1.25fr;gap:26px;align-items:start"><div>' + tb + '</div><div>' + MENU + '</div></div>']
LSTEPS = ['Play the tune alone until you can hum it.', 'Find each chord in the table. Play them as <b>Block chords</b>, one for each name, saying the names out loud.', 'Tune and Block chords together, slowly.',
          'Choose a pattern from the menu and play the song through.', 'Choose a second pattern. Which one fits this song?']
sb = json.load(open('md7.json')); g7 = sb['gig']; _b = g7['song_grid'][-1][-1]; assert _b['r'] == 'F - F -' and _b['head'] == 3; _b['r'] = 'F - F'; _b['ch'] = 'F - -'; tb7 = re.search(r'<table class="ftb">.*?</table>', g7['extra'][1], re.S)[0]
song('Scotland the Brave', 'lead', '',
 '<b>No left hand at all</b>: only the tune and the names of the chords. This is a <b>lead sheet</b>, the way most songs are written down. You know six left-hand patterns now. The left hand is yours to choose.',
 None, 'Each coral name lasts until the next one. Find its three keys in the table; choose how to play them from the menu. Home is F: the ♭ at the start of every line means every B is B♭, the black key.',
 g7['ready'], g7['song_grid'], 4, ['A bagpipe has a drone: hold F and C in the left hand through a whole line.', 'Change the pattern at line 5, where the tune climbs.'],
 sb['composer']['name'], g7['src'], key=-1, split=g7['split'], steps=LSTEPS, ticks=LT, extra=menu(tb7))

cn = copy.deepcopy(OLDS['Canon'])
song('Canon', 'lead', '',
 'Eight chords that go <b>round and round</b>: C G Am Em, F C F G. Pachelbel built the whole piece on them, and so have hundreds of songs since. Here they change on every beat, so each chord gets one beat of your pattern.',
 None, 'One chord to a beat. Start with <b>Roots</b>: C G A E, F C F G, the bass Pachelbel wrote. Then try Block chords. For a Zigzag, play bottom and top quickly inside one beat. Lines 1 and 2 have finger numbers, and so has the first bar of line 3; after that the quick notes are yours to finger, in pencil.',
 'the left hand can go round the eight chords while you talk.',
 [[B(b['r'], b['ch'], '', b.get('f') or '') for b in ln] for ln in cn['lines']], 4,
 ['Lines 1 and 2 with Roots, lines 3 and 4 with Block chords: the piece grows, as Pachelbel’s does.', 'Make up a third tune of your own over the same eight chords.'],
 cn['composer'], cn['src'], split=4, group=[2, 2, 2, 3], steps=LSTEPS, ticks=LT, extra=menu(table(['C', 'G', 'Am', 'Em', 'F'])))

ty = json.load(open('md9.json')); g9 = ty['gig']
song('Twinkle, Yours', 'lead', '',
 'Music Box 1 gave you Twinkle with one key. In this book it had Mozart’s left hand. Here it is one last time, <b>with nothing but the tune and the chord names</b>. Everything else is up to you.',
 None, 'Play it six times, each time with a different left hand from the menu. Then swap some chords for their minor cousins: Am for C, Dm for F, Em for G. Keep what you like. That is arranging.',
 'you can take a tune you know, find its chords, and choose a left hand for it.',
 g9['song_grid'], 4, ['Write your favourite version down: chord names over the tune, and the name of the pattern.', 'Do the same with Song 1 of Music Box 1.'],
 'Traditional, France, 1700s', 'Traditional tune, as in Music Box 1', steps=LSTEPS, ticks=['Six different left hands', 'With minor colours', 'My own version', 'For someone'],
 extra=menu(table(['C', 'F', 'G', 'Am', 'Dm', 'Em'])))

# ---------------------------------------------------------------- same tune, another left hand
HOWP = {'Block chord': 'All three keys of the chord together. Hold them.', 'Broken chord': 'One key at a time: bottom, middle, top, middle.', 'Zigzag': 'Bottom and top of the chord, rocking. No middle key.',
        'Zigzag, slow': 'Bottom on beat 1, top on beat 3.', 'Alberti bass': 'Bottom, top, middle, top.', 'Alberti bass, slow': 'Bottom, top, middle, top: one key to a beat.',
        'Alberti bass, quick': 'Bottom, top, middle, top: two keys to a beat.'}
def ex(k, r, ch, lp, pat, what):
    s = S3[k - 1]
    return {'bar': {'r': r, 'w': '', 'ch': ch, 'lp': lp}, 'stage': 'plain', 'unit': s['unit'], 'beats': s['beats'], 'key': s['key'], 'pat': pat, 'how': HOWP[pat], 'what': what,
            'counts': s['g'].get('counts'), 'time': s['g'].get('time'), 'beam': s['g'].get('beam')}
EXS = {1: [ex(1, 'G E G -', 'C', 'C E G E', 'Broken chord', 'this song, an older way')],
       2: [ex(2, 'E -.G G -', 'C', 'C+E+G - - -', 'Block chord', 'this song, an older way'), ex(1, 'G E G -', 'C', 'C - G -', 'Zigzag, slow', 'on Song 1, This Old Man')],
       3: [ex(3, "A.B C'.D' E'.C' E'", 'Am', 'A+C+E - - -', 'Block chord', 'this song, an older way')],
       5: [ex(5, 'E E F G', 'C', 'C E G E', 'Broken chord', 'this song, an older way'), ex(1, 'G E G -', 'C', 'C G E G', 'Alberti bass', 'on Song 1, This Old Man')],
       6: [ex(6, 'C - C - G - G -', 'C', 'C - G - E - G -', 'Alberti bass, slow', 'this song, Song 5’s way'), ex(5, 'E E F G', 'C', 'C.G E.G C.G E.G', 'Alberti bass, quick', 'on Song 5, Ode to Joy')],
       7: [ex(7, "C' - - - E' - G' -", 'C', 'C+E+G - - - - - - -', 'Block chord', 'this song, an older way')]}

P0 = 3
pages = lambda i: len(PdfReader(f'lesson-mg{i}.pdf').pages) if os.path.exists(f'lesson-mg{i}.pdf') else None
for i, s in enumerate(S3, 1):
    if s['group']:
        flat = [b for ln in s['lines'] for b in ln]; s['lines'] = []
        for n in s['group']: s['lines'].append(flat[:n]); flat = flat[n:]
    d = copy.deepcopy(base); g = d['gig']; last = i == len(S3)
    d.update(id=f'mg{i}', title=s['title'], lesson=i, beats=s['beats'], book="THE PIANO BUTLER'S MUSIC BOX 3", label=f'Song {i}')
    d['composer'] = {'name': s['composer'], 'years': '', 'stamp': ''}
    d['page0'] = P0; P0 += pages(i) or (1 + -(-len(s['lines']) // s['split']))
    for k in ('shapes', 'ways', 'ways2', 'lkb_from', 'cword', 'counts', 'ready_label', 'ways_ex', 'today', 'extra', 'steps', 'song_note', 'time', 'beam', 'lclef', 'rfing'): g.pop(k, None)
    g.update(mb2=s['stage'], unit=s['unit'], job=s['job'], song_how=s['how'], ready=s['ready'], song_grid=s['lines'], ways_txt=s['ways'], ticks=s['ticks'], simple=1, grid=1, nokb=1,
             song_title=s['title'], src=s['src'], split=s['split'], key=s['key'])
    if s['today']: g['today'] = s['today']
    if s['hands']: g['extra'] = ['Where your hands go', f'<p><b>Left hand.</b> {s["hands"][0]}</p><p style="margin-top:6px"><b>Right hand.</b> {s["hands"][1]}</p>']
    if s['extra']: g['extra'] = s['extra']
    if s['steps']: g['steps'] = s['steps']
    elif s['stage'] != 'bare': g['steps'] = ['<b>Clap the rhythm</b> of line 1 while you count out loud.', 'Name the first note of each line. Read the rest by shape.', '<b>Left hand alone</b>, counting out loud.',
                                              '<b>Right hand alone</b>, with the finger numbers.', '<b>Hands together</b>, one line at a time, so slowly that you never have to stop.']
    if s['note']: g['song_note'] = s['note']
    if i in EXS: g['ways_ex'] = EXS[i]
    g.update(s['g'])
    if last: g['ready_label'] = 'You have finished Music Box 3 when'
    json.dump(d, open(f'mg{i}.json', 'w'), ensure_ascii=False)

# ---------------------------------------------------------------- opening pages and the pattern card
RH = {1: 'One letter in each bar', 2: 'No letters: plain notes', 3: 'Quick pairs; ♯ and ♭ signs', 4: 'The left hand’s own five lines', 5: 'Chords as notes on the bass staff',
      6: 'Boxes of half a beat; beams', 7: 'Both hands as Mozart wrote them', 8: 'A lead sheet: tune and chord names', 9: 'A chord on every beat', 10: 'A lead sheet of your own'}
LH = {1: 'Zigzag: bottom and top, rocking', 2: 'Zigzag, slow', 3: 'Zigzag in A minor', 4: 'A bass line, read from notes', 5: 'Alberti bass: bottom, top, middle, top',
      6: 'Alberti bass, two keys to a beat', 7: 'Alberti bass, as written', 8: 'You choose the pattern', 9: 'You choose: eight chords, round and round', 10: 'You choose, and change the chords'}
U = {1: 'Unit 1 · Zigzag, and the bass staff', 5: 'Unit 2 · Alberti bass', 8: 'Unit 3 · Choosing a pattern'}
rows = ''
for i, s in enumerate(S3, 1):
    if i in U: rows += f'<tr class="u"><td colspan="4">{U[i]}</td></tr>'
    rows += f'<tr><td class="n">{i}</td><td><b>{s["title"]}</b></td><td>{RH[i]}</td><td>{LH[i]}</td></tr>'
ABOUT3 = 'Real notes in both hands, two new left hands, the <b>Zigzag</b> and the <b>Alberti bass</b>, and then the choice is yours.'
p1 = f'''<div class="kick">Start here</div><h1>Music Box 3</h1><p class="byl">Ten songs, from plain notes to a lead sheet</p>
<p class="ab">{ABOUT3}</p><table class="ftb"><tr><th style="width:4%"></th><th style="width:34%">Song</th><th style="width:31%">What the eyes learn</th><th style="width:31%">What the left hand learns</th></tr>{rows}</table>'''
p2 = json.load(open('md0.json'))['gig']['front'][1]
for a, b in (('<p>This book prints no finger numbers. Choose your own and <b>write them in pencil</b>. Three rules cover almost everything:',
              '<p>Finger numbers are printed in the first songs and where a new hand place is hard to find. Everywhere else, choose your own and <b>write them in pencil</b>. Three rules cover almost everything:'),
             ('the one new thing, the chords in the song with their keys, and five steps', 'the one new thing, where your hands go, and five steps'),
             ('<li>In Unit 2, write the chord name over any left-hand shape you cannot read yet. Rub it out next week.</li>', '<li>Write the letter over any note you cannot read yet. Rub it out next week.</li>'),
             ('Long songs run over two or three pages;', 'Long songs run over two or more pages;'), ('<div class="ah">Two or three pages for every song</div>', '<div class="ah">Two pages or more for every song</div>'),
             ('The patterns are the ones taught, one at a time, across Music Box 1 and 2.', 'The patterns are the ones taught, one at a time, across Music Box 1, 2 and 3.')):
    assert p2.count(a) == 1, a; p2 = p2.replace(a, b)
NOTE = {'This Old Man': 'As in Music Box 1.', 'Goin’ Home': 'The whole theme. Each bar of the score is written as two bars here, so the quick notes become slow ones.', 'In the Hall of the Mountain King': 'The theme, its answer a fifth higher, and the theme again.',
        'Minuet in G': 'Complete. Three left-hand bars with two voices are written as one line.', 'Ode to Joy': 'The low G in line 3 is played by the left hand.',
        'Twinkle, Twinkle, Little Star': 'The tune as it is sung. The left hand is in the manner of Mozart’s variations, K. 265, not copied from them.',
        'Sonata in C, K. 545': 'Bars 1 to 4. The trill in bar 4 is left out.', 'Scotland the Brave': 'As in the source.', 'Canon': 'The first four rounds of the tune. The quick notes of lines 3 and 4 follow the first violin.',
        'Twinkle, Yours': 'As in Music Box 1.'}
srcrows = ''.join(f'<tr><td class="n">{i}</td><td><b>{s["title"]}</b><br>{s["composer"]}</td><td>{s["src"]}</td><td>{NOTE[s["title"]]}</td></tr>' for i, s in enumerate(S3, 1))
p3 = f'''<div class="kick">Start here</div><h1>Where the tunes come from</h1><p class="byl">Every melody in this book was checked note by note against an open score</p>
<div class="mb-intro"><p style="font-size:16px">All ten tunes are old enough to belong to everyone. Each was compared, pitch by pitch and length by length, with a published open edition. Where this book differs, the last column says how.</p></div>
<div class="sp"></div><table class="ftb sm"><tr><th></th><th>Song</th><th>Checked against</th><th>What is different here</th></tr>{srcrows}</table>
<div class="sp"></div><p class="fp" style="font-size:13px">Some tunes are moved to a key that sits under the hand; the notes keep their distances. Except in the Minuet and the Sonata, the left-hand chords are this book’s own, and so are all the fingerings. Open scores: Mutopia Project (mutopiaproject.org), Nottingham Music Database, the Humdrum edition of Mozart’s piano sonatas.</p>'''
d = copy.deepcopy(base); d.update(id='mg0', title='How this book works', lesson=0, label='Start here', page0=0, book="THE PIANO BUTLER'S MUSIC BOX 3"); d['gig']['front'] = [p1, p2, p3]
for k in ('cword', 'split'): d['gig'].pop(k, None)
json.dump(d, open('mg0.json', 'w'), ensure_ascii=False)
c3 = ST.card(3, ST.INTRO, [('Zigzag', 'C G C G', 'Bottom and top of the chord, rocking. No middle key.', 'Songs 1, 2 and 3'),
                           ('Alberti bass', 'C G E G', 'Bottom, top, middle, top.', 'Songs 5, 6 and 7'),
                           ('A bass line', 'G - A', 'A tune of its own in the left hand, now read from notes.', 'Song 4'),
                           ('Waltz style', 'C E+G C E+G', 'Bottom key, then the top two together.', 'Music Box 2; on the menu in Songs 8, 9 and 10'),
                           ('Broken chord', 'C E G E', 'One key at a time: bottom, middle, top, middle.', 'Music Box 2; on the menu in Songs 8, 9 and 10'),
                           ('Block chord', 'C+E+G - - -', 'All the keys of the chord together, held.', 'Music Box 1 and 2; on the menu'),
                           ('Roots', 'C - - -', 'One key: the letter in the chord’s name, held.', 'Music Box 1; on the menu')])
ST.save('mg1.json', 'mg11', 'Pattern card', 'End of Music Box 3', [c3], P0)
print('book 3 rebuilt:', len(S3), 'songs; card on page', P0)
