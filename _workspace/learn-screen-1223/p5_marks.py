#!/usr/bin/env python3
"""Read & listen, Pitch 5 (Reading the notes): lights that did not follow the words, put right in both copies of the
reader's data (books/read/index.html and index-preview.html). Run from the repo root:

    python3 _workspace/learn-screen-1223/p5_marks.py [--root=.]      then: python3 _workspace/book-v3/check_read.py

Safe to run again: it works on this chapter's data, line by line, and writes a line only when it differs. No sound and
no word changes. Times inside a phrase are read off the sound (words.py). The notes of page 28's grand staff are
0.0293 of the page apart, one step 0.0048 up; their boxes have the size the chapter's data already gives them.

'Reading the notes' (page 28): the three notes to start from (bass F, Middle C, treble G) lit only while the piano
    played them. Now also as the Butler names them, twice (6.72 and 16.84 s lines); "walk to the one you want" and "Every line and
    space after it is the next letter" walk on from treble G, one note at a time; the rings no longer cover the neighbours; "line one is the bottom line, space one the bottom space"
    lights the bottom line's note in each clef (E, G), then the bottom space's (F, A).
'Words to remember' (page 29): the rings are the size of the notes (they lay over the words) and carry no letter (the
    letters are printed above the notes, and the badge covered them). Clara's "Dragons and cows" and the King's "The dragons keep eating the cows' grass"
    light those words' notes. The traps: bass G at "the bottom line is G", then the bottom note of both clefs.
Example 1: the picture has two red notes in the treble, and the voice asks for one: the D on line 4 is ringed, then the
    bass D as it is named, through the question and the pause.
Example 2: WRONG before: "Bass: G, for Great" lit the G on line 2 of the TREBLE staff. Now the bass clef's bottom note.
    Both notes are ringed through the question; "Look at the clef first" frames the two clefs.
Example 3: the start (G) and the end (Middle C) are ringed as they are named; Clara's five letters light one by one.
Example 4: WRONG before: "Treble C" lit Bass C (and Treble C went out). Now each as it is named. "The cows are very
    proud of you" and the two notes after it: page 28's grand staff with Bass C, Middle C and Treble C.
Mary Had a Little Lamb: E, D, C light as they are said (all three came within half a second), then again one at a time
    at "line", "space" and "Middle C's own little line". Clara's "downstairs and back up again" keeps the tune on
    the screen (the picture had left) and lights E D C D E.
"""
import copy, io, json, os, sys

root = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--root=')), '.')


def nt(t, e, r, n=None, pop=None):
    m = {'k': 'nt', 't': t, 'e': e, 'p': 28, 'r': [list(r)]}
    if n: m['n'] = n
    if pop: m['pop'] = pop
    return m


def pg(t, e, x, y, n=None, p=28):      # a note of page 28's grand staff by its centre in the 1000 x 1416 page
    return nt(t, e, [round(x / 1000 - .0073, 4), round(y / 1416 - .0043, 4), .0146, .0086], n)      # a ring no wider than the space between two notes


BASS = {n: (249.4 + 29.33 * i, 752 - 6.95 * i) for i, n in enumerate(('G', 'A', 'B', 'C', 'D', 'E', 'F', 'G2', 'A2', 'B2', 'MC', 'D2'))}
TREB = {n: (601.5 + 29.33 * i, 607.5 - 6.95 * i) for i, n in enumerate(('E', 'F', 'G', 'A', 'B', 'C', 'D', 'E2', 'F2'))}


def with_marks(ln, new):
    """The line with its marks set: same keys in the same order, 'mk' before 'sp' when the line had none."""
    if 'mk' in ln: ln['mk'] = new; return ln
    out = {}
    for k, v in ln.items():
        if k == 'sp': out['mk'] = new
        out[k] = v
    if 'mk' not in out: out['mk'] = new
    return out


def blk(t, e, r, pop): return {'k': 'blk', 't': t, 'e': e, 'r': [list(x) for x in r], 'pop': pop}
def hi(l): return [m for m in l.get('mk', []) if m['k'] == 'hi']


def fix(ch):
    C = {c['t']: c['l'] for c in ch['clips']}

    L = C['Reading the notes']; assert [l['who'] for l in L] == ['P', 'B', 'piano', 'B', 'B']
    three = lambda a, b, c, e: [pg(a, e, *BASS['F'], 'F'), pg(b, e, *BASS['MC'], 'C'), pg(c, e, *TREB['G'], 'G')]
    L[1]['mk'] = hi(L[1]) + three(9.8, 10.66, 11.5, 12.75) + [pg(12.75, 13.15, *TREB['G'], 'G'), pg(13.15, 13.55, *TREB['A'], 'A'), pg(13.55, 14.68, *TREB['B'], 'B')]
    L[2]['mk'] = [pg(14.68, 16.84, *BASS['F'], 'F'), pg(15.3, 16.84, *BASS['MC'], 'C'), pg(15.92, 16.84, *TREB['G'], 'G')]
    L[3]['mk'] = hi(L[3]) + three(18.97, 19.85, 20.85, 22.1) + [pg(t, t2, *TREB[n], n) for t, t2, n in ((22.3, 22.9, 'A'), (22.9, 23.5, 'B'), (23.5, 24.1, 'C'), (24.1, 25.55, 'D'))]
    L[4]['mk'] = hi(L[4]) + [pg(28.62, 30.55, *TREB['E']), pg(28.62, 30.55, *BASS['G']), pg(30.7, 33.26, *TREB['F']), pg(30.7, 33.26, *BASS['A'])]

    W = C['Words to remember']; assert [l['who'] for l in W] == ['B', 'Q', 'Q', 'K', 'K', 'P', 'K', 'B']
    def of(l, t): return next(m for m in l['mk'] if m['k'] == 'nt' and m['t'] == t)
    # rings the size of the notes (they were 2.4 heads wide and lay over the words), and no letter badge: every letter is
    # printed right above its note, and the badge covered it
    for l in W:
        for m in l.get('mk', []):
            if m['k'] != 'nt': continue
            m.pop('n', None)
            for b in m['r']:
                if b[2] == .0316: b[:] = [round(b[0] + .0053, 4), round(b[1] + .0033, 4), .021, .012]
    G, D, A, C2, GR = of(W[3], 15.91), of(W[3], 16.51), of(W[4], 19.75), of(W[4], 20.0), of(W[4], 20.78); E = of(W[1], 6.47)
    at = lambda m, t, e: dict(copy.deepcopy(m), t=t, e=e)
    W[5] = with_marks(W[5], [at(D, 22.0, 25.99), at(C2, 22.65, 25.99)])
    W[6]['mk'] = hi(W[6]) + [at(D, 27.7, 30.72), at(C2, 29.1, 30.72), at(GR, 29.45, 30.72)]
    W[7]['mk'] = hi(W[7]) + [at(G, 32.5, 34.9), at(E, 35.15, 38.8), at(G, 35.15, 38.8)]

    X = C['Example: a line note with its sentence']; T, B = ([m for m in X[2]['mk'] if m['t'] == t][0]['r'][0] for t in (14.04, 16.05)); q = 'P5-2-q'
    X[0] = with_marks(X[0], [nt(.9, X[0]['t1'], T, pop=q), nt(3.3, X[0]['t1'], B, pop=q)])
    X[1] = with_marks(X[1], [nt(X[1]['t0'], X[1]['t1'], T, pop=q), nt(X[1]['t0'], X[1]['t1'], B, pop=q)])
    X[2]['mk'] = [nt(14.04, 19.0, T, 'D', 'P5-2'), nt(16.05, 19.0, B, 'D', 'P5-2')]
    for m in X[4]['mk']: m.pop('n', None)      # both together, small on a phone: no letters over them

    X = C['Example: one line, two notes']; q = 'P5-3-q'; assert len(X) == 7
    T, B = (m['r'][0] for m in X[6]['mk']); clefs = [[.018, .222, .066, .262], [.532, .262, .056, .135]]
    both = lambda l, a=None: [nt(a or l['t0'], l['t1'], T, pop=q), nt(a or l['t0'], l['t1'], B, pop=q)]
    X[0] = with_marks(X[0], both(X[0], .35)); X[1] = with_marks(X[1], both(X[1])); X[2] = with_marks(X[2], both(X[2]))
    X[3] = with_marks(X[3], both(X[3]) + [blk(19.35, X[3]['t1'], clefs, q)])
    X[4]['mk'] = [nt(21.52, 27.28, T, pop='P5-3'), nt(22.87, 27.28, B, pop='P5-3'), blk(25.24, 27.28, clefs, 'P5-3')]
    for m in X[6]['mk']: m.pop('n', None)      # no letter badges here: they covered the clefs, and the letters are printed below

    X = C['Example: read it downwards']; assert len(X) == 5
    X[4]['mk'][4]['r'] = [[.4825, .432, .0427, .082]]      # the frame on Middle C ends above its letter (it cut the C and the "?")
    five = [m['r'] for m in X[4]['mk']]; assert len(five) == 5; q = 'P5-4-q'
    X[0] = with_marks(X[0], [blk(.65, X[0]['t1'], five[0], q), blk(3.55, X[0]['t1'], five[4], q)])
    X[1] = with_marks(X[1], [blk(X[1]['t0'], X[1]['t1'], five[0] + five[4], q)])
    ts = (12.13, 12.38, 12.6, 12.84, 13.06, 14.3)
    X[2]['mk'] = hi(X[2]) + [blk(ts[i], ts[i + 1], five[i], 'P5-4') for i in range(5)]

    X = C['Example: Treble C and Bass C']; assert len(X) == 5; q = 'P5-5-q'
    T, B = (m['r'][0] for m in X[4]['mk'] if m.get('pop'))
    X[0] = with_marks(X[0], [nt(.3, X[0]['t1'], T, pop=q), nt(1.45, X[0]['t1'], B, pop=q)])
    X[1] = with_marks(X[1], [nt(X[1]['t0'], X[1]['t1'], T, pop=q), nt(X[1]['t0'], X[1]['t1'], B, pop=q)])
    X[2]['mk'] = [nt(11.6, 12.0, T, 'C', 'P5-5'), nt(11.6, 12.0, B, 'C', 'P5-5'), nt(12.1, 15.99, T, 'C', 'P5-5'), nt(12.95, 15.99, B, 'C', 'P5-5')]
    X[3] = with_marks(X[3], [pg(15.99, 19.18, *BASS['MC'], 'C'), pg(15.99, 19.18, *BASS['C'], 'C'), pg(15.99, 19.18, *TREB['C'], 'C')])
    X[4]['mk'] = [m for m in X[4]['mk'] if m.get('pop')] + [pg(19.18, 20.64, *TREB['C'], 'C'), pg(19.8, 20.64, *BASS['C'], 'C')]

    X = C['Try it: Mary Had a Little Lamb']; e, d, c = (m['r'][0] for m in X[0]['mk'][:3]); q = 'P5-6'
    X[0]['mk'] = [nt(.2, 1.3, e, 'E', q), nt(.5, 1.3, d, 'D', q), nt(.85, 1.3, c, 'C', q), nt(1.43, 1.9, e, 'E', q), nt(1.95, 2.6, d, 'D', q), nt(2.7, 4.25, c, 'C', q)] \
        + [nt(t, 6.3, r, n, q) for t, r, n in ((4.35, e, 'E'), (4.65, d, 'D'), (5.0, c, 'C'))]
    for m in X[0]['mk']: m.pop('n', None)      # the letters are printed under the notes; the E badge covered the time signature
    tune = [m['r'][0] for m in X[1]['mk']]; assert len(tune) == 7
    if not X[2].get('lens'): X[2]['lens'] = copy.deepcopy(X[3]['lens'])
    X[2] = with_marks(X[2], [nt(t, t2, tune[i], pop=q) for i, (t, t2) in enumerate(((14.6, 14.9), (14.9, 15.2), (15.2, 15.6), (15.6, 15.95), (15.95, 17.21)))])


def dump(o): return json.dumps(o, ensure_ascii=False)


for p in ('books/read/index.html', 'books/read/index-preview.html'):
    path = root + '/' + p
    if not os.path.exists(path): print('not here:', p); continue
    s = io.open(path, encoding='utf8', newline='').read()
    j = s.index('[', s.index('const CH'))
    CH, _ = json.JSONDecoder().raw_decode(s[j:])
    ch = next(c for c in CH if c.get('k') == 'P5'); assert ch['pages'] == [28, 29], ch['pages']
    before = copy.deepcopy(ch); fix(ch); n = 0
    for cb, ca in zip(before['clips'], ch['clips']):
        for lb, la in zip(cb['l'], ca['l']):
            old, new = dump(lb), dump(la)
            if old == new: continue
            assert s.count(old) == 1, (p, cb['t'], lb['t0'], s.count(old))
            s = s.replace(old, new); n += 1
    if not n: print('already done:', p); continue
    CH2, _ = json.JSONDecoder().raw_decode(s[j:])      # the file still reads, and only this chapter changed
    assert [c for c in CH2 if c.get('k') != 'P5'] == [c for c in CH if c.get('k') != 'P5'] and next(c for c in CH2 if c.get('k') == 'P5') == ch
    io.open(path, 'w', encoding='utf8', newline='').write(s); print(n, 'lines of Pitch 5 written in', p)
