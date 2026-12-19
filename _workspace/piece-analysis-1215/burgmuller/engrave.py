#!/usr/bin/env python3
"""score.py -> eng/<piece>-<w|n>-<line>.svg (our engraving; ids on every notehead and bar line), eng/meta.json, notes.json, full.ly + MIDI check."""
import json, os, re, subprocess, sys, fractions
from score import *
import lilypond
F = fractions.Fraction
LP = lilypond.executable()
OUT = 'eng'; os.makedirs(OUT, exist_ok=True)
DUR = {'16': F(1, 4), '8': F(1, 2), '4': F(1), '4.': F(3, 2), '2': F(2)}
STEP = dict(c=0, d=2, e=4, f=5, g=7, a=9, b=11)
def midi(p):
    m = re.fullmatch(r"([a-g])(is|es)?([',]*)", p); v = 48 + STEP[m[1]] + {'is': 1, 'es': -1, None: 0}[m[2]]
    return v + 12 * (m[3].count("'") - m[3].count(','))
NAME = lambda p: p[0].upper() + ('♯' if 'is' in p else '')
# heads: one per printed notehead; ids h0...
heads, hid = [], {}
for h, S in ((0, RH), (1, LH)):
    for b in range(1, NBARS + 1):
        pos = F(0)
        for ei, (ps, d, mk) in enumerate(S[b]):
            if ps not in ('r', 'R'):
                for k, p in enumerate(ps.split()):
                    hid[h, b, ei, k] = len(heads)
                    heads.append(dict(id=len(heads), hand=h, bar=b, pos=float(pos), len=float(DUR[d]), midi=midi(p), name=NAME(p), marks=mk))
            pos += DUR[d]
        assert pos == 2, (h, b, pos)
def ev(h, b, ei, e, ids=True, ctx=None):
    ps, d, mk = e
    if ps == 'R': return 'R2'
    if ps == 'r': return 'r' + d
    P = ps.split()
    tw = lambda k: ('\\tweak output-attributes #\'((id . "h%d") (class . "nh")) ' % hid[h, b, ei, k]) if ids else ''
    s = tw(0) + P[0] + d if len(P) == 1 else '<' + ' '.join(tw(k) + p for k, p in enumerate(P)) + '>' + d
    if '(' in mk: s += '('
    if ')' in mk: s += ')'
    if '~' in mk: s += '~' if (ctx is None or b + 1 in ctx) else '\\laissezVibrer'
    if '.' in mk: s += '\\staccato'
    if '^' in mk: s += '\\staccatissimo'
    if '>' in mk: s += '\\accentm'
    if 'F' in mk: s += '\\fermata'
    f = re.findall(r'\d', mk)
    if len(f) == 1: s += ('^' if h == 0 or b < 17 or b > 19 else '_') + '-' .replace('-', '') + '\\markup\\fontsize #-5 \\number "%s"' % f[0]
    if len(f) == 3: s = s.replace('>4', '>4') + ' _\\markup\\fontsize #-5 \\number "5 2 1"'
    return s
HEAD = r'''\version "2.24.0"
#(set-global-staff-size 20)
\paper { indent = 0 line-width = %s\mm ragged-right = ##t print-page-number = ##f page-breaking = #ly:one-line-breaking
 oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f }
\header { tagline = ##f }
accentm = _\accent
'''
def barline(b, nxt, last):
    a = b in REP_END; s = (nxt in REP_START) if nxt else False
    if b == NBARS: return '|.'
    if a and s: return ':|.|:'
    if a: return ':|.'
    if s: return '.|:' if b != 11 else '.|:'
    return '|'
def lily(bars, ids=True, first=True, mid=False):
    r, l, d = [], [], []
    for i, b in enumerate(bars):
        pre = ''
        if b in VOLTA: pre += '\\set Score.repeatCommands = #\'((volta "%s")) ' % VOLTA[b]
        elif b - 1 in VOLTA and i: pre += '\\set Score.repeatCommands = #\'((volta #f)) '
        if b in (11, 28) and i: pre = '\\set Score.repeatCommands = #\'((volta #f) (volta "%s")) ' % VOLTA[b]
        rr, ll = list(RH[b]), list(LH[b])
        rs = '\x01'.join(ev(0, b, k, e, ids, bars) for k, e in enumerate(rr)); ls = '\x01'.join(ev(1, b, k, e, ids, bars) for k, e in enumerate(ll))
        if i == 0 and b in (9, 26): q = rs.split('\x01'); q[0] = re.sub(r"(8)", r"\1\\repeatTie", q[0][::-1].replace('8', '\x028', 1)[::-1].replace('\x028'[::-1], '8') if False else re.sub(r"''8", "''8\\\\repeatTie", q[0])) if False else q[0].replace("''8", "''8\\repeatTie"); rs = '\x01'.join(q)
        def beams(evs, txt):
            out, k = txt.split('\x01'), 0
            while k < len(evs):
                if evs[k][0] in ('r', 'R'): k += 1; continue
                j = k
                while j + 1 < len(evs) and evs[j + 1][1] == evs[k][1] and evs[j + 1][0] != 'r': j += 1
                if evs[k][0] not in ('r', 'R') and evs[k][1] in ('16', '8') and j > k: out[k] += '['; out[j] += ']'
                k = j + 1
            return ' '.join(out)
        top1 = [t for t in TEXT.get(b, []) if t[0] == 'top' and b != 1]
        if top1: q = rs.split('\x01'); q[0] += '^\\markup{ %s }' % ({'tempo': '\\bold "%s"', 'itb': '\\bold\\italic "%s"'}[top1[0][2]] % top1[0][1]); rs = '\x01'.join(q)
        rs, ls = beams(rr, rs), beams(ll, ls)
        tops = [t for t in TEXT.get(b, []) if t[0] == 'top']
        if tops and b == 1: rs = '\\textMark \\markup{\\bold "Allegro scherzando (♩ = 152)"} ' + rs
        # (words over a first note are added before the beams, below)
        low = [t for t in TEXT.get(b, []) if t[0] == 'low']
        if low: ls = re.sub(r'(>4\S*)', r'\1\\p', ls, count=1)
        nxt = bars[i + 1] if i + 1 < len(bars) else (b + 1 if b < NBARS else None)
        bl = barline(b, nxt, i == len(bars) - 1)
        if i == len(bars) - 1 and bl == '.|:': bl = '|'
        endv = ' \\set Score.repeatCommands = #\'((volta #f))' if i == len(bars) - 1 and b in VOLTA else ''
        clef = ''
        if b == 17: clef = '\\clef treble '
        if b == 20 and i: clef = '\\clef bass '
        if i == 0: clef = '\\clef %s ' % ('treble' if 17 <= b <= 19 else 'bass')
        g33 = ''
        r.append(pre + g33 + rs + endv + ' \\bar "%s"' % bl); l.append(clef + g33 + ls)
        # the middle line of words: quaver grid
        m = {}
        for t in TEXT.get(b, []):
            k = {'mid': 0, 'mid2': 1, 'mid4': 2}.get(t[0])
            if k is None: continue
            m[k] = '\\markup{\\dynamic %s}' % t[1] if t[2][:3] == 'dyn' else '\\markup{\\italic\\fontsize #-.5 "%s"}' % t[1]
        d.append(g33 + ' '.join('s8' + (('-\\tweak X-offset #%s -' % ('1.9' if b == 33 else '-3.6') if any(t[2] == 'dynL' for t in TEXT.get(b, [])) else '-') + m[k] if k in m else '') for k in range(4)))
    ts = '\\time 2/4' if bars[0] == 1 else '\\omit Staff.TimeSignature \\time 2/4'
    start = '\\bar ".|:" ' if bars[0] in REP_START else ''
    return r'''\score { \new PianoStaff <<
 \new Staff = "R" { \autoBeamOff \numericTimeSignature \clef treble %s %s%s }
 \new Dynamics { \override TextScript.outside-staff-priority = ##f \override TextScript.self-alignment-X = #-1 \override TextScript.X-offset = #-0.6 %s }
 \new Staff = "L" { \autoBeamOff \numericTimeSignature %s %s }
>> \layout { \context { \Score \override SpacingSpanner.base-shortest-duration = #(ly:make-moment 1/14)
  \override VoltaBracket.font-size = #1 \override BarNumber.break-visibility = ##(#f #f #f) \override BarLine.output-attributes = #'((class . "bl")) }
  \context { \Staff \override StaffSymbol.output-attributes = #'((class . "st")) }
  \context { \PianoStaff \override StaffGrouper.staff-staff-spacing.basic-distance = #12.5 \override StaffGrouper.staff-staff-spacing.minimum-distance = #12 } } %s }
''' % (ts, start, ' '.join(r), ' '.join(d), ts, ' '.join(l), '\\midi { \\tempo 4 = 60 }' if mid else '')
PIECES = [('p1', [1, 6]), ('p2', [7, 11]), ('p3', [12, 15]), ('p4', [16, 19]), ('p5', [20, 23]), ('p6', [24, 28]), ('p7', [28, 31]), ('p8', [32, 33])]
JOINS = [[6, 7], [11, 12], [15, 16], [19, 20], [23, 24], [26, 28], [31, 32]]
def lines(a, b, w):
    B = list(range(a, b + 1))
    if w == 'w': return [B]
    if (a, b) == (1, 6): return [[1, 2], [3, 4], [5, 6]]
    if (a, b) == (7, 11): return [[7, 8], [9, 10], [11]]
    return [B[i:i + 2] for i in range(0, len(B), 2)]
def render(name, bars):
    p = f'{OUT}/{name}.ly'; open(p, 'w').write(HEAD % 600 + lily(bars))
    r = subprocess.run([LP, '-dbackend=svg', '-dcrop', '-dno-point-and-click', '-o', f'{OUT}/{name}', p], capture_output=True, text=True)
    er = [x for x in r.stderr.splitlines() if 'error' in x.lower() or ('warning' in x.lower() and 'cropped' not in x)]
    if r.returncode or er: print(name, r.returncode, '\n'.join(er)[:800])
    s = open(f'{OUT}/{name}.cropped.svg').read(); s = s[s.index('<svg'):]
    os.makedirs(OUT + '/svg', exist_ok=True); open(f'{OUT}/svg/{name}.svg', 'w').write(s); return s
if __name__ == '__main__':
    meta = {}
    for pid, (a, b) in PIECES:
        for w in 'wn':
            meta[f'{pid}-{w}'] = []
            for i, B in enumerate(lines(a, b, w)):
                n = f'{pid}-{w}-{i}'; render(n, B); meta[f'{pid}-{w}'].append([n, B])
    for k, B in enumerate(JOINS): n = f'j{k}'; render(n, B); meta[n] = [[n, B]]
    for n, B in (('c-royal2a', [18, 19]), ('c-royal2b', [20, 21])): render(n, B)                # the score strip of the second royal clip
    json.dump(meta, open(OUT + '/meta.json', 'w')); json.dump(heads, open(OUT + '/heads.json', 'w'))
    open(OUT + '/full.ly', 'w').write((HEAD % 175).replace('page-breaking = #ly:one-line-breaking', '') + lily(list(range(1, 34)), ids=False, mid=True))
    r = subprocess.run([LP, '--png', '-dresolution=130', '-dno-point-and-click', '-o', OUT + '/full', OUT + '/full.ly'], capture_output=True, text=True); print(r.stderr[-600:])
