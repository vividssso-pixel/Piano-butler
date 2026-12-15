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
def fr_text(p, block, sub):   # the page lines of a block whose words contain sub ('=x': exactly x)
    fs = [f for f in M.W[p][block] if (f['t'] == sub[1:] if sub.startswith('=') else sub in f['t'])]; assert fs, (p, block, sub); return [r4(f['r']) for f in fs]
def hi(t, e, p, items): return {'k': 'hi', 't': t, 'e': e, 'p': p, 'r': [r for b, sub in items for r in fr_text(p, b, sub)]}
# 15 Dec 13:17 (the fun rewrite): every rule below names its line by (clip, the start of its text), not by a time, so a new
# recording keeps them. Times come from the clips (t0, t1, sp, notes) and from the word times build_audio.py writes
# (f8-clips-wordtimes.json: [clip][line] -> [[time, first character of the word]]).
WT = json.load(open(os.path.join(PS, 'f8-clips-wordtimes.json')))
# a phrase -> what it lights, in place of the rule's text marks: [(block, words)] text lines, ['part.name', ...] a picture part
# (framed box), [] nothing. PHR: (clip, text start) -> {phrase: ...} or a list for every phrase.
PHR = {
 (0, 'Not quite, Clara.'): {1: ['picture.harpsichord']},
 (0, 'The harpsichord plucks.'): ['picture.harpsichord'], (0, 'And now, as hard'): ['picture.harpsichord'],
 (0, 'That sounded exactly'): ['picture.harpsichord'], (0, 'It did. Press gently'): ['picture.harpsichord'],
 (0, 'Obviously.'): [], (0, 'The clavichord pushes.'): ['picture.clavichord'], (0, 'And what does that'): ['picture.clavichord'],
 (0, 'It is very quiet.'): ['picture.clavichord'], (0, 'And the piano strikes.'): ['picture.piano'], (0, 'Now that one I can'): ['picture.piano'],
 (1, 'So they cheated?'): [], (1, 'They were clever'): [], (1, 'Half? And the other'): [], (1, 'Silence, beautifully'): [],
 (1, 'I can hear the gaps'): [], (1, 'Good ears.'): [],
 (2, 'Bach gave the new piano'): [], (2, 'An honest one.'): {0: []}, (2, 'The king gave him'): {0: [('c1', 'The king gave him a theme')]},
 (2, 'Made it up on the spot'): [], (2, 'Then keep practising'): [],
 (3, 'They had sixty-one keys'): {2: [('t2', 'no ped'), ('t2', '=yet')]}, (3, 'With your knee?'): {0: [('t2', 'lifted by a lever')], 1: []},
 (3, 'Only the dampers'): [], (3, 'Now, true or not?'): {0: []}, (3, 'True! Mozart played'): [], (3, 'Light and clear. Got it.'): [], (3, 'And no knees.'): [],
 (4, 'Jangled?'): [('c2', 'hammer fall straight back, a note never jangled')], (4, 'Rattled on'): [], (4, 'The piano maker joined'): [], (4, 'On his own pianos'): [], (4, 'Did he like them?'): [], (4, 'Very much. He wrote'): [('c2', 'He wrote to his father that')],
 (5, 'In Beethoven’s lifetime'): [[('e3', 'In Beethoven’s lifetime')], ['keys.k61'], ['keys.k68', 'keys.k73']],
 (5, 'Did they just keep'): ['keys.k61', 'keys.k68', 'keys.k73'], (5, 'At both ends.'): [['keys.k61', 'keys.k73'], ['keys.k61', 'keys.k73']],
 (5, 'The second one is showing'): ['keys.k73'], (5, 'Growing, Clara.'): ['keys.k61', 'keys.k68', 'keys.k73'],
 (5, 'Eight hundred!'): [('good3', 'nearly 800 times')], (5, 'Someone very patient.'): {0: []},
 (6, 'A grand piano as a present?'): [], (6, 'Socks are easier'): [], (6, 'Beethoven’s piano, then'): [], (6, 'And now a museum’s.'): [('c3', 'the Hungarian National Museum in Budapest')],
 (7, 'Is it stuck?'): [('r4-esc', 'the same note repeated'), ('r4-esc', '=fast')], (7, 'No, Clara. That is'): [('r4-esc', 'the same note repeated'), ('r4-esc', '=fast')],
 (7, 'Now that one sings.'): [], (7, 'It does. The pedal helps.'): [],
 (8, 'His first Paris concert'): [], (8, 'In Pleyel’s rooms, Clara.'): {0: [('c4', 'the rooms of the piano maker Pleyel')], 1: []},
 (9, 'Three pedals!'): {1: [('clara5', 'Three pedals!')]}, (9, 'On a grand, the left pedal'): ['pedals.left'],
 (9, 'And the right one makes'): ['pedals.right'], (9, 'Then let us hear it.'): {0: ['pedals.right']}, (9, 'It’s still ringing!'): ['pedals.right'], (9, 'As it should.'): ['pedals.right'],
 (10, 'At the end? So I hear'): {0: [('c5', 'He put each title at the end of the piece')]}, (10, 'Exactly. No peeking.'): {1: []},
 (10, 'Pluck, push, strike. I remember'): [], (10, 'Splendid.'): [],
}
# the piano notes: the part that sounds (clip, text start of the line before) -> [(note index, part)]
NOTE = {(0, 'First, a quiz.'): [(0, 'picture.harpsichord')], (0, 'The harpsichord plucks.'): [(0, 'picture.harpsichord')],
        (0, 'And now, as hard'): [(0, 'picture.harpsichord')], (0, 'And the piano strikes.'): [(0, 'picture.piano')],
        (5, 'At both ends.'): [(0, 'keys.k61'), (1, 'keys.k73')], (9, 'Then let us hear it.'): [(0, 'pedals.right')]}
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
class Lines:   # find lines and times by text
    def __init__(s, clips): s.c = clips
    def i(s, ci, start):
        ix = [k for k, l in enumerate(s.c[ci]['l']) if (l.get('text') or '').startswith(start)]; assert len(ix) == 1, (ci, start, ix); return ix[0]
    def L(s, ci, start): return s.c[ci]['l'][s.i(ci, start)]
    def after(s, ci, start, n=1): return s.c[ci]['l'][s.i(ci, start) + n]   # the line n after it (a sound line)
    def ph(s, ci, start, n): return s.L(ci, start)['sp'][n][0]
    def word(s, ci, start, w, nth=0):   # the time a word of the line is said (from the alignment)
        k = s.i(ci, start); txt = s.c[ci]['l'][k]['text']; pos = -1
        for _ in range(nth + 1): pos = txt.index(w, pos + 1)
        wt = WT[ci][k]; assert wt, (ci, start, 'no word times'); return next(t for t, c in wt if c >= pos)
def moments(clips):
    X = Lines(clips); mo = []
    h1, h2 = X.after(0, 'The harpsichord plucks.')['notes'], X.after(0, 'And now, as hard')['notes']
    mo.append((0, {'k': 'mo-pluck', 'h': 'Harpsichord · a quill plucks', 'a': X.L(0, 'The harpsichord plucks.')['t0'], 'b': X.L(0, 'The clavichord pushes.')['t0'],
                   'ev': [[X.word(0, 'The harpsichord plucks.', 'catches')]] + [[t] for t in h1 + h2],
                   'lab': [[h1[0], X.L(0, 'And now, as hard')['t0'], 'gently'], [h2[0], X.L(0, 'That sounded exactly')['t0'], 'hard'],
                           [X.L(0, 'That sounded exactly')['t0'], X.L(0, 'The clavichord pushes.')['t0'], 'gently or hard: much the same']]}))
    mo.append((0, {'k': 'mo-tangent', 'h': 'Clavichord · a tangent pushes and stays', 'a': X.L(0, 'The clavichord pushes.')['t0'], 'b': X.L(0, 'And the piano strikes.')['t0'],
                   'hold': [[X.word(0, 'The clavichord pushes.', 'presses'), X.L(0, 'The clavichord pushes.')['t1']]],
                   'lab': [[X.word(0, 'It is very quiet.', 'very'), X.L(0, 'And the piano strikes.')['t0'], 'very quiet']]}))
    pf = X.after(0, 'And the piano strikes.'); st = X.L(0, 'And the piano strikes.')['sp']; ns = pf['notes']
    mo.append((0, {'k': 'mo-hammer', 'h': 'Piano · a hammer strikes, falls back', 'a': st[0][0], 'b': pf['t1'],
                   'ev': [[X.word(0, 'And the piano strikes.', 'hits'), .6], [st[3][0] + .45, .25], [st[5][0] + .45, 1]] + [[t, a] for t, a in zip(ns, (.25, 1))],
                   'lab': [[st[3][0], st[4][0], 'soft'], [st[5][0], ns[0], 'loud'], [ns[0], ns[1], 'soft'], [ns[1], pf['t1'], 'loud']]}))
    det = X.after(1, 'Usually, yes.'); leg = X.after(1, 'Usually, yes.', 2)
    mo.append((1, {'k': 'mo-roll', 'h': 'The same notes: detached, then legato', 'a': X.ph(1, 'Usually, yes.', 2), 'b': leg['t1'],
                   'rows': [{'lab': 'detached', 'n': tune(spec('DET'), det['notes'])}, {'lab': 'legato', 'n': tune(spec('LEG'), leg['notes'])}]}))
    kp = X.after(5, 'At both ends.')
    a5 = X.ph(5, 'At both ends.', 1)
    mo.append((5, {'k': 'mo-kbd', 'h': 'The top note of each keyboard', 'a': a5, 'b': X.L(5, 'The second one is showing')['t1'],
                   'br': [[29, 89, '61 keys: Mozart', a5, kp['notes'][0]], [24, 96, '73 keys: Beethoven’s Broadwood', a5, kp['notes'][1]]],
                   'lit': [[kp['notes'][0], 89], [kp['notes'][1], 96]]}))
    w3 = X.after(5, 'Yes. Music was written'); p3l = X.after(5, 'Yes. Music was written', 2); p3 = p3l['notes']; up3 = round(p3[-1] + .62 * 3, 2)
    mo.append((5, {'k': 'mo-roll', 'h': 'Three short notes: without the pedal, then with it', 'a': X.ph(5, 'Yes. Music was written', 2), 'b': p3l['t1'],
                   'same': 1, 'rows': [{'lab': 'without', 'n': [[t, .25, m] for t, m in zip(w3['notes'], (60, 64, 67))]},
                            {'lab': 'with pedal', 'n': [[t, round(up3 - t, 2), m] for t, m in zip(p3, (60, 64, 67))], 'ped': [p3[0], up3]}]}))
    mo.append((7, {'k': 'mo-hammer', 'h': 'Double escapement: the same note repeated fast', 'a': X.ph(7, 'Inside, the piano', 2), 'b': X.L(7, 'Is it stuck?')['t1'],
                   'ev': [[t, .5] for t in X.after(7, 'Inside, the piano')['notes']]}))
    lgl = X.after(7, 'Good to know: Romantic')
    lg = tune('E5*2 D5 C5 D5*2 G4*2 E5 F5 E5 D5 C5*3', lgl['notes']); up4 = round(lg[-1][0] + lg[-1][1] + .62, 2)
    mo.append((7, {'k': 'mo-roll', 'h': 'A singing legato tune, with the pedal', 'a': X.ph(7, 'Good to know: Romantic', 3), 'b': lgl['t1'],
                   'rows': [{'lab': 'legato', 'n': lg, 'ped': [lg[0][0], up4], 'chg': [lg[3][0], lg[5][0], lg[9][0]]}]}))
    p5l = X.after(9, 'Then let us hear it.'); p5 = p5l['notes']; up5 = round(p5[-1] + .62 * 4, 2)
    mo.append((9, {'k': 'mo-roll', 'h': 'With the right pedal down, notes ring on together', 'a': X.ph(9, 'Then let us hear it.', 3), 'b': p5l['t1'],
                   'rows': [{'lab': 'right pedal', 'n': [[t, round(up5 - t, 2), m] for t, m in zip(p5, (60, 67, 74, 81, 88))], 'ped': [p5[0], up5]}]}))
    return mo
def part_or_text(t, e, p, item):
    if not item: return None
    return hi(t, e, p, item) if isinstance(item[0], tuple) else blk(t, e, p, *item)
def build(f8):
    f8 = copy.deepcopy(f8); clips = f8['clips']; X = Lines(clips)
    keyed = {}
    for (ci, start) in PHR: keyed[(ci, X.i(ci, start))] = PHR[(ci, start)]
    notes = {}
    for (ci, start), ev in NOTE.items(): notes[(ci, X.i(ci, start) + 1)] = ev
    for ci, c in enumerate(clips):
        for li, l in enumerate(c['l']):
            cue = l.get('cue') or {}; p, r = cue.get('p'), cue.get('r'); key = (ci, li)
            sp = l.get('sp') or [[l['t0'], 0, len(l.get('text') or '')]]
            E = lambda i: sp[i + 1][0] if i + 1 < len(sp) else round(l['t1'] + .4, 2)
            if key in notes:
                ev = notes[key]; T = [l['notes'][n] for n, _ in ev]
                l['mk'] = [blk(T[i], T[i + 1] if i + 1 < len(T) else round(l['t1'] + .4, 2), p, ev[i][1]) for i in range(len(ev))]; continue
            if l['who'] in ('B', 'P') and 'Episode ' in (l.get('text') or ''):
                n = 'h-e' + str(int(l['text'].split('Episode ')[1].split(':')[0].replace('one', '1').replace('two', '2').replace('three', '3').replace('four', '4').replace('five', '5')))
                k0 = next(i for i, x in enumerate(sp) if l['text'][x[1]:].lstrip().startswith('Episode '))
                hd = {'k': 'hi', 't': sp[k0][0], 'e': round(l['t1'] + .4, 2), 'p': p, 'r': [r4(f['r']) for f in M.W[p][n]]}
                l['mk'] = [m for m in l.get('mk', []) if m['t'] < sp[k0][0]] + [hd]
            if key in keyed:
                rule = keyed[key]
                if isinstance(rule, dict): per = rule
                elif rule and isinstance(rule[0], list): assert len(rule) == len(sp), (key, l['text']); per = dict(enumerate(rule))
                else: per = {i: rule for i in range(len(sp))}
                mk = [m for m in l.get('mk', []) if not any(abs(m['t'] - sp[i][0]) < .001 for i in per)]
                # a whole-picture box (insert.py's mark for a picture cue) gives way to the parts
                if r in ('picture', 'keys', 'pedals'): mk = []
                for i, item in per.items():
                    m = part_or_text(sp[i][0], E(i), p, item)
                    if m: mk.append(m)
                l['mk'] = sorted(mk, key=lambda m: m['t'])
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
        built = 'function drawMo(' in s
        new = build(CH[j]); CH[j] = new; s2 = rl_io.put(s, 'CH', CH)
        for a, b in (ENG_HOOK, ENG_FN):
            if built: assert s2.count(b) == 1, (name, 'engine hook'); continue
            assert s2.count(a) == 1, (name, a); s2 = s2.replace(a, b)
        nmk = sum(len(l.get('mk', [])) for c in new['clips'] for l in c['l']); nlen = len({json.dumps(l['lens']) for c in new['clips'] for l in c['l'] if 'lens' in l})
        print(name, 'F8 marks', nmk, 'moments', nlen, 'size', len(s), '->', len(s2))
        if WRITE: open(f, 'w', encoding='utf-8').write(s2)
