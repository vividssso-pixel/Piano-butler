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
# 15 Dec 13:17 (the fun rewrite): rules name their line by (clip, the start of its text), never by a time, so a new recording
# keeps them; times come from clips.json (t0, t1, sp, notes). A phrase rule: [(block, words)] text lines, ['part.name'] a sign
# of Bach's table (framed box), [] nothing; (clip, text start) -> {phrase: rule}, one rule for every phrase, or a list per phrase.
PHR = {(0, 'Welcome to Styles'): {5: [('h-listen', 'Listen first')]}, (0, 'Well spotted.'): {0: [], 1: []}, (0, 'Extra notes, for free?'): [], (0, 'For free.'): {0: []},
       (1, 'Indispensable.'): [], (1, 'A longer way'): [],
       (3, 'Here are three signs'): [[('table', 'Three signs from')], ['table.trill'], ['table.trill'], ['table.trill']],
       (3, 'All that, from one'): ['table.trill'], (3, 'A very hard-working'): [['table.trill'], ['table.mordent'], ['table.mordent'], ['table.mordent']],
       (3, 'And the turn,'): ['table.turn'], (3, 'Trill, mordent, turn.'): [['table.trill', 'table.mordent', 'table.turn'], []],
       (3, 'Three, yes.'): [],
       (4, 'A hunt, Clara'): {0: [('h-ex', 'Worked examples')], 1: [('ex1', 'with a short trill sign over the B')]}, (4, 'Over the B!'): [('ex1', 'with a short trill sign over the B')], (4, 'Now the Invention.'): {0: []},
       (4, 'The C before it'): {1: [('ex1', 'C before it is already'), ('ex1', 'then on to C.')]},
       (4, 'It’s so quick!'): [], (4, 'Then do not blink.'): {0: []},
       (5, 'Not everyone liked'): {0: []}, (5, 'Someone didn’t like'): [], (5, 'Who was that?'): [], (5, 'Bach.'): [('c2', 'He meant')],
       (5, 'And who wrote the letter?'): [], (5, 'He wrote a letter to his own'): [], (5, 'Without signing it. Yes.'): [('c2', 'an unsigned letter')], (5, 'True! Everyone knows'): {0: []}, (5, 'Not true. Anna'): {0: [('tn', 'Not true')]},
       (5, 'Poor Petzold.'): [], (5, 'Lucky Petzold.'): [],
       (6, 'He did say always.'): {0: [], 1: []}, (6, 'Your little task'): {0: [('try', '=Try it')]},
       (6, 'I can hear it!'): [], (6, 'Then my work'): []}
NOTE = {(3, 'Here are three signs'): 'table.trill', (3, 'A very hard-working'): 'table.mordent', (3, 'And the turn,'): 'table.turn'}
def find(ci, start):
    ix = [k for k, l in enumerate(clips[ci]['l']) if (l.get('text') or '').startswith(start)]; assert len(ix) == 1, (ci, start, ix); return ix[0]
Lx = lambda ci, start: clips[ci]['l'][find(ci, start)]
After = lambda ci, start, n=1: clips[ci]['l'][find(ci, start) + n]
src = open(os.path.join(PSD, 'build_audio.py'), encoding='utf-8').read()
def spec(name): return re.search(r'^' + name + r" = '([^']*)'", src, re.M).group(1)
def tune(sp, times, slot=.62):   # [time, name, sounding length] of the notes of a sound line
    out = []; ns = [t for t in sp.split() if not t.startswith('R')]; assert len(ns) == len(times), (sp, times)
    for tok, t in zip(ns, times):
        m = re.match(r'([A-G]#?\d)(?:/(\d+)|\*([\d.]+))?$', tok); d = slot / int(m.group(2)) if m.group(2) else slot * float(m.group(3)) if m.group(3) else slot
        out.append([t, m.group(1), round(d, 3)])
    return out
MOS = [
 (0, {'k': 'mo-staff', 'h': 'Bar 1: plain, then as Bach marked it', 'a': Lx(0, 'Here is the first bar')['t0'], 'b': Lx(0, 'The second one has')['t0'],
      'rows': [{'lab': 'plain', 'n': tune(spec('PLAIN'), After(0, 'Here is the first bar')['notes'])},
               {'lab': 'as Bach marked it', 'pre': round(After(0, 'And now, as Bach')['notes'][0] - Lx(0, 'And now, as Bach')['t0'], 2), 'n': tune(spec('TRILL'), After(0, 'And now, as Bach')['notes'])}]}),
 (3, {'k': 'mo-staff', 'h': 'The trill: it starts on the note above', 'a': Lx(3, 'Here are three signs')['sp'][1][0], 'b': Lx(3, 'A very hard-working')['t0'], 'rows': [{'lab': 'trill', 'w': ['C5', 'tr'], 'n': tune(spec('TR'), After(3, 'Here are three signs')['notes'])}]}),
 (3, {'k': 'mo-staff', 'h': 'The mordent: the note, one step down, back', 'a': Lx(3, 'A very hard-working')['t0'], 'b': Lx(3, 'And the turn,')['t0'], 'rows': [{'lab': 'mordent', 'w': ['C5', 'mord'], 'n': tune(spec('MO'), After(3, 'A very hard-working')['notes'])}]}),
 (3, {'k': 'mo-staff', 'h': 'The turn: above, the note, below, the note', 'a': Lx(3, 'And the turn,')['t0'], 'b': After(3, 'And the turn,')['t1'], 'rows': [{'lab': 'turn', 'w': ['C5', 'turn'], 'n': tune(spec('TU'), After(3, 'And the turn,')['notes'])}]}),
 (4, {'k': 'mo-staff', 'h': 'Bar 1: plain, then with the trill', 'a': Lx(4, 'The C before it')['sp'][2][0], 'b': Lx(4, 'Then do not blink.')['t0'],
      'rows': [{'lab': 'plain', 'n': tune(spec('PLAIN'), After(4, 'The C before it')['notes'])}, {'lab': 'with the trill', 'n': tune(spec('TRILL'), After(4, 'The C before it', 2)['notes'])}]}),
 (4, {'k': 'mo-staff', 'h': 'Bar 5: C, B, C quickly, then hold the C', 'a': Lx(4, 'Then do not blink.')['t0'], 'b': Lx(4, 'Quick, then hold.')['t1'], 'rows': [{'lab': 'bar 5', 'w': ['C5', 'mord'], 'n': tune(spec('BAR5'), After(4, 'Then do not blink.')['notes'])}]}),
 (6, {'k': 'mo-staff', 'h': 'A trill on C: starting on D, then on C', 'a': Lx(6, 'Your little task')['sp'][1][0], 'b': After(6, 'Your little task', 2)['t1'],
      'rows': [{'lab': 'starting on D', 'w': ['C5', 'tr'], 'n': tune(spec('TR'), After(6, 'Your little task')['notes'])}, {'lab': 'starting on C', 'n': tune(spec('TRC'), After(6, 'Your little task', 2)['notes'])}]}),
]
BX = {int(p['foot']): p['ids'] for p in json.load(open(os.path.join(PSD, 'baroque-1-boxes.json')))}
# 15 Dec 23:08 (Director's note; her "바 5 이렇게 하는데 어딜 봐야 하는지 예제가 없네 악보를 넣던지"): the engraved bars on p. 2
# (sc1, sc5). Every line read from a worked example (cue ex1 / ex5) lights its bar on the page, the whole line long; a moment card
# about bar 1 or bar 5 shows the engraved bar above its notes (moments.js, L.sc).
SCB = {'ex1': 'sc1', 'ex5': 'sc5'}
def _ratio(k):
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', open(os.path.join(PSD, 'bars', k + '.svg')).read()).group(1).split()]; return round(vb[3] / vb[2], 4)
for _cj, _m in MOS:
    _b = re.match(r'Bar ([15])\b', _m['h'])
    if _b: _m['sc'] = 'styles/baroque-1/bar%s.svg' % _b.group(1); _m['sr'] = _ratio('bar' + _b.group(1))
out = []
KEY = {(ci, find(ci, st)): v for (ci, st), v in PHR.items()}; NK = {(ci, find(ci, st) + 1): v for (ci, st), v in NOTE.items()}
for ci, c in enumerate(clips):
    lines = []
    for li, l in enumerate(c['l']):
        cue = l.get('cue') or {}; p, r = cue.get('p'), cue.get('r'); key = (ci, li); mk = []
        sp = l.get('sp') or [[l['t0'], 0, len(l.get('text') or '')]]
        E = lambda i: sp[i + 1][0] if i + 1 < len(sp) else round(l['t1'] + .4, 2)
        if key in NK: mk = [blk(l['t0'], round(l['t1'] + .4, 2), p, NK[key])]
        elif l['who'] in ('B', 'P') and r:
            mk = M.phrase_marks(l, p, r)
            if key in KEY:
                rule = KEY[key]
                if isinstance(rule, dict): per = rule
                elif rule and isinstance(rule[0], list): assert len(rule) == len(sp), (key, l['text']); per = dict(enumerate(rule))
                else: per = {i: rule for i in range(len(sp))}
                mk = [m for m in mk if not any(abs(m['t'] - sp[i][0]) < .001 for i in per)]
                for i, item in per.items():
                    if item: mk.append(hi(sp[i][0], E(i), p, item) if isinstance(item[0], tuple) else blk(sp[i][0], E(i), p, *item))
                mk.sort(key=lambda m: m['t'])
        mo = [m for cj, m in MOS if cj == ci and l['t0'] < m['b'] and l['t1'] > m['a']]
        assert len(mo) <= 1, (key, l.get('text'), mo)
        if cue.get('r') in SCB and p == 2: mk.append({'k': 'blk', 't': l['t0'], 'e': round(l['t1'] + .4, 2), 'p': 2, 'r': [r4(BX[2][SCB[cue['r']]]['b'])]}); mk.sort(key=lambda m: m['t'])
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
