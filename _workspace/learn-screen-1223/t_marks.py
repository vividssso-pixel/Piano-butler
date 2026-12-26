#!/usr/bin/env python3
"""Read & listen, Rhythm 1 to 7: lights that follow the words, in both copies of the reader's data (books/read/index.html
and index-preview.html). Run from the repo root:

    python3 _workspace/learn-screen-1223/t_marks.py [--root=.]      then: python3 _workspace/book-v3/check_read.py

Safe to run again; only the lines listed below change, and only their lights (printed-text highlights stay). Times are
read off the sound (words.py; the notes by their onsets).

Wrong before, put right here:
  Ties, part 2: "two minims with no tie" lit crotchets of the 2/4 picture; it lights the two minims now.
  Ties, part 4: the four notes played at the end rise (a slur), but the tied notes were lit; the slur's staff lights now.
  Dotted notes, part 6: the E and the Ds of "then E, D, D" lit the notes of the bar before; the last D's light sat beside it.
  Dotted notes, part 3: the dot's half beat lit as the next note sounded; it lights inside the dotted crotchet now.
  Rests, part 6: both big rests were lit throughout; each lights when it is named.
  Polyrhythm: the lower part's notes had no light.
Everything else here is a light where there was none.
"""
import copy, io, json, os, sys
root = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--root=')), '.')


def blk(t, e, p, rs, pop=None):
    if not isinstance(rs[0], (list, tuple)): rs = [rs]
    m = {'k': 'blk', 't': t, 'e': e, 'p': p, 'r': [[round(v, 4) for v in r] for r in rs]}
    if pop: m['pop'] = pop
    return m


def nt(t, e, c, p, s=(.0135, .009)): return {'k': 'nt', 't': t, 'e': e, 'p': p, 'r': [[round(c[0] - s[0] / 2, 4), round(c[1] - s[1] / 2, 4), s[0], s[1]]]}


def run(t0, step, last, p, rs, pop=None):      # one after another, each until the next; the last until `last`
    ts = [round(t0 + step * i, 2) for i in range(len(rs))] + [last]
    return [blk(ts[i], ts[i + 1], p, r, pop) for i, r in enumerate(rs)]


def t5():
    P = 39; bx = lambda i, x: [x - (.036, .021)[i % 4 > 0], .4108 - (.025, .016)[i % 4 > 0], *((.072, .05), (.042, .032))[i % 4 > 0]]; B = [bx(i, x) for i, x in enumerate((.1363, .1998, .2634, .327, .4077, .4713, .5349, .5985, .6792, .7428, .8064, .8699))]; big = [B[0], B[4], B[8]]
    c = lambda x, w=.07: [x - w / 2, .3, w, .16]; W = [[x, .258, .035, .095] for x in (.172, .407, .643)]; M = [[x, .485, .084, .257] for x in (.036, .243, .45, .657)]
    beats = [10.67, 11.29, 11.91, 12.53, 13.15, 13.77, 14.39, 15.01, 15.63, 16.25, 16.87, 17.49, 18.41]
    return {(0, 2): [blk(10.0, 13.68, P, [.1, .385, .8, .05]), blk(17.4, 20.35, P, big)], (0, 3): [blk(20.35 + round(.62 * i, 2), 28.09 if i == 11 else round(20.97 + .62 * i, 2), P, B[i]) for i in range(12)], (0, 4): [blk(29.4, 31.56, P, B[6])],
            (1, 0): [blk(4.8, 9.6, P, [.093, .684, .112, .056])], (1, 2): [blk(13.9, 17.44, P, [.093, .7425, .12, .054])],
            (2, 2): [blk(17.7, 17.95, P, c(.267), 'T5-1'), blk(17.95, 18.2, P, c(.375), 'T5-1'), blk(18.2, 18.45, P, c(.484), 'T5-1'), blk(18.45, 22.09, P, c(.643, .08), 'T5-1')],
            (3, 1): [blk(round(6.83 + .62 * i, 2), 12.71 if i == 8 else round(7.45 + .62 * i, 2), P, [max(x, .177), .258, .03, .092], 'T5-3-q') for i, x in enumerate((.172, .246, .322, .407, .482, .557, .643, .718, .793))], (3, 3): [blk(15.71, 18.95, P, W, 'T5-3')], (3, 6): [blk(24.3, 27.64, P, M, 'T5-march')],
            (4, 0): [blk(4.4, 5.8, P, big)],
            (4, 1): KEEP + [blk(beats[i], beats[i + 1], P, B[i]) for i in range(12)]}


def t1():
    P = 40; head, stem, flag = [.17, .4175, .044, .018], [.193, .366, .02, .05], [.2, .366, .026, .037]; two = [.586, .366, .024, .05]
    b1, b2 = [.364, .3655, .076, .0095], [.728, .3655, .165, .0195]
    return {(0, 0): [blk(6.64, 10.48, P, [.565, .5, .05, .03])], (6, 0): [blk(1.3, 4.7, P, [.078, .551, .835, .061]), blk(2.8, 4.7, P, [.078, .484, .835, .061])],
            (7, 0): [blk(.6, 1.73, P, head), blk(3.2, 4.54, P, stem), blk(6.4, 7.64, P, [flag, two]), blk(7.64, 8.7, P, flag), blk(8.7, 10.9, P, two)],
            (7, 1): [blk(12.4, 14.31, P, [b1, b2]), blk(14.31, 15.7, P, b1), blk(15.7, 17.46, P, b2), blk(17.46, 20.12, P, [b1, b2])]}


def t2():
    P = 41; N, R = [.125, .275, .075, .25], [.305, .275, .095, .25]; r1, r2 = [.305, .27, .095, .046], [.305, .3245, .095, .04]
    b3, b2 = [.288, .7, .064, .034], [.7355, .7, .064, .034]; q = 'T2-2-q'; c = lambda x: [x, .22, .046, .25]; mi, cr, re = c(.265), c(.349), c(.403)
    s1, s2, s3 = [.393, .285, .165, .18], [.563, .285, .083, .18], [.65, .285, .09, .18]; z = 'T2-3-q'
    row = lambda y: [.09, y, .85, .052]; Rw = {(1, 0): (.2, 7.0, .268), (1, 3): (16.16, 18.71, .268), (2, 0): (.2, 3.67, .32), (3, 0): (.2, 4.16, .373), (4, 0): (.2, 4.33, .426)}
    return {**{k: [blk(a, e, P, row(y))] for k, (a, e, y) in Rw.items()}, (0, 0): [blk(4.3, 8.37, P, R)], (0, 2): [blk(10.84, 15.51, P, R), blk(16.18, 18.0, P, [N, R]), blk(18.0, 18.9, P, R), blk(18.9, 20.9, P, N)],
            (5, 0): [blk(.2, 2.18, P, [r1, r2]), blk(2.18, 6.76, P, r1), blk(6.76, 10.46, P, r2)], (5, 1): [blk(10.46, 13.28, P, r1), blk(13.28, 17.06, P, [b3, b2]), blk(18.5, 19.8, P, b3), blk(19.8, 21.35, P, b2)],
            (7, 0): [blk(.4, 2.82, P, mi, q), blk(.9, 2.82, P, cr, q), blk(1.6, 2.82, P, re, q)], (7, 2): [blk(11.0, 11.3, P, mi, q[:-2]), blk(11.3, 11.6, P, cr, q[:-2]), blk(11.6, 12.55, P, re, q[:-2]), blk(12.55, 14.07, P, [mi, cr, re], q[:-2])],
            (8, 0): [blk(1.3, 2.95, P, s1, z), blk(2.1, 2.95, P, s2, z), blk(2.95, 5.75, P, s3, z)], (8, 1): [blk(7.04, 10.04, P, s3, z)],
            (8, 2): [blk(10.39, 11.15, P, s3, z[:-2]), blk(11.15, 11.55, P, s1, z[:-2]), blk(11.55, 12.05, P, s2, z[:-2]), blk(12.05, 12.44, P, s3, z[:-2]), blk(12.44, 14.07, P, [s1, s2, s3], z[:-2])]}


def t3():
    P = 42; o = 'T3-2-q'; mr = lambda t, x, y, n, e=9.8, pop=o: {'k': 'nt', 't': t, 'e': e, 'p': 42, 'r': [[x - .0045, y, .009, .022]], 'n': n, 'pop': pop}; ob = lambda t, e, x: blk(t, e, P, [x - .019, .322, .038, .147], o); dot = [.572, .336, .028, .029]; Y = .319; C = [[x, Y, .08, .057] for x in (.675, .76, .846)]; mn = [.108, .3, .045, .064]
    a1, a2 = [.352, .657, .055, .039], [.449, .657, .055, .039]; b1, b2 = [.352, .6965, .055, .039], [.449, .6965, .055, .039]
    q = 'T3-1-q'; nd, nq = [.297, .275, .046, .205], [.349, .275, .046, .205]; k = lambda x: [x - .028, .265, .056, .22]; c1, c2, c3 = k(.48), k(.5445), k(.608)
    return {(0, 0): [blk(9.6, 12.4, P, dot)], (1, 0): [blk(.6, 3.65, P, mn)], (1, 2): [blk(6.3, 9.41, P, dot), blk(10.3, 13.8, P, C[2]), blk(11.76, 13.8, P, C[:2])], (1, 5): [blk(21.25, 23.59, P, dot), blk(25.6, 27.92, P, C)],
            (2, 1): [blk(7.92, 8.54, P, a1), blk(8.54, 8.85, P, a2)], (2, 0): [blk(.59, 4.12, P, a1), blk(2.6, 5.43, P, a2), blk(4.12, 5.43, P, a1)], (2, 2): [blk(11.2, 13.1, P, b1), blk(11.9, 13.1, P, b2), blk(13.1, 15.55, P, [b1, b2])], (3, 0): [blk(1.4, 3.47, P, dot)],
            (4, 0): [blk(.4, 2.35, P, nd, q), blk(1.4, 2.35, P, nq, q), blk(4.2, 5.42, P, nq, q)], (4, 2): [blk(10.77, 11.4, P, [c1, c2], q[:-2]), blk(11.4, 12.01, P, c3, q[:-2]), blk(12.01, 12.97, P, [c1, c2, c3], q[:-2]), blk(12.97, 15.52, P, nq, q[:-2])],
            (4, 4): [blk(17.65, 18.58, P, nd, q[:-2]), blk(18.58, 19.89, P, nq, q[:-2])],
            (5, 0): [mr(5.55, .328, .387, 'C'), mr(5.83, .382, .387, 'C'), mr(6.25, .4365, .376, 'D'), mr(6.79, .4895, .366, 'E'), mr(7.28, .5503, .366, 'E'), mr(7.52, .6204, .376, 'D'), mr(7.91, .6555, .376, 'D')],
            (5, 1): [ob(9.8, 10.42, .328), ob(10.42, 11.04, .382), ob(11.04, 11.66, .4365), ob(11.66, 12.28, .4895), ob(12.28, 13.21, .5503), ob(13.21, 13.52, .6204), ob(13.52, 15.14, .6555)],
            (5, 2): [mr(15.3, .5503, .366, 'E', 18.51, o[:-2]), mr(18.94, .6204, .376, 'D', 20.73, o[:-2])],
            (6, 0): [blk(2.3, 2.7, P, C[0]), blk(2.7, 3.05, P, C[1]), blk(3.05, 3.72, P, C[2]), blk(3.72, 5.05, P, C), blk(5.05, 7.22, P, [a1, a2])],
            (6, 1): KEEP + [blk(9.09, 9.71, P, C[0]), blk(9.71, 10.33, P, C[1]), blk(10.33, 10.95, P, C[2]), blk(10.95, 13.81, P, [a1, a2])]}


def t4():
    P = 43; G, H = (.155, .6952), (.229, .6952); g = lambda t, e: nt(t, e, G, P); h = lambda t, e: nt(t, e, H, P); curve = [.36, .425, .2, .034]; pr = [.1405, .6855, .104, .0195]
    n2, n1 = [.372, .425, .04, .032], [.514, .425, .04, .032]; slur = [.552, .655, .33, .075]; tie = [.145, .666, .1, .04]
    q = 'T4-1-q'; w = lambda x: [x, .24, .046, .24]; d, t, c = w(.317), w(.473), w(.585); z = 'T4-2-q'; D, T = [.265, .26, .24, .23], [.575, .26, .245, .23]
    return {(0, 0): [blk(5.0, 7.49, P, pr), g(7.49, 8.8), blk(8.8, 12.25, P, pr)], (1, 0): [g(.9, 3.91), h(.9, 3.91)], (1, 1): [g(3.91, 5.15), h(5.15, 7.39)], (1, 2): [g(8.56, 9.4), blk(9.4, 12.76, P, pr)],
            (1, 3): [g(12.76, 13.38), blk(13.38, 16.24, P, pr)], (1, 4): [h(16.24, 18.69)], (1, 5): [h(18.69, 22.31)], (1, 6): [blk(22.31, 27.64, P, pr)],      # held: a box round both, not a ring on the second (it is not struck again)
            (2, 0): [blk(4.84, 9.41, P, curve)], (2, 1): [blk(11.43, 13.4, P, curve), blk(13.6, 16.21, P, n2), blk(14.5, 16.21, P, n1)],
            (3, 0): [blk(1.39, 4.75, P, tie), blk(4.95, 9.88, P, slur)], (3, 1): [blk(9.88, 13.28, P, slur)],
            (4, 0): [blk(.4, 3.37, P, d, q), blk(1.2, 3.37, P, t, q), blk(2.2, 3.37, P, c, q)], (4, 2): [blk(10.7, 12.62, P, [d, t, c], q[:-2]), blk(12.62, 15.22, P, [t, c], q[:-2])],
            (5, 0): [blk(.5, 3.92, P, D, z), blk(1.6, 3.92, P, T, z)], (5, 2): [blk(9.25, 11.05, P, D, z[:-2]), blk(9.6, 11.05, P, T, z[:-2]), blk(11.05, 13.79, P, D, z[:-2])]}


def t11():
    P = 44; tri, two = [.4, .368, .096, .062], [.505, .384, .087, .046]; q = 'T11-1-q'; T = [.337, .185, .112, .165]; a = 'T11-1'; n = lambda x: [x - .018, .375, .036, .085]
    z = 'T11-2-q'; g = [[.283, .2, .036, .175], [.375, .2, .075, .175], [.473, .2, .092, .175], [.571, .2, .085, .175]]
    return {(0, 0): [blk(7.96, 12.38, P, tri)], (1, 0): [blk(1.3, 5.04, P, tri), blk(5.04, 8.02, P, two)], (1, 2): [blk(12.74, 15.45, P, tri)], (1, 3): [blk(18.04, 20.91, P, tri)],
            (4, 0): [blk(1.3, 2.81, P, T, q)], (4, 2): [blk(7.76, 7.98, P, n(.22), a), blk(7.98, 8.2, P, n(.35), a), blk(8.2, 8.4, P, n(.394), a), blk(8.4, 8.56, P, n(.438), a), blk(8.56, 8.85, P, n(.481), a), blk(8.85, 10.06, P, n(.613), a)],
            (5, 0): [blk(.32, 3.52, P, g[0], z), blk(.7, 3.52, P, g[1], z), blk(1.3, 3.52, P, g[2], z), blk(2.7, 3.52, P, g[3], z)],
            (5, 2): [blk(10.77, 11.0, P, g[0], z[:-2]), blk(11.0, 11.5, P, g[1], z[:-2]), blk(11.5, 12.3, P, g[2], z[:-2]), blk(12.3, 13.75, P, g[3], z[:-2])],
            (6, 0): [blk(.5, 5.16, P, tri)]}


def t12():
    P, Q = 45, 46; o = [.214, .404, .19, .026]; b = lambda x: [x - .02, .331, .04, .028]; beats = [b(x) for x in (.138, .3236, .51, .695)]; two = [.303, .331, .041, .055]; an = [.21, .331, .041, .055]
    up = [[x - .015, .2165, .032, .0195] for x in (.156, .253, .3486)]; lo = [[.139, .229, .036, .0265], [.2845, .229, .036, .0265]]; both = [.145, .2165, .027, .036]; top3, low2 = [.137, .2165, .232, .0175], [.137, .2305, .185, .023]
    red = [.303, .195, .048, .145]; q = 'T12-2-q'; hem = lambda x: [x, .629, .181, .221]
    st, ru = [.278, .3785, .605, .034], [.278, .4285, .605, .034]; sw = [[x - .015, .8435, .03, .022] for x in (.576, .68, .7327, .8367)]
    return {(0, 0): [blk(7.33, 11.16, P, beats)], (0, 2): [blk(14.75, 16.6, P, beats)],
            (1, 0): [blk(1.36, 6.55, P, o), blk(2.3, 4.0, P, an), blk(4.6, 6.55, P, two)], (1, 1): [blk(6.96, 9.02, P, beats), blk(9.02, 14.14, P, o), blk(10.2, 11.3, P, an), blk(12.2, 14.14, P, two)],
            (1, 3): [blk(17.62, 19.86, P, two)], (1, 4): [blk(21.1, 25.21, P, two)],
            (2, 0): [dict(nt(t, e, (x, .379), P, (.029, .034)), pop='T12-hem') for t, e, x in ((6.47, 6.85, .1595), (6.85, 7.15, .2865), (7.15, 8.34, .4135))],
            (2, 2): [blk(13.06, 15.83, P, [hem(.133), [.387, .629, .227, .221], hem(.686)], 'T12-hem'), blk(15.83, 18.43, P, [.387, .629, .227, .221], 'T12-hem'), blk(18.43, 20.29, P, [hem(.133), [.387, .629, .227, .221], hem(.686)], 'T12-hem')],
            (3, 2): [blk(7.4, 10.81, P, sw[:2])], (3, 3): [blk(10.81, 11.23, P, sw[0]), blk(11.23, 11.43, P, sw[1]), blk(11.43, 11.85, P, sw[2]), blk(11.85, 13.05, P, sw[3])],
            (4, 0): [blk(3.6, 4.7, Q, top3), blk(4.7, 5.75, Q, low2), blk(5.75, 7.75, Q, both)], (4, 1): [blk(7.75, 8.16, Q, both), blk(8.16, 8.57, Q, up[1]), blk(8.37, 8.99, Q, lo[1]), blk(8.57, 8.99, Q, up[2]), blk(8.99, 9.4, Q, both), blk(9.4, 9.81, Q, up[1]), blk(9.61, 10.23, Q, lo[1]), blk(9.81, 10.23, Q, up[2]), blk(10.23, 11.77, Q, both)],
            (4, 3): [blk(14.63, 17.39, Q, both)], (5, 0): [blk(3.94, 6.85, Q, st)], (5, 2): [blk(12.9, 15.25, Q, ru), blk(15.25, 16.9, Q, [.4, .4285, .285, .034]), blk(16.9, 19.25, Q, [.72, .4285, .165, .034])],
            (5, 4): [blk(25.13, 26.4, Q, [.4, .4285, .285, .034]), blk(26.4, 28.2, Q, [.72, .4285, .165, .034])], (5, 5): [blk(29.13, 31.61, Q, [.828, .374, .055, .092])],
            (6, 0): [blk(1.9, 5.4, P, red, q)], (6, 1): [blk(6.68, 9.68, P, red, q)], (6, 2): [blk(9.68, 13.35, P, red, q[:-2])]}


KEEP = [{'keep': 1}]      # the line's own lights stay, these are added
NEW = {'T5': t5(), 'T1': t1(), 'T2': t2(), 'T3': t3(), 'T4': t4(), 'T11': t11(), 'T12': t12()}


def with_marks(ln, new):
    if new and new[0].get('keep'):
        new = new[1:]; own = [m for m in ln.get('mk', []) if m not in new]; new = own + new
    else: new = [m for m in ln.get('mk', []) if m['k'] == 'hi'] + new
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
            assert all(t0 - .01 <= m['t'] < m['e'] <= t1 + .01 for m in mk if 'keep' not in m), (ch['k'], ci, li, t0, t1, [(m['t'], m['e']) for m in mk if 'keep' not in m])
            old, new = dump(a), dump(b)
            if old == new: continue
            assert s.count(old) == 1, (p, ch['k'], ci, li, s.count(old)); s = s.replace(old, new); n += 1
    if not n: print('already done:', p); continue
    CH2, _ = json.JSONDecoder().raw_decode(s[j:]); assert CH2 == want
    io.open(path, 'w', encoding='utf8', newline='').write(s); print(n, 'lines of Rhythm 1 to 7 written in', p)
