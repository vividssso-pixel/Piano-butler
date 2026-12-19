#!/usr/bin/env python3
"""score.py -> eng/svg/<line>.svg (an id on every notehead), eng/meta.json, eng/heads.json, eng/full*.png + full.midi (check)."""
import json, os, re, subprocess, sys, fractions
from concurrent.futures import ThreadPoolExecutor
from score import *
from content import PICS
import lilypond
Q = fractions.Fraction; LP = lilypond.executable(); OUT = 'eng'; os.makedirs(OUT + '/svg', exist_ok=True)
DUR = {'4': Q(1), '2': Q(2), '2.': Q(3)}; STEP = dict(c=0, d=2, e=4, f=5, g=7, a=9, b=11)
def midi(p):
    m = re.fullmatch(r"([a-g])(is|es)?([',]*)!?", p); return 48 + STEP[m[1]] + {'is': 1, 'es': -1, None: 0}[m[2]] + 12 * (m[3].count("'") - m[3].count(','))
NAME = lambda p: p[0].upper() + ('♯' if 'is' in p else '♭' if 'es' in p else '')
def parse(txt):
    ev, d = [], '4'
    for t in re.findall(r"<[^>]+>\S*|\S+", txt):
        if t == 'R': ev.append(dict(k='R')); continue
        m = re.fullmatch(r"(<[^>]+>|[a-g](?:is)?[',]*!?|r)(\d\.?)?(~?)", t); assert m, t
        d = m[2] or d; ev.append(dict(k='r' if m[1] == 'r' else 'n', p=m[1].strip('<>').split(), d=d, len=DUR[d], tie=m[3]))
    return ev
EV, heads = {}, []
for b in ORDER:      # v: t tune, c chord, l low, i inner; the right hand plays the tune (and the chords of 37-39, 76-78), the left hand everything else
    for v, txt in (('t', S[b][0]), ('l', S[b][3]), ('c', S[b][1]), ('i', INNER.get(b, ''))):
        evs = EV[v, b] = parse(txt); pos = Q(0); hand = 0 if v == 't' or (v == 'c' and b in (37, 76)) else 1
        for e in evs:
            if e['k'] == 'n':
                e['id'] = []
                for p in e['p']: e['id'].append(len(heads)); heads.append(dict(id=len(heads), hand=hand, bar=b, pos=float(pos), len=float(e['len']), midi=midi(p), name=NAME(p), v=v, tie=bool(e['tie'])))
            if e['k'] != 'R': pos += e['len']
        assert not evs or evs[0]['k'] == 'R' or pos == 3, (v, b, pos)
ALL = sorted({(n['bar'], n['pos']) for n in heads if n['v'] == 't'})
def nh(i): return '\\tweak output-attributes #\'((id . "h%d") (class . "nh")) ' % i
def items(bars):
    out = []
    for i, b in enumerate(bars):
        if b in BASE:
            if i and bars[i - 1] == BASE[b]: out[-1] = (BASE[b], 'w')
            else: out.append((BASE[b], 't'))
        else: out.append((b, 'h' if b in CUT else 'w'))
    return out
beats = lambda its: [(b, k) for b, kind in its for k in range(3) if not (kind == 'h' and k >= CUT[b]) and not (kind == 't' and k < CUT[b])]
def voice(v, its, ids, staff=None):
    """one voice over the printed bars. staff: the chord voice is printed on the staff its bar names, empty on the other."""
    out = []; on = {}; SH = {}        # slurs: where each starts and ends on this line
    pts = [(b, float(p)) for b, kind in its for p in [sum((e['len'] for e in EV['t', b][:j] if e['k'] != 'R'), Q(0)) for j, e in enumerate(EV['t', b]) if e['k'] == 'n'] if not (kind == 'h' and p >= CUT[b]) and not (kind == 't' and p < CUT[b])]
    if v == 't':
        for a, z in SLUR:
            x = [p for p in pts if a <= p <= z]
            if len(x) > 1:      # a slur that comes from, or goes on to, another line is drawn open on that side
                nx = next((q for q in ALL if q > x[-1]), z); l, r = x[0] > a, x[-1] < z and nx != z      # only the last note is on the next line: close it here
                sh = "\\shape #'((%s) (%s) (%s) (%s)) Slur " % ('-2.6 . 2.4' if l else '0 . 0', '-1.5 . 1.2' if l else '0 . 0', '1.5 . 1.2' if r else '0 . 0', '2.6 . 2.4' if r else '0 . 0') if l or r else ''
                if sh: SH[x[0]] = '\\once' + sh
                on[x[0]] = on.get(x[0], '') + '('; on[x[-1]] = ')' + on.get(x[-1], '')
    for i, (b, kind) in enumerate(its):
        evs = EV[v, b]; n = {'w': 3, 'h': CUT.get(b), 't': 3 - CUT.get(b, 0)}[kind]
        if not evs or (staff and S[b][2] != staff): out.append('s4*%d' % n); continue
        if evs[0]['k'] == 'R': out.append('\\once\\override MultiMeasureRest.staff-position=#6 R2.'); continue
        pos = 0; o = []
        for e in evs:
            L = int(e['len']); p0 = pos; pos += L
            if kind == 't' and p0 < CUT[b]: continue
            if kind == 'h' and p0 >= CUT[b]: continue
            over = kind == 'h' and pos > CUT[b]; sc = '*%d/%d' % (CUT[b] - p0, L) if over else ''
            if e['k'] == 'r': o.append({'t': "\\tweak staff-position #6 r", 'c': "\\tweak staff-position #%d r" % (2 if S[b][2] != 'T' else -9 if S[b][0][0] in 'ef' and S[b][0][1] in "'i" and "''" not in S[b][0] else -7 if S[b][0].startswith("a'2.") else -5), 'i': '\\tweak staff-position #4 r', 'l': 'r'}[v] + e['d'] + sc); continue
            P = [(nh(x) if ids else '') + q for x, q in zip(e['id'], e['p'])]
            s = (P[0] if len(P) == 1 else '<' + ' '.join(P) + '>') + e['d'] + sc
            nxt = i + 1 < len(its) and its[i + 1][0] == b + 1 and its[i + 1][1] != 't'
            if e['tie']: s += '~' if nxt else '\\laissezVibrer'
            if v == 't' and p0 == 0 and b > 1 and any(x['k'] == 'n' and x['tie'] for x in EV['t', b - 1]) and not (i and its[i - 1][0] == b - 1): s += '\\repeatTie'
            if v == 't': s += ''.join('-\\tweak height-limit #4 (' if c == '(' else c for c in on.get((b, float(p0)), '')); s = SH.get((b, float(p0)), '') + s
            o.append(s)
        if kind == 't' and not o: o = ['s4*%d' % n]
        out.append(' '.join(o))
    return out
def dyn(its, up):
    bt = beats(its); m = {}
    for p, t in (DYN_UP if up else DYN).items():
        if p in bt: m.setdefault(p, []).append(("-\\tweak extra-offset #'(-2.2 . -1.7) " if t == 'f' else '') + '\\' + t)
    if up:
        for k, a, z in HAIR:
            x = [p for p in bt if a <= p <= z]
            if len(x) > 1: m.setdefault(x[-1], []).insert(0, '\\!'); m.setdefault(x[0], []).append('\\' + k)
    return ' '.join('s4' + ''.join(m.get(p, [])) for p in bt)
HEAD = r'''\version "2.24.0"
#(set-global-staff-size 20)
\paper { indent = 0 line-width = %s\mm ragged-right = ##t print-page-number = ##f %s
 oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f }
\header { tagline = ##f }
'''
def lily(its, ids=True, mid=False):
    bars = [b for b, _ in its]; tune = voice('t', its, ids); r = []
    for i, (b, kind) in enumerate(its):
        part = '' if kind == 'w' else '\\partial 4*%d ' % (CUT[b] if kind == 'h' else 3 - CUT[b])
        tm = '\\textMark \\markup{\\bold "Lent et douloureux"} ' if b == 1 else ('\\textMark \\markup{\\tiny "%d"} ' % b) if mid else ''
        r.append(part + tm + tune[i] + ' \\bar "%s"' % ('' if kind == 'h' else '|.' if b == 78 else '|'))
    J = lambda x: '\n '.join(x); ts = ('' if bars[0] == 1 else '\\omit Staff.TimeSignature ') + '\\key d \\major \\time 3/4'; one = len(its) == 1 and its[0][1] != 'w'
    pt = lambda x: [('\\partial 4*%d ' % (CUT[b] if k == 'h' else 3 - CUT[b]) if k != 'w' else '') + y for (b, k), y in zip(its, x)]
    return r'''\score { \new PianoStaff <<
 \new Dynamics { %s }
 \new Staff = "R" << \clef treble %s \new Voice { \voiceOne \tieUp \slurUp %s } \new Voice { \voiceTwo %s } >>
 \new Dynamics { %s }
 \new Staff = "L" << \clef bass %s \new Voice { \voiceTwo %s } \new Voice { \voiceOne %s } \new Voice { \voiceFour \override NoteColumn.ignore-collision = ##t %s } >>
>> \layout { \context { \Score \override SpacingSpanner.base-shortest-duration = #(ly:make-moment 1/6) \override TextMark.padding = #3.2
  \override BarNumber.break-visibility = ##(#f #f #f) \override BarLine.output-attributes = #'((class . "bl")) \override Hairpin.to-barline = ##f }
  \context { \Staff \override StaffSymbol.output-attributes = #'((class . "st")) }
  \context { \PianoStaff \override StaffGrouper.staff-staff-spacing.basic-distance = #11.5 \override StaffGrouper.staff-staff-spacing.minimum-distance = #11 } } %s }
''' % (dyn(its, 1), ts, J(r), J(voice('c', its, ids, 'T')), dyn(its, 0), ts, J(voice('l', its, ids)), J(voice('c', its, ids, 'B')), J(voice('i', its, ids)), '\\midi { \\tempo 4 = 60 }' if mid else '')
def B(a, b): return SORDER[SORDER.index(a):SORDER.index(b) + 1]
def chunk(x, n):      # n printed bars a line; a bar's two parts stay together
    out, c = [], 0
    for b in x:
        if b in BASE and out and out[-1][-1] == BASE[b]: out[-1].append(b); continue
        if c % n == 0: out.append([])
        out[-1].append(b); c += 1
    return out
ROWS = [('p1', 1, 4, 4), ('p2', 5, 12, 4), ('p3', 13, 21, [4, 5]), ('p4', 22, 26, 5), ('p5', 226, 31, 6), ('p6', 231, 39, [5, 4])]
P = []
for o in (0, 39):
    for i, (pid, a, z, w) in enumerate(ROWS):
        x = B(a + o, z + o); w = [x[:w[0]], x[w[0]:]] if isinstance(w, list) else chunk(x, w); P.append((f'p{i + 1 + (6 if o else 0)}', x[0], x[-1], 'A' if i < 3 else 'B2' if o else 'B', w, chunk(x, 2)))
for i, t in ((5, 231), (11, 270)):      # the last piece on a phone: no bar alone on a line
    z = t - 200; P[i] = (*P[i][:5], [[t, z + 1, z + 2], [z + 3, z + 4], [z + 5, z + 6], [z + 7, z + 8]])
JOINS = [B(P[i][2], P[i + 1][1]) if P[i][2] not in TAIL else [P[i][2], TAIL[P[i][2]], P[i][2] + 1] for i in range(len(P) - 1)]
def run(name, src, *a): open(f'{OUT}/{name}.ly', 'w').write(src); return subprocess.run([LP, *a, '-dno-point-and-click', '-o', f'{OUT}/{name}', f'{OUT}/{name}.ly'], capture_output=True, text=True)
def render(name, bars):
    r = run(name, HEAD % (900, 'page-breaking = #ly:one-line-breaking') + lily(items(bars)), '-dbackend=svg', '-dcrop')
    er = [x for x in r.stderr.splitlines() if 'error' in x.lower() or ('warning' in x.lower() and not re.search('cropped|run off the page|unsupported formats', x))]
    if r.returncode or er: print(name, r.returncode, '\n'.join(er)[:500])
    s = open(f'{OUT}/{name}.cropped.svg').read(); open(f'{OUT}/svg/{name}.svg', 'w').write(s[s.index('<svg'):])
if __name__ == '__main__':
    meta, jobs = {}, []
    for pid, a, z, sec, w, n in P:
        assert sum(w, []) == B(a, z) == sum(n, []), pid
        for k, L in (('w', w), ('n', n)): meta[f'{pid}-{k}'] = [[f'{pid}-{k}-{i}', bs] for i, bs in enumerate(L)]; jobs += meta[f'{pid}-{k}']
    for k, bs in enumerate(JOINS): meta[f'j{k}'] = [[f'j{k}', bs]]; jobs += meta[f'j{k}']
    for k, bs in PICS.items(): meta[f'c-{k}'] = [[f'c-{k}', bs]]; jobs += meta[f'c-{k}']
    json.dump(meta, open(OUT + '/meta.json', 'w')); json.dump(heads, open(OUT + '/heads.json', 'w'))
    if 'full' not in sys.argv:
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda j: render(*j), jobs))
    r = run('full', (HEAD % (185, '')).replace('ragged-right = ##t', 'ragged-right = ##f') + lily([(b, 'w') for b in ORDER], ids=False, mid=True), '--png', '-dresolution=130'); print(len(heads), 'heads;', r.stderr[-400:])
