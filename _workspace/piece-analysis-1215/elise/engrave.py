#!/usr/bin/env python3
"""score.py -> eng/svg/<line>.svg (an id on every notehead), eng/meta.json, eng/heads.json, eng/full*.png + full.midi (check)."""
import json, os, re, subprocess, sys, fractions
from concurrent.futures import ThreadPoolExecutor
from score import *
import lilypond
Q = fractions.Fraction; LP = lilypond.executable(); OUT = 'eng'; os.makedirs(OUT + '/svg', exist_ok=True)
DUR = {'32': Q(1, 4), '16': Q(1, 2), '16.': Q(3, 4), '8': Q(1), '8.': Q(3, 2), '4': Q(2), '4.': Q(3)}
STEP = dict(c=0, d=2, e=4, f=5, g=7, a=9, b=11)
def midi(p):
    m = re.fullmatch(r"([a-g])(is|es)?([',]*)!?", p); return 48 + STEP[m[1]] + {'is': 1, 'es': -1, None: 0}[m[2]] + 12 * (m[3].count("'") - m[3].count(','))
NAME = lambda p: p[0].upper() + ('♯' if 'is' in p else '♭' if 'es' in p else '')
def parse(txt, trip):
    ev, d = [], '8'
    for t in re.findall(r"<[^>]+>\S*|\S+", txt):
        if t == ',': ev.append(dict(k='break')); continue
        if t.startswith('clef'): ev.append(dict(k='clef', c=t[4])); continue
        if t.startswith('g:'): ev.append(dict(k='grace', p=t[2:].split('+'))); continue
        if t.startswith('a:'): ev.append(dict(k='app', p=[t[2:]])); continue
        if t == 'R': ev.append(dict(k='R')); continue
        m = re.fullmatch(r"(<[^>]+>|[a-g](?:is|es)?[',]*!?|r)(\d+\.?)?([()&%{}]*)", t); assert m, t
        if m[2]: d = m[2]
        ln = DUR[d] * (Q(2, 3) if trip else 1)
        ev.append(dict(k='r' if m[1] == 'r' else 'n', p=m[1].strip('<>').split(), d=d, len=ln, m=m[3]))
    return ev
EV = {}; heads = []
for h in (0, 1):
    for b in ORDER:
        evs = EV[h, b] = parse(S[b][h], h == 0 and b in TRIP); pos = Q(0)
        for e in evs:
            if e['k'] in ('n', 'grace', 'app'):
                e['id'] = []
                for k, p in enumerate(e['p']):
                    off = {'grace': Q(-3, 10) + Q(3 * k, 20), 'app': Q(-3, 20)}.get(e['k'], Q(0)); L = Q(3, 20) if e['k'] != 'n' else e['len']
                    e['id'].append(len(heads)); heads.append(dict(id=len(heads), hand=h, bar=b, pos=float(pos + off), len=float(L), midi=midi(p), name=NAME(p), grace=e['k'] != 'n', marks=e.get('m', '')))
            if e['k'] in 'nr': pos += e['len']
        assert evs[0]['k'] == 'R' or pos == BL[b], (h, b, pos)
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
def part(evs, k, cut):
    """the events before the cut, or from it on; a slur over the cut becomes a half slur on each side"""
    pos, A, Z = Q(0), [], []
    for e in evs: (A if pos < Q(cut) else Z).append(dict(e)); pos += e['len'] if e['k'] in 'nr' else 0
    if sum('(' in e.get('m', '') for e in A) > sum(')' in e.get('m', '') for e in A):
        x = [e for e in A if '(' in e.get('m', '')][-1]; y = [e for e in Z if ')' in e.get('m', '')][0]; x['m'] = x['m'].replace('(', '{'); y['m'] = y['m'].replace(')', '}')
    assert sum((e['len'] for e in A if e['k'] in 'nr'), Q(0)) == Q(cut) and not any(c in e.get('m', '') for e in evs for c in '&%')
    return A if k == 'h' else Z
def hand(h, b, kind, its, i, ids):
    """one bar (or a part of it) of one hand -> LilyPond; clef changes, beams as in the table"""
    evs = EV[h, b]; nxt = kind != 'h' and i + 1 < len(its) and its[i + 1][0] == ORDER[(ORDER.index(b) + 1) % len(ORDER)]; prv = kind != 't' and i > 0 and its[i - 1][0] == ORDER[ORDER.index(b) - 1]
    if evs[0]['k'] == 'R': return '\\once\\override MultiMeasureRest.staff-position=#0 R8*%d' % BL[b] if kind == 'w' else {2: 'r4', 1: 'r8'}[CUT[b] if kind == 'h' else BL[b] - CUT[b]]
    if kind != 'w': evs = part(evs, kind, CUT[b])
    beam = {}; run = []
    def close():
        if len(run) > 1: beam[run[0]] = beam.get(run[0], '') + '['; beam[run[-1]] = beam.get(run[-1], '') + ']'
        run.clear()
    for j, e in enumerate(evs):
        if e['k'] in ('break', 'clef', 'r'): close() if not (e['k'] == 'clef' and 0) else None
        elif e['k'] == 'n':
            if e['d'][:2] in ('4', '4.') or e['d'].startswith('4'): close()
            elif '&' in e['m'] or '%' in e['m']: close(); beam[j] = ('[' if '&' in e['m'] else ']') if (nxt if '&' in e['m'] else prv) else ''
            else: run.append(j)
    close(); out = []; grp = []; trip = h == 0 and b in TRIP; n3 = 0
    for j, e in enumerate(evs):
        if e['k'] == 'break': continue
        if e['k'] == 'clef': out.append('\\clef ' + ('treble' if e['c'] == 'T' else 'bass')); continue
        if e['k'] in ('grace', 'app'):
            ns = [nh(x, ids) + p + '16' for x, p in zip(e['id'], e['p'])]
            out.append('\\grace { %s }' % (ns[0] if len(ns) == 1 else ns[0] + '[ ' + ' '.join(ns[1:]) + ']')); continue
        if e['k'] == 'r': out.append('r' + e['d']); continue
        P = [nh(x, ids) + p for x, p in zip(e['id'], e['p'])]
        s = (P[0] if len(P) == 1 else '<' + ' '.join(P) + '>') + e['d'] + beam.get(j, ''); m = e['m']
        if '(' in m: s += '('
        if ')' in m: s += ')'
        if '{' in m: s += '(' if nxt else '\\laissezVibrer'
        if '}' in m: s += ')' if prv else '\\repeatTie'
        if trip:
            if n3 % 3 == 0: s = ('' if b == 77 else '\\once\\omit TupletNumber ') + '\\tuplet 3/2 { ' + s
            if n3 % 3 == 2: s += ' }'
            if b == 79 and n3 == 0: s = '\\ottava #1 ' + s
            if b == 80 and n3 == 0 and i == 0: s = '\\ottava #1 ' + s
            if b == 80 and n3 == 3: s += ' \\ottava #0'
            if b == 79 and n3 == 8 and not nxt: s += ' \\ottava #0'
            n3 += 1
        out.append(s)
    return ' '.join(out)
HEAD = r'''\version "2.24.0"
#(set-global-staff-size 20)
\paper { indent = 0 line-width = %s\mm ragged-right = ##t print-page-number = ##f %s
 oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f }
\header { tagline = ##f }
'''
ONE = 'page-breaking = #ly:one-line-breaking'
def lily(its, ids=True, mid=False, pre=''):
    r, l, d, pd = [], [], [], []; bars = [b for b, _ in its]
    for i, (b, kind) in enumerate(its):
        n16 = int(2 * {'w': BL[b], 'h': CUT.get(b, 0), 't': BL[b] - CUT.get(b, 0)}[kind]); short = BL[b] != 3 or kind != 'w'; P0 = '\\partial 16*%d ' % n16 if kind != 'w' else '\\partial 8*%d ' % BL[b]
        a = ''
        if b in VOLTA and kind != 't': a = '\\set Score.repeatCommands = #\'((volta #f) (volta "%s")) ' % VOLTA[b] if i and bars[i - 1] in VOLTA else '\\set Score.repeatCommands = #\'((volta "%s")) ' % VOLTA[b]
        elif i and bars[i - 1] in VOLTA and its[i - 1][1] != 't': a = '\\set Score.repeatCommands = #\'((volta #f)) '
        if short: a += P0
        nx = bars[i + 1] if i + 1 < len(bars) else None
        bl = '' if kind == 'h' else '|.' if b == 103 else ':|.' if b in REP_END else '.|:' if nx in REP_START else '|'
        endv = ' \\set Score.repeatCommands = #\'((volta #f))' if nx is None and b in VOLTA and kind != 't' else ''
        clef = ''
        if i == 0: clef = '\\clef %s ' % ('treble' if b in LTREBLE else 'bass')
        elif b - 1 in LTREBLE and b in (16, 53, 97) or (b == 15 + 0 and 0): clef = '\\clef bass '
        tm = '\\textMark \\markup{\\bold "Poco moto."} ' if b == 0 else ('\\textMark \\markup{\\tiny "%s"} ' % LABEL[b]) if mid else ''
        r.append(a + tm + hand(0, b, kind, its, i, ids) + endv + ' \\bar "%s"' % bl); l.append((P0 if short else '') + clef + hand(1, b, kind, its, i, ids))
        pt = P0 if short else ''
        if b == 23: l[-1] = clef + '\\grace { s16 s16 } ' + l[-1][len(clef):]; pt = '\\grace { s16 s16 } '      # keeps the clef with the grace notes
        d.append(pt + 's16' + ('-\\tweak X-offset #-1 -\\markup{\\dynamic pp}' if b in PP and kind != 't' else '') + ' s16*%d' % (n16 - 1))
        on = '-\\tweak X-offset #-1 -\\markup{\\fontsize #-1.5 \\musicglyph "pedal.Ped"}' if b in PED and kind != 't' else ''; off = '-\\tweak X-offset #1.4 -\\markup{\\fontsize #0 \\musicglyph "pedal.*"}' if b in PED.values() and kind != 'h' else ''
        pd.append(pt + 's16' + on + ' s16*%d s16' % (n16 - 2) + off)
    ts = '\\time 3/8' if bars[0] == 0 else '\\omit Staff.TimeSignature \\time 3/8'
    st = '\\bar ".|:" ' if bars[0] in REP_START else ''
    ro = '\\override TextScript.outside-staff-priority = ##f \\override TextScript.self-alignment-X = #-1'
    return r'''\score { \new PianoStaff <<
 \new Staff = "R" { \autoBeamOff \numericTimeSignature \clef treble %s %s%s }
 \new Dynamics { %s %s }
 \new Staff = "L" { \autoBeamOff \numericTimeSignature %s %s }
 \new Dynamics { %s %s }
>> \layout { \context { \Score \override SpacingSpanner.base-shortest-duration = #(ly:make-moment 1/24)
  \override TextMark.padding = #2 \override VoltaBracket.font-size = #1 \override TupletNumber.font-size = #1 \override TupletBracket.direction = #UP
  \override BarNumber.break-visibility = ##(#f #f #f) \override BarLine.output-attributes = #'((class . "bl")) }
  \context { \Staff \override StaffSymbol.output-attributes = #'((class . "st")) }
  \context { \PianoStaff \override StaffGrouper.staff-staff-spacing.basic-distance = #11.5 \override StaffGrouper.staff-staff-spacing.minimum-distance = #11 } } %s }
''' % (ts, st, '\n '.join(r), ro, ' '.join(d), ts, '\n '.join(l), ro, ' '.join(pd), '\\midi { \\tempo 8 = 60 }' if mid else '')
def B(a, b): return SORDER[SORDER.index(a):SORDER.index(b) + 1]
def chunk(x, n): return [x[i:i + n] for i in range(0, len(x), n)]
# id, first, last, section, wide lines, phone lines
P = [('p1', 0, 4, 'A', [B(0, 4)], [B(0, 2), B(3, 4)]), ('p2', 204, 108, 'A', [B(204, 108)], [B(204, 6), B(7, 8), [108]]), ('p3', 308, 11, 'A', [B(308, 11)], [B(308, 10), [11]]),
 ('p4', 12, 14, 'A', [B(12, 14)], [B(12, 13), [14]]), ('p5', 214, 122, 'A', [B(214, 18), B(19, 122)], [B(214, 16), B(17, 18), B(19, 20), B(21, 22), [122]]),
 ('p6', 23, 26, 'B', [B(23, 26)], [B(23, 24), B(25, 26)]), ('p7', 27, 29, 'B', [B(27, 29)], [B(27, 28), [29]]), ('p8', 30, 33, 'B', [B(30, 31), B(32, 33)], [[30], [31], [32], [33]]),
 ('p9', 34, 37, 'B', [B(34, 37)], [[34], [35], B(36, 37)]), ('p10', 237, 45, 'A', [B(237, 41), B(42, 45)], [B(237, 39), B(40, 41), B(42, 43), B(44, 45)]), ('p11', 245, 51, 'A', [B(245, 48), B(49, 51)], [B(245, 47), [48], B(49, 50), [51]]),
 ('p12', 251, 58, 'A', [B(251, 55), B(56, 58)], [B(251, 53), B(54, 55), B(56, 57), [58]]), ('p13', 59, 66, 'C', [B(59, 62), B(63, 66)], chunk(B(59, 66), 2)), ('p14', 67, 76, 'C', [B(67, 71), B(72, 76)], chunk(B(67, 76), 2)),
 ('p15', 77, 81, 'C', [B(77, 79), B(80, 81)], [[b] for b in B(77, 81)]), ('p16', 82, 89, 'A', [B(82, 85), B(86, 89)], chunk(B(82, 89), 2)), ('p17', 289, 95, 'A', [B(289, 92), B(93, 95)], [B(289, 91), [92], B(93, 94), [95]]),
 ('p18', 295, 103, 'A', [B(295, 99), B(100, 103)], [B(295, 97), B(98, 99), B(100, 101), B(102, 103)])]
JOINS = [B(P[i][2], SORDER[SORDER.index(P[i + 1][1]) + (P[i + 1][1] in BASE)]) for i in range(len(P) - 1)]; JOINS[8] = B(36, 38); JOINS[2] = [11, 12, 13]
def run(name, src, *a): open(f'{OUT}/{name}.ly', 'w').write(src); return subprocess.run([LP, *a, '-dno-point-and-click', '-o', f'{OUT}/{name}', f'{OUT}/{name}.ly'], capture_output=True, text=True)
def render(name, bars):
    r = run(name, HEAD % (900, ONE) + lily(items(bars)), '-dbackend=svg', '-dcrop')
    er = [x for x in r.stderr.splitlines() if 'error' in x.lower() or ('warning' in x.lower() and not re.search('cropped|run off the page|unsupported formats', x))]
    if r.returncode or er: print(name, r.returncode, '\n'.join(er)[:500])
    s = open(f'{OUT}/{name}.cropped.svg').read(); open(f'{OUT}/svg/{name}.svg', 'w').write(s[s.index('<svg'):])
if __name__ == '__main__':
    meta, jobs = {}, []
    for pid, a, z, sec, w, n in P:
        assert sum(w, []) == B(a, z) == sum(n, []), pid
        for k, L in (('w', w), ('n', n)):
            meta[f'{pid}-{k}'] = []
            for i, bs in enumerate(L): jobs.append((f'{pid}-{k}-{i}', bs)); meta[f'{pid}-{k}'].append([f'{pid}-{k}-{i}', bs])
    for k, bs in enumerate(JOINS): jobs.append((f'j{k}', bs)); meta[f'j{k}'] = [[f'j{k}', bs]]
    if 'full' not in sys.argv:
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda j: render(*j), jobs))
    json.dump(meta, open(OUT + '/meta.json', 'w')); json.dump(heads, open(OUT + '/heads.json', 'w'))
    f = lily([(b, 'w') for b in ORDER], ids=False, mid=True).replace("\\score { \\new PianoStaff", "\\score { \\new PianoStaff")
    r = run('full', (HEAD % (185, '')).replace('ragged-right = ##t', 'ragged-right = ##f') + f, '--png', '-dresolution=150'); print(r.stderr[-700:])
