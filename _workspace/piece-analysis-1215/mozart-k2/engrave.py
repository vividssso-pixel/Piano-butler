#!/usr/bin/env python3
"""score.py -> eng/svg/<line>.svg (an id on every notehead), eng/meta.json, eng/heads.json, eng/full.png + full.midi (check)."""
import json, os, re, subprocess, fractions
from concurrent.futures import ThreadPoolExecutor
from score import *
from content import PICS
import lilypond
Q = fractions.Fraction; LP = lilypond.executable(); OUT = 'eng'; os.makedirs(OUT + '/svg', exist_ok=True)
DUR = {'8': Q(1, 2), '4': Q(1), '2': Q(2), '2.': Q(3)}; STEP = dict(c=0, d=2, e=4, f=5, g=7, a=9, b=11)
def midi(p):
    m = re.fullmatch(r"([a-g])(is|es)?([',]*)", p); return 48 + STEP[m[1]] + {'is': 1, 'es': -1, None: 0}[m[2]] + 12 * (m[3].count("'") - m[3].count(','))
NAME = lambda p: p[0].upper() + ('♯' if 'is' in p else '♭' if 'es' in p else '')
EV, heads = {}, []
for h, S in ((0, RH), (1, LH)):
    for b in ORDER:
        pos, d, tr, evs = Q(0), None, 0, []
        for t in S[b].split():
            if t == 't': tr = 3; continue
            m = re.fullmatch(r"([a-g](?:is|es)?[',]*)(\d\.?)?([()F]*)", t); assert m, t
            d = m[2] or d; ln = DUR[d] * (Q(2, 3) if tr else 1)
            evs.append(dict(p=m[1], d=d, m=m[3], id=len(heads), tr=tr)); heads.append(dict(id=len(heads), hand=h, bar=b, pos=float(pos), len=float(ln), midi=midi(m[1]), name=NAME(m[1]), marks=m[3]))
            pos += ln; tr = max(0, tr - 1)
        EV[h, b] = evs; assert pos == 3, (h, b, pos)
def hand(h, b, ids):
    out = []; evs = EV[h, b]; q = [i for i, e in enumerate(evs) if e['d'] == '8']
    for i, e in enumerate(evs):
        s = ('\\tweak output-attributes #\'((id . "h%d") (class . "nh")) ' % e['id'] if ids else '') + e['p'] + e['d']
        if q and i == q[0]: s += '['
        if q and i == q[-1]: s += ']'
        s += ''.join({'(': '(', ')': ')', 'F': '\\fermata'}[c] for c in e['m'])
        if e['tr'] == 3: s = '\\tuplet 3/2 { ' + s
        if e['tr'] == 1: s += ' }'
        out.append(s)
    return ("\\shape #'((0 . .9) (.2 . 2.1) (0 . 1.9) (0 . .5)) Slur " if (h, b) == (0, 9) else '') + ' '.join(out)      # bar 9: clear of the flat
HEAD = r'''\version "2.24.0"
#(set-global-staff-size 20)
\paper { indent = 0 line-width = %s\mm ragged-right = ##t print-page-number = ##f %s
 oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f }
\header { tagline = ##f }
'''
def lily(bars, ids=True, mid=False):
    bl = lambda b: '|.' if b == 24 else ':|.' if b in REP_END else '|'
    r = '\n '.join(('\\textMark \\markup{\\tiny "%d"} ' % b if mid else '') + hand(0, b, ids) + ' \\bar "%s"' % bl(b) for b in bars); l = '\n '.join(hand(1, b, ids) for b in bars)
    ts = ('' if bars[0] == 1 else '\\omit Staff.TimeSignature ') + '\\key f \\major \\time 3/4'
    return r'''\score { \new PianoStaff <<
 \new Staff = "R" { \autoBeamOff \numericTimeSignature \clef treble %s %s }
 \new Staff = "L" { \autoBeamOff \numericTimeSignature \clef bass %s %s }
>> \layout { \context { \Score \override SpacingSpanner.base-shortest-duration = #(ly:make-moment 1/12) \override TupletNumber.font-size = #1 \override TupletBracket.bracket-visibility = ##f
  \override BarNumber.break-visibility = ##(#f #f #f) \override BarLine.output-attributes = #'((class . "bl")) }
  \context { \Staff \override StaffSymbol.output-attributes = #'((class . "st")) }
  \context { \PianoStaff \override StaffGrouper.staff-staff-spacing.basic-distance = #11 \override StaffGrouper.staff-staff-spacing.minimum-distance = #10.5 } } %s }
''' % (ts, r, ts, l, '\\midi { \\tempo 4 = 60 }' if mid else '')
B = lambda a, z: list(range(a, z + 1))
P = [('p1', 1, 4, 'A'), ('p2', 5, 8, 'A'), ('p3', 9, 12, 'B'), ('p4', 13, 16, 'B'), ('p5', 17, 20, 'A2'), ('p6', 21, 24, 'A2')]
JOINS = [[P[i][2], P[i + 1][1]] for i in range(5)]
def run(name, src, *a): open(f'{OUT}/{name}.ly', 'w').write(src); return subprocess.run([LP, *a, '-dno-point-and-click', '-o', f'{OUT}/{name}', f'{OUT}/{name}.ly'], capture_output=True, text=True)
def render(name, bars):
    r = run(name, HEAD % (900, 'page-breaking = #ly:one-line-breaking') + lily(bars), '-dbackend=svg', '-dcrop')
    er = [x for x in r.stderr.splitlines() if 'error' in x.lower() or ('warning' in x.lower() and not re.search('cropped|run off the page|unsupported formats', x))]
    if r.returncode or er: print(name, r.returncode, '\n'.join(er)[:500])
    s = open(f'{OUT}/{name}.cropped.svg').read(); open(f'{OUT}/svg/{name}.svg', 'w').write(s[s.index('<svg'):])
if __name__ == '__main__':
    meta, jobs = {}, []
    for pid, a, z, _ in P:
        for k, L in (('w', [B(a, z)]), ('n', [B(a, a + 1), B(a + 2, z)])):
            meta[f'{pid}-{k}'] = [[f'{pid}-{k}-{i}', bs] for i, bs in enumerate(L)]; jobs += meta[f'{pid}-{k}']
    for k, bs in enumerate(JOINS): meta[f'j{k}'] = [[f'j{k}', bs]]; jobs += meta[f'j{k}']
    for k, bs in PICS.items(): meta[f'c-{k}'] = [[f'c-{k}', bs]]; jobs += meta[f'c-{k}']       # the little score inside a word's card
    with ThreadPoolExecutor(6) as ex: list(ex.map(lambda j: render(*j), jobs))
    json.dump(meta, open(OUT + '/meta.json', 'w')); json.dump(heads, open(OUT + '/heads.json', 'w'))
    r = run('full', (HEAD % (185, '')).replace('ragged-right = ##t', 'ragged-right = ##f') + lily(ORDER, ids=False, mid=True), '--png', '-dresolution=150'); print(r.stderr[-300:])
