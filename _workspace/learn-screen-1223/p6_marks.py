#!/usr/bin/env python3
"""Read & listen, Pitch 6 (Ledger lines): lights that did not follow the words, put right in both copies of the reader's
data (books/read/index.html and index-preview.html). Run from the repo root:

    python3 _workspace/learn-screen-1223/p6_marks.py [--root=.]      then: python3 _workspace/book-v3/check_read.py

Safe to run again: it works on this chapter's data, line by line, and writes a line only when it differs. No sound and no
word changes. Times inside a phrase are read off the sound (words.py); note places are measured on the print page.

'Ledger lines' (page 30) had no note lit at all. Now: Clara's floating note (high C); "too high or too low"; frames on the
    short lines at "a few short lines"; the climb F G A past the top line and E D C below the bottom one at the magic
    ladder, then the short lines one at a time; "line, space, line" walks F, G, A.
'Above the treble': the A on the first ledger line was never lit; B and C lit before their words.
'Middle C, two ways': the words are about both staves, the page that stayed up showed the treble one only. The two
    lines now turn to page 31, where Middle C stands in both, and each lights as it is named.
'Below and above the bass': WRONG before: "Middle C, step up: C, D, E" lit the LOW C, D and E under the staff. Now E, D, C
    below, then Middle C, D, E above. The traps light page 31's own pictures: the first ledger lines, then G on top
    and D underneath, then the lid and the stand.
Example 1: the red note lights as it is asked for, then F, "the top line", and the red note again.
Rings are no wider than the space between two notes, and carry no letter where the letter is printed at the note.
"""
import copy, io, json, os, sys

root = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--root=')), '.')
W30, WB, W31, WD = (.0305, .0155), (.0219, .0114), (.0267, .0134), (.019, .0114)      # the ring is 2.1 times this


def nt(t, e, c, s=W30, p=30, pop=None):
    m = {'k': 'nt', 't': t, 'e': e, 'p': p, 'r': [[round(c[0] - s[0] / 2, 4), round(c[1] - s[1] / 2, 4), s[0], s[1]]]}
    if pop: m['pop'] = pop
    return m


def blk(t, e, r, p=30): return {'k': 'blk', 't': t, 'e': e, 'p': p, 'r': [list(x) for x in r]}


UP = {'F': (.56, .4189), 'G': (.6275, .4096), 'A': (.695, .3987), 'B': (.7625, .3894), 'C': (.83, .3785)}
DN = {'E': (.2692, .4996), 'D': (.3367, .5088), 'C': (.4042, .5197), 'B': (.4717, .5292), 'A': (.5392, .54)}
BS = {'E': (.3586, .8299), 'D': (.4183, .8349), 'C': (.478, .8399), 'MC': (.5377, .7699), 'D2': (.5974, .7649), 'E2': (.6571, .7599)}
FL = {'tC': (.2127, .2512), 'bC': (.4238, .1873), 'A': (.6348, .1871), 'E': (.846, .2512)}      # page 31, the four first ledger lines
TR = {'G': (.2533, .6391), 'D': (.3475, .683), 'xG': (.6454, .6391), 'xD': (.7394, .683)}      # page 31, the trap
LINES_UP = [.664, .3665, .198, .0415]      # the short lines above the staff, with their notes
LINES_DN = [.373, .5075, .198, .0425]


def with_marks(ln, new):
    if 'mk' in ln: ln['mk'] = new; return ln
    out = {}
    for k, v in ln.items():
        if k == 'sp': out['mk'] = new
        out[k] = v
    if 'mk' not in out: out['mk'] = new
    return out


def hi(l): return [m for m in l.get('mk', []) if m['k'] == 'hi']


def fix(ch):
    C = {c['t']: c['l'] for c in ch['clips']}

    L = C['Ledger lines']; assert [l['who'] for l in L] == ['P', 'B', 'B', 'P', 'B', 'P', 'B', 'B']
    L[0] = with_marks(L[0], [nt(4.2, 7.42, UP['C'])])
    L[1] = with_marks(L[1], [nt(7.42, 9.26, UP['C'])])
    L[2]['mk'] = hi(L[2]) + [nt(10.0, 14.2, UP['C']), nt(10.9, 14.2, DN['A']), blk(14.2, 19.22, [LINES_UP, LINES_DN])]
    L[3] = with_marks(L[3], [nt(19.22, 20.71, UP['C'])])
    L[4] = with_marks(L[4], [nt(24.0, 24.7, UP['F']), nt(24.7, 25.2, UP['G']), nt(25.2, 26.3, UP['A']),
                             nt(26.4, 27.0, DN['E']), nt(27.0, 27.5, DN['D']), nt(27.5, 28.4, DN['C']),
                             nt(28.6, 29.5, UP['A']), nt(29.5, 30.4, UP['B']), nt(30.4, 34.43, UP['C'])])
    L[5] = with_marks(L[5], [blk(34.88, 38.79, [LINES_UP])])
    L[6]['mk'] = hi(L[6]) + [blk(39.54, 43.53, [LINES_UP, LINES_DN])]
    L[7]['mk'] = hi(L[7]) + [nt(45.6, 47.4, UP['F']), nt(47.4, 48.0, UP['G']), nt(48.0, 52.44, UP['A'])]

    L = C['Above the treble']; assert [l['who'] for l in L] == ['B', 'piano']
    L[0]['mk'] = [nt(1.65, 3.25, UP['G']), nt(3.25, 5.05, UP['A']), nt(5.05, 6.1, UP['B']), nt(6.1, 7.66, UP['C'])]
    L[1]['mk'] = [nt(t, L[1]['t1'], UP[n]) for t, n in zip(L[1]['notes'], 'FGABC')]

    L = C['Middle C, two ways']; assert [l['who'] for l in L] == ['B', 'Q']
    two = lambda a, b, e: [nt(a, e, FL['tC'], W31, 31), nt(b, e, FL['bC'], W31, 31)]
    for l in L: l['cue'] = {'p': 31, 'r': 'picture'}
    L[0]['mk'] = two(.45, .45, 2.9) + [nt(2.9, 4.6, FL['tC'], W31, 31), nt(4.6, 6.2, FL['bC'], W31, 31)] + two(6.2, 6.2, 8.89)
    L[1]['mk'] = two(8.89, 8.89, 12.3) + [nt(12.3, 15.9, FL['tC'], W31, 31), nt(15.9, 19.08, FL['bC'], W31, 31)]

    L = C['Below and above the bass']; assert [l['who'] for l in L] == ['B', 'piano', 'B', 'B']
    b = lambda t, e, n: nt(t, e, BS[n], WB)
    L[0]['mk'] = [b(5.65, 7.25, 'E'), b(7.25, 7.9, 'D'), b(7.9, 9.1, 'C'), b(11.3, 14.25, 'MC'), b(14.25, 14.55, 'D2'), b(14.55, 16.89, 'E2')]
    L[1]['mk'] = [b(t, L[1]['t1'], n) for t, n in zip(L[1]['notes'], ('E', 'D', 'C', 'MC', 'D2', 'E2'))]
    f = lambda t, e, n: nt(t, e, FL[n], W31, 31)
    L[2]['mk'] = hi(L[2]) + [f(21.6, 29.66, 'A'), f(21.6, 29.66, 'E')]
    d = lambda t, e, n: nt(t, e, TR[n], WD, 31)
    L[3]['mk'] = hi(L[3]) + [d(31.8, 36.0, 'G'), d(32.9, 36.0, 'D'), d(36.1, 38.69, 'xG'), d(37.4, 38.69, 'xD')]

    X = C['Example: a high note']; assert [l['who'] for l in X] == ['B', 'pause', 'P', 'B', 'piano']; q = 'P6-1-q'
    at = {n: m['r'][0] for n, m in zip('FGABC', X[4]['mk'])}
    m2 = lambda t, e, n, pop: {'k': 'nt', 't': t, 'e': e, 'p': 30, 'r': [list(at[n])], 'pop': pop}
    X[0] = with_marks(X[0], [m2(.3, 3.8, 'C', q), m2(3.8, 6.4, 'F', q), m2(6.4, 8.39, 'C', q)])
    X[1] = with_marks(X[1], [m2(8.39, 12.39, 'C', q)])
    X[2]['mk'] = [m2(a, e, n, 'P6-1') for a, e, n in ((12.39, 12.6, 'G'), (12.6, 12.8, 'A'), (12.8, 13.0, 'B'), (13.0, 16.27, 'C'))]
    X[4]['mk'] = [m2(t, X[4]['t1'], n, 'P6-1') for t, n in zip(X[4]['notes'], 'FGABC')]
    # the same notes on page 30's own picture: the lesson screen shows the example there
    for l in X[:2]: l['mk'] += [nt(m['t'], m['e'], UP['F'] if m['r'][0] == at['F'] else UP['C']) for m in list(l['mk']) if m.get('pop')]
    X[2]['mk'] += [nt(m['t'], m['e'], UP[n]) for m, n in zip(list(X[2]['mk']), 'GABC')]
    X[3] = with_marks(X[3], [nt(X[3]['t0'], X[3]['t1'], UP['C'])])
    X[4]['mk'] += [nt(t, X[4]['t1'], UP[n]) for t, n in zip(X[4]['notes'], 'FGABC')]


def dump(o): return json.dumps(o, ensure_ascii=False)


for p in ('books/read/index.html', 'books/read/index-preview.html'):
    path = root + '/' + p
    if not os.path.exists(path): print('not here:', p); continue
    s = io.open(path, encoding='utf8', newline='').read()
    j = s.index('[', s.index('const CH'))
    CH, _ = json.JSONDecoder().raw_decode(s[j:])
    ch = next(c for c in CH if c.get('k') == 'P6'); assert ch['pages'] == [30, 31], ch['pages']
    before = copy.deepcopy(ch); fix(ch); n = 0
    for cb, ca in zip(before['clips'], ch['clips']):
        for lb, la in zip(cb['l'], ca['l']):
            old, new = dump(lb), dump(la)
            if old == new: continue
            assert s.count(old) == 1, (p, cb['t'], lb['t0'], s.count(old))
            s = s.replace(old, new); n += 1
    two = next(c for c in ch['clips'] if c['t'] == 'Middle C, two ways')      # the part opens on the page its first line shows
    if two['p'] != 31:
        old = '"f": "%s", "s": %s, "p": 30' % (two['f'], two['s']); assert s.count(old) == 1, old
        s = s.replace(old, old[:-2] + '31'); two['p'] = 31; n += 1
    if not n: print('already done:', p); continue
    CH2, _ = json.JSONDecoder().raw_decode(s[j:])      # the file still reads, and only this chapter changed
    assert [c for c in CH2 if c.get('k') != 'P6'] == [c for c in CH if c.get('k') != 'P6'] and next(c for c in CH2 if c.get('k') == 'P6') == ch
    io.open(path, 'w', encoding='utf8', newline='').write(s); print(n, 'lines of Pitch 6 written in', p)
