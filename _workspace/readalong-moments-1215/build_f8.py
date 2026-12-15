#!/usr/bin/env python3
"""Read along + moments for The piano's story (F8) in Read & listen (Director's note 15 Dec 10:47; her 10:44).
(a) Each phrase lights only what it says: text phrases by the rule of insert.py (marks_lib.py, unchanged; it reproduces the
    marks of 876ef5c exactly), plus the episode headings ("Episode one: pluck, push, strike." lights "1 · Pluck, push, strike");
    a phrase about a picture lights the one part it names, as a framed box ('blk', the kind Read & listen already uses for
    pictures), measured from the rendered page (parts.js -> f8-parts.json), covering all of the part; the piano notes light
    the part that sounds.
(b) Moments: a lens {k: 'mo-<scene>', a, b, ...} on every line inside [a, b); books/read/moments.js draws it in time.
Only F8's entry changes in CH; REG and every other chapter stay byte for byte; the engine gains drawMo (patch_engine).
Usage: build_f8.py <books/read dir> [--write]"""
import json, re, sys, os, copy
import marks_lib as M, rl_io
D = sys.argv[1]; WRITE = '--write' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__)); PS = os.path.join(HERE, '..', 'piano-story-1214')
M.W = {int(p['foot']): p['frag'] for p in json.load(open(os.path.join(PS, 'f8-words.json')))}
PARTS = {int(p['foot']): p['parts'] for p in json.load(open(os.path.join(HERE, 'f8-parts.json')))}
r4 = lambda b: [round(v, 4) for v in b]
def blk(t, e, p, *names):   # names: 'picture.harpsichord' ...
    return {'k': 'blk', 't': t, 'e': e, 'p': p, 'r': [r4(PARTS[p][n.split('.')[0]][n.split('.')[1]]) for n in names]}
# which picture part each phrase of a picture line names (clip, line t0) -> one part list per phrase
def fr_text(p, block, sub):   # the page lines of a block whose words contain sub ('=x': exactly x)
    fs = [f for f in M.W[p][block] if (f['t'] == sub[1:] if sub.startswith('=') else sub in f['t'])]; assert fs, (p, block, sub); return [r4(f['r']) for f in fs]
def hi(t, e, p, items): return {'k': 'hi', 't': t, 'e': e, 'p': p, 'r': [r for b, sub in items for r in fr_text(p, b, sub)]}
# fresh review 15 Dec: a phrase the rule placed wrongly, or left dark: (clip, line t0) -> {phrase: [(block, words)] or [] for none}
OVR = {(2, 23.33): {0: [('c1', 'The king gave him a theme')]}, (9, 16.97): {1: [('clara5', 'Three pedals!')]},
       (3, 15.47): {2: [('t2', 'no ped'), ('t2', '=yet')]}}
PIC = {(0, 20.48): [['picture.harpsichord']] * 3, (0, 29.1): [['picture.harpsichord']] * 2,
       (0, 33.62): [['picture.clavichord']] * 3, (0, 42.68): [['picture.piano']] * 6,
       (5, 3.33): [[('e3', 'In Beethoven’s lifetime')], ['keys.k61'], ['keys.k68', 'keys.k73']],
       (5, 16.53): [['keys.k61', 'keys.k73']],
       (9, 19.66): [['pedals.left'], ['pedals.left']]}
# the piano notes: the part that sounds, [(from, part)] (until the next one or the line's end)
NOTE = {(0, 25.42): [(25.42, 'picture.harpsichord')], (0, 50.66): [(50.66, 'picture.piano')],
        (5, 23.08): [(23.08, 'keys.k61'), (24.32, 'keys.k73')], (9, 36.48): [(36.48, 'pedals.right')]}
def spec(name):   # a sound line of build_audio.py, as written there
    src = open(os.path.join(PS, 'build_audio.py')).read(); return re.search(name + r" = '([^']*)'", src).group(1)
MIDI = lambda n: (int(n[-1]) + 1) * 12 + {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}[n[0]] + (1 if '#' in n else 0)
def tune(sp, times, slot=.62):   # [time, sounding length, midi] for the notes of a sound line ('X/2' half a slot, 'X*2' two)
    out = []; ns = [t for t in sp.split() if t not in ('Ped', '*', '^') and not t.startswith('R')]
    assert len(ns) == len(times), (sp, times)
    for tok, t in zip(ns, times):
        tok = tok.split(':')[-1].rstrip('_!'); m = re.match(r'([A-G]#?\d)(?:/(\d+)|\*([\d.]+))?$', tok)
        d = slot / int(m.group(2)) if m.group(2) else slot * float(m.group(3)) if m.group(3) else slot
        out.append([t, round(d, 3), MIDI(m.group(1))])
    return out
def moments(clips):
    L = lambda ci, t0: next(l for l in clips[ci]['l'] if abs(l['t0'] - t0) < .005)
    nt = lambda ci, t0: L(ci, t0)['notes']
    mo = []
    mo.append((0, {'k': 'mo-pluck', 'h': 'Harpsichord · a quill plucks', 'a': 20.48, 'b': 33.62,
                   'ev': [[21.6]] + [[t] for t in nt(0, 25.42)] + [[30.2], [32.3]],
                   'lab': [[29.1, 33.62, 'gently or hard: much the same']]}))
    mo.append((0, {'k': 'mo-tangent', 'h': 'Clavichord · a tangent pushes and stays', 'a': 33.62, 'b': 42.68,
                   'hold': [[35.7, 40.6]], 'lab': [[40.77, 42.68, 'very quiet']]}))
    mo.append((0, {'k': 'mo-hammer', 'h': 'Piano · a hammer strikes, falls back', 'a': 42.68, 'b': 52.2,
                   'ev': [[43.4, .6], [45.2, .6], [47.84, .25], [49.34, 1]] + [[t, a] for t, a in zip(nt(0, 50.66), (.25, 1))],
                   'lab': [[47.84, 48.51, 'soft'], [49.34, 50.66, 'loud'], [50.66, 51.28, 'soft'], [51.28, 52.2, 'loud']]}))
    mo.append((1, {'k': 'mo-roll', 'h': 'The same notes: detached, then legato', 'a': 36.48, 'b': 53.1,
                   'rows': [{'lab': 'detached', 'n': tune(spec('DET'), nt(1, 41.34))}, {'lab': 'legato', 'n': tune(spec('LEG'), nt(1, 47.22))}]}))
    mo.append((5, {'k': 'mo-kbd', 'h': 'The top note of each keyboard', 'a': 16.53, 'b': 25.86,
                   'br': [[29, 89, '61 keys: Mozart', 16.53, 23.08], [24, 96, '73 keys: Beethoven’s Broadwood', 16.53, 24.32]],
                   'lit': [[nt(5, 23.08)[0], 89], [nt(5, 23.08)[1], 96]]}))
    p3 = nt(5, 50.66); up3 = round(p3[-1] + .62 * 3, 2)
    mo.append((5, {'k': 'mo-roll', 'h': 'Three short notes: without the pedal, then with it', 'a': 44.59, 'b': 56.26,
                   'same': 1, 'rows': [{'lab': 'without', 'n': [[t, .25, m] for t, m in zip(nt(5, 48.5), (60, 64, 67))]},
                            {'lab': 'with pedal', 'n': [[t, round(up3 - t, 2), m] for t, m in zip(p3, (60, 64, 67))], 'ped': [p3[0], up3]}]}))
    mo.append((7, {'k': 'mo-hammer', 'h': 'Double escapement: the same note repeated fast', 'a': 9.8, 'b': 15.58,
                   'ev': [[t, .5] for t in nt(7, 12.8)]}))
    lg = tune('E5*2 D5 C5 D5*2 G4*2 E5 F5 E5 D5 C5*3', nt(7, 55.18)); up4 = round(lg[-1][0] + lg[-1][1] + .62, 2)
    mo.append((7, {'k': 'mo-roll', 'h': 'A singing legato tune, with the pedal', 'a': 50.41, 'b': 67.6,
                   'rows': [{'lab': 'legato', 'n': lg, 'ped': [lg[0][0], up4], 'chg': [lg[3][0], lg[5][0], lg[9][0]]}]}))
    p5 = nt(9, 36.48); up5 = round(p5[-1] + .62 * 4, 2)
    mo.append((9, {'k': 'mo-roll', 'h': 'With the right pedal down, notes ring on together', 'a': 32.63, 'b': 43.94,
                   'rows': [{'lab': 'right pedal', 'n': [[t, round(up5 - t, 2), m] for t, m in zip(p5, (60, 67, 74, 81, 88))], 'ped': [p5[0], up5]}]}))
    return mo
def build(f8):
    f8 = copy.deepcopy(f8); clips = f8['clips']
    for ci, c in enumerate(clips):
        for l in c['l']:
            cue = l.get('cue') or {}; p, r = cue.get('p'), cue.get('r'); key = (ci, round(l['t0'], 2))
            if key in PIC:
                sp = l['sp']; assert len(sp) == len(PIC[key]), key
                E = lambda i: sp[i + 1][0] if i + 1 < len(sp) else round(l['t1'] + .4, 2)
                l['mk'] = [hi(sp[i][0], E(i), p, PIC[key][i]) if isinstance(PIC[key][i][0], tuple) else blk(sp[i][0], E(i), p, *PIC[key][i]) for i in range(len(sp))]
            elif key in NOTE:
                ev = NOTE[key]; l['mk'] = [blk(ev[i][0], ev[i + 1][0] if i + 1 < len(ev) else round(l['t1'] + .4, 2), p, ev[i][1]) for i in range(len(ev))]
            elif l['who'] in ('B', 'P') and l.get('text', '').startswith(('Here is the piano’s story', 'Episode ')):
                n = 'h-e' + str(int(l['text'].split('Episode ')[1].split(':')[0].replace('one', '1').replace('two', '2').replace('three', '3').replace('four', '4').replace('five', '5')))
                sp = l['sp']; k0 = next(i for i, x in enumerate(sp) if l['text'][x[1]:].startswith('Episode '))
                hd = {'k': 'hi', 't': sp[k0][0], 'e': round(l['t1'] + .4, 2), 'p': p, 'r': [r4(f['r']) for f in M.W[p][n]]}
                l['mk'] = [m for m in l.get('mk', []) if m['t'] < sp[k0][0]] + [hd]
            if key in OVR:
                sp = l['sp']; E = lambda i: sp[i + 1][0] if i + 1 < len(sp) else round(l['t1'] + .4, 2)
                for i, items in OVR[key].items():
                    l['mk'] = sorted([m for m in l.get('mk', []) if m['t'] != sp[i][0]] + ([hi(sp[i][0], E(i), p, items)] if items else []), key=lambda m: m['t'])
    BX = {int(p['foot']): p['ids'] for p in json.load(open(os.path.join(PS, 'f8-boxes.json')))}
    for ci, L in moments(clips):
        ls = [l for l in clips[ci]['l'] if l['t0'] < L['b'] and l['t1'] > L['a']]
        pg = ls[0]['cue']['p']; ys = []   # where the card must not sit: the lit lines and the cue blocks of the moment's lines
        for l in ls:
            for m in l.get('mk', []):
                if m['p'] == pg and m['e'] > L['a'] and m['t'] < L['b']: ys += [(r[1], r[1] + r[3]) for r in m['r']]
            b = BX[pg].get(l['cue']['r'], {}).get('b');
            if b: ys.append((b[1], b[1] + b[3]))
        L['av'] = [round(min(y[0] for y in ys), 4), round(max(y[1] for y in ys), 4)]
        for l in ls: assert 'lens' not in l, (ci, l['t0']); l['lens'] = L
    return f8
ENG_HOOK = ("  if (L.k.indexOf('pen-') === 0) return drawPen(L.k.slice(4));\n",
            "  if (L.k.indexOf('pen-') === 0) return drawPen(L.k.slice(4));\n  if (L.k.indexOf('mo-') === 0) return drawMo(L, t);\n")
ENG_FN = ("function drawWarm(id) {",
          "function drawMo(L, t) {   // 15 Dec (Director's note 10:47): a small moving example at the moment a phrase names it (moments.js, loaded once)\n"
          "  if (!window.MO) { if (!window.__moLoading) { window.__moLoading = 1; const sc = document.createElement('script'); sc.src = 'moments.js?v=1215'; document.head.appendChild(sc); } return; }\n"
          "  window.MO.draw(lensEl, L, t);\n}\nfunction drawWarm(id) {")
if __name__ == '__main__':
    for name in ('index.html', 'index-preview.html'):
        f = os.path.join(D, name); s = open(f, encoding='utf-8').read()
        CH, _, _ = rl_io.get(s, 'CH'); j = [c['k'] for c in CH].index('F8')
        if any('drawMo' in x for x in [s]): raise SystemExit(name + ': already built (drawMo present)')
        new = build(CH[j]); CH[j] = new; s2 = rl_io.put(s, 'CH', CH)
        for a, b in (ENG_HOOK, ENG_FN):
            assert s2.count(a) == 1, (name, a); s2 = s2.replace(a, b)
        nmk = sum(len(l.get('mk', [])) for c in new['clips'] for l in c['l']); nlen = len({json.dumps(l['lens']) for c in new['clips'] for l in c['l'] if 'lens' in l})
        print(name, 'F8 marks', nmk, 'moments', nlen, 'size', len(s), '->', len(s2))
        if WRITE: open(f, 'w', encoding='utf-8').write(s2)
