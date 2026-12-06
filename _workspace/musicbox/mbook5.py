# Music Box 5, rebuilt (her 5 Dec 14:36 "that's right, do it"): a book about making accompaniments, not about reading whole pieces.
# Each unit is one pattern: put on known tunes (the melodies already checked in Books 1-4), seen in a few bars of a real piece that
# uses it as written, and played on Twinkle at the end. The first draft (six complete pieces) is mbook5-draft1.py.
# PLAN.md: inversions and Walking bass -> right-hand fills -> Secondary dominants, in normal notation.
# Notes come from the open scores through ly2ev.py (LilyPond reads the score and logs every printed note with its spelling and length)
# and ev2tok.py (turns those notes into Music Box boxes). Nothing is typed in by hand except the book's own arrangements.
import json, copy, os
from pypdf import PdfReader
import ev2tok as V
SCR = 'scores/' if os.path.isdir('scores') else '../lyrun/'   # the scores read with ly2ev.py (JSON), and the three .ly files made for this book
base = json.load(open('mh1.json'))
def B(r, lp='', ch='', f='', pick=0):
    d = {'r': r, 'w': ''}
    for k, v in (('ch', ch), ('lp', lp), ('f', f), ('pick', pick)):
        if v: d[k] = v
    return d
S5 = []
TICKS = ['Left hand alone', 'Right hand alone', 'Hands together', 'Three times through']
STEPS = ['<b>Clap the rhythm</b> of the right hand, line by line, counting out loud.', '<b>Left hand alone</b>, slowly, until it runs by itself.', '<b>Right hand alone</b>; pencil in fingers where none are printed.',
         '<b>Hands together</b>, two bars at a time, so slowly that you never have to stop.', 'All the way through. Then once more, listening only to the left hand.']
def song(title, today, job, hands, how, ready, lines, beats, ways, composer, src, note='', **g):
    S5.append(dict(title=title, today=today, job=job, hands=hands, how=how, ready=ready, lines=lines, beats=beats, ways=ways, composer=composer, src=src, note=note, g=g))
def score(js, L, P, bs, meter, rh='rh', lh='lh', lconv='lh'):
    """Both hands of a score as bars of B(); the pick-up bar padded to a full bar and marked."""
    ev = json.load(open(SCR + js)); V.warn.clear()
    R = V.bars(ev, rh, L, P, bs, 'rh'); Lh = V.bars(ev, lh, L, P, bs, lconv)
    assert not V.warn, V.warn
    out = []
    for k, (r, l) in enumerate(zip(R, Lh)):
        if P and k == 0:
            n = int(round(P / bs)); pad = ' '.join(['r'] * (meter - n))
            out.append(B(pad + ' ' + r, pad + ' ' + l, pick=n))
        else: out.append(B(r, l))
    for b in out:   # a bar of silence: one whole-bar rest
        for k in ('r', 'lp'):
            t = b.get(k, '').split()
            if t and not b.get('pick') and all(x == 'r' for x in t): b[k] = ' '.join(['r'] + ['-'] * (len(t) - 1))
    return out
def groups(bs, first, n):   # the first line holds `first` bars, the rest n bars a line
    return [bs[:first]] + [bs[i:i + n] for i in range(first, len(bs), n)]
def pairs(bs, first=3):
    return [bs[:first]] + [bs[i:i + 2] for i in range(first, len(bs), 2)]

# ---------------------------------------------------------------- UNIT 1 · INVERSIONS AND A WALKING BASS
# The book's own left hands (rules below), on tunes checked in earlier books. Left-hand letters: C = the C below middle C.
SH = {'C': 'C+E+G', 'G': 'B,+D+G', 'G7': 'B,+F+G', 'F': 'C+F+A'}          # inversions: every chord within the hand's five keys around C
WALK = {'C': 'C E G A', 'G': 'G, B, D E', 'F': 'F, A, C D'}              # walking bass: 1, 3, 5, then a step up (6)
WALK2 = {'C': 'C E', 'G': 'G, B,', 'F': 'F, A,'}                         # half a bar: 1 and 3
def blocks(chs):   # one inverted chord a half bar (minims)
    return ' '.join(SH[c] + ' -' for c in chs)

# Ode to Joy (Book 1 Song 4, Book 3 Song 5; Beethoven, Symphony No. 9; the melody as checked there). Chords from Book 3, half a bar each.
ODE_R = ['E E F G', 'G F E D', 'C C D E', 'E -.D D -', 'E E F G', 'G F E D', 'C C D E', 'D -.C C -',
         'D D E C', 'D E.F E C', 'D E.F E D', 'C D r r', 'E E F G', 'G F E D', 'C C D E', 'D -.C C -']
ODE_C = [['C', 'C'], ['G', 'G'], ['C', 'C'], ['C', 'G'], ['C', 'C'], ['G', 'G'], ['C', 'C'], ['G', 'C'],
         ['G', 'C'], ['G', 'C'], ['G', 'C'], ['C', 'G'], ['C', 'C'], ['G', 'G'], ['C', 'C'], ['G7', 'C']]
ode = [B(r, blocks(c)) for r, c in zip(ODE_R, ODE_C)]
song('Ode to Joy, Inversions', 'Inversions',
 'The same chord can stand on a different bottom note. <b>C E G</b> is C major; so are <b>E G C</b> and <b>G C E</b>. Those other shapes are <b>inversions</b>. Here the G chord is played as <b>B D G</b>, right next to C E G: the hand stays where it is and only two fingers move.',
 ('Two chords a bar, one on beat 1 and one on beat 3, held. C E G with fingers 5, 3, 1; for G, slide finger 5 down to B and finger 3 down to D, and keep the thumb on G. In the last bar, B F G is G7.',
  'The tune you know from Books 1 and 3, in quavers where it skips. Let it sing over the held chords.'),
 'Four beats in a bar; a box is one beat. The left-hand chords are minims: play, and hold for two beats.',
 'the left hand changes chords without looking down, because it hardly moves.',
 groups(ode, 4, 4), 4, ['Play it again with the G chord as G B D (root position). Where does the hand have to jump?', 'Play the chords as a broken chord, bottom, middle, top, middle, in quavers: the Book 2 pattern in the new shapes.'],
 'Ludwig van Beethoven, 1824 (Symphony No. 9); left hand: Music Box', 'Melody as checked in Music Box 1 and 3; chords from Music Box 3; the left hand is this book’s own',
 unit='q', key=0, split=4, zoom=.88, time=[4, 4], counts=['1', '2', '3', '4'])

# When the Saints Go Marching In (Book 1 Song 7; the melody and chords as checked there). A walking bass: one note a beat.
SAI_R = ['r C E F', 'G - - -', 'r C E F', 'G - - -', 'r C E F', 'G - E -', 'C - E -', 'D - - -',
         'r E E D', 'C - - C', 'E - G G', 'G F - -', '~F - E F', 'G - E -', 'C - D -', 'C - - -']
SAI_C = ['C', 'C', 'C', 'C', 'C', 'C', 'C', 'G', 'G', 'C', 'C', 'F', 'F', 'C', 'G', 'C']
sai = [B(r, WALK[c] if k < 15 else 'C - - -') for k, (r, c) in enumerate(zip(SAI_R, SAI_C))]
song('When the Saints', 'Walking bass',
 'A <b>walking bass</b> moves on every beat, like footsteps: the bottom of the chord, the middle, the top, then <b>one step further up</b> (C E G A). When the chord changes, the walk starts again from the new bottom note: G B D E, F A C D.',
 ('One note a beat, all the way through, even under the long notes of the tune. C E G A is fingers 5, 3, 2, 1; for G and F the hand moves down to the new bottom note on beat 1.',
  'The tune starts after a rest: three quick notes into the long G. The tied F in lines 3 and 4 is held across the bar line.'),
 'Four beats in a bar; a box is one beat. The walking bass is four crotchets in every bar. The last bar holds C.',
 'the left hand walks steadily, even where the right hand holds a long note.',
 groups(sai, 4, 4), 4, ['Play the walking bass alone with a metronome, then hum the tune over it.', 'Walk down instead of up: C A G E. Which do you like better?'],
 'Traditional; left hand: Music Box', 'Melody and chords as checked in Music Box 1; the left hand is this book’s own',
 unit='q', key=0, split=4, zoom=.86, time=[4, 4], counts=['1', '2', '3', '4'])

# Where it lives (1): Bach, Air BWV 1068, bars 1-2 (Mutopia, after the Bach-Gesellschaft: first violins and continuo, as in the first draft)
ba = score('bachair.json', 4, 0, .25, 16, 'up', 'down')[:2]
song('Where It Lives: Bach', 'Walking bass',
 'Bach wrote a walking bass in 1730: the left hand of his Air moves in quavers, every second note an <b>octave</b> lower or higher, stepping down the scale while the tune holds a long note above. These are its first two bars: his tune and his bass as he wrote them (the middle string parts are left out).',
 ('Quavers, low and high an octave apart, stepping down: D, C sharp, B, A … Even and quiet, like footsteps.',
  'One long note that grows, then a quick turn of small notes.'),
 'Four beats in a bar; a box is a semiquaver, sixteen boxes a bar. Two sharps: F♯ and C♯. Two notes in one box are demisemiquavers.',
 'you can hear the bass walk down under the long note.',
 [[b] for b in ba], 16, ['Play the bass of bar 1 as single notes, without the octaves. Then put the octaves back.'],
 'Johann Sebastian Bach, about 1730 (BWV 1068)', 'Mutopia Project (Bach, BWV 1068, after the Bach-Gesellschaft): first violin and continuo, bars 1-2 as written',
 unit='s', key=2, split=3, time=[4, 4], beam=4, counts=['1', '', '&', '', '2', '', '&', '', '3', '', '&', '', '4', '', '&', ''], kpair=.72)

# Where it lives (2): Joplin, The Entertainer, bars 5-8 (the start of the first strain; Mutopia, from the 1902 edition)
en = score('entu.json', 2, 0, .25, 8, 'up', 'down')[4:8]
song('Where It Lives: Joplin', 'Inversions',
 'Scott Joplin’s Entertainer (1902) uses inversions in a <b>stride</b> left hand: a low note, then a chord in the middle of the keyboard. Look at the chords: <b>E G C</b> is C major with E at the bottom, and <b>F G B</b> is G7 with F at the bottom.',
 ('Low note, chord, low note, chord: the hand jumps on every beat. Look at the chord before you jump.',
  'The tune in octaves with a middle note; many notes are tied across the middle of the bar, the ragtime kick.'),
 'Two beats in a bar; a box is a semiquaver, eight boxes a bar.',
 'you can name every left-hand chord and say which note is at its bottom.',
 groups(en, 2, 2), 8, ['Play only the left-hand chords as block chords, two to a bar. Which inversion does Joplin use most?'],
 'Scott Joplin, 1902', 'Mutopia Project (Joplin, The Entertainer, from the 1902 edition): bars 5-8 as written',
 unit='s', key=0, split=3, time=[2, 4], beam=4, counts=['1', '', '&', '', '2', '', '&', ''], kpair=.72)

# Twinkle, walking (Twinkle as checked in Books 1 and 3; chords from Book 3, half a bar each): the end of Unit 1
TW_R = ['C C G G', 'A A G -', 'F F E E', 'D D C -', 'G G F F', 'E E D -', 'G G F F', 'E E D -', 'C C G G', 'A A G -', 'F F E E', 'D D C -']
TW_C = [['C'], ['F', 'C'], ['F', 'C'], ['G', 'C'], ['C', 'F'], ['C', 'G'], ['C', 'F'], ['C', 'G'], ['C'], ['F', 'C'], ['F', 'C'], ['G', 'C']]
tw = [B(r, (WALK[c[0]] if len(c) == 1 else ' '.join(WALK2[x] for x in c)) if k < 11 else 'G, B, C -') for k, (r, c) in enumerate(zip(TW_R, TW_C))]
song('Twinkle, Walking', 'Walking bass',
 'Twinkle closes the unit, as in every book: the tune you know, with a walking bass. Where the chord changes in the middle of the bar, the walk takes two steps on each chord: the bottom note and the middle one.',
 ('Four steps on a chord that lasts the whole bar (C E G A); two steps where the chord changes halfway (F A, then C E). The last bar steps G, B, then lands on C.',
  'Crotchets and minims, as in Book 1.'),
 'Four beats in a bar; a box is one beat.',
 'you can walk under any tune that uses C, F and G.',
 groups(tw, 4, 4), 4, ['Make your own walking bass for Ode to Joy: four steps for a whole-bar chord, two for a half-bar chord.'],
 'Traditional French tune; left hand: Music Box', 'Melody as checked in Music Box 1 and 3; chords from Music Box 3; the left hand is this book’s own',
 unit='q', key=0, split=4, zoom=.86, time=[4, 4], counts=['1', '2', '3', '4'])

P0 = 1
pages =lambda i: len(PdfReader(f'lesson-mi{i}.pdf').pages) if os.path.exists(f'lesson-mi{i}.pdf') else None
for i, s in enumerate(S5, 1):
    d = copy.deepcopy(base); g = d['gig']
    d.update(id=f'mi{i}', title=s['title'], lesson=i, beats=s['beats'], book="THE PIANO BUTLER'S MUSIC BOX 5", label=f'Song {i}')
    d['composer'] = {'name': s['composer'], 'years': '', 'stamp': ''}
    d['page0'] = P0; P0 += pages(i) or 3
    for k in ('shapes', 'ways', 'ways2', 'lkb_from', 'cword', 'counts', 'ready_label', 'ways_ex', 'today', 'extra', 'steps', 'song_note', 'time', 'beam', 'lclef', 'rfing', 'show_once', 'key', 'unit', 'split', 'ped', 'kpair'): g.pop(k, None)
    g.update(mb2='grand', lhrow=1, unit='q', key=0, split=3, job=s['job'], song_how=s['how'], ready=s['ready'], song_grid=s['lines'], ways_txt=s['ways'], ticks=TICKS, simple=1, grid=1, nokb=1,
             song_title=s['title'], src=s['src'], today=s['today'], steps=STEPS, barno=1, kc2=1,
             extra=['Where your hands go', f'<p><b>Left hand.</b> {s["hands"][0]}</p><p style="margin-top:6px"><b>Right hand.</b> {s["hands"][1]}</p>'])
    if s['note']: g['song_note'] = s['note']
    g.update(s['g'])
    json.dump(d, open(f'mi{i}.json', 'w'), ensure_ascii=False)
HAVE = {s['title'] for s in S5}
st = lambda t: 'in this draft' if t in HAVE else 'to come'
PLANROWS = [('Unit 1 · Inversions and a walking bass', [('Ode to Joy: inversions', st('Ode to Joy, Inversions')), ('When the Saints: walking bass', st('When the Saints')),
              ('Where it lives: Bach, Air, bars 1-2', st('Where It Lives: Bach')), ('Where it lives: Joplin, The Entertainer, bars 5-8', st('Where It Lives: Joplin')), ('Twinkle, walking', st('Twinkle, Walking'))]),
            ('Unit 2 · Right-hand fills', [('Silent Night: thirds and sixths under the tune', 'to come'), ('Brahms’s Lullaby: filling the gaps', 'to come'),
              ('Where it lives: Brahms, Waltz Op. 39 No. 15, bars 1-8', 'to come'), ('Twinkle, filled', 'to come')]),
            ('Unit 3 · Secondary dominants', [('Oh! Susanna: D7 before G', 'to come'), ('Daisy Bell', 'to come'),
              ('Where it lives: Chopin, Prelude in A, bars 9-16', 'to come'), ('Twinkle with D7, E7 and A7', 'to come'), ('Pattern card', 'to come')])]
rows = ''.join(f'<tr class="u"><td colspan="3">{u}</td></tr>' + ''.join(f'<tr><td><b>{t}</b></td><td>{st}</td><td></td></tr>' for t, st in r) for u, r in PLANROWS)
p1 = f'''<div class="kick">Start here</div><h1>Music Box 5</h1><p class="byl">Make it beautiful: three new ways to accompany a tune</p>
<p class="ab">In every unit you learn one way to accompany, put it on tunes you already know, see it in a few bars of a real piece, and play Twinkle with it at the end. The three ways: <b>inversions and a walking bass</b>, <b>right-hand fills</b>, and <b>secondary dominants</b>, chords that borrow a pull from another key.</p>
<table class="ftb"><tr><th style="width:60%">Song</th><th style="width:25%">State</th><th></th></tr>{rows}</table>'''
d = copy.deepcopy(base); d.update(id='mi0', title='Music Box 5', lesson=0, label='Start here', page0=0, book="THE PIANO BUTLER'S MUSIC BOX 5"); d['gig']['front'] = [p1]
for k in ('cword', 'split'): d['gig'].pop(k, None)
json.dump(d, open('mi0.json', 'w'), ensure_ascii=False)
print('book 5 draft:', len(S5), 'songs; next page', P0)
