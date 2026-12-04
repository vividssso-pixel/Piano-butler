# Music Box 2, re-paced (30 Nov; PLAN.md "Book 2 re-paced"). A second version beside the current Book 2: ids mf0..mf12.
# Nothing in mc*.json changes. Unit 1 teaches Waltz style, Unit 2 Broken chord. The reading ladder of the current book stays:
# letters inside note heads -> five lines -> letters fade. One new thing in each song.
# Songs come from the current Book 2 (already checked; see mc-sources.json) except:
#   The Blue Danube  - Music Box 1's version (Mutopia, Strauss Op. 314, first sixteen bars)
#   Brahms's Lullaby - NEW, Mutopia Op. 49 No. 4 (the original), checked 30 Nov (PLAN.md)
#   Happy Birthday   - Music Box 1 Song 23's right hand (thumb on G)
# The left hand is written from the chord names by one rule per pattern (lh() below), so every bar follows its pattern.
# Run mball.sh first (needs mb18.json, mc*.json), then this, then build mf0..mf12 (twice: page numbers come from the build).
import json, copy, os
from pypdf import PdfReader
import mbstory as ST
NS = {}
src = open('mbox2.py').read(); cut = src.index("for i, s in enumerate(S, 1):\n    ex = [")
exec(src[:cut], NS)                     # the song data, VO, pat(), HOWP of Book 2, without writing any file
B, VO, pat, HOWP, OLDS = NS['B'], NS['VO'], NS['pat'], NS['HOWP'], {s['title']: s for s in NS['S']}
base = json.load(open('mc1.json'))

def lh(name, ch, n, home, last=False):
    """Left hand for one bar of n boxes from its chord row ('C' or 'C - G -'), in pattern `name`."""
    t = ch.split()
    if len(t) == 1: t = t + ['-'] * (n - 1)
    seg = []                            # (start, length, chord)
    for i, c in enumerate(t):
        if c != '-': seg.append([i, 1, c])
        elif seg: seg[-1][1] += 1
    out = ['-'] * n
    for s0, L, c in seg:
        v = VO[home][c].split()
        if last: cell = ['+'.join(v)] + ['-'] * (L - 1)
        elif name == 'Waltz style':
            cell = {1: [v[1] + '+' + v[2]] if s0 else [v[0]], 2: [v[0], v[1] + '+' + v[2]], 3: [v[0], v[1] + '+' + v[2], v[1] + '+' + v[2]]}.get(L) or ([v[0], '-', '-', v[1] + '+' + v[2], '-', '-'] if L == 6 else [v[0], v[1] + '+' + v[2]] * (L // 2))
        elif name == 'Broken chord':
            cyc = [v[0], v[1], v[2], v[1]]; cell = [c[0] if c[0] in v else v[0]] if L == 1 else [v[0], v[2]] if L == 2 else [cyc[k % 4] if L != 3 and L != 6 else (v * 2)[k] for k in range(L)]
        else: raise KeyError(name)
        out[s0:s0 + L] = cell
    return ' '.join(out)

def relh(s, name, home, keep=()):
    """Rewrite the left hand of every bar of song s (lines) in pattern `name`; bars in `keep` (line, bar) are left as they are."""
    lines = copy.deepcopy(s['lines']); nb = s['beats'] if s['unit'] == 'q' else 6
    flat = [(li, bi) for li, ln in enumerate(lines) for bi, b in enumerate(ln)]
    for k, (li, bi) in enumerate(flat):
        b = lines[li][bi]
        if (li, bi) in keep or b.get('pick') or not b.get('ch'): continue
        b['lp'] = lh(name, b['ch'], nb, home, last=k == len(flat) - 1); b.pop('l', None)
    return lines

S2 = []
def song(title, stage, job, lcap, rcap, how, ready, lkb, rkb, lines, beats, today, home='C', key=0, unit='q', counts=None, src='', composer='', cword=None, group=None, split=99):
    S2.append(dict(title=title, stage=stage, job=job, lcap=lcap, rcap=rcap, how=how, ready=ready, lkb=lkb, rkb=rkb, lines=lines, beats=beats, today=today,
                   home=home, key=key, unit=unit, counts=counts, src=src, composer=composer, cword=cword, group=group, split=split))
def old(title, **kw):
    s = OLDS[title]; d = dict(stage=s['stage'], job=s['job'], lcap=s['lcap'], rcap=s['rcap'], how=s['how'], ready=s['ready'], lkb=s['lkb'], rkb=s['rkb'],
                              lines=s['lines'], beats=s['beats'], unit=s['unit'], counts=s['counts'], src=s['src'], composer=s['composer'])
    d.update(kw); song(title, **d)
LKB_C = ['b', 7, 'x 5 x 3 x 1 x']

# ---------------------------------------------------------------- UNIT 1 · THE STAFF, THEN WALTZ STYLE (3/4)
# 1 Go Tell Aunt Rhody (her 4 Dec 16:56: 'the staff from Book 2 on'): the five lines arrive on a tune with the left hand of Music Box 1,
#   so only the reading is new. The song rested in Music Box 1 (mbook1.py SPARE); notes and fingering are from there.
RA = lambda: [B('E E.D C C', ch='C', lp='C+G - - -', f='3 3.2 1 1'), B('D D E.D C', ch='G - C -', lp='D+G - C+G -', f='2 2 3.2 1'),
              B('G G.F E E', ch='C', lp='C+G - - -', f='5 5.4 3 3'), B('D.C D.E C -', ch='G - C -', lp='D+G - C+G -', f='2.1 2.3 1')]
rh = [RA(), [B('E E.F G G', ch='C', lp='C+G - - -', f='2 2.3 4 4'), B('A A G.F E', ch='F - C -', lp='C+F - C+G -', f='5 5 4.3 2'),
             B('E E.F G G', ch='C', lp='C+G - - -', f='2 2.3 4 4'), B('A A G -', ch='F - C -', lp='C+F - C+G -', f='5 5 4')], RA()]
song('Go Tell Aunt Rhody', 'staff',
 'Welcome to Music Box 2. The boxes have turned into <b>five lines</b>. A note higher on the lines is a key further to the right. The letters are still inside the notes, so you cannot get lost. The left hand is the one you know from Music Box 1: the <b>Block chord</b>, two keys together.',
 'C chord: C and G (5, 1). G chord: D and G (4, 1). F chord: C and F (5, 2). Play them on beat 1 and hold; in some bars the chord changes on beat 3.',
 'Thumb on middle C for lines 1 and 3. For line 2 the thumb moves up to D, so finger 5 reaches A.',
 'A <b>black note</b> lasts one beat, a <b>white note</b> two. Notes joined by a beam are quick: two of them share one beat. Middle C sits on a short line of its own, just under the five lines. Say the letters out loud the first time through.',
 'you can point to any note in line 1 and say whether the next one goes up, goes down or stays.',
 ['b', 7, 'x 5 4 x 2 1 x'], ['c', 8, '1 2 3 4 5 x x x'], rh, 4, 'Block chord',
 src='A tune by Rousseau that became a nursery song; as in the first Music Box drafts', composer='Jean-Jacques Rousseau, 1752')
# 1 The Blue Danube: Music Box 1's version, in note heads with letters
DAN = json.load(open('mb18.json'))['gig']['song_grid']
F1 = [['- - 1', '1 3 5', '5 - 5', '5 - 3', '3 - 1'], ['1 3 5', '5 - 5', '5 - 4', '4 - 1'], ['1 1 5', '5 - 5', '5 - 3', '3 - 1'], ['1 1 5', '5 - 5', '5 - 2', '2']]
dan = [[B(b['r'], ch=b['l'] or '', f=F1[li][bi], **({'pick': 1} if li == 0 and bi == 0 else {})) for bi, b in enumerate(ln)] for li, ln in enumerate(DAN)]
dan[0][0]['r'] = 'r r C'
# Her 4 Dec 17:12: whole melodies, not cut in the middle. The main theme complete (Mutopia bars 18-34), same convention as the first half:
# the answering chords as their top note, an octave lower. Chords from the score's own left hand (C, D minor, G, F).
assert dan[3][3]['r'] == 'E - -'; dan[3][3]['r'] = 'E - C'; dan[3][3]['f'] = '2 - 1'
W = lambda r, c, f: B(r, ch=c, f=f)
dan += [[W('C E G', 'C', '1 2 3'), W("C' - C'", 'C', '5 - 5'), W("C' - G", 'C', '5 - 3'), W('G - C', 'C', '3 - 1')],
        [W('C E G', 'C', '1 2 3'), W("C' - C'", 'Dm', '5 - 5'), W("C' - A", 'Dm', '5 - 4'), W('A - D', 'Dm', '4 - 1')],
        [W('D F A', 'Dm', '1 3 5'), W('A - -', 'G', '5'), W('~A F# G', 'G', '- 3 4'), W("E' - -", 'C', '5')],
        [W("~E' C' E", 'C', '- 3 1'), W('E - D', 'F', '2 - 1'), W('A - G', 'G', '5 - 4'), W("C -.C' C'", 'C', '1 -.5 5'), W("C' r r", 'C', '5')]]
song('The Blue Danube', 'staff',
 'Strauss’s most famous waltz, from 1867, and this is <b>its whole first tune</b>, from the first note to the last chord. The left hand is the Waltz style you know well by now. After each long note the orchestra answers twice: those are the two notes that follow it.',
 'C: C, then E and G (5, then 3 and 1). G: B, then D and G. D minor: D, then F and A. F: C, then F and A (5, then 2 and 1).',
 'Thumb on middle C. B↓ is the key just below it: the thumb steps down to it, then up to D, and finger 5 lands on A.',
 'The tune starts on beat 3 with one note. It comes four times, each time a little higher: find the four starts before you play. In line 7 a curved line ties two notes: play once and hold. The F♯ after it is a black key.',
 'the left hand keeps low, high, high going while the right hand holds a long note.',
 LKB_C, ['b', 8, '1 2 3 4 5 x x x'], relh(dict(lines=dan, beats=3, unit='q'), 'Waltz style', 'C'), 3, 'Waltz style',
 src='Mutopia Project (Strauss, Op. 314, arranged for piano): the main theme, complete', composer='Johann Strauss II, 1867', split=3)

# 2 The First Noel: already in Waltz style
fn = OLDS['The First Noel']
old('The First Noel', stage='staff', today='Waltz style', home='C',
 how='Say <b>ONE two three</b> and play the left hand alone first: low, high, high. The song starts on beat 3 with two quick notes. Lean a little on beat 1; keep beats 2 and 3 light.',
 job='A carol in three, ONE two three, and a new left hand to go with it: the <b>Waltz style</b>. The bottom key on ONE, the top two keys together on two and three. The right hand climbs a whole scale; the finger numbers show where the thumb goes under.',
 lcap='C: C, then E and G (5, 3 1). F: C, then F and A (5, 2 1). G: B, then D and G (5, 3 1). The bottom key on beat 1, the top two together on 2 and 3.')

# 3 Brahms's Lullaby: NEW, from the original (Op. 49 No. 4), moved from E flat to C. Chords are this book's own.
W3 = lambda r, c, f='': B(r, ch=c, f=f)
br = [[B('r r E.E', f='- - 3.3', pick=1), W3('G -.E E', 'C', '5 -.3 3'), W3('G r E.G', 'C', '5 - 3.5'), W3("C' B -.A", 'C - G', '4 3 -.2')],
      [W3('A G D.E', 'G', '2 1 1.2'), W3('F D D.E', 'G', '3 1 1.2'), W3('F r D.F', 'G', '3 - 1.3'), W3('B.A G B', 'G', '3.2 1 3')],
      [W3("C' r C.C", 'C', '4 - 1.1'), W3("C' - A.F", 'F', '5 - 3.1'), W3('G - E.C', 'C', '5 - 3.1'), W3('F G A', 'Dm - G', '1 2 3')],
      [W3('G - C.C', 'C', '2 - 1.1'), W3("C' - A.F", 'F', '5 - 3.1'), W3('G - E.C', 'C', '5 - 3.1'), W3('F E D', 'G', '4 3 2'), W3('C - -', 'C', '1')]]
song('Brahms’s Lullaby', 'staff',
 'The lullaby Brahms wrote for a friend’s baby in 1868, the most famous one there is. Rock it slowly: the Waltz style becomes a cradle.',
 'C, F and G as before. One new chord: <b>D minor</b>, D, then F and A (5, 3 1), in bar 3 of line 3, with D and G on beat 3.',
 'The hand moves often in this song: follow the numbers. It starts with the thumb on middle C. In bar 3 it moves up for the high C; in bar 4 it comes down again.',
 'Two quick notes before bar 1, on beat 3. <b>A dot</b> after a note makes it half as long again: G lasts one and a half beats, and E comes on the <i>and</i> of 2.',
 'you can play it softly enough to put someone to sleep.',
 LKB_C, ['c', 8, '1 2 3 4 5 x x x'], relh(dict(lines=br, beats=3, unit='q'), 'Waltz style', 'C'), 3, 'Waltz style',
 cword='D minor is D, F and A. Turn the letters round and they spell <b>FAD</b>.', group=[5, 4, 4, 4],
 src='Mutopia Project (Brahms, Op. 49 No. 4, Wiegenlied, voice and piano); second source: Mutopia, Lullaby (arrangement)', composer='Johannes Brahms, 1868')

# 4 Silent Night: the five lines arrive; Waltz style instead of the old fan
sn = OLDS['Silent Night']
old('Silent Night', today='Waltz style', home='C', lines=relh(sn, 'Waltz style', 'C'), group=[4, 4, 4, 4, 4, 4], split=4,
 ready='you can play line 3 with your eyes on the page, not on your hands.',
 job='A carol from an Austrian village church, first sung on Christmas Eve 1818. Slow and rocking: the left hand keeps its waltz, and the long notes float above it.',
 lcap='C: C, then E and G. F: C, then F and A. G: B, then D and G. Fingers 5, then the top two together, on beats 2 and 3.')

# 5 Daisy Bell: home moves to G; the key signature; a first minor chord
# review 1 Dec: line 4 bars 1-2 had C under E F# G and A B; the source (Nottingham, in D) has A7 there -> A minor in this book
db = copy.deepcopy(OLDS['Daisy Bell']); db['lines'][3][0]['ch'] = 'Am'; db['lines'][3][1]['ch'] = 'Am'
VO['G']['Am'] = 'A C E'
old('Daisy Bell', today='Waltz style', home='G', key=1, lines=relh(db, 'Waltz style', 'G'), split=4,
 job='A song for a bicycle made for two, from 1892, in three: the Waltz style fits it like a glove. And home moves to <b>G</b>. The <b>♯ at the start of every line</b> is the key signature: every F in this song is F♯, the black key. Two new colours too: <b>E minor</b> and <b>A minor</b>.',
 lcap='G: G, then B and D. C: G, then C and E. D: F♯, then A and D. New: Em, G then B and E; and Am, A then C and E. The bottom key on beat 1, the top two on 2 and 3.',
 how='A white note with a dot fills a whole bar of three. While the right hand waits on it, keep the left hand’s low, high, high going.',
 ready='you can hear the Em bar sound a little sadder than the bars around it.',
 cword='E minor is E, G and B. Turn the letters round and they spell <b>BEG</b>.')

# ---------------------------------------------------------------- UNIT 2 · BROKEN CHORD
# 6 Little Brown Jug: the Broken chord arrives, back home in C
lj = copy.deepcopy(OLDS['Little Brown Jug'])
for ln in lj['lines'][2:4]: assert ln[0]['f'] == '5 3 2 1'; ln[0]['f'] = '5 3 3 1'   # review 1 Dec: E' to E is an octave; the hand moves after C'
old('Little Brown Jug', stage='staff', rcap='Start with the thumb on E. In bar 4 the thumb jumps up to high C; in bar 5 it jumps back to E. Lines 3 and 4 start high: E and C, then the hand moves down for G and E.', today='Broken chord', home='C', lines=relh(lj, 'Broken chord', 'C'),
 job='A new left hand: the <b>Broken chord</b>. The same three keys you know, played one at a time: bottom, middle, top, middle. Back home in C, so only the left hand is new.',
 lcap='C: C E G E (5 3 1 3). F: C F A F (5 2 1 2). G: B D G D (5 3 1 3). Fingers 5 and 1 move one key between chords; the hand stays in place.', lkb=['b', 7, '5 5 3 3 2 1 1'],
 how='Count <b>1 2 3 4</b>, one left-hand key on each count. Play the left hand alone until it runs by itself, then add the tune.',
 ready='the left hand keeps walking bottom, middle, top, middle while the right hand plays the quick B B.')

# 7 Good King Wenceslas: Broken chord in G
gk = copy.deepcopy(OLDS['Good King Wenceslas']); gk['lines'].insert(1, copy.deepcopy(gk['lines'][0]))   # review 1 Dec: the carol sings its first tune twice
old('Good King Wenceslas', today='Broken chord', home='G', key=1, lines=relh(gk, 'Broken chord', 'G'), group=[4, 4, 4, 5],   # the last bar joins line 4, so the page still has four lines
 job='The Broken chord moves to <b>G</b>. A carol tune from 1582: steady, like walking through snow. Where the chord changes inside a bar, the broken chord starts again from its bottom key.',
 lcap='G: G B D B (5 3 1 3). C: G C E (5 2 1), the bottom key stays. D: F♯ then D (5, 1), finger 5 on the black key. A chord that lasts one beat is just its own letter: C, D or G.',
 how='Line 2 is line 1 again: the carol sings its first tune twice. Where a bar has two chords, follow the letters above the left hand.')

# 8 Minuet in G: a bass line of its own (unchanged)
mn = copy.deepcopy(OLDS['Minuet in G']); b = mn['lines'][1][2]; assert b['lp'] == 'D B G' and b['ch'] == 'D'; b['ch'] = 'D - G'   # review 1 Dec: the bass goes to G
old('Minuet in G', lines=mn['lines'], today='A bass line', home='G', key=1, split=3,   # four lines a page do not fit (65px over)
 job='Until now the left hand played chords. Today it plays <b>a tune of its own</b> while the right hand dances on top. Two tunes at once: this is how Bach wrote.')

# 9 Greensleeves: the letters fade; A minor; Broken chord in 6/8
gs = copy.deepcopy(OLDS['Greensleeves'])
GF = {"G' - - G' -.F#' E'": '5 - - 5 -.4 3', "D' - B G -.A B": '5 - 3 1 -.2 3', "C' - A A -.G# A": '5 - 3 3 -.2 3', 'B - G# E - r': '4 - 2 1',
      "C' -.B A G# -.F# G#": '5 -.4 3 2 -.1 2', 'A - - A - -': '3 - - 3'}
for ln in gs['lines']:
    for b in ln:
        if b.get('ch') == 'Am - - F - -': b['ch'] = 'Am'   # review 1 Dec: the G# passing note sounded harsh over F
        if not b.get('f') and b['r'] in GF: b['f'] = GF[b['r']]   # the chorus had no finger numbers
old('Greensleeves', today='Broken chord', home='Am', lines=relh(gs, 'Broken chord', 'Am'), group=[3, 2, 2, 2, 2, 2, 2, 2], split=4,   # 4 Dec audit: two bars a line; with three, a sharp had no room beside its note
 job='Most of the letters have gone: now only the <b>first note of each bar</b> carries one. Read the rest by its shape, step or skip, up or down. And home is a darker place: <b>A minor</b>. The left hand plays its broken chord three keys to each big beat.',
 lcap='Am: A C E (5 3 1). C: G C E. G: G B D. F: A C F. E: G♯ B E, with finger 5 on the black key. One key on each quick count, bottom to top.',
 cword='A, C, E, from the bottom up: the A minor chord spells <b>ACE</b>.',
 how='Six quick counts in a bar, felt as two big swings: <b>1</b> 2 3 <b>4</b> 5 6. In this song a box is one quick count: a black note with a tail fills one box, a black note without a tail two. A dotted note with a tiny note after it goes <i>looong-short</i>.')

# 10 Für Elise: its left hand is already a broken chord (unchanged)
old('Für Elise', today='Broken chord', home='Am', group=[3, 3, 3, 3, 3, 3, 3, 2], split=3, lcap=OLDS['Für Elise']['lcap'].replace('E, E, G♯ with 5, 1, 2', 'E, E, G♯ with 5, 2, 1'))

# 11 Happy Birthday: the last song, Broken chord in three (Music Box 1 Song 23's right hand)
hb = [[B('r r G.G', f='- - 1.1', pick=1, show='G'), B("A G C'", ch='C', f='2 1 4', show='A'), B('B - G.G', ch='G', f='3 - 1.1', show='B'), B("A G D'", ch='G', f='2 1 5', show='A'), B("C' - G.G", ch='C', f='4 - 1.1', show='C')],
      [B("G' E' C'", ch='C', f='5 3 1', show='G'), B("B A F'.F'", ch='F', f='2 1 4.4', show='B'), B("E' C' D'", ch='C - G', f='3 1 2', show='E'), B("C' - -", ch='C', f='1', show='C')]]
song('Happy Birthday', 'bare',
 'The song for every birthday, with the left hand this book ends on: the <b>Broken chord</b> in three, bottom, middle, top. Play it at the next birthday you go to.',
 'C: C E G (5 3 1). F: C F A (5 2 1). G: B D G (5 3 1). One key on each beat.',
 'Thumb on G. In line 2 the hand climbs to high G with the thumb on C; after A it jumps up again, thumb on C, for the high F.',
 'It starts on beat 3 with two quick notes. Only the first note of each bar has its letter: you can read the rest now.',
 'you can play it for someone on their birthday, without the book.',
 LKB_C, ['g', 8, '1 2 3 4 5 x x x'], relh(dict(lines=hb, beats=3, unit='q'), 'Broken chord', 'C'), 3, 'Broken chord',
 src='Traditional tune, as in Music Box 1 (its last song)', composer='Mildred and Patty Hill, 1893 (Good Morning to All)')

# ---------------------------------------------------------------- whole songs from Music Box 1 (her 4 Dec 17:12: 'the whole melody, not cut in the middle')
# Both sit one octave higher than in Music Box 1, so the right hand never meets the left hand's Broken chord.
# Long, Long Ago: A A' as in Music Box 1 (Musica Viva abc 2895 and Traditional Tune Archive agree); the middle part B from the Tune Archive's
#   first two bars, sung twice, as the song is usually printed (the Archive's own bars 3-4 are a dance variant). ONE source for B: her-ear list.
# Jingle Bells: verse from one open transcription (ucalgary.ca, abc; in C), chorus as in Music Box 1. ONE source for the verse: her-ear list.
_A = lambda end: [W("C' C'.D' E' E'.F'", 'C', '1 1.2 3 1.2'), W("G' A'.G' E' -", 'C', '3 4.3 1')] + end
_Bm = lambda: [W("G' F'.E' D' G.G", 'G', '5 4.3 2 1.1'), W("F' E'.D' C' -", 'C', '5 4.3 2')]
lla = [_A([W("G' F'.E' D' -", 'G', '5 4.3 2'), W("F' E'.D' C' -", 'G - C -', '4 3.2 1')]), _A([W("G' F'.E' D' E'.D'", 'G', '5 4.3 2 3.2'), W("C' - - -", 'C', '1')]),
       _Bm() + _Bm(), _A([W("G' F'.E' D' E'.D'", 'G', '5 4.3 2 3.2'), W("C' - - -", 'C', '1')])]
song('Long, Long Ago', 'staff',
 'You played the first half of this song in Music Box 1. Here is <b>the whole song</b>, with a new left hand: the <b>Broken chord</b>. The same three keys you know, played one at a time: bottom, middle, top, middle.',
 'C: C E G E (5 3 1 3). G: B D G D (5 3 1 3). One key on each count. In the last bar of line 1 the chord changes on beat 3.',
 'One octave higher than in Music Box 1: thumb on the C <i>above</i> middle C. In bar 1 the thumb moves up to E, then the hand comes back. In line 3 the thumb drops to G.',
 'Long, short-short: a note for a whole beat, then two quick ones sharing a beat. Lines 1, 2 and 4 are almost the same; line 3 is the middle of the song, the part Music Box 1 left out.',
 'the left hand keeps walking bottom, middle, top, middle while the right hand plays the quick notes.',
 LKB_C, ['c', 8, '1 2 3 4 5 x x x'], relh(dict(lines=lla, beats=4, unit='q'), 'Broken chord', 'C'), 4, 'Broken chord',
 src='Musica Viva and the Traditional Tune Archive (open transcriptions); the middle part from one of them', composer='Thomas Haynes Bayly, 1833', split=2)

_V = lambda: [W("G E' D' C'", 'C', '1 5 4 3')]
jb = [_V() + [W('G - - G.G', 'C', '1 - - 1.1')] + _V() + [W('A - - -', 'F', '1')],
      [W("A F' E' D'", 'F', '1 5 4 3'), W('B - - -', 'G', '1'), W("G' G' F' D'", 'G', '5 5 4 2'), W("E' - - -", 'C', '3')],
      _V() + [W('G - - -', 'C', '1')] + _V() + [W('A - - A', 'F', '1 - - 1')],
      [W("A F' E' D'", 'F', '1 5 4 3'), W("G' G' G' -.G'", 'G', '4 4 4 -.4'), W("A' G' F' D'", 'G', '5 4 3 1'), W("C' - G' -", 'C', '1 - 5')]]
_C = lambda: [W("E' E' E' -", 'C', '3 3 3'), W("E' E' E' -", 'C', '3 3 3'), W("E' G' C' -.D'", 'C', '3 5 1 -.2'), W("E' - - -", 'C', '3')]
_F = lambda: [W("F' F' F' -.F'", 'F', '4 4 4 -.4'), W("F' E' E' E'.E'", 'F - C -', '4 3 3 3.3')]
jb += [_C(), _F() + [W("E' D' D' E'", 'G', '3 2 2 3'), W("D' - G' -", 'G', '2 - 5')], _C(), _F() + [W("G' G' F' D'", 'G', '5 5 4 2'), W("C' - - -", 'C', '1')]]
song('Jingle Bells', 'staff',
 'In Music Box 1 you played the chorus. Here is <b>the whole song</b>: first the verse, the sleigh ride through the snow, then the chorus you know. The left hand is the Broken chord.',
 'C: C E G E. F: C F A F. G: B D G D. Fingers 5 3 1 3 on every chord.',
 'One octave higher than in Music Box 1. Verse, lines 1 to 4: thumb on the G above middle C; it steps up to A and to B, and back. Chorus, lines 5 to 8: thumb on the C above middle C.',
 'Lines 1 to 4 are the verse, lines 5 to 8 the chorus. The verse starts low and leaps up six keys, G to E. The highest note, A, sits on a short line of its own above the five lines. A dot after a note makes it half as long again; the short note after it comes late.',
 'you can play verse and chorus without stopping between them.',
 LKB_C, ['c', 8, '1 2 3 4 5 x x x'], relh(dict(lines=jb, beats=4, unit='q'), 'Broken chord', 'C'), 4, 'Broken chord',
 src='Verse: one open transcription; chorus as in Music Box 1', composer='James Lord Pierpont, 1857', split=3)

# ---------------------------------------------------------------- ways: an older pattern on this song, and this unit's pattern on an older song
WAYS = {
 1: ['Left hand: the bottom key on every beat instead of the top two. Is it still a waltz?', 'Right hand eight keys higher, like a music box.'],
 2: ['Hold the whole chord for the bar instead of low, high, high. Which do you like better?', 'Sing the tune while the left hand plays alone.'],
 3: ['Play it as quietly as you can and still hear every note.', 'Left hand: the bottom key only, held for the whole bar. A cradle that stopped rocking.'],
 4: ['Play the left hand and hum the tune.', 'Line 5 softly, line 6 even more softly.'],
 5: ['Play the Em bar as plain G. What is missing?', 'Left hand as a block chord, held. Then the waltz again. Hear the difference.'],
 6: ['Left hand: bottom, middle, top, top. Does the jug still roll?', 'Loud like a brass band; then as soft as a secret.'],
 7: ['Left hand: only the bottom key of each chord. Is it still the same song?', 'March it: a whole chord on every beat.'],
 8: ['Play the left hand and sing the right hand.', 'Right hand loud, left hand soft. Then swap.'],
 9: ['Play every E chord with white G instead of G♯. Hear why the black key matters.', 'Left hand as a waltz: the bottom key on 1, the top two together on 4.'],
 10: ['Keep the left hand\'s three keys held down after you play them, so the chord rings under the answer.', 'From memory, two bars at a time, eyes on the keys.'],
 11: ['Play it again with the Waltz style from Unit 1.', 'Make it yours: choose a pattern for each line.'],
}
OLDWAY = {1: 'Block chord', 2: 'Block chord', 3: 'Roots', 4: 'Block chord', 5: 'Roots', 6: 'Waltz style', 7: 'Waltz style', 8: 'Block chord', 9: 'Block chord', 10: 'Block chord', 11: 'Waltz style'}
BACK = {2: (1, 'Roots'), 3: (2, 'Block chord'), 4: (3, 'Roots'), 5: (4, 'Block chord'), 6: (4, 'Broken chord'), 7: (5, 'Broken chord'), 8: (6, 'Waltz style'),
        9: (3, 'Broken chord'), 10: (2, 'Broken chord'), 11: (1, 'Broken chord')}
# 4 Dec: Go Tell Aunt Rhody came in as Song 1; every number in the tables above moves up by one
_sh = lambda D: {k + 1: v for k, v in D.items()}
WAYS = {1: ['Left hand: only the bottom key of each chord, as at the start of Music Box 1.', 'Right hand eight keys higher, like a music box.'], **_sh(WAYS)}
OLDWAY = {1: 'Roots', **_sh(OLDWAY)}
BACK = {k + 1: (j + 1, nm) for k, (j, nm) in BACK.items()}
# 4 Dec 17:12: The Blue Danube, now complete, moves to the end of the Waltz unit; the tables follow the songs by title
_t = [s['title'] for s in S2]
_t = _t[:len(WAYS)]   # the tables were written before the two whole songs were added at the end of S2
_W, _O, _B = {_t[k - 1]: v for k, v in WAYS.items()}, {_t[k - 1]: v for k, v in OLDWAY.items()}, {_t[k - 1]: (_t[j - 1], nm) for k, (j, nm) in BACK.items()}
# the order now; Little Brown Jug rests (its place as the first Broken chord song goes to Long, Long Ago)
ORDER2 = ['Go Tell Aunt Rhody', 'The First Noel', 'Brahms’s Lullaby', 'Silent Night', 'Daisy Bell', 'The Blue Danube', 'Long, Long Ago', 'Jingle Bells', 'Good King Wenceslas',
          'Minuet in G', 'Greensleeves', 'Für Elise', 'Happy Birthday']
REST2 = [s for s in S2 if s['title'] not in ORDER2]; assert [s['title'] for s in REST2] == ['Little Brown Jug']
S2[:] = [next(s for s in S2 if s['title'] == t) for t in ORDER2]; _n = {s['title']: i for i, s in enumerate(S2, 1)}
del _B['The First Noel']   # its older song was The Blue Danube, which now comes later
for t in ('Little Brown Jug',): _W.pop(t); _O.pop(t); _B.pop(t)
_W['Long, Long Ago'] = ['Play it once the Music Box 1 way: two keys together, held. Then the Broken chord again.', 'Play line 3 softly, like something half remembered.']
_W['Jingle Bells'] = ['Chorus with Block chords, loud; verse with Broken chords, light.', 'Add sleigh bells: someone shakes keys on every beat.']
_O['Long, Long Ago'] = 'Block chord'; _O['Jingle Bells'] = 'Roots'
_B['Long, Long Ago'] = ('Silent Night', 'Broken chord'); _B['Jingle Bells'] = ('The Blue Danube', 'Broken chord'); _B['Minuet in G'] = ('Long, Long Ago', 'Waltz style')
WAYS = {_n[t]: v for t, v in _W.items()}; OLDWAY = {_n[t]: v for t, v in _O.items()}; BACK = {_n[t]: (_n[j], nm) for t, (j, nm) in _B.items()}
assert all(j < k for k, (j, nm) in BACK.items())
def exbar(k, name):
    s = S2[k - 1]; home = s['home']
    for strict in (True, False):
        for ln in s['lines']:
            for b in ln:
                c = (b.get('ch') or '').split()
                if b.get('pick') or not c or c[0] not in VO[home] or (strict and any(x != '-' for x in c[1:])): continue
                nb = {'r': b['r'], 'w': '', 'ch': c[0], 'lp': pat(name, c[0], s['beats'], home)}
                return {'bar': nb, 'stage': s['stage'], 'unit': s['unit'], 'beats': s['beats'], 'key': s['key'], 'pat': name, 'how': HOWP[name], 'counts': s['counts']}
    raise KeyError((k, name))

P0 = 3   # page0 = pages before this one: the three opening pages come first
pages = lambda i: len(PdfReader(f'lesson-mf{i}.pdf').pages) if os.path.exists(f'lesson-mf{i}.pdf') else None
for i, s in enumerate(S2, 1):
    if s['group']:
        flat = [b for ln in s['lines'] for b in ln]; s['lines'] = []
        for n in s['group']: s['lines'].append(flat[:n]); flat = flat[n:]
        assert not flat, s['title']
    ex = [dict(exbar(i, OLDWAY[i]), what='this song, an older way')]
    if i in BACK: k, nm = BACK[i]; ex.append(dict(exbar(k, nm), what=f'on Song {k}, {S2[k - 1]["title"]}'))
    d = copy.deepcopy(base); g = d['gig']; last = i == len(S2)
    d.update(id=f'mf{i}', title=s['title'], lesson=i, beats=s['beats'], book="THE PIANO BUTLER'S MUSIC BOX 2", label=f'Song {i}')
    d['composer'] = {'name': s['composer'], 'years': '', 'stamp': ''}
    d['page0'] = P0; P0 += pages(i) or (1 + -(-len(s['lines']) // s['split']))
    for k in ('shapes', 'ways', 'ways2', 'lkb_from', 'cword', 'counts', 'ready_label'): g.pop(k, None)
    g.update(mb2=s['stage'], unit=s['unit'], job=s['job'], tool_cap=s['lcap'], r_cap=s['rcap'], song_how=s['how'], ready=s['ready'], lkb=s['lkb'], rkb=s['rkb'],
             song_grid=s['lines'], ways_txt=WAYS[i], ways_ex=ex, today=s['today'], simple=1, grid=1, song_title=s['title'], src=s['src'], split=s['split'], key=s['key'])
    if s['cword']: g['cword'] = s['cword']
    if s['counts']: g['counts'] = s['counts']
    if last: g['ready_label'] = 'You have finished Music Box 2 when'
    json.dump(d, open(f'mf{i}.json', 'w'), ensure_ascii=False)

# ---------------------------------------------------------------- opening pages and the pattern card
RH = {1: 'Letters inside the notes; three beats', 2: 'The C scale fingering', 3: 'Dotted notes; a hand that moves', 4: 'Five lines, letters still inside', 5: 'Home on G; the key signature',
      6: 'Five lines, back home in C', 7: 'Two hand places', 8: 'Quick beamed notes', 9: 'A letter at the start of each bar only', 10: 'Very quick notes', 11: 'One letter in each bar'}
LH = {1: 'Waltz style: low, high, high', 2: 'Waltz style with the F chord', 3: 'A first minor chord, D minor', 4: 'Waltz style, a slow rock', 5: 'Waltz style in G; E and A minor',
      6: 'Broken chord: bottom, middle, top, middle', 7: 'Broken chord in G', 8: 'A bass line of its own', 9: 'Broken chord in A minor', 10: 'Hands pass the music to each other', 11: 'Broken chord in three'}
RH = {1: 'Five lines, letters inside the notes', **_sh(RH)}; LH = {1: 'Block chord, as in Music Box 1', **_sh(LH)}
RH[2] = 'Three beats in a bar'; RH[5] = 'Long notes over a moving left hand'; RH[7] = 'Back home in C'
_r, _l = {_t[k - 1]: v for k, v in RH.items()}, {_t[k - 1]: v for k, v in LH.items()}
_r['The First Noel'] = 'Three beats in a bar; the C scale fingering'; _l['The First Noel'] = 'Waltz style: low, high, high'
_r['The Blue Danube'] = 'A whole piece, three pages; a tie; F♯'; _l['The Blue Danube'] = 'Waltz style with all four chords'
_r.pop('Little Brown Jug'); _l.pop('Little Brown Jug')
_r['Long, Long Ago'] = 'A whole song; notes above the middle line'; _l['Long, Long Ago'] = 'Broken chord: bottom, middle, top, middle'
_r['Jingle Bells'] = 'Verse and chorus; a note above the five lines'; _l['Jingle Bells'] = 'Broken chord with C, F and G'
RH = {_n[t]: v for t, v in _r.items()}; LH = {_n[t]: v for t, v in _l.items()}
U = {1: 'Unit 1 · Five lines, and the Waltz style', _n['Long, Long Ago']: 'Unit 2 · Broken chord, and a bass line', _n['Happy Birthday']: 'The last song'}
rows = ''
for i, s in enumerate(S2, 1):
    if i in U: rows += f'<tr class="u"><td colspan="4">{U[i]}</td></tr>'
    rows += f'<tr><td class="n">{i}</td><td><b>{s["title"]}</b></td><td>{RH[i]}</td><td>{LH[i]}</td></tr>'
ABOUT2 = 'Famous tunes read from real notes, with two new left hands: the <b>Waltz style</b> and the <b>Broken chord</b>.'
p1 = f'''<div class="kick">Start here</div><h1>Music Box 2</h1><p class="byl">Thirteen songs, all on five lines</p>
<p class="ab">{ABOUT2}</p><table class="ftb"><tr><th style="width:4%"></th><th style="width:34%">Song</th><th style="width:31%">What the eyes learn</th><th style="width:31%">What the left hand learns</th></tr>{rows}</table>'''
front_old = json.load(open('mc0.json'))['gig']['front']
p2 = front_old[1]
for a, b in (('<div class="ah">Two pages for every song</div><p>The <b>left page</b> gets you ready: the one new thing, where each hand sits, how to read the page, and five steps to practise in order. The <b>right page</b> is the song. Do not skip the left page.</p>',
              '<div class="ah">A left page, then the song</div><p>The <b>left page</b> gets you ready: the one new thing, where each hand sits, how to read the page, and five steps to practise in order. Then comes the song, on one page or two. Do not skip the left page.</p>'),
             ('Then comes the song, on one page or two.', 'Then comes the song, on one page or more.'),
             ('Each right page ends with <i>Ready for the next song when</i>.', 'The last page of each song ends with <i>Ready for the next song when</i>.'),
             (' The last box on each left page turns the song into a small arranging exercise.', ''),
             ('<li><b>Notes joined by a beam</b> are quick: two of them share one box.</li>', '<li><b>Notes joined by a beam</b> are quick: two of them share one box, unless the left page says otherwise.</li>'),
             ('<li><b>A long line</b> after a note or chord: keep holding.</li>',
              '<li><b>A long line</b> after a note or chord: keep holding.</li><li><b>A curved line</b> joining two notes of the same name: play once, hold for both.</li><li><b>A rest sign</b>, or a small circle in a left-hand box: play nothing; the hand waits.</li><li><b>♮</b> before a note: the white key again, after a ♯ or ♭.</li><li><b>↑↑</b>: two keys of that name higher.</li>')):
    assert p2.count(a) == 1, a; p2 = p2.replace(a, b)
a = 'The left-hand patterns are the standard ways to accompany a melody, in order: whole chord, changing chord, split chord, broken chord, an independent line, a ground bass.'
assert p2.count(a) == 1; p2 = p2.replace(a, 'The left-hand patterns are the standard ways to accompany a melody, in order: the split chord (Waltz style), the broken chord, then an independent line. Each left page also shows the song in an older pattern.')
NOTE = {'Good King Wenceslas': 'As in the sources. Line 1 is printed twice, as it is sung.', 'The First Noel': 'Verse once, then the refrain.',
        'Silent Night': 'As in the Mutopia score.', 'Daisy Bell': 'The whole chorus. One lead-in note that is not sung is left out.',
        'Minuet in G': 'Complete. Three left-hand bars with two voices are written as one line.', 'Little Brown Jug': 'Two lead-in notes that fiddlers add between the halves are left out.',
        'Greensleeves': 'Verse and chorus. The source prints one F in the chorus without its ♯; here it has it.', 'The Blue Danube': 'The whole main theme. The orchestra’s answering chords are written as their top note, an octave lower.',
        'Brahms’s Lullaby': 'As in Brahms’s song, moved from E flat to C. The ornament in the last bar is left out.',
        'Happy Birthday': 'Two even quick notes at the start, where it is often sung long-short.',
        'Long, Long Ago': 'The whole song, an octave higher than in Music Box 1.', 'Jingle Bells': 'Verse and chorus, an octave higher than in Music Box 1.',
        'Go Tell Aunt Rhody': 'The tune with its middle part.'}
srcrows = ''.join(f'<tr><td class="n">{i}</td><td><b>{s["title"]}</b><br>{s["composer"]}</td><td>{s["src"]}</td><td>{NOTE.get(s["title"], "As in the source.")}</td></tr>' for i, s in enumerate(S2, 1))
p3 = f'''<div class="kick">Start here</div><h1>Where the tunes come from</h1><p class="byl">Every melody in this book was checked note by note against an open score</p>
<div class="mb-intro"><p style="font-size:16px">All thirteen tunes are old enough to belong to everyone. Each was compared, pitch by pitch and length by length, with a published open edition. Where this book differs, the last column says how.</p></div>
<div class="sp"></div><table class="ftb sm"><tr><th></th><th>Song</th><th>Checked against</th><th>What is different here</th></tr>{srcrows}</table>
<div class="sp"></div><p class="fp" style="font-size:13px">Some tunes are moved to a key that sits under the hand; the notes keep their distances. The left-hand chords and all the fingerings are this book’s own. Open scores: Mutopia Project (mutopiaproject.org), Nottingham Music Database, Essen Folksong Collection.</p>'''
d = copy.deepcopy(base); d.update(id='mf0', title='How this book works', lesson=0, label='Start here', page0=0); d['gig']['front'] = [p1, p2, p3]
for k in ('cword', 'split'): d['gig'].pop(k, None)
json.dump(d, open('mf0.json', 'w'), ensure_ascii=False)
said = lambda ns: ('Song ' if len(ns) == 1 else 'Songs ') + ', '.join(str(n) for n in ns[:-1]) + (' and ' if len(ns) > 1 else '') + str(ns[-1])
use = lambda nm: [i for i, s in enumerate(S2, 1) if s['today'] == nm]
c2 = ST.card(2, ST.INTRO, [('Waltz style', 'C E+G E+G', 'Bottom key, then the top two together, twice.', said(use('Waltz style'))),
                           ('Broken chord', 'C E G E', 'One key at a time: bottom, middle, top. In four beats, then the middle again.', said(use('Broken chord'))),
                           ('A bass line', 'C B A', 'A tune of its own in the left hand, as Bach wrote it. This is one example.', said(use('A bass line'))),
                           ('Block chord', 'C+E+G - - -', 'All the keys of the chord together, held.', 'Song 1, with two keys; the older way on the songs’ left pages'),
                           ('Roots', 'C - - -', 'One key: the letter in the chord’s name, held.', 'The oldest way, on the songs’ left pages')])
ST.save('mf1.json', f'mf{len(S2) + 1}', 'Pattern card', 'End of Music Box 2', [c2], P0)
print('book 2 re-paced:', len(S2), 'songs; card on page', P0)
