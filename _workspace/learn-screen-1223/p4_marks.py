#!/usr/bin/env python3
"""Read & listen, Pitch 4 (The staff and the keyboard): lights that did not follow the words, put right in both
copies of the reader's data (books/read/index.html and index-preview.html). Run from the repo root:

    python3 _workspace/learn-screen-1223/p4_marks.py [--root=.]      then: python3 _workspace/book-v3/check_read.py

Safe to run again: it works on this chapter's data, line by line, and writes a line only when it differs. No sound and
no word changes. Every box is one the chapter's data already had, but for the second Middle C. Times inside a phrase are
read off the sound (words.py: the pauses, and what a speech recogniser hears from each moment on).

'The staff and the keyboard' (page 27)
 1. Middle C is drawn twice in the picture (in the treble staff and in the bass staff: one key). Only the upper one
    lit; now both do, wherever the line lights Middle C (19.28, 25.42, 38.77 and 43.42 s lines).
 2. Clara, 35.02 s, "So one step, line to space, is the very next white key?": nothing lit in the picture. Now D on
    its line ("line", 35.75), E in its space ("to space", 36.1), and their two keys, side by side (E's at "the very
    next white key", 36.7).
'Example: mirror notes'
 3. Butler, 0.2 s: treble G stayed lit through "and bass F", bass F lit while he said "count each from Middle C" and
    Middle C at "Pause and count". Now each lights as it is named (G 0.97, F 1.55, Middle C 3.4), then G at "up to
    G" (4.35) and F at "down to F" (5.15).
 4. Clara, 11.92 s: "C D E F G: five. C B A G F: five as well!": the five keys lit all at once (and the second five
    late, at 14.0; said from 13.75 s). Now one by one as she counts (each letter's place: the phrase's length shared
    out, 12.0-12.95 and 13.78-14.55 s).
'The staff and the keyboard', 20.82 and 21.68 s: Bass C and Treble C light their keys too, not only their notes.
'Example: from the page to the key': the note asked for is ringed (no letter) through the question and the pause; in
    the answer F and its key light on page 27's picture too (the lesson screen shows that picture there).
'Example: from the key to the page', 16.39 s, "Exactly right, Clara.": the E stays lit (it went back to "?").
'Try it: Frere Jacques': 0.45 s, "Play Middle C": its key lights.
 5. Butler, 12.88 s: "C D E C" lit C and D together; now one by one as he says them. At "the left hand the same
    letters" nothing lit in the bass clef; now its four notes do (17.3 s).
"""
import copy, io, json, os, sys

root = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--root=')), '.')
MID_LOW = [0.5494, 0.4995, 0.032, 0.0149]     # Middle C in the bass staff: the upper one's size; its centre (y 0.5069) measured on the page picture


def with_marks(ln, new):
    """The line with its marks set: same keys in the same order, 'mk' before 'sp' when the line had none."""
    if 'mk' in ln: ln['mk'] = new; return ln
    out = {}
    for k, v in ln.items():
        if k == 'sp': out['mk'] = new
        out[k] = v
    if 'mk' not in out: out['mk'] = new
    return out


def fix(ch):
    clips = {c['t']: c for c in ch['clips']}
    L = clips['The staff and the keyboard']['l']
    assert [l['who'] for l in L] == ['B', 'B', 'B', 'piano', 'P', 'B', 'K'], [l['who'] for l in L]
    for i in (2, 3, 5, 6):
        (m,) = [m for m in L[i]['mk'] if m['k'] == 'nt' and m['r'] == [[0.5494, 0.4441, 0.032, 0.0149]]]
        low = [x for x in L[i]['mk'] if x['k'] == 'nt' and x['r'] == [MID_LOW]]
        if not low: L[i]['mk'].insert(L[i]['mk'].index(m) + 1, {'k': 'nt', 't': m['t'], 'e': m['e'], 'p': 27, 'r': [list(MID_LOW)]})      # no letter of its own: its badge would cover the upper one
    run = {(m['k'], m['t']): m['r'] for m in L[3]['mk']}
    e = L[4]['mk'][0]['e']; his = [m for m in L[4]['mk'] if m['k'] == 'hi']; assert len(his) == 3
    def nk(k, t, src, n): return {'k': k, 't': t, 'e': e, 'p': 27, 'r': copy.deepcopy(run[(k, src)]), 'n': n}
    L[4]['mk'] = his + [nk('nt', 35.75, 26.04, 'D'), nk('nt', 36.1, 26.66, 'E'), nk('key', 35.75, 26.04, 'D'), nk('key', 36.7, 26.66, 'E')]

    # Bass C and Treble C: their keys too, as the scale line has them
    if len([m for m in L[2]['mk'] if m['k'] == 'key']) == 1:
        for t, src in ((20.82, 25.42), (21.68, 34.1)): L[2]['mk'].append({'k': 'key', 't': t, 'e': L[2]['mk'][-1]['e'], 'p': 27, 'r': copy.deepcopy(run[('key', src)]), 'n': 'C'})

    E1 = clips['Example: from the page to the key']['l']
    assert [l['who'] for l in E1] == ['B', 'pause', 'P', 'B', 'piano']
    f = next(m for m in E1[2]['mk'] if m.get('pop') == 'P4-1')
    def on_page(l, t, e): return [{'k': k, 't': t, 'e': e, 'p': 27, 'r': copy.deepcopy(run[(k, 27.28)]), 'n': 'F'} for k in ('nt', 'key')]
    def ring(t, e): return {'k': 'nt', 't': t, 'e': e, 'p': 27, 'pop': 'P4-1-q', 'r': copy.deepcopy(f['r'])}
    pop = lambda l: [m for m in l.get('mk', []) if m.get('pop') == 'P4-1']
    E1[0] = with_marks(E1[0], [ring(0.45, E1[0]['t1'])]); E1[1] = with_marks(E1[1], [ring(E1[1]['t0'], E1[1]['t1'])])
    E1[2] = with_marks(E1[2], pop(E1[2]) + on_page(E1[2], 12.45, E1[2]['t1']))
    E1[3] = with_marks(E1[3], [dict(f, t=E1[3]['t0'], e=E1[3]['t1'])] + on_page(E1[3], E1[3]['t0'], E1[3]['t1']))
    E1[4] = with_marks(E1[4], pop(E1[4]) + on_page(E1[4], 19.39, E1[4]['t1']))

    E3 = clips['Example: from the key to the page']['l']
    E3[3] = with_marks(E3[3], [dict(copy.deepcopy(m), t=E3[3]['t0'], e=E3[3]['t1']) for m in E3[2]['mk'][-2:]])

    M = clips['Example: mirror notes']['l']
    a = M[0]['mk'][0]; NOTE = {}
    G = [[0.6458, 0.3125, 0.0333, 0.0378], [0.7178, 0.5357, 0.0726, 0.3439]]
    F = [[0.1043, 0.4161, 0.0333, 0.0378], [0.137, 0.5357, 0.0726, 0.3439]]
    C = [[0.375, 0.3384, 0.0333, 0.0378], [0.4274, 0.5357, 0.0726, 0.3439]]
    def blk(t, e, r):
        m = {k: v for k, v in a.items()}; m['t'] = t; m['e'] = e; m['r'] = copy.deepcopy(r); return m
    assert sorted(json.dumps(m['r']) for m in M[0]['mk'])[:1] and all(m['r'] in (G, F, C) for m in M[0]['mk']), M[0]['mk']
    M[0]['mk'] = [blk(0.97, 1.55, G), blk(1.55, 2.6, F), blk(3.4, 7.92, C), blk(4.35, 5.15, G), blk(5.15, 6.1, F)]
    if len(M[2]['mk']) == 2:
        up, down = M[2]['mk']; assert len(up['r']) == len(down['r']) == 5
        M[2]['mk'] = [dict(up, t=t, e=13.65, r=[r]) for t, r in zip((12.0, 12.18, 12.37, 12.56, 12.75), up['r'])] \
            + [dict(down, t=t, e=16.09, r=[r]) for t, r in zip((13.78, 13.94, 14.1, 14.26, 14.42), down['r'])]

    T = clips['Try it: Fr\u00e8re Jacques']['l']
    p = T[3]['mk']; assert len(p) == 8
    first = T[1]['mk'][0]; assert first['k'] == 'key' and first['n'] == 'C'
    T[0] = with_marks(T[0], [dict(copy.deepcopy(first), t=0.45, e=4.5)])
    b = T[2]['mk'][0]
    def nt(t, e, r, n):
        m = {k: v for k, v in b.items()}; m['t'] = t; m['e'] = e; m['r'] = copy.deepcopy(r); m['n'] = n; return m
    T[2]['mk'] = [nt(t, 16.9, p[i]['r'], n) for i, (t, n) in enumerate(((15.15, 'C'), (15.45, 'D'), (15.8, 'E'), (16.05, 'C')))] \
        + [nt(17.3, 21.26, [q['r'][0] for q in p[4:]], None)]
    if T[2]['mk'][-1]['n'] is None: del T[2]['mk'][-1]['n']


def dump(o): return json.dumps(o, ensure_ascii=False)


for p in ('books/read/index.html', 'books/read/index-preview.html'):
    path = root + '/' + p
    if not os.path.exists(path): print('not here:', p); continue
    s = io.open(path, encoding='utf8', newline='').read()
    j = s.index('[', s.index('const CH'))
    CH, _ = json.JSONDecoder().raw_decode(s[j:])
    ch = next(c for c in CH if c.get('k') == 'P4')
    assert ch['pages'] == [27], ch['pages']
    before = copy.deepcopy(ch); fix(ch)
    n = 0
    for cb, ca in zip(before['clips'], ch['clips']):
        for lb, la in zip(cb['l'], ca['l']):
            old, new = dump(lb), dump(la)
            if old == new: continue
            assert s.count(old) == 1, (p, cb['t'], lb['t0'], s.count(old))
            s = s.replace(old, new); n += 1
    if not n: print('already done:', p); continue
    CH2, _ = json.JSONDecoder().raw_decode(s[j:])      # the file still reads, and only this chapter changed
    assert [c for c in CH2 if c.get('k') != 'P4'] == [c for c in CH if c.get('k') != 'P4'] and next(c for c in CH2 if c.get('k') == 'P4') == ch
    io.open(path, 'w', encoding='utf8', newline='').write(s); print(n, 'lines of Pitch 4 written in', p)
