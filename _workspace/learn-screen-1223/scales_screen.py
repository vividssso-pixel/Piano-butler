#!/usr/bin/env python3
"""Scales and keys 1 to 6 on the lesson screen (Library, 27 Dec 2026; her 18:19 "어 바꿔줘. 이것만. 공개할 건 아니라"): writes the entries s1 s2 s3 s5 s4 s6
of chapters.json. Pictures: make_figs.py with the chapter's print PDF (290.4 dpi); S4-e is made by keys10.py. All lights here are for the lesson screen
only ("lights"); the reader's own wrong ones are put right by s_marks.py. Times are read off the sound (al.py: words; note onsets from the reader)."""
import io, json, os
here = os.path.dirname(os.path.abspath(__file__)); path = os.path.join(here, 'chapters.json')

def Z(cx, cy, w): return [round(cx - w / 2, 4), round(cy - w / 5.664, 4), w, round(w / 2.832, 4)]
def blk(t, e, p, rs, pop=None):
    if not isinstance(rs[0], (list, tuple)): rs = [rs]
    m = {'k': 'blk', 't': t, 'e': e, 'p': p, 'r': [[round(v, 4) for v in r] for r in rs]}
    if pop: m['pop'] = pop
    return m
def key(t, e, p, r, n=None, pop=None):
    m = {'k': 'key', 't': t, 'e': e, 'p': p, 'r': [[round(v, 4) for v in r]]}
    if n: m['n'] = n
    if pop: m['pop'] = pop
    return m
def nt(t, e, p, c, n=None, s=(.0135, .009)):
    m = {'k': 'nt', 't': t, 'e': e, 'p': p, 'r': [[round(c[0] - s[0] / 2, 4), round(c[1] - s[1] / 2, 4), s[0], s[1]]]}
    if n: m['n'] = n
    return m
def at(x, y, w, h): return [x - w / 2, y - h / 2, w, h]
def run(t0, last, f, items, step=.62): return [f(round(t0 + step * i, 2), round(t0 + step * (i + 1), 2) if i < len(items) - 1 else last, it) for i, it in enumerate(items)]
def same(names, box): return {n + q: box for n in names for q in ('', '-q')}

OUT = {}

# ---------------------------------------------------------------- S1 Major scales, Handbook p. 75
P = 75; A = Z(.497, .399, .60); B = Z(.29, .694, .46)
L = {'C': (.281, .464), 'D': (.343, .4455), 'E': (.4065, .4265), 'F': (.469, .4175), 'G': (.5315, .399), 'A': (.593, .3795), 'B': (.6555, .361), 'C2': (.718, .352)}
let = lambda n: at(*L[n], .044, .031)
S34, S78 = [.402, .377, .072, .036], [.652, .311, .072, .037]
row = lambda y: [.075, y, .37, .0225]
st = 'S1-steps'; arc = lambda i: [.215 + .0808 * i, .235, .082, .165]; kk = lambda i: [.1775 + .0808 * i, .42, .0805, .36]
T = [23.0, 23.56, 23.92, 24.84, 25.40, 25.96, 26.32]
OUT['s1'] = dict(
    hook='A scale climbs from a home note to the next note with the same name.', hook_from='A scale climbs from a home note, the key note, to the next note with the same name',
    idea='Every major scale: tone, tone, semitone, tone, tone, tone, semitone.', idea_src='Handbook p. 75, REMEMBER',
    drill_title='Drill: play the scale up, step by step',
    drill_line="Ten major scales, key by key. Right here, no new page.", again=[[1, 'The steps of a major scale'], [3, 'Build G major']],
    parts=[1, 3, 4, 5], parts_why='Left out (it stays in Read & listen): part 2, Where are the short steps? (part 1 has just said and shown it)',
    figs=[dict(p=P, pg=1, n='a', b=[.235, .305, .53, .19], what='the staircase, C to C, with its two short steps'),
          dict(p=P, pg=1, n='b', b=[.07, .6205, .87, .145], what='the table: C, G, D, A, F and B flat major with their notes')],
    pic={'0:0': [[0, 0]], '0:1': [[0, 0]], '0:2': [[0, 0]], '0:5': [[0, 0]], '0:6': [[0, 0]], '0:7': [[0, 1]], '0:8': [[0, 1]]},
    cam={**{'0:%d' % i: [[0, A]] for i in (0, 1, 2, 5, 6)}, '0:7': [[0, B]], '0:8': [[0, B]]},
    lights={'0:0': [blk(4.7, 6.2, P, let('C')), blk(6.6, 8.1, P, let('C2'))] + [blk(round(8.15 + .17 * i, 2), round(8.32 + .17 * i, 2) if i < 7 else 10.6, P, let(n)) for i, n in enumerate(L)],
            '0:1': [blk(round(11.31 + .62 * i, 2), round(11.93 + .62 * i, 2) if i < 7 else 16.57, P, let(n)) for i, n in enumerate(L)],
            '0:3': [blk(T[i], T[i + 1] if i < 6 else 27.7, P, arc(i), st) for i in range(7)],
            '0:4': [blk(29.35, 30.3, P, [kk(2), kk(3)], st), blk(30.3, 31.3, P, [kk(6), kk(7)], st), blk(31.4, 33.6, P, [.234, .42, .048, .215], st), blk(34.1, 37.1, P, [arc(2), arc(6)], st)],
            '0:5': [blk(37.8, 41.7, P, [S34, S78])], '0:6': [blk(41.76, 43.6, P, [S34, S78])],
            '0:7': [blk(43.75, 45.4, P, row(.6455)), blk(45.4, 47.6, P, at(.390, .6563, .031, .021)), blk(47.6, 49.05, P, row(.6695)), blk(49.05, 50.4, P, row(.694)), blk(50.4, 52.4, P, row(.7185)), blk(52.4, 54.1, P, at(.335, .730, .031, .021))],
            '0:8': [blk(54.18, 59.4, P, row(.6455))]},
    popcam={**same([st], [.16, .21, .68, .59]), **same(['S1-2'], [.19, .14, .62, .38]), **same(['S1-4'], [.2, .17, .62, .42]), **same(['S1-8'], [.085, .26, .4, .47])})

# ---------------------------------------------------------------- S2 Minor scales, pp. 76 and 77
P, Q = 76, 77; W1, W2 = Z(.5, .4635, .56), Z(.5, .6535, .54)
k1 = lambda i: [.2558 + .0611 * i, .4102, .0611, .1408]; k2 = lambda i: [.2558 + .0611 * i, .5941, .0611, .1408]
Eb, Ab, Bb = [.3602, .5941, .0354, .0845], [.5434, .5941, .0354, .0845], [.6045, .5941, .0354, .0845]
NA = [(.2425, .3016), (.3165, .2957), (.3902, .2904), (.4642, .2845), (.5379, .2789), (.6117, .2733), (.6856, .2677), (.7596, .262)]
HA = [(.2017, .5123), (.2875, .5054), (.3733, .4992), (.4592, .4925), (.5446, .4861), (.6304, .4795), (.7163, .4729), (.8021, .4664)]
ME = [(.1562, .6713), (.2058, .6671), (.255, .6638), (.3042, .6598), (.3533, .6561), (.4027, .6524), (.4521, .6486), (.5012, .6448), (.5504, .6487), (.5998, .6524), (.6492, .6561), (.6983, .6598), (.7475, .6638), (.7969, .6671), (.8458, .6713)]
an, ah = 'A B C D E F G A'.split(), 'A B C D E F G♯ A'.split(); am = 'A B C D E F♯ G♯ A G F E D C B A'.split()
big = (.019, .0118); up, dn = Z(.305, .638, .45), Z(.695, .638, .45)
am_ = lambda x, y: [[[.072, .110, .107, .0205], x, y, .8]]      # the words 'A minor' from the page's own heading, set over the staff: C minor was on the screen just before
g7 = lambda t, e: nt(t, e, Q, HA[6], 'G♯', big)
OUT['s2'] = dict(
    hook='Same home note, but the mood turns darker.', hook_from='Same home note, but the mood turns darker and more serious.',
    idea='Natural minor: the major on the same note with 3, 6 and 7 a semitone lower.', idea_src='Handbook p. 76, REMEMBER',
    drill_title='Drill: the raised 7th of the harmonic minor', again=[[1, 'Three, six and seven, lower'], [2, 'A minor in three forms']],
    parts=[1, 2, 3, 5], parts_why='Left out (it stays in Read & listen): part 4, build D natural minor (the same task as part 3, on another note)',
    figs=[dict(p=P, pg=1, n='a', b=[.235, .372, .53, .366], what='C major and C minor, one under the other'),
          dict(p=Q, pg=2, n='b', b=[.15, .207, .68, .108], what='A natural minor'), dict(p=Q, pg=2, n='c', b=[.095, .388, .77, .136], copy=am_(.142, .3985), what='A harmonic minor, G sharp red'),
          dict(p=Q, pg=2, n='d', b=[.095, .588, .8, .096], copy=am_(.142, .5985), what='A melodic minor, up and down')],
    pic={'0:0': [[0, 0]], '0:1': [[0, 0]], '0:2': [[0, 0]], '0:3': [[0, 0]], '0:4': [[0, 2], [29.95, 3]], '0:5': [[0, 3]], '0:6': [[0, 3]],
         '1:0': [[0, 1]], '1:1': [[0, 1]], '1:2': [[0, 2]], '1:3': [[0, 2]], '1:4': [[0, 3]], '1:5': [[0, 3]], '1:6': [[0, 0], [41.75, 3]]},
    cam={'0:0': [[0, 'whole'], [5.0, W1]], '0:1': [[0, W1], [11.6, W2]], '0:2': [[0, W2]], '0:3': [[0, W2]], '0:4': [[0, 'whole'], [29.95, up], [33.6, dn]], '0:5': [[0, 'whole']], '0:6': [[0, 'whole']],
         '1:0': [[0, 'whole']], '1:1': [[0, 'whole']], '1:2': [[0, 'whole']], '1:3': [[0, 'whole']], '1:4': [[0, up], [25.1, dn]], '1:5': [[0, up], [32.6, dn]], '1:6': [[0, W2], [41.75, up]]},
    lights={'0:0': [blk(4.15, 4.95, P, [.446, .378, .107, .026])],
            '0:1': run(7.04, 12.0, lambda t, e, r: key(t, e, P, r), [k1(i) for i in range(8)]) + [(blk if i in (2, 5, 6) else key)(round(12 + .62 * i, 2), round(12.62 + .62 * i, 2) if i < 7 else 17.26, P, {2: Eb, 5: Ab, 6: Bb}.get(i) or k2(i)) for i in range(8)],
            '0:3': [blk(23.25, 27.7, P, Eb), blk(23.95, 27.7, P, Ab), blk(24.65, 27.7, P, Bb)],
            '0:4': [g7(28.45, 29.95)] + [nt(32.0, 33.6, Q, ME[5], 'F♯'), nt(32.4, 33.6, Q, ME[6], 'G♯'), nt(34.2, 37.05, Q, ME[8], 'G'), nt(34.5, 37.05, Q, ME[9], 'F')],
            '1:0': [nt(4.3, 8.7, Q, c, None, big) for c in NA],
            '1:1': [nt(round(8.76 + .62 * i, 2), 14.0, Q, c, an[i], big) for i, c in enumerate(NA)],
            '1:2': [g7(14.7, 17.4)], '1:3': [nt(round(17.45 + .62 * i, 2), 22.7, Q, c, ah[i], big) for i, c in enumerate(HA)],
            '1:4': [nt(23.05, 25.1, Q, ME[5], 'F♯'), nt(23.8, 25.1, Q, ME[6], 'G♯'), nt(25.35, 28.1, Q, ME[8], 'G'), nt(26.0, 28.1, Q, ME[9], 'F')],
            '1:5': [nt(round(28.14 + .62 * i, 2), 32.6 if i < 7 else 38.3, Q, c, am[i]) for i, c in enumerate(ME)],
            '1:6': [blk(39.1, 41.7, P, Eb), blk(39.6, 41.7, P, Ab), blk(40.35, 41.7, P, Bb), nt(42.8, 46.0, Q, ME[5], 'F♯'), nt(42.8, 46.0, Q, ME[6], 'G♯')]},
    popcam={**same(['S2-1'], [.175, .165, .67, .5]), **same(['S2-6'], [.02, .36, .53, .34])})

# ---------------------------------------------------------------- S3 Key signatures, p. 78
P = 78; SH, FL = Z(.235, .5555, .3125), Z(.672, .5555, .3125)
sig = [.1475, .3115, .0215, .036]; Fs = [at(x, y, .042, .03) for x, y in ((.2025, .4105), (.5575, .4105), (.795, .4105))]; heads = [at(.203, .3718, .034, .018), at(.5583, .3295, .034, .018), at(.796, .3718, .034, .018)]
sg = lambda t, e, x, y, n: [blk(t, e, P, [x - .0062, y - .0135, .0124, .5975 - y + .0135])]      # the sign and its letter in one ring
sx = [(.1509, .5323), (.1625, .5449), (.1744, .528), (.1861, .5407), (.1979, .5533), (.2096, .5366), (.2215, .5491)]
fx = [(.5923, .5444), (.6042, .5317), (.616, .5487), (.6279, .536), (.6398, .5528), (.6517, .5402), (.6638, .557)]
shn, fln = 'F C G D A E B'.split(), 'B E A D G C F'.split()
lt = lambda xw, xs: [[[a - .0006, .6068, w + .0012, .0132], x, .589, .8] for (a, w), (x, _) in zip(xw, xs)]      # the letters of the page's own captions
lsh = lt([(.1575, .0083), (.1725, .0108), (.1904, .0112), (.2092, .0104), (.2263, .0112), (.2442, .0088), (.2604, .0096)], sx); lfl = lt([(.5813, .0096), (.5983, .0088), (.6133, .0112), (.6312, .0104), (.6488, .0112), (.6675, .0108), (.6854, .0083)], fx)
ts, tf = [39.56, 39.84, 40.12, 40.36, 40.6, 40.8, 41.04, 41.7], [43.80, 44.12, 44.44, 44.72, 45.08, 45.44, 45.72, 46.6]; tk = [46.8, 47.28, 47.72, 47.96, 48.22, 48.56, 48.98, 50.0]
one = lambda ts, xs, ns: [m for i in range(7) for m in sg(ts[i], ts[i + 1], *xs[i], ns[i])]
OUT['s3'] = dict(
    hook='The key signature says it once, for the whole piece.', hook_from='The key signature at the start of each line says it once, for the whole piece.',
    idea='The key signature says once which notes are always sharp or flat.', idea_src='Handbook p. 78, REMEMBER',
    drill_title='Drill: which notes get a sharp or a flat?', again=[[1, 'The order of sharps and flats'], [2, 'Which notes are sharp?']],
    figs=[dict(p=P, pg=1, n='a', b=[.07, .305, .84, .125], what='one sharp at the start: every F plays F sharp'),
          dict(p=P, pg=1, n='b', b=[.09, .512, .36, .0885], copy=lsh, what='the seven sharps in order, each with its letter'), dict(p=P, pg=1, n='c', b=[.535, .512, .36, .0885], copy=lfl, what='the seven flats in order, each with its letter')],
    pic={**{'0:%d' % i: [[0, 0]] for i in (0, 1, 2, 3, 4, 5, 8)}, '0:6': [[0, 1], [41.75, 2]], '0:7': [[0, 1]]},
    cam={**{'0:%d' % i: [[0, 'whole']] for i in (0, 1, 2, 3, 4, 5, 8)}, '0:6': [[0, SH], [41.75, FL]], '0:7': [[0, SH]]},
    lights={'0:0': [blk(4.7, 8.6, P, Fs)], '0:2': [blk(11.0, 12.9, P, Fs), blk(13.2, 18.9, P, sig)], '0:3': [blk(20.5, 27.0, P, sig)],
            '0:5': [blk(32.1, 34.2, P, sig), blk(34.2, 37.1, P, Fs)], '0:6': one(ts, sx, shn) + one(tf, fx, fln), '0:7': one(tk, sx, shn),
            '0:8': [blk(54.6, 58.0, P, sig), blk(58.85, 61.4, P, heads)]},
    popcam={**same(['S3-1'], [.27, .2, .49, .32]), **same(['S3-2'], [.27, .28, .52, .28]), **same(['S3-4'], [.015, .35, .53, .4])})

# ---------------------------------------------------------------- S5 Finding the key, p. 79
P = 79; FC = Z(.23, .786, .3125); last = [.4495, .3265, .055, .042]; three = [.42, .3265, .0845, .0665]
Ak, Gs = [.5455, .6145, .083, .061], [.519, .514, .05, .0975]; b3 = [.138, .7625, .0345, .0385]; e2 = [.1495, .7635, .0115, .0225]; b1 = [.1385, .7745, .0115, .0225]
OUT['s5'] = dict(
    hook='Every key signature names a major key, and two quick rules find it.', hook_from='Every key signature names a major key, and two quick rules find it.',
    idea='Last sharp, then the next key up. Second-last flat: that is the key.', idea_src='Handbook p. 79, REMEMBER',
    drill_title='Drill: which major key has this key signature?', again=[[1, 'The two rules'], [3, 'The rule for flats']],
    figs=[dict(p=P, pg=1, n='a', b=[.33, .322, .265, .165], what='three sharps, the last one ringed'), dict(p=P, pg=1, n='b', b=[.28, .51, .442, .17], what='from G sharp to the next key up, A'),
          dict(p=P, pg=1, n='c', b=[.095, .7575, .315, .066], what='three flats'),
          dict(p=P, pg=1, n='d', b=[.095, .7575, .315, .066], paint=[[[.1493, .758, .0245, .05], 'col:.2']], what='one flat: the three with the last two painted out')],
    pic={'0:0': [[0, 0]], '0:1': [[0, 0], [11.15, 1], [13.1, 2]], '0:2': [[0, 0], [19.75, 1], [20.75, 2]], '0:3': [[0, 0], [26.25, 1], [28.8, 2], [32.8, 3]]},
    cam={'0:1': [[0, 'whole'], [11.15, 'whole'], [13.1, FC]], '0:2': [[0, 'whole'], [20.75, FC]], '0:3': [[0, 'whole'], [28.8, FC]]},
    lights={'0:0': [blk(4.2, 9.3, P, three)], '0:1': [blk(9.85, 11.15, P, last), blk(11.3, 13.05, P, Ak), blk(12.1, 13.05, P, Gs), blk(14.1, 18.5, P, e2)],
            '0:2': [blk(19.0, 19.75, P, last), blk(19.9, 20.75, P, Ak), blk(20.9, 24.4, P, e2)],
            '0:3': [blk(24.55, 25.3, P, three), blk(25.3, 26.25, P, last), blk(26.3, 27.1, P, Gs), blk(27.1, 28.75, P, Ak), blk(28.95, 29.8, P, b3), blk(29.85, 32.75, P, e2), blk(33.1, 36.2, P, b1)]},
    popcam={**same(['S5-1'], [.28, .28, .51, .28]), **same(['S5-2'], [.28, .3, .5, .33])})

# ---------------------------------------------------------------- S4 Relative minor, pp. 80 and 81
P, Q = 80, 81; TB, CL, ML, MR = Z(.545, .662, .45), Z(.372, .3115, .62), Z(.31, .7344, .45), Z(.69, .7344, .45)
wk = lambda i: [.327 + .0577 * i, .3066, .0577, .1274]; FS, GS = [.367, .3066, .0363, .079], [.4247, .3066, .0363, .079]; Ak, Gk = [.4445, .389, .054, .0435], [.387, .389, .054, .0435]
tr = lambda y: [.345, y - .0105, .39, .021]; cr = lambda y: [.079, y - .013, .583, .026]
mx = lambda x: .1 + (x - .12) / .72 * .8; my = lambda y: .7 + (y - .21) / .22 * .0688
m1 = at(mx(.1735), my(.2825), .034, .026); ds = [at(mx(.396), my(.297), .04, .028), at(mx(.661), my(.365), .04, .028)]; en = at(mx(.7215), my(.362), .032, .024)
a7, gs7 = at(.129, .535, .026, .13), at(.382, .56, .032, .16)      # Fuer Elise: the red A, the red G sharp
w = lambda i: [.2 + .06 * i, .3, .06, .148]; TEN = 'A B C D E F G A B C'.split()
OUT['s4'] = dict(
    hook='Every key signature belongs to two keys: a major and a minor.', hook_from='Every key signature belongs to two keys: a major and a minor that share all its notes.',
    idea='From the major key note, go down a minor 3rd: two keys between, then land.', idea_src='Handbook p. 80, REMEMBER',
    drill_title='Drill: which minor key has this key signature?', again=[[1, 'Down a minor third'], [3, 'Example: C major']],
    parts=[1, 2, 3, 5, 6, 7], parts_why='Left out (it stays in Read & listen): part 4, the relative minor of F major (the same task as part 3, on another note)',
    figs=[dict(p=P, pg=1, n='a', b=[.315, .287, .366, .157], what='from A, two keys between, land on F sharp'), dict(p=P, pg=1, n='b', b=[.075, .5935, .86, .17], what='the pairs, up to three sharps or flats'),
          dict(p=Q, pg=2, n='c', b=[.075, .2385, .8, .222], what='the clue note of each minor key'),
          dict(p=Q, pg=2, n='d', card='pops/S5-3-q', cut=[.12, .21, .72, .22], b=[.1, .7, .8, .0688], what='the tune of the example: one sharp, D sharps, ends on E; for the three things to look for'),
          dict(p=P, pg=1, n='e', made='keys10.py', b=[.2, .3, .6, .148], what='the white keys from A to C: C major and A natural minor both fit')],
    pic={'0:0': [[0, 0]], '0:1': [[0, 0]], '0:2': [[0, 0]], '0:3': [[0, 0]], '0:4': [[0, 0]], '0:5': [[0, 1]], '1:0': [[0, 2]], '1:1': [[0, 3]], '1:2': [[0, 3]], '1:3': [[0, 3]], '5:0': [[0, 4]], '5:1': [[0, 4]]},
    cam={'0:5': [[0, TB]], '1:0': [[0, CL]], '1:1': [[0, ML], [17.7, MR]], '1:2': [[0, MR]], '1:3': [[0, 'whole']]},
    lights={'0:0': [blk(6.5, 9.2, P, Ak), blk(7.7, 9.2, P, FS), blk(9.8, 13.0, P, FS)], '0:1': [],
            '0:2': [blk(17.6, 23.2, P, Ak), blk(19.95, 23.2, P, GS), blk(20.45, 23.2, P, Gk), blk(21.6, 23.2, P, FS)],
            '0:3': [blk(23.45, 24.9, P, Ak), blk(23.65, 26.5, P, GS), blk(24.1, 26.5, P, Gk), blk(24.9, 26.5, P, FS), blk(26.6, 30.1, P, Ak), blk(27.75, 30.1, P, FS)],
            '0:4': [blk(30.13, 30.75, P, Ak), blk(30.75, 31.6, P, FS)],
            '0:5': [blk(31.72, 33.0, P, tr(.604)), blk(33.0, 34.95, P, tr(.6285)), blk(34.95, 36.8, P, tr(.7045)), blk(36.9, 40.2, P, [.335, .5945, .41, .144])],
            '1:0': [blk(5.7, 7.4, Q, cr(.2535)), blk(7.4, 9.75, Q, cr(.2845)), blk(9.75, 12.4, Q, cr(.3795))],
            '1:1': [blk(13.4, 15.9, Q, m1), blk(16.7, 17.7, Q, ds[0]), blk(17.8, 18.6, Q, ds[1]), blk(18.7, 23.8, Q, en)], '1:2': [blk(24.1, 26.2, Q, ds[1])],
            '6:0': [blk(1.95, 3.9, Q, gs7, 'S5-7'), blk(4.75, 6.2, Q, a7, 'S5-7'), blk(6.4, 7.05, Q, a7, 'S5-7'), blk(7.05, 7.7, Q, gs7, 'S5-7'), blk(7.7, 10.5, Q, a7, 'S5-7')],
            '6:1': [blk(10.92, 11.54, Q, a7, 'S5-7'), blk(11.54, 12.16, Q, gs7, 'S5-7'), blk(12.16, 13.6, Q, a7, 'S5-7')], '6:2': [blk(19.45, 20.9, Q, gs7, 'S5-7')],
            '5:0': [key(1.0, 3.0, P, w(2), 'C'), key(3.0, 5.0, P, w(0), 'A')],
            '5:1': [key(round(8.17 + .62 * i, 2), round(8.79 + .62 * i, 2) if i not in (7, 15) else round(8.79 + .62 * i, 2), P, w(j), TEN[j]) for i, j in enumerate([2, 3, 4, 5, 6, 7, 8, 9, 0, 1, 2, 3, 4, 5, 6, 7])]},
    popcam={**same(['S4-1'], [.2, .14, .63, .5]), **same(['S5-3'], [.12, .2, .84, .25]), '4:0': [[0, [.12, .2, .42, .25]], [1.7, [.52, .2, .44, .25]], [3.0, [.12, .2, .84, .25]]], **same(['S5-7'], [.05, .37, .46, .33])})

# ---------------------------------------------------------------- S6 The circle of fifths, pp. 82 and 83 (one picture for both)
P = 82; U = Z(.5, .5375, .70); F = Z(.5, .5015, .80)
K = {'C': (.5, .459), 'G': (.6135, .481), 'D': (.6965, .539), 'A': (.7265, .6205), 'F': (.3875, .481), 'Bb': (.305, .539), 'Eb': (.274, .6205)}
sgn = {'G': (.655, .4325), 'D': (.767, .5115), 'A': (.808, .6205), 'F': (.346, .4325), 'Bb': (.234, .5115), 'Eb': (.193, .6205)}
inn = {'C': (.5, .522), 'G': (.57, .5345), 'D': (.6215, .5705), 'A': (.64, .6205), 'F': (.43, .5345), 'Bb': (.379, .5705), 'Eb': (.36, .6205)}
c = lambda n: at(*K[n], .062, .04); s = lambda n: at(*sgn[n], .036, .024); i_ = lambda n: at(*inn[n], .05, .023)
arr = [[.52, .355, .14, .0685], [255, 255, 255]]; mid = [[.43, .6295, .14, .0315], [255, 255, 255]]      # the arrow and the two small lines in the middle: they would be cut by the close view's edges
rt, lf = ('G', 'D', 'A'), ('F', 'Bb', 'Eb')
OUT['s6'] = dict(
    hook='Read this clock and you can name any key signature in seconds.', hook_from='Read this clock and you can name any key signature in seconds.',
    idea='Go right: one more sharp. Go left: one more flat.', idea_src='Handbook p. 82, REMEMBER',
    drill_title='Drill: which major key has this key signature?', again=[[1, 'Right for sharps, left for flats'], [2, 'How to read the clock']],
    figs=[dict(p=P, pg=1, n='a', b=[.16, .355, .68, .495], what='the circle of fifths'),
          dict(p=P, pg=1, n='b', b=[.16, .355, .68, .495], paint=[arr, mid] + [[[x - .024, y - .0155, .048, .031], [255, 255, 255]] for x, y in sgn.values()], what='for the close view, without the first three sharps and flats: the question asks how many'),
          dict(p=P, pg=1, n='c', b=[.16, .355, .68, .495], paint=[arr, mid], what='for the close view, with them')],
    pic={**{'%d:%d' % q: [[0, 0]] for q in ((0, 0), (0, 1), (0, 2))}, **{'%d:%d' % q: [[0, 2]] for q in ((1, 0), (1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 2), (3, 3))}, **{'%d:%d' % q: [[0, 1]] for q in ((2, 0), (2, 1), (3, 0), (3, 1))}},
    cam={'0:0': [[0, 'whole']], '0:1': [[0, 'whole'], [10.9, F]], '0:2': [[0, F]], **{'%d:%d' % q: [[0, U]] for q in ((1, 0), (1, 1), (1, 2), (1, 3), (2, 0), (2, 1), (2, 2), (2, 3), (3, 0), (3, 1), (3, 2), (3, 3))}},
    lights={'0:0': [], '0:1': [blk(11.6, 13.6, P, c('C'))], '0:2': [blk(18.7 + .4 * i, 20.3, P, s(n)) for i, n in enumerate(rt)] + [blk(20.6 + .4 * i, 22.4, P, s(n)) for i, n in enumerate(lf)],
            '1:0': [blk(.4, 2.4, P, [c(n) for n in K]), blk(2.5, 5.0, P, [i_(n) for n in K]), blk(5.2, 8.8, P, [s(n) for n in sgn])],
            '1:1': [blk(9.0, 11.9, P, [c('C')]), blk(11.9, 14.4, P, c('G')), blk(14.5, 16.3, P, c('C')), blk(16.3, 18.8, P, c('F'))],
            '1:2': [blk(round(20.82 + .62 * i, 2), round(21.44 + .62 * i, 2) if i < 7 else 26.0, P, c(n)) for i, n in enumerate(('C', 'G', 'D', 'A', 'C', 'F', 'Bb', 'Eb'))],
            '1:3': [blk(26.3, 31.1, P, [c('C'), c('G'), c('F')])],
            '2:0': [blk(.4, 2.2, P, c('C')), blk(2.25, 5.6, P, c('A'))], '2:2': [blk(8.7, 8.95, P, c('G')), blk(8.95, 9.2, P, c('D')), blk(9.2, 9.9, P, c('A')), blk(9.9, 11.5, P, s('A'))], '2:3': [blk(11.57, 13.3, P, s('A'))],
            '3:0': [blk(.75, 1.3, P, c('C')), blk(1.3, 3.8, P, c('Eb'))], '3:2': [blk(6.86, 7.1, P, c('F')), blk(7.1, 7.5, P, c('Bb')), blk(7.5, 7.95, P, c('Eb')), blk(7.95, 9.7, P, s('Eb'))], '3:3': [blk(9.75, 11.8, P, s('Eb'))]},
    popcam=same(['S6-5'], [.03, .27, .42, .57]))

CUE = {'s2': {'1:': 77}, 's4': {'1:': 81, '4:': 81, '6:': 81}, 's6': {'1:': 83}}      # the reader draws a line's lights only on the page it is reading: they carry that page's number
for k, o in OUT.items():
    first = o['figs'][0]['p']
    for q, ms in o['lights'].items():
        for m in ms:
            if not m.get('pop'): m['p'] = CUE.get(k, {}).get(q[:2], first)

ORDER = [('s1', 'Major scales'), ('s2', 'Minor scales'), ('s3', 'Key signatures'), ('s5', 'Finding the key'), ('s4', 'Relative minor'), ('s6', 'The circle of fifths')]
links = [('e10', 'Grace notes')] + ORDER + [('h1', 'Chords and triads')]
s = io.open(path, encoding='utf8').read().rstrip(); cut = s.find(',\n "s1": {'); s = s[:cut] if cut > 0 else s[:-1].rstrip()      # the other chapters stay as they are written
for n, (k, name) in enumerate(ORDER):
    o = OUT[k]; o['popwide'] = {a: b for a, b in o['popcam'].items() if ':' not in a}
    e = dict(key=k.upper(), src='learn/%s.html' % k, out='learn/%s-player-preview.html' % k, pdf='learn/print/hb-%s.pdf' % k, screen_title='Listen and watch: ' + name,
             next=[links[n + 2][0] + '.html', links[n + 2][1]], prev=[links[n][0] + '.html', links[n][1]], poster={'fig': 0, 'box': None}, **{'pass': 8}, **o)
    s += ',\n "%s": {\n%s\n }' % (k, ',\n'.join('  %s: %s' % (json.dumps(a), json.dumps(b, ensure_ascii=False)) for a, b in e.items()))
s += '\n}\n'; print('chapters.json:', len(json.loads(s)), 'chapters'); io.open(path, 'w', encoding='utf8').write(s)
