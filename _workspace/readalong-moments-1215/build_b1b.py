#!/usr/bin/env python3
"""Read along + moments for Styles through time, Baroque 1, version B (Director's note 15 Dec 17:06; build_b1.py stays for A) (Director's note 15 Dec 10:47): per line of clips.json, the page
marks (mk: each phrase lights only the page lines that say it, by marks_lib.py's rule over the words of the rendered page,
b1-words.json; a phrase naming a sign lights that sign in Bach's table, b1-parts.json) and the moments (lens: mo-staff,
drawn by moments.js). Writes b1-read.json, read by _workspace/period-styles/learn_page.py.
Usage: build_b1.py <period-styles dir> <out json>"""
import json, re, sys, os
import marks_lib as M
PSD, OUT = sys.argv[1:3]; HERE = os.path.dirname(os.path.abspath(__file__))
clips = json.load(open(os.path.join(PSD, 'clips-b.json'), encoding='utf-8'))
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
PHR = {(0, 'But first, a riddle.'): [], (0, 'Someone told off'): [], (0, 'Someone who wrote'): [], (0, 'Keep listening.'): [], (0, 'I’ll guess it'): [], (0, 'A butler always'): [],
       (1, 'Listen first.'): {0: [('h-listen', 'Listen first')]}, (1, 'Which one had'): [], (1, 'Well spotted.'): [], (1, 'Extra notes, for free?'): [], (1, 'For free.'): {0: []},
       (2, 'Indispensable.'): [], (2, 'The second one sounds'): [], (2, 'That is what he meant'): [],
       (3, 'Guess his age.'): [], (3, 'Fifteen?'): [], (3, 'Nine.'): [], (3, 'Nine! A book'): [], (3, 'A table:'): {3: [], 4: ['table.trill']},
       (4, 'Bach’s table shows'): {1: [], 2: []}, (4, 'Thirteen! I counted.'): [], (4, 'I was about to pause'): [], (4, 'Sorry. You can'): [],
       (4, 'Thank you.'): [[], [], [('table', 'Three signs from')], ['table.trill'], ['table.trill'], ['table.trill']],
       (4, 'Now the wrong way'): [], (4, 'It sounds nearly'): [], (4, 'Nearly.'): {0: [], 1: ['table.trill']}, (4, 'Always?'): [], (4, 'Always. He did'): [],
       (5, 'Now the right way'): [], (5, 'That’s not a trill.'): [], (5, 'Slowly is how'): [],
       (5, 'Next, the mordent'): ['table.mordent'], (5, 'And upside down.'): [], (5, 'That one went up!'): [],
       (5, 'In Bach’s table, the mordent'): [['table.mordent'], ['table.turn'], ['table.turn'], ['table.turn']], (5, 'Is this one right'): [], (5, 'Wrong! It started'): [],
       (5, 'Correct.'): {0: [], 1: ['table.turn']}, (5, 'Trill, mordent, turn.'): [['table.trill', 'table.mordent', 'table.turn'], []], (5, 'Basically.'): [],
       (6, 'A hunt, Clara'): {0: [('h-ex', 'Worked examples')], 1: [('ex1', 'with a short trill sign over the B')]}, (6, 'Over the B!'): [('ex1', 'with a short trill sign over the B')],
       (6, 'The C before it'): {1: [('ex1', 'C before it is already'), ('ex1', 'then on to C.')]}, (6, 'Now with the pedal'): [], (6, 'It sounds like soup!'): [],
       (6, 'Every note rings'): [], (6, 'Blink and'): [], (6, 'A butler never'): [],
       (7, 'Bar five.'): {2: [], 3: []}, (7, 'Down!'): [], (7, 'I had not'): [], (7, 'Down is always'): [], (7, 'I said:'): {0: [], 1: []}, (7, 'And without'): [], (7, 'Quick, then hold.'): {1: []},
       (8, 'True or not?'): {2: []}, (8, 'True! Everyone knows'): {0: []}, (8, 'Not true. Anna'): {0: [('tn', 'Not true')]}, (8, 'Poor Petzold.'): [], (8, 'Lucky Petzold.'): [],
       (9, 'He did say always.'): {0: []}, (9, 'Your little task'): {0: [('try', '=Try it')]}, (9, 'I can hear it!'): [],
       (10, 'And now, the riddle.'): {0: []}, (10, 'Bach!'): [('c2', 'He meant')], (10, 'So who wrote'): [], (10, 'The answer, after'): [], (10, 'That was a good pause.'): [], (10, 'Thank you, Clara.'): {0: []}, (10, 'The one who wrote'): [],
       (10, 'Without signing it. Yes.'): [[('c2', 'an unsigned letter')], []],
       (10, 'One last thing.'): [], (10, 'What’s a suite?'): [], (10, 'That is episode two.'): [], (10, 'You paused!'): [], (10, 'Dramatically.'): []}
NOTE = {(3, 'A table:'): 'table.trill', (4, 'Thank you.'): 'table.trill', (5, 'Now the right way'): 'table.trill', (5, 'Slowly is how'): 'table.trill',
        (5, 'Next, the mordent'): 'table.mordent', (5, 'In Bach’s table, the mordent'): 'table.turn'}
def find(ci, start):
    ix = [k for k, l in enumerate(clips[ci]['l']) if (l.get('text') or '').startswith(start)]; assert len(ix) == 1, (ci, start, ix); return ix[0]
Lx = lambda ci, start: clips[ci]['l'][find(ci, start)]
After = lambda ci, start, n=1: clips[ci]['l'][find(ci, start) + n]
src = open(os.path.join(PSD, 'build_audio_b.py'), encoding='utf-8').read()
def spec(name):
    if name == 'PED': return 'Ped ' + spec('TRILL').replace('R/4 ', '') + ' *'
    return re.search(r'^' + name + r" = '([^']*)'", src, re.M).group(1)
def tune(sp, times, slot=.62):   # [time, name, sounding length] of the notes of a sound line
    out = []; ns = [t for t in sp.split() if not t.startswith('R') and t not in ('Ped', '*')]; assert len(ns) == len(times), (sp, times)
    for tok, t in zip(ns, times):
        m = re.match(r'([A-G]#?\d)(?:/(\d+)|\*([\d.]+))?$', tok); d = slot / int(m.group(2)) if m.group(2) else slot * float(m.group(3)) if m.group(3) else slot
        out.append([t, m.group(1), round(d, 3)])
    return out
MIDI = lambda n: (int(n[-1]) + 1) * 12 + {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}[n[0]] + (1 if '#' in n else 0)
def up(notes): return round(notes[-1] + .62 * 1.5 + .12, 2)   # the pedal comes up after the last note (audio.piano_ped: '*' + 0.12 s)
def roll(sp, times, held=False):   # [time, sounding length, midi] (moments.js roll); under the pedal every note rings on to the pedal's lifting
    return [[t, round(up(times) - t, 2) if held else d, MIDI(m)] for t, m, d in tune(sp, times)]
MOS = [
 (0, {'k': 'mo-staff', 'h': 'Bar 1, as Bach marked it', 'a': clips[0]['l'][0]['t0'], 'b': clips[0]['l'][0]['t1'], 'rows': [{'lab': 'as marked', 'n': tune(spec('TRILL'), clips[0]['l'][0]['notes'])}]}),
 (1, {'k': 'mo-staff', 'h': 'Bar 1: plain, then as Bach marked it', 'a': Lx(1, 'Listen first.')['sp'][1][0], 'b': Lx(1, 'Which one had')['t0'],
      'rows': [{'lab': 'plain', 'n': tune(spec('PLAIN'), After(1, 'Listen first.')['notes'])},
               {'lab': 'as Bach marked it', 'pre': round(After(1, 'Now as Bach')['notes'][0] - Lx(1, 'Now as Bach')['t0'], 2), 'n': tune(spec('TRILL'), After(1, 'Now as Bach')['notes'])}]}),
 (2, {'k': 'mo-staff', 'h': 'Bar 5: without, then with the mordent', 'a': Lx(2, 'A longer way')['sp'][-2][0], 'b': Lx(2, 'The second one sounds')['t1'],
      'rows': [{'lab': 'without', 'n': tune(spec('BAR5P'), After(2, 'A longer way')['notes'])}, {'lab': 'with the mordent', 'w': ['C5', 'mord'], 'n': tune(spec('BAR5'), After(2, 'A longer way', 2)['notes'])}]}),
 (3, {'k': 'mo-staff', 'h': 'The trill on C, from Bach’s table', 'a': Lx(3, 'A table:')['sp'][3][0], 'b': After(3, 'A table:')['t1'], 'rows': [{'lab': 'trill', 'w': ['C5', 'tr'], 'n': tune(spec('TR'), After(3, 'A table:')['notes'])}]}),
 (4, {'k': 'mo-staff', 'h': 'The trill: from above, not from the C', 'a': Lx(4, 'Thank you.')['sp'][3][0], 'b': Lx(4, 'It sounds nearly')['t1'],
      'rows': [{'lab': 'right: from D', 'w': ['C5', 'tr'], 'n': tune(spec('TR'), After(4, 'Thank you.')['notes'])}, {'lab': 'wrong: from C', 'n': tune(spec('TRC'), After(4, 'Now the wrong way')['notes'])}]}),
 (5, {'k': 'mo-staff', 'h': 'Practise slowly, then faster', 'a': Lx(5, 'Now the right way')['t0'], 'b': After(5, 'Slowly is how')['t1'],
      'rows': [{'lab': 'very slowly', 'w': ['C5', 'tr'], 'n': tune(spec('TRS'), After(5, 'Now the right way')['notes'])}, {'lab': 'faster', 'w': ['C5', 'tr'], 'n': tune(spec('TR'), After(5, 'Slowly is how')['notes'])}]}),
 (5, {'k': 'mo-staff', 'h': 'The mordent goes down, not up', 'a': Lx(5, 'Next, the mordent')['t0'], 'b': Lx(5, 'In Bach’s table, the mordent')['t0'],
      'rows': [{'lab': 'right: down', 'w': ['C5', 'mord'], 'n': tune(spec('MO'), After(5, 'Next, the mordent')['notes'])}, {'lab': 'wrong: up', 'n': tune(spec('MOU'), After(5, 'And upside down.')['notes'])}]}),
 (5, {'k': 'mo-staff', 'h': 'The turn starts above, not below', 'a': Lx(5, 'In Bach’s table, the mordent')['t0'], 'b': Lx(5, 'Correct.')['t1'],
      'rows': [{'lab': 'right: above first', 'w': ['C5', 'turn'], 'n': tune(spec('TU'), After(5, 'In Bach’s table, the mordent')['notes'])}, {'lab': 'wrong: below first', 'n': tune(spec('TUB'), After(5, 'Is this one right')['notes'])}]}),
 (6, {'k': 'mo-roll', 'h': 'Bar 1: clean, then with the pedal held', 'a': Lx(6, 'The C before it')['sp'][1][0], 'b': Lx(6, 'Blink and')['t1'], 'same': 1,
      'rows': [{'lab': 'clean', 'n': roll(spec('TRILL'), After(6, 'The C before it')['notes'])},
               {'lab': 'pedal held', 'n': roll(spec('PED'), After(6, 'Now with the pedal')['notes'], True), 'ped': [After(6, 'Now with the pedal')['notes'][0], up(After(6, 'Now with the pedal')['notes'])]}]}),
 (7, {'k': 'mo-staff', 'h': 'Bar 5: with the mordent, then without', 'a': Lx(7, 'Bar five.')['t0'],   # 15 Dec 23:08: from "Bar five." on (was "I said:")
      'b': Lx(7, 'Quick, then hold.')['t1'],
      'rows': [{'lab': 'with the mordent', 'w': ['C5', 'mord'], 'n': tune(spec('BAR5'), After(7, 'I said:')['notes'])}, {'lab': 'without', 'n': tune(spec('BAR5P'), After(7, 'And without')['notes'])}]}),
 (9, {'k': 'mo-staff', 'h': 'A trill on C: starting on D, then on C', 'a': Lx(9, 'Your little task')['sp'][1][0], 'b': After(9, 'Your little task', 2)['t1'],
      'rows': [{'lab': 'starting on D', 'w': ['C5', 'tr'], 'n': tune(spec('TR'), After(9, 'Your little task')['notes'])}, {'lab': 'starting on C', 'n': tune(spec('TRC'), After(9, 'Your little task', 2)['notes'])}]}),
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
