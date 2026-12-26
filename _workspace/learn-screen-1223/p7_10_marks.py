#!/usr/bin/env python3
"""Read & listen, Pitch 7 to 10: lights that did not follow the words, put right in both copies of the reader's data
(books/read/index.html and index-preview.html). Run from the repo root:

    python3 _workspace/learn-screen-1223/p7_10_marks.py [--root=.]      then: python3 _workspace/book-v3/check_read.py

Safe to run again; only the lines listed below change, and only their lights. Times are read off the sound (words.py).

Pitch 7: "from one key to the very next", "Two semitones make a tone" and "E and F, and B and C" had no light; "C to D has
    a black key between" lit the wrong keyboard (B and C's picture) on page 32.
Pitch 8: the first two parts' talk about black keys, sharp, flat and natural had no light; "E sharp is F, and C flat is B"
    lit a key in another picture; "C sharp is D flat" and the examples' questions light now.
Pitch 9: Monday, Tuesday, Wednesday count C, D, E; step and skip light as they are explained, and at the traps.
Pitch 10: "C to E flat" lit both notes on the C to E picture; the keys between, the table's rows, and the white key Clara forgot.
"""
import copy, io, json, os, sys
root = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--root=')), '.')


def K(p, y, wh, hh, bh, whites, blacks, w):      # a keyboard of a page: name -> (kind, box)
    d = {n: [x, y, w, wh] for n, x in whites.items()}; d.update({n: [x, y, bh, hh] for n, x in blacks.items()}); return (p, d)


def key(t, e, kb, n, pop=None, name=False):
    m = {'k': 'key', 't': t, 'e': e, 'p': kb[0], 'r': [list(kb[1][n])]}
    if name: m['n'] = n
    if pop: m['pop'] = pop
    return m


def nt(t, e, c, s, p, pop=None):
    m = {'k': 'nt', 't': t, 'e': e, 'p': p, 'r': [[round(c[0] - s[0] / 2, 4), round(c[1] - s[1] / 2, 4), s[0], s[1]]]}
    if pop: m['pop'] = pop
    return m


def blk(t, e, p, rs, pop=None):
    m = {'k': 'blk', 't': t, 'e': e, 'p': p, 'r': [list(r) for r in rs]}
    if pop: m['pop'] = pop
    return m


def p7():
    a = K(32, .293, .115, .069, .031, {'E': .154, 'F': .207, 'B': .447, 'C': .5}, {}, .053)
    k = K(32, .293, .115, .069, .031, {'C': .687, 'D': .74}, {'C♯': .724}, .053)
    q = 'P7-1-q'; c = K(32, .177, .511, .307, .05, {'C': .162, 'D': .249, 'E': .335, 'F': .422}, {'C♯': .224}, .087)
    return {(0, 0): [key(7.1, 10.35, k, 'C'), key(8.3, 10.35, k, 'C♯'), key(10.35, 12.89, k, 'C'), key(10.95, 12.89, k, 'C♯'), key(11.5, 12.89, k, 'D')],
            (0, 2): [key(15.66, 19.55, k, 'C'), key(16.3, 19.55, k, 'C♯'), key(18.0, 19.55, k, 'D')],
            (2, 0): [key(5.45, 7.9, a, 'E'), key(5.9, 7.9, a, 'F'), key(6.55, 7.9, a, 'B'), key(6.95, 7.9, a, 'C')],
            (2, 2): [key(13.45, 17.47, k, 'C'), key(13.85, 17.47, k, 'D'), key(14.5, 17.47, k, 'C♯')],
            (2, 4): [key(19.3, 26.07, k, 'C♯'), key(22.0, 24.6, k, 'C'), key(22.0, 24.6, k, 'D')],
            (1, 6): [key(22.8, 25.85, k, 'C'), key(23.4, 25.85, k, 'D')],
            (1, 7): [key(26.14, 31.56, k, 'C', name=True), key(27.3, 31.56, k, 'C♯', name=True), key(28.2, 31.56, k, 'D', name=True)],
            (4, 2): [key(11.28, 13.7, c, 'E', q[:-2], True), key(11.6, 13.7, c, 'F', q[:-2], True), key(13.8, 16.64, c, 'C', q[:-2], True), key(14.2, 16.64, c, 'D', q[:-2], True), key(14.8, 16.64, c, 'C♯', q[:-2], True)],
            (4, 0): [key(1.5, 3.98, c, 'E', q), key(1.9, 3.98, c, 'F', q), key(4.6, 7.28, c, 'C', q), key(4.95, 7.28, c, 'D', q)]}


def p8():
    b = K(33, .296, .205, .123, .052, {'C': .275, 'D': .365, 'E': .455}, {'D♭': .34, 'D♯': .429}, .09)
    s = K(33, .797, .103, .062, .029, {'E': .139, 'F': .188, 'C2': .817, 'B2': .768}, {}, .049)
    q = 'P8-1-q'; c = K(33, .135, .458, .271, .057, {'F': .406, 'B': .702}, {}, .098)
    N, W = [.0745, .6445, .701, .0455], [.0745, .5745, .701, .1155]
    n3 = 'P8-3-q'; Bn, Bb, Bz = (.245, .3755), (.332, .3755), (.506, .3755); sz = (.0145, .032)
    E5, D5 = [.116, .429, .017, .05], [.155, .453, .017, .05]; el = lambda t, e, r, n: {'k': 'nt', 't': t, 'e': e, 'p': 33, 'r': [r], 'n': n, 'pop': 'P8-5'}
    return {(1, 5): [blk(47.4, 52.8, 34, [[.4605, .335, .017, .125]], 'P8-2')], (6, 0): [el(2.2, 7.36, E5, 'E'), el(2.74, 7.36, D5, 'D♯')],
            (0, 0): [key(3.6, 6.73, b, 'D♭'), key(3.6, 6.73, b, 'D♯'), key(6.73, 11.0, b, 'D♯'), key(8.5, 11.0, b, 'D'), key(8.5, 11.0, b, 'E'), key(11.9, 13.88, b, 'D♯'), key(12.7, 13.88, b, 'D♭')],
            (0, 1): [key(14.34, 17.14, b, 'D'), key(15.4, 17.14, b, 'D♯'), key(17.14, 20.21, b, 'D'), key(18.2, 20.21, b, 'D♭')],
            (0, 3): [blk(24.0, 27.46, 33, [N]), blk(27.46, 30.73, 33, [W])],
            (1, 0): [key(1.61, 3.96, b, 'D'), key(1.9, 3.96, b, 'D♯'), key(7.16, 8.5, s, 'E'), key(7.8, 8.5, s, 'F'), key(8.6, 10.05, s, 'C2'), key(9.2, 10.05, s, 'B2'), key(10.6, 14.42, b, 'D♭')],
            (1, 1): [key(15.0, 17.67, s, 'E'), key(15.8, 17.67, s, 'F')], (1, 2): [key(17.67, 20.24, s, 'F')],
            (2, 0): [key(.45, 7.98, c, 'F', q), key(.95, 7.98, c, 'B', q)], (2, 1): [key(7.98, 11.98, c, 'F', q), key(7.98, 11.98, c, 'B', q)],
            (4, 0): [nt(.25, .75, Bn, sz, 33, n3), nt(.75, 1.45, Bb, sz, 33, n3), nt(1.7, 6.45, Bz, sz, 33, n3)], (4, 1): [nt(6.45, 9.45, Bz, sz, 33, n3)]}


def p9():
    k = K(35, .385, .134, .08, .04, {'C': .266, 'D': .333, 'E': .4}, {}, .067)
    G, A, g, B = (.2625, .336), (.3835, .327), (.6125, .336), (.7665, .317); S = (.0275, .0138); n = lambda t, e, c: nt(t, e, c, S, 36)
    q = 'P9-1-q'; c = K(35, .198, .459, .27, .05, {'E': .372, 'C': .779}, {}, .081)
    z = 'P9-2-q'; F2, G2, A2, C3, G3 = (.222, .415), (.3, .401), (.378, .386), (.535, .358), (.769, .401); s = (.018, .034); m = lambda t, e, c: nt(t, e, c, s, 35, z)
    return {(0, 1): [key(8.1, 10.86, k, 'C'), key(8.55, 10.86, k, 'D'), key(9.0, 10.86, k, 'E')],
            (0, 2): [key(16.0, 19.43, k, 'C'), key(16.4, 19.43, k, 'D'), key(16.8, 19.43, k, 'E')],
            (0, 3): [key(19.45, 23.39, k, 'C'), key(19.8, 20.2, k, 'E'), key(20.5, 23.39, k, 'D'), key(20.85, 23.39, k, 'E')],
            (0, 5): [key(27.3, 35.17, k, 'C'), key(27.7, 35.17, k, 'D'), key(28.1, 35.17, k, 'E')],
            (1, 0): [n(3.24, 6.84, G), n(4.68, 6.84, A), n(6.84, 11.5, g), n(8.45, 11.5, B)],
            (1, 1): [n(11.5, 12.99, G), n(12.12, 12.99, A), n(12.99, 14.28, g), n(13.61, 14.28, B)],
            (1, 2): [n(14.4, 17.17, g), n(15.0, 17.17, B), n(17.17, 21.3, g), n(17.17, 21.3, B)],
            (1, 3): [n(21.3, 22.79, g), n(21.92, 22.79, B), n(22.79, 24.29, g), n(22.79, 24.29, B)],
            (1, 4): [n(27.7, 29.92, G), n(28.7, 29.92, A), n(29.92, 33.33, g), n(30.7, 33.33, B)],
            (2, 0): [key(1.21, 6.19, c, 'E', q), key(1.8, 6.19, c, 'C', q)], (2, 1): [key(6.19, 10.19, c, 'E', q), key(6.19, 10.19, c, 'C', q)],
            (3, 0): [m(.2, 1.16, F2), m(.6, 1.16, A2), m(1.3, 2.75, C3), m(1.95, 2.75, G3), m(2.75, 6.15, F2), m(2.75, 6.15, C3)], (3, 1): [m(6.15, 10.15, F2), m(6.15, 10.15, C3)]}


def p10():
    a = K(37, .288, .097, .058, .029, {'C': .102, 'D': .153, 'E': .203}, {'1': .138, '3': .189}, .051)
    b = K(37, .288, .097, .058, .029, {'C': .544, 'D': .595}, {'1': .58, 'E♭': .631}, .051)
    row = lambda a, z=0: [.074, round(a - .0085, 4), .434, round((z or a) - a + .017, 4)]; U, R2, R3, R4, R5, R6, R7, R8 = .5905, .6157, .6413, .6675, .6934, .7185, .7441, .772
    perf = [row(U), row(R4, R5), row(R8)]
    q, an = 'P10-3-q', 'P10-3'; c = K(37, .154, .412, .247, .046, {'F': .479, 'G': .5525, 'A': .626}, {'1': .5295, '3': .603}, .0735)
    z = 'P10-4-q'; d = K(37, .144, .451, .27, .05, {'D': .269, 'A': .591}, {}, .081)
    g, e = [.279, .455, .041, .162], [.35, .47, .055, .155]
    x = K(37, .288, .097, .058, .029, {'C': .102, 'D': .1527, 'E': .2034, 'F': .2541, 'G': .3048, 'A': .3555}, {'C♯': .139, 'D♯': .19, 'F♯': .2904, 'G♯': .3412}, .0507)
    k = lambda t, e_, ns: [key(t, e_, x, n) for n in ns]      # the same on page 37's own keyboard: the lesson screen asks there, without the printed count
    return {(0, 0): [key(4.34, 5.2, a, 'C'), key(4.75, 5.2, a, 'E'), key(5.25, 6.52, b, 'C'), key(5.65, 6.52, b, 'E♭'), key(6.52, 8.3, a, 'C'), key(6.52, 8.3, a, 'E'), key(6.52, 8.3, b, 'C'), key(6.52, 8.3, b, 'E♭')],
            (0, 2): [key(11.5, 12.7, a, 'C'), key(11.5, 12.7, a, 'E'), key(12.7, 14.57, b, 'C'), key(12.7, 14.57, b, 'E♭')],
            (1, 0): [key(2.0, 4.62, a, '1'), key(2.0, 4.62, a, 'D'), key(2.0, 4.62, a, '3'), key(5.35, 7.83, a, '1'), key(5.65, 7.83, a, 'D'), key(5.95, 7.83, a, '3'), key(7.83, 10.6, b, '1'), key(8.15, 10.6, b, 'D')],
            (1, 1): [key(10.9, 12.47, a, 'C'), key(10.9, 12.47, a, 'D'), key(10.9, 12.47, a, 'E'), key(12.6, 15.37, a, '1'), key(12.6, 15.37, a, 'D'), key(12.6, 15.37, a, '3')],
            (2, 0): [blk(.45, .9, 37, [row(R2)]), blk(.9, 5.71, 37, [row(R2, R3)]), blk(1.5, 2.05, 37, [row(R6)]), blk(2.05, 5.71, 37, [row(R6, R7)]),
                     blk(5.71, 11.09, 37, [row(U)]), blk(6.2, 6.65, 37, [row(R4)]), blk(6.65, 11.09, 37, [row(R4, R5)]), blk(7.3, 11.09, 37, [row(R8)])],
            (2, 1): [blk(11.09, 13.44, 37, perf)], (2, 2): [blk(13.44, 14.84, 37, perf)],
            (5, 0): [key(.6, 4.7, c, 'F', q), key(1.0, 4.7, c, 'A', q)] + k(.6, 4.7, 'F') + k(1.0, 4.7, 'A'), (5, 1): [key(4.7, 8.7, c, 'F', q), key(4.7, 8.7, c, 'A', q)] + k(4.7, 8.7, 'FA'),
            (5, 2): [key(8.7, 11.28, c, '1', q), key(8.7, 11.28, c, '3', q)] + k(8.7, 11.28, ['F♯', 'G♯']),
            (5, 3): [key(12.59, 14.54, c, '1', q), key(12.59, 14.54, c, '3', q), key(14.54, 18.95, c, 'G', q)] + k(12.59, 14.54, ['F♯', 'G♯']) + k(14.54, 18.95, 'G'),
            (5, 4): [key(18.95, 20.22, c, '1', an), key(19.2, 20.22, c, 'G', an), key(19.45, 20.22, c, '3', an), key(20.22, 23.21, c, 'F', an), key(20.22, 23.21, c, 'A', an)]
                    + k(18.95, 20.6, ['F♯']) + k(19.2, 20.6, 'G') + k(19.45, 20.6, ['G♯']) + k(20.6, 23.21, 'FA'),
            (5, 5): k(23.21, 24.61, 'FA'), (5, 6): [key(24.61, 26.36, c, 'F', an, True), key(24.61, 26.36, c, 'A', an, True)] + k(24.61, 26.36, 'FA'),
            (6, 0): [key(.2, 4.55, d, 'D', z), key(.6, 4.55, d, 'A', z)] + k(.2, 4.55, 'D') + k(.6, 4.55, 'A'), (6, 1): [key(4.55, 8.55, d, 'D', z), key(4.55, 8.55, d, 'A', z)] + k(4.55, 8.55, 'DA'),
            (6, 2): [key(8.55, 13.41, d, 'D', z[:-2], True), key(8.78, 13.41, d, 'A', z[:-2], True)] + [m for i_, n in enumerate('DEFGA') for m in k(8.55 + .3 * i_, 10.5, n)]
                    + [m for i_, n in enumerate(['D♯', 'E', 'F', 'F♯', 'G', 'G♯']) for m in k(10.5 + .16 * i_, 11.77, [n])] + k(11.77, 13.41, 'DA'),
            (6, 3): k(13.41, 14.71, 'DA'), (6, 4): [key(14.71, 16.46, d, 'D', z[:-2], True), key(14.71, 16.46, d, 'A', z[:-2], True)] + k(14.71, 16.46, 'DA'),
            (7, 0): [blk(2.1, 8.01, 37, [g], 'P10-5'), blk(2.9, 8.01, 37, [e], 'P10-5')],
            (7, 3): k(19.0, 20.4, 'C') + k(19.6, 20.4, 'E') + k(20.6, 26.0, 'C') + k(21.4, 26.0, ['D♯'])}


NEW = {'P7': p7(), 'P8': p8(), 'P9': p9(), 'P10': p10()}


def with_marks(ln, new):
    new = [m for m in ln.get('mk', []) if m['k'] == 'hi'] + new
    if 'mk' in ln: ln['mk'] = new; return
    it = list(ln.items()); ln.clear()
    for k, v in it:
        if k == 'sp': ln['mk'] = new
        ln[k] = v
    ln.setdefault('mk', new)


def dump(o): return json.dumps(o, ensure_ascii=False)


for p in ('books/read/index.html', 'books/read/index-preview.html'):
    path = root + '/' + p
    if not os.path.exists(path): print('not here:', p); continue
    s = io.open(path, encoding='utf8', newline='').read(); j = s.index('[', s.index('const CH')); CH, _ = json.JSONDecoder().raw_decode(s[j:]); n = 0; want = copy.deepcopy(CH)
    for ch, w in zip(CH, want):
        for (ci, li), mk in NEW.get(ch.get('k'), {}).items():
            a, b = ch['clips'][ci]['l'][li], w['clips'][ci]['l'][li]; with_marks(b, copy.deepcopy(mk)); t0, t1 = a['t0'], a['t1']
            assert all(t0 - .01 <= m['t'] < m['e'] <= t1 + .01 for m in mk), (ch['k'], ci, li, t0, t1, [(m['t'], m['e']) for m in mk])
            old, new = dump(a), dump(b)
            if old == new: continue
            assert s.count(old) == 1, (p, ch['k'], ci, li, s.count(old)); s = s.replace(old, new); n += 1
    if not n: print('already done:', p); continue
    CH2, _ = json.JSONDecoder().raw_decode(s[j:]); assert CH2 == want
    io.open(path, 'w', encoding='utf8', newline='').write(s); print(n, 'lines of Pitch 7 to 10 written in', p)
