#!/usr/bin/env python3
"""score.py -> eng/svg/<line>.svg (an id on every notehead), eng/meta.json, eng/heads.json, eng/full*.png + full.midi (check).
From k485/engrave.py. New here: three voices on a staff, ties of single chord notes, a tied small note, tenuto, arpeggios, hairpins, the words over the staff, a note printed on the other hand's staff."""
import json, os, re, subprocess, sys, fractions
from concurrent.futures import ThreadPoolExecutor
from score import *
import lilypond
try: from content import PICS
except ImportError: PICS = {}
Q = fractions.Fraction; LP = str(lilypond.executable()); OUT = 'eng'; os.makedirs(OUT + '/svg', exist_ok=True)
DUR = {'32': Q(1, 8), '16': Q(1, 4), '8': Q(1, 2), '8.': Q(3, 4), '4': Q(1), '4.': Q(3, 2), '2': Q(2), '2.': Q(3), '1': Q(4)}; STEP = dict(c=0, d=2, e=4, f=5, g=7, a=9, b=11)
def midi(p):
    m = re.fullmatch(r"([a-g])(is|es|s)?([',]*)!?", p); return 48 + STEP[m[1]] + {'is': 1, 'es': -1, 's': -1, None: 0}[m[2]] + 12 * (m[3].count("'") - m[3].count(','))
NAME = lambda p: p[0].upper() + ('♯' if 'is' in p else '♭' if 's' in p[1:] else '')
def parse(txt):
    ev, d, tr = [], '4', False
    for t in re.findall(r"<[^>]+>\S*|\S+", txt):
        if t == 'R': ev.append(dict(k='R')); continue
        if t == '3{': tr = True; ev.append(dict(k='t{')); continue
        if t == '}': tr = False; ev.append(dict(k='t}')); continue
        if re.fullmatch('clef[TB]', t): ev.append(dict(k='clef', c=t[4])); continue
        if t in ('U', 'D', 'N'): ev.append(dict(k='stem', c=t)); continue
        m = re.fullmatch(r'(ag|g|q|jS|c):(.+)', t)
        if m: ev.append(dict(k=m[1], p=m[2].split('+'))); continue
        m = re.fullmatch(r"(<[^>]+>|[a-g](?:is|es|s)?[',]*!?|r|s)(\d+\.?)?([()~`^T&nP\-ALWH]*)", t); assert m, t
        d = m[2] or d; ev.append(dict(k=m[1] if m[1] in 'rs' else 'n', p=[x.rstrip('~') for x in m[1].strip('<>').split()], t=[x.endswith('~') for x in m[1].strip('<>').split()], d=d, len=DUR[d] * (Q(2, 3) if tr else 1), m=m[3]))
    return ev
SMALL = ('g', 'q', 'jS', 'c')      # small notes before the beat's note, played ON the beat
EV, heads, SLUR, CL = {}, [], {h: [] for h in range(6)}, {}      # voices: 0 right, 1 left, 2 right below, 3 left below
for v in range(6):
    op = None; cl = 'T'
    for b in ORDER:
        x = S[b][v % 2].split(' | '); src = x[v // 2] if v // 2 < len(x) else 's2.'
        evs = EV[v, b] = parse(src); pos = Q(0)
        if v < 2: CL[v, b] = evs[0]['c'] if evs[0]['k'] == 'clef' else cl
        for i, e in enumerate(evs):
            e['pos'] = pos
            if e['k'] == 'clef': cl = e['c']
            if e['k'] in ('n', 'ag') + SMALL:
                e['id'] = []; n = len(e['p'])
                for k, p in enumerate(e['p']):
                    off, L = Q(0), e.get('len')
                    if e['k'] in SMALL:
                        nx = evs[i + 1]; L = Q(1, 4) if e['k'] == 'c' else Q(1, 2) if e['k'] == 'q' else Q(1, 8) if e['k'] == 'jS' or nx['len'] < 1 or n > 1 else Q(1, 4); off = k * L; nx['late'] = n * L
                    if e['k'] == 'ag': off = Q(4) - Q(n - k, 6) - pos; L = Q(1, 6)
                    if e['k'] == 'n' and e.get('late'): off = e['late']; L = e['len'] - off
                    e['id'].append(len(heads)); heads.append(dict(id=len(heads), hand=0 if (b, v) in RIGHT else v % 2, v=v, tie='~' in e.get('m', '') or (e['k'] == 'n' and e['t'][k]) or e['k'] == 'c', bar=b, pos=float(pos + off), col=float(pos), len=float(L), midi=midi(p), name=NAME(p), k=e['k'], marks=e.get('m', '')))
            for c in e.get('m', ''):
                if c == ')': assert op, (v, b); SLUR[v].append((op, (b, pos))); op = None
            for c in e.get('m', ''):
                if c == '(': assert op is None, (v, b); op = (b, pos)
            if e['k'] in 'nrs': pos += e['len']
        assert evs[-1]['k'] == 'R' or pos == 3, (v, b, pos)
    assert op is None, (v, op)
NOTES = {v: [(b, e['pos']) for b in ORDER for e in EV[v, b] if e['k'] == 'n'] for v in range(6)}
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
TWO = lambda h, b: ' | ' in S[b][h]
def lead(v, b):      # the small notes a bar starts with, as a length
    e = next((e for e in EV.get((v, b), []) if e['k'] != 'clef'), None); return e and e['k'] in SMALL and ('8' if e['k'] in 'qc' else '16*%d' % len(e['id'])) or ''
def pad(b, v=None): return next(('\\grace s%s ' % x for x in (lead(u, b) for u in range(6)) if x), '') if v is None or not lead(v, b) else ''      # every other line waits for them, or the clef and key at the front go out of order
def hand(v, its, ids):
    h = v % 2; pts = [(b, e['pos']) for b, kind in its for e in EV[v, b] if e['k'] == 'n' and inside(b, kind, e['pos'])]; on, SH = {}, {}
    for a, z in SLUR[v]:
        x = [p for p in pts if a <= p <= z]
        if len(x) < 2: continue
        nx = next((q for q in NOTES[v] if q > x[-1]), z); l, r = x[0] > a, x[-1] < z and nx != z      # a slur that comes from, or goes on to, another line is open on that side
        if l or r: SH[x[0]] = "\\once\\shape #'((%s) (%s) (%s) (%s)) Slur " % ('-2.2 . 1.6' if l else '0 . 0', '-1.2 . 1' if l else '0 . 0', '1.2 . 1' if r else '0 . 0', '2.2 . 1.6' if r else '0 . 0')
        on[x[0]] = on.get(x[0], '') + '('; on[x[-1]] = ')' + on.get(x[-1], '')
    out = []; prevtwo = None; trill = False
    for i, (b, kind) in enumerate(its):
        o = []; st = ''; n = {'w': 3, 'h': CUT.get(b), 't': 3 - CUT.get(b, 0)}[kind]; pre = '' if kind == 'w' else '\\partial 4*%d ' % n
        if i == 0 and v < 2: pre += '\\clef %s ' % ('treble' if CL[h, b] == 'T' else 'bass')
        tw = TWO(h, b)
        if v < 2 and tw != prevtwo: pre += '\\voiceOne ' if tw else '\\oneVoice '
        prevtwo = tw
        if kind != 't': pre += pad(b, v)
        if v > 1 and S[b][h].count(' | ') < v // 2: out.append(pre + 's1*%d/4' % n); continue
        for j, e in enumerate(EV[v, b]):
            if e['k'] == 'R': o.append('R2.'); continue
            if e['k'] == 'stem': st = {'U': '\\once\\stemUp ', 'D': '\\once\\stemDown ', 'N': ''}[e['c']]; continue
            if not inside(b, kind, e['pos']): continue
            if e['k'] == 'clef':
                if not (i == 0 and j == 0): o.append('\\clef ' + ('treble' if e['c'] == 'T' else 'bass'))
                continue
            if e['k'] == 't{': o.append('\\tuplet 3/2 {'); continue
            if e['k'] == 't}': o.append('}'); continue
            if e['k'] == 'ag': x, y = re.fullmatch(r'(\\once\\shape.*? Slur )?(.*)', o[-1], re.S).groups(); o[-1] = (x or '') + '\\afterGrace 7/8 ' + y + ' { %s16[ %s] }' % tuple(nh(x, ids) + p for x, p in zip(e['id'], e['p'])); continue
            if e['k'] in SMALL:
                if e['k'] == 'c': o.append('\\acciaccatura { ' + nh(e['id'][0], ids) + e['p'][0] + '8~ }'); continue
                ns = [nh(x, ids) + p + ('8' if e['k'] in 'qc' else '16') for x, p in zip(e['id'], e['p'])]
                o.append(('\\appoggiatura' if e['k'] in ('q', 'jS') else '\\grace') + ' { %s }' % (ns[0] if len(ns) == 1 else ns[0] + '[ ' + ' '.join(ns[1:]) + ']')); continue
            if e['k'] in 'rs': o.append(e['k'] + e['d']); continue
            P = [nh(x, ids) + p + ('~' if t else '') for x, p, t in zip(e['id'], e['p'], e['t'])]; s = (P[0] if len(P) == 1 else '<' + ' '.join(P) + '>') + e['d']; m = e['m']
            if '~' in m: s += '~'
            if 'H' in m: s = 's32 ' + s.replace('>4', '>4*7/8')      # stands (and sounds) just after the held chord, as printed
            if 'W' in m: s = '\\set tieWaitForNote = ##t ' + s
            if 'L' in m: s += '\\laissezVibrer'
            if 'A' in m: s += '\\arpeggio'
            if '-' in m: s += '-- '
            if '`' in m: s += '-!'
            if '^' in m: s += '-.'
            if '&' in m: s += '^\\turn'
            if 'n' in m: s += '^\\markup\\override #\'(baseline-skip . 1.4) \\center-column{\\fontsize #-5 \\natural \\musicglyph "scripts.turn"}'
            if 'P' in m: s += '^\\prall'
            if 'T' in m: s += '\\startTrillSpan'; trill = True
            elif trill: s += '\\stopTrillSpan'; trill = False
            s = st + SH.get((b, e['pos']), '') + s + on.get((b, e['pos']), ''); o.append(s)
        out.append(pre + ' '.join(o))
    return out
def dyn(its, D=DYN):
    r = []; op = False
    for b, kind in its:
        n = 3; at = sorted(p for (x, p) in D if x == b); cur = 0; o = []
        for p in at:
            if p > cur: o.append('s4*%s' % Q(p - cur).limit_denominator(24))
            nxt = min([q for q in at if q > p], default=n); t = D[b, p]; m = ''
            if '!' in t: m += '\\!' if op else ''; op = False
            w = t.strip('<>!')
            if w in ('p', 'f', 'pp', 'mf'): m += '\\' + w
            elif w[:1] == '/': m += '-\\markup{\\italic "%s"}' % w[1:]
            elif w: m += '-\\markup{%s "%s"}' % ('\\bold' if D is TXT else '\\italic', w)
            if '<' in t: m += '\\<'; op = True
            if '>' in t: m += '\\>'; op = True
            o.append('s4*%s' % Q(nxt - p).limit_denominator(24) + m); cur = nxt
        if cur < n: o.append('s4*%s' % Q(n - cur).limit_denominator(24))
        r.append((pad(b) if kind != 't' else '') + ' '.join(o))
    return r
HEAD = r'''\version "2.24.0"
#(set-global-staff-size 20)
\paper { indent = 0 line-width = %s\mm ragged-right = ##t print-page-number = ##f %s
 oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f }
\header { tagline = ##f }
'''
def lily(its, ids=True, mid=False):
    bars = [b for b, _ in its]; V = [hand(v, its, ids) for v in range(6)]
    for i, (b, kind) in enumerate(its):
        bl = '' if kind == 'h' else '|.' if b == LAST else ':|.' if b in REP_END else '|'
        tm = ('\\textMark \\markup{\\tiny "%d"} ' % b) if mid else ''
        V[0][i] = tm + V[0][i] + ' \\bar "%s"' % bl
    J = lambda x: '\n '.join(x); nt = '' if bars[0] == 1 else '\\with { \\omit TimeSignature }'; ts = '\\time 3/4'; key = '\\key ges \\major ' + (pad(bars[0]) if its[0][1] != 't' else '')
    sec = lambda v: ('\\new Voice { %s %s }' % ({2: '\\voiceTwo', 3: '\\voiceTwo', 4: '\\voiceFour', 5: '\\voiceFour'}[v], J(V[v]))) if any(S[b][v % 2].count(' | ') >= v // 2 for b in bars) else ''
    tx = '\\new Dynamics \\with { \\override VerticalAxisGroup.nonstaff-relatedstaff-spacing.padding = #1.2 } { %s }' % J(dyn(its, TXT)) if any(b in bars for b, _ in TXT) else ''
    dy = '\\new Dynamics { %s }' % J(dyn(its)) if any(b in bars for b, _ in DYN) else ''
    return r'''\score { \new PianoStaff \with { connectArpeggios = ##t } << %s
 \new Staff = "R" %s << { %s %s } \new Voice { %s } %s %s >>
 %s
 \new Staff = "L" %s << { %s %s } \new Voice { %s } %s %s >>
>> \layout { \context { \Score \override SpacingSpanner.base-shortest-duration = #(ly:make-moment 1/24)
  \override BarNumber.break-visibility = ##(#f #f #f) \override BarLine.output-attributes = #'((class . "bl")) \override TupletBracket.bracket-visibility = ##f }
  \context { \Staff \override StaffSymbol.output-attributes = #'((class . "st")) }
  \context { \PianoStaff \override StaffGrouper.staff-staff-spacing.basic-distance = #11 \override StaffGrouper.staff-staff-spacing.minimum-distance = #10.5 } } %s }
''' % (tx, nt, key, ts, J(V[0]), sec(2), sec(4), dy, nt, key, ts, J(V[1]), sec(3), sec(5), '\\midi { \\tempo 4 = 60 }' if mid else '')
def B(a, b): return SORDER[SORDER.index(a):SORDER.index(b) + 1]
def chunk(x, n):      # n printed bars a line; a bar's two parts stay together
    out, c = [], 0
    for b in x:
        if b in BASE and out and out[-1][-1] == BASE[b]: out[-1].append(b); continue
        if c % n == 0: out.append([])
        out[-1].append(b); c += 1
    return out
# piece, first, last, section, bars a line (wide), bars a line (phone)
ROWS = [(1, 4, 'I', [1], [1, 2, 3]), (5, 7, 'I', [5], [5, 6]), (8, 11, 'I', [8, 10], [8, 9, 10, 11]), (12, 13, 'II', [12], [12, 13]), (14, 16, 'II', [14], [14, 15, 16]), (17, 18, 'II', [17], [17, 18]), (19, 21, 'II', [19], [19, 20, 21]),
 (22, 23, 'II', [22], [22, 23]), (24, 27, 'II', [24, 26], [24, 25, 26, 27]), (28, 32, 'III', [28, 31], [28, 30, 31]), (33, 35, 'III', [33], [33, 34, 35]), (36, 39, 'III', [36], [36, 38])]
def lines(x, w):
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
    if r.returncode or er: print(name, bars, r.returncode, '\n'.join(er)[:300])
    s = open(f'{OUT}/{name}.cropped.svg').read(); open(f'{OUT}/svg/{name}.svg', 'w').write(s[s.index('<svg'):])
if __name__ == '__main__':
    meta, jobs = {}, []
    assert sum((B(x[1], x[2]) for x in P), []) == SORDER
    for pid, a, z, sec, w, n in P:
        assert sum(w, []) == B(a, z) == sum(n, []), pid
        for k, L in (('w', w), ('n', n)): meta[f'{pid}-{k}'] = [[f'{pid}-{k}-{i}', bs] for i, bs in enumerate(L)]; jobs += meta[f'{pid}-{k}']
    for k, bs in enumerate(JOINS): meta[f'j{k}'] = [[f'j{k}-{i}', x] for i, x in enumerate(lines(bs, 1))]; jobs += meta[f'j{k}']
    for k, bs in PICS.items(): meta[f'c-{k}'] = [[f'c-{k}', bs]]; jobs += meta[f'c-{k}']
    json.dump(meta, open(OUT + '/meta.json', 'w')); json.dump(heads, open(OUT + '/heads.json', 'w'))
    if 'full' not in sys.argv:
        with ThreadPoolExecutor(2) as ex: list(ex.map(lambda j: render(*j), jobs))
    r = run('full', (HEAD % (185, '')).replace('ragged-right = ##t', 'ragged-right = ##f') + lily([(b, 'w') for b in ORDER], ids=False, mid=True), '--png', '-dresolution=130'); print(len(heads), 'heads;', r.stderr[-1500:])
