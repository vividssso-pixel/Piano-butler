#!/usr/bin/env python3
"""score.py -> eng/svg/<line>.svg (an id on every notehead), eng/meta.json, eng/heads.json, eng/full*.png + full.midi (check)."""
import json, os, re, subprocess, sys, fractions
from concurrent.futures import ThreadPoolExecutor
from score import *
import lilypond
try: from content import PICS
except ImportError: PICS = {}
Q = fractions.Fraction; LP = lilypond.executable(); OUT = 'eng'; os.makedirs(OUT + '/svg', exist_ok=True)
DUR = {'32': Q(1, 8), '16': Q(1, 4), '8': Q(1, 2), '8.': Q(3, 4), '4': Q(1), '4.': Q(3, 2), '2': Q(2), '1': Q(4)}; STEP = dict(c=0, d=2, e=4, f=5, g=7, a=9, b=11)
def midi(p):
    m = re.fullmatch(r"([a-g])(is|es)?([',]*)!?", p); return 48 + STEP[m[1]] + {'is': 1, 'es': -1, None: 0}[m[2]] + 12 * (m[3].count("'") - m[3].count(','))
NAME = lambda p: p[0].upper() + ('♯' if 'is' in p else '♭' if 'es' in p else '')
def parse(txt):
    ev, d = [], '4'
    for t in re.findall(r"<[^>]+>\S*|\S+", txt):
        if t == 'R': ev.append(dict(k='R')); continue
        if t.startswith('clef'): ev.append(dict(k='clef', c=t[4])); continue
        if t.startswith('ag:'): ev.append(dict(k='ag', p=t[3:].split('+'))); continue
        m = re.fullmatch(r"(<[^>]+>|[a-g](?:is|es)?[',]*!?|r)(\d+\.?)?([()~`T]*)", t); assert m, t
        d = m[2] or d; ev.append(dict(k='r' if m[1] == 'r' else 'n', p=m[1].strip('<>').split(), d=d, len=DUR[d], m=m[3]))
    return ev
EV, heads, SLUR, CL = {}, [], {0: [], 1: []}, {}
for h in (0, 1):
    op = None; cl = 'T'
    for b in ORDER:
        evs = EV[h, b] = parse(S[b][h]); pos = Q(0); CL[h, b] = evs[0]['c'] if evs[0]['k'] == 'clef' else cl
        for e in evs:
            e['pos'] = pos
            if e['k'] == 'clef': cl = e['c']
            if e['k'] in ('n', 'ag'):
                e['id'] = []
                for k, p in enumerate(e['p']):
                    x, L = (Q(11 + k, 3) - Q(0) + Q(0), Q(1, 6)) if e['k'] == 'ag' else (pos, e['len'])
                    if e['k'] == 'ag': x = Q(4) - Q(2 - k, 6)
                    e['id'].append(len(heads)); heads.append(dict(id=len(heads), hand=h, bar=b, pos=float(x), len=float(L), midi=midi(p), name=NAME(p), ag=e['k'] == 'ag', marks=e.get('m', '')))
            for c in e.get('m', ''):
                if c == ')': SLUR[h].append((op, (b, pos))); op = None
            for c in e.get('m', ''):
                if c == '(': assert op is None, (h, b); op = (b, pos)
            if e['k'] in 'nr': pos += e['len']
        assert evs[0]['k'] == 'R' or pos == 4, (h, b, pos)
    assert op is None, (h, op)
NOTES = {h: [(b, e['pos']) for b in ORDER for e in EV[h, b] if e['k'] == 'n'] for h in (0, 1)}
def nh(i, ids): return ('\\tweak output-attributes #\'((id . "h%d") (class . "nh")) ' % i) if ids else ''
def items(bars):
    """the page's bars -> what is printed: (bar, 'w' whole | 'h' only up to the cut | 't' only from the cut on)"""
    out = []
    for i, b in enumerate(bars):
        if b in BASE:
            if i and bars[i - 1] == BASE[b]: out[-1] = (BASE[b], 'w')
            else: out.append((BASE[b], 't'))
        else: out.append((b, 'h' if b in CUT else 'w'))
    return out
inside = lambda b, kind, p: not (kind == 'h' and p >= CUT[b]) and not (kind == 't' and p < CUT[b])
def hand(h, its, ids):
    pts = [(b, e['pos']) for b, kind in its for e in EV[h, b] if e['k'] == 'n' and inside(b, kind, e['pos'])]; on, SH = {}, {}
    for a, z in SLUR[h]:
        x = [p for p in pts if a <= p <= z]
        if len(x) < 2: continue
        nx = next((q for q in NOTES[h] if q > x[-1]), z); l, r = x[0] > a, x[-1] < z and nx != z      # a slur that comes from, or goes on to, another line is open on that side
        if l or r: SH[x[0]] = "\\once\\shape #'((%s) (%s) (%s) (%s)) Slur " % ('-2.2 . 1.6' if l else '0 . 0', '-1.2 . 1' if l else '0 . 0', '1.2 . 1' if r else '0 . 0', '2.2 . 1.6' if r else '0 . 0')
        on[x[0]] = on.get(x[0], '') + '('; on[x[-1]] = ')' + on.get(x[-1], '')
    out = []
    for i, (b, kind) in enumerate(its):
        o = []; n = {'w': 4, 'h': CUT.get(b), 't': 4 - CUT.get(b, 0)}[kind]; pre = '' if kind == 'w' else '\\partial 4*%d ' % n
        if i == 0: pre += '\\clef %s ' % ('treble' if CL[h, b] == 'T' else 'bass')
        for j, e in enumerate(EV[h, b]):
            if e['k'] == 'R': o.append('R1'); continue
            if not inside(b, kind, e['pos']): continue
            if e['k'] == 'clef':
                if not (i == 0 and j == 0): o.append('\\clef ' + ('treble' if e['c'] == 'T' else 'bass'))
                continue
            if e['k'] == 'ag': x, y = re.fullmatch(r'(\\once\\shape.*? Slur )?(.*)', o[-1], re.S).groups(); o[-1] = (x or '') + '\\afterGrace 5/6 ' + y + ' { %s16[ %s] }' % tuple(nh(x, ids) + p for x, p in zip(e['id'], e['p'])); continue
            if e['k'] == 'r': o.append('r' + e['d']); continue
            P = [nh(x, ids) + p for x, p in zip(e['id'], e['p'])]; s = (P[0] if len(P) == 1 else '<' + ' '.join(P) + '>') + e['d']; m = e['m']
            if '~' in m: s += '~'
            if '`' in m: s += '-.'
            if 'T' in m: s += '\\startTrillSpan' if e['d'] == '1' else '\\trill'
            s = SH.get((b, e['pos']), '') + s + on.get((b, e['pos']), ''); o.append(s)
        if b in (26, 71) and h == 0 and i and its[i - 1][0] == b - 1: o[0] += '\\stopTrillSpan'
        out.append(pre + ' '.join(o))
    return out
HEAD = r'''\version "2.24.0"
#(set-global-staff-size 20)
\paper { indent = 0 line-width = %s\mm ragged-right = ##t print-page-number = ##f %s
 oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f }
\header { tagline = ##f }
'''
def lily(its, ids=True, mid=False):
    bars = [b for b, _ in its]; R, L = hand(0, its, ids), hand(1, its, ids); r = []
    for i, (b, kind) in enumerate(its):
        nx = bars[i + 1] if i + 1 < len(bars) else None
        bl = '' if kind == 'h' else ':|.' if b == 73 or (b == 28 and nx is None) else ':..:' if b == 28 else '|'
        tm = '\\textMark \\markup{\\bold "Allegro"} ' if b == 1 else ('\\textMark \\markup{\\tiny "%d"} ' % b) if mid else ''
        r.append(('\\bar ".|:" ' if b == 29 and i == 0 else '') + tm + R[i] + ' \\bar "%s"' % bl)
    J = lambda x: '\n '.join(x); ts = ('' if bars[0] == 1 else '\\omit Staff.TimeSignature ') + '\\time 4/4'
    end = '' if bars[-1] not in (25, 70) else ''
    return r'''\score { \new PianoStaff <<
 \new Staff = "R" { %s %s }
 \new Staff = "L" { %s %s }
>> \layout { \context { \Score \override SpacingSpanner.base-shortest-duration = #(ly:make-moment 1/24)
  \override BarNumber.break-visibility = ##(#f #f #f) \override BarLine.output-attributes = #'((class . "bl")) }
  \context { \Staff \override StaffSymbol.output-attributes = #'((class . "st")) }
  \context { \PianoStaff \override StaffGrouper.staff-staff-spacing.basic-distance = #11 \override StaffGrouper.staff-staff-spacing.minimum-distance = #10.5 } } %s }
''' % (ts, J(r), ts, J(L), '\\midi { \\tempo 4 = 60 }' if mid else '')
def B(a, b): return SORDER[SORDER.index(a):SORDER.index(b) + 1]
def chunk(x, n):      # n printed bars a line; a bar's two parts stay together
    out, c = [], 0
    for b in x:
        if b in BASE and out and out[-1][-1] == BASE[b]: out[-1].append(b); continue
        if c % n == 0: out.append([])
        out[-1].append(b); c += 1
    return out
# piece, first, last, section, bars a line (wide), bars a line (phone)
ROWS = [(1, 4, 'A', 2, 1), (5, 8, 'A', 2, 1), (9, 12, 'A', 2, 1), (13, 17, 'B', [13, 15, 17], 1), (18, 21, 'B', 2, 1), (22, 26, 'B', [22, 24], 1), (226, 28, 'B', 3, 1),
 (29, 32, 'C', 2, 1), (33, 36, 'C', 2, 1), (37, 41, 'C', [37, 39, 41], 1), (42, 45, 'A2', 2, 1), (46, 49, 'A2', 2, 1), (50, 53, 'A2', 2, 1), (54, 57, 'A2', 2, 1),
 (58, 62, 'B2', [58, 60, 62], 1), (63, 66, 'B2', 2, 1), (67, 71, 'B2', [67, 69], 1), (271, 73, 'B2', 3, 1)]
def lines(x, w, narrow=False):
    if isinstance(w, int): L = chunk(x, w)
    else:
        L = []
        for b in x:
            if b in w: L.append([])
            L[-1].append(b)
    if len(L) > 1 and L[-1][0] in CUT and len(L[-1]) == 1: x = L.pop(); L[-1] = L[-1] + x      # the one beat of the cut bar does not stand alone
    return L
P = [(f'p{i + 1}', a, z, s, lines(B(a, z), w), lines(B(a, z), n)) for i, (a, z, s, w, n) in enumerate(ROWS)]
JOINS = [B(x[2], y[1]) if x[2] not in TAIL else [x[2] - 1, x[2], TAIL[x[2]]] for x, y in zip(P, P[1:])]
def run(name, src, *a): open(f'{OUT}/{name}.ly', 'w').write(src); return subprocess.run([LP, *a, '-dno-point-and-click', '-o', f'{OUT}/{name}', f'{OUT}/{name}.ly'], capture_output=True, text=True)
def render(name, bars):
    r = run(name, HEAD % (900, 'page-breaking = #ly:one-line-breaking') + lily(items(bars)), '-dbackend=svg', '-dcrop')
    er = [x for x in r.stderr.splitlines() if 'error' in x.lower() or ('warning' in x.lower() and not re.search('cropped|run off the page|unsupported formats', x))]
    if r.returncode or er: print(name, r.returncode, '\n'.join(er)[:500])
    s = open(f'{OUT}/{name}.cropped.svg').read(); open(f'{OUT}/svg/{name}.svg', 'w').write(s[s.index('<svg'):])
if __name__ == '__main__':
    meta, jobs = {}, []
    assert sum((B(x[1], x[2]) for x in P), []) == SORDER
    for pid, a, z, sec, w, n in P:
        assert sum(w, []) == B(a, z) == sum(n, []), pid
        for k, L in (('w', w), ('n', n)): meta[f'{pid}-{k}'] = [[f'{pid}-{k}-{i}', bs] for i, bs in enumerate(L)]; jobs += meta[f'{pid}-{k}']
    for k, bs in enumerate(JOINS): meta[f'j{k}'] = [[f'j{k}', bs]]; jobs += meta[f'j{k}']
    for k, bs in PICS.items(): meta[f'c-{k}'] = [[f'c-{k}', bs]]; jobs += meta[f'c-{k}']
    json.dump(meta, open(OUT + '/meta.json', 'w')); json.dump(heads, open(OUT + '/heads.json', 'w'))
    if 'full' not in sys.argv:
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda j: render(*j), jobs))
    r = run('full', (HEAD % (185, '')).replace('ragged-right = ##t', 'ragged-right = ##f') + lily([(b, 'w') for b in ORDER], ids=False, mid=True), '--png', '-dresolution=130'); print(len(heads), 'heads;', r.stderr[-600:])
