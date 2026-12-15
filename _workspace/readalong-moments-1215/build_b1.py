#!/usr/bin/env python3
"""Read along + moments for Styles through time, Baroque 1 (Director's note 15 Dec 10:47): per line of clips.json, the page
marks (mk: each phrase lights only the page lines that say it, by marks_lib.py's rule over the words of the rendered page,
b1-words.json; a phrase naming a sign lights that sign in Bach's table, b1-parts.json) and the moments (lens: mo-staff,
drawn by moments.js). Writes b1-read.json, read by _workspace/period-styles/learn_page.py.
Usage: build_b1.py <period-styles dir> <out json>"""
import json, re, sys, os
import marks_lib as M
PSD, OUT = sys.argv[1:3]; HERE = os.path.dirname(os.path.abspath(__file__))
clips = json.load(open(os.path.join(PSD, 'clips.json'), encoding='utf-8'))
M.W = {int(p['foot']): p['frag'] for p in json.load(open(os.path.join(HERE, 'b1-words.json')))}
PARTS = {int(p['foot']): p['parts'] for p in json.load(open(os.path.join(HERE, 'b1-parts.json')))}
r4 = lambda b: [round(v, 4) for v in b]
def blk(t, e, p, *names): return {'k': 'blk', 't': t, 'e': e, 'p': p, 'r': [r4(PARTS[p][n.split('.')[0]][n.split('.')[1]]) for n in names]}
def fr_text(p, block, sub):   # the page lines of a block whose words contain sub ('=x': exactly x)
    fs = [f for f in M.W[p][block] if (f['t'] == sub[1:] if sub.startswith('=') else sub in f['t'])]; assert fs, (p, block, sub); return [r4(f['r']) for f in fs]
def hi(t, e, p, items): return {'k': 'hi', 't': t, 'e': e, 'p': p, 'r': [r for b, sub in items for r in fr_text(p, b, sub)]}
# fresh review 15 Dec: a phrase the rule placed wrongly or left dark, and the headings said aloud: (clip, line t0) -> {phrase: [(block, words)] or [] for none}
OVR = {(0, 3.4): {5: [('h-listen', 'Listen first')]}, (0, 29.27): {0: []}, (4, 0.2): {0: [('h-ex', 'Worked examples')]},
       (4, 10.5): {1: [('ex1', 'C before it is already'), ('ex1', 'then on to C.')]},
       (5, 0.2): {0: []}, (5, 37.15): {0: []}, (5, 39.68): {0: [('tn', 'Not true')]},
       (6, 14.16): {2: [('h-viva', 'An examiner might ask')]}, (6, 27.09): {0: [('try', '=Try it')]}}
PIC = {(3, 0.2): [[('table', 'Three signs from')], ['table.trill'], ['table.trill'], ['table.trill']], (3, 11.99): [['table.mordent']] * 3, (3, 18.35): [['table.turn']] * 3}
NOTE = {(3, 9.99): 'table.trill', (3, 16.81): 'table.mordent', (3, 25.06): 'table.turn'}
src = open(os.path.join(PSD, 'build_audio.py'), encoding='utf-8').read()
def spec(name): return re.search(r'^' + name + r" = '([^']*)'", src, re.M).group(1)
def tune(sp, times, slot=.62):   # [time, name, sounding length] of the notes of a sound line
    out = []; ns = [t for t in sp.split() if not t.startswith('R')]; assert len(ns) == len(times), (sp, times)
    for tok, t in zip(ns, times):
        m = re.match(r'([A-G]#?\d)(?:/(\d+)|\*([\d.]+))?$', tok); d = slot / int(m.group(2)) if m.group(2) else slot * float(m.group(3)) if m.group(3) else slot
        out.append([t, m.group(1), round(d, 3)])
    return out
L = lambda ci, t0: next(l for l in clips[ci]['l'] if abs(l['t0'] - t0) < .005)
nt = lambda ci, t0: L(ci, t0)['notes']
MOS = [
 (0, {'k': 'mo-staff', 'h': 'Bar 1: plain, then as Bach marked it', 'a': 11.33, 'b': 26.27,
      'rows': [{'lab': 'plain', 'n': tune(spec('PLAIN'), nt(0, 16.75))}, {'lab': 'as Bach marked it', 'pre': round(nt(0, 22.87)[0] - 20.15, 2), 'n': tune(spec('TRILL'), nt(0, 22.87))}]}),
 (3, {'k': 'mo-staff', 'h': 'The trill: it starts on the note above', 'a': 3.99, 'b': 11.99, 'rows': [{'lab': 'trill', 'w': ['C5', 'tr'], 'n': tune(spec('TR'), nt(3, 9.99))}]}),
 (3, {'k': 'mo-staff', 'h': 'The mordent: the note, one step down, back', 'a': 11.99, 'b': 18.35, 'rows': [{'lab': 'mordent', 'w': ['C5', 'mord'], 'n': tune(spec('MO'), nt(3, 16.81))}]}),
 (3, {'k': 'mo-staff', 'h': 'The turn: above, the note, below, the note', 'a': 18.35, 'b': 26.76, 'rows': [{'lab': 'turn', 'w': ['C5', 'turn'], 'n': tune(spec('TU'), nt(3, 25.06))}]}),
 (4, {'k': 'mo-staff', 'h': 'Bar 1: plain, then with the trill', 'a': 17.29, 'b': 27.11,
      'rows': [{'lab': 'plain', 'n': tune(spec('PLAIN'), nt(4, 20.31))}, {'lab': 'with the trill', 'n': tune(spec('TRILL'), nt(4, 23.71))}]}),
 (4, {'k': 'mo-staff', 'h': 'Bar 5: C, B, C quickly, then hold the C', 'a': 27.11, 'b': 37.73, 'rows': [{'lab': 'bar 5', 'w': ['C5', 'mord'], 'n': tune(spec('BAR5'), nt(4, 34.29))}]}),
 (6, {'k': 'mo-staff', 'h': 'A trill on C: starting on D, then on C', 'a': 28.89, 'b': 40.5,
      'rows': [{'lab': 'starting on D', 'w': ['C5', 'tr'], 'n': tune(spec('TR'), nt(6, 36.64))}, {'lab': 'starting on C', 'n': tune(spec('TRC'), nt(6, 38.65))}]}),
]
BX = {int(p['foot']): p['ids'] for p in json.load(open(os.path.join(PSD, 'baroque-1-boxes.json')))}
out = []
for ci, c in enumerate(clips):
    lines = []
    for l in c['l']:
        cue = l.get('cue') or {}; p, r = cue.get('p'), cue.get('r'); key = (ci, round(l['t0'], 2)); mk = []
        if key in PIC:
            sp = l['sp']; assert len(sp) == len(PIC[key]), key
            E = lambda i: sp[i + 1][0] if i + 1 < len(sp) else round(l['t1'] + .4, 2)
            mk = [hi(sp[i][0], E(i), p, PIC[key][i]) if isinstance(PIC[key][i][0], tuple) else blk(sp[i][0], E(i), p, *PIC[key][i]) for i in range(len(sp))]
        elif key in NOTE: mk = [blk(l['t0'], round(l['t1'] + .4, 2), p, NOTE[key])]
        elif l['who'] in ('B', 'P') and r:
            mk = M.phrase_marks(l, p, r)
            if key in OVR:
                sp = l['sp']; E = lambda i: sp[i + 1][0] if i + 1 < len(sp) else round(l['t1'] + .4, 2)
                for i, items in OVR[key].items():
                    mk = sorted([m for m in mk if m['t'] != sp[i][0]] + ([hi(sp[i][0], E(i), p, items)] if items else []), key=lambda m: m['t'])
        mo = [m for cj, m in MOS if cj == ci and l['t0'] < m['b'] and l['t1'] > m['a']]
        assert len(mo) <= 1, (key, mo)
        lines.append({'mk': mk, **({'lens': mo[0]} if mo else {})})
    for cj, Lm in MOS:   # where the card must not sit: the lit lines and the cue blocks of the moment's lines
        if cj != ci: continue
        ls = [(l, x) for l, x in zip(c['l'], lines) if l['t0'] < Lm['b'] and l['t1'] > Lm['a']]; pg = ls[0][0]['cue']['p']; ys = []
        for l, x in ls:
            ys += [(r[1], r[1] + r[3]) for m in x['mk'] if m['p'] == pg and m['e'] > Lm['a'] and m['t'] < Lm['b'] for r in m['r']]
            b = BX[pg][l['cue']['r']]['b']; ys.append((b[1], b[1] + b[3]))
        Lm['av'] = [round(min(y[0] for y in ys), 4), round(max(y[1] for y in ys), 4)]
    out.append(lines)
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=0)
print('clips', len(out), 'marks', sum(len(x['mk']) for c in out for x in c), 'moments', len(MOS))
for ci, c in enumerate(out):
    for l, x in zip(clips[ci]['l'], c):
        print(ci, l['t0'], l['who'], (l.get('text') or '')[:50], '|', [(m['k'], m['t'], len(m['r'])) for m in x['mk']], x.get('lens', {}).get('k', ''))
