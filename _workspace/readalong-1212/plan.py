#!/usr/bin/env python3
"""Read-along sweep, the 25 open Learn chapters (B1-B3, P1-P10, T1-T12). Builds plan-open.json for apply_plan.py.
Same rules as fix_sp.py (S1-S6), plus a gate, because some words here (crotchet, semibreve, hemiola...) had no
dictionary entry and were given rough sounds: a later phrase's new time is used only where the recording itself
confirms it (a clear pause, 0.15 s or more, ends within 0.15 s of the aligned first word). A line with no highlight that fails the gate gets one
phrase for the whole line from its start; a line with a highlight that fails it is left as it is and listed."""
import json, re, subprocess, numpy as np, sys
ROOT = sys.argv[1]
A = json.load(open(sys.argv[2] if len(sys.argv) > 2 else 'align.json'))
src = open(f'{ROOT}/books/read/index.html', encoding='utf-8').read()
i = src.index('const CH = ') + 11; CH, _ = json.JSONDecoder().raw_decode(src[i:])
F = {(c['k'], ci): k['f'].split('?')[0] for c in CH for ci, k in enumerate(c.get('clips', []))}
env = {}
def E(f):
    if f not in env:
        p = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{ROOT}/books/read/' + f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(float)
        env[f] = np.array([np.sqrt((p[j:j + 160] ** 2).mean()) for j in range(0, len(p) - 160, 160)])
    return env[f]
def pause_ends(x):
    e = E(F[(x['ch'], x['clip'])]); a, b = int(x['t0'] * 100), int(x['t1'] * 100); seg = e[a:b]
    if len(seg) < 20: return []
    thr = np.percentile(seg, 60) * 0.12; q = seg < thr; out = []; j = 0
    while j < len(q):
        if q[j]:
            k = j
            while k < len(q) and q[k]: k += 1
            if k - j >= 15: out.append((a + k) / 100)
            j = k
        else: j += 1
    return out
def phrases(text):
    cuts = sorted(set([0] + [m.end() for m in re.finditer(r'[.!?:](?:’|")?\s+', text)] + [len(text)]))
    return [(a, b) for a, b in zip(cuts, cuts[1:]) if text[a:b].strip()]
plan, held, st = [], [], {'added': 0, 'retimed': 0, 'held': 0}
for x in A:
    if x['hits']: continue
    W = x['words']
    if not W:
        if not x['sp']:   # no timing needed: one phrase, the whole line, from its start
            plan.append({'ch': x['ch'], 'clip': x['clip'], 'line': x['line'], 't0': x['t0'], 'text': x['text'], 'old': None, 'sp': [[x['t0'], 0, len(x['text'])]]}); st['added (whole line)'] = st.get('added (whole line)', 0) + 1
        else: held.append((x, 'not aligned')); st['held'] += 1
        continue
    old = x['sp']; P = pause_ends(x)
    conf = lambda T: any(abs(T - p) <= 0.15 for p in P)
    if old:   # keep the existing phrase cuts; move only a phrase more than 0.3 s from its first word, and only when confirmed
        new = [list(s_) for s_ in old]; moved = unconf = 0
        for s_ in new[1:]:
            T = next((w[1] for w in W if w[2] >= s_[1]), None)
            if T is None or abs(s_[0] - T) <= 0.3: continue
            if conf(T): s_[0] = max(x['t0'], round(T - 0.08, 2)); moved += 1
            else: unconf += 1
        if unconf: held.append((x, f'{unconf} phrase(s) off but not confirmed by a pause')); st['held'] += 1
        if moved:
            plan.append({'ch': x['ch'], 'clip': x['clip'], 'line': x['line'], 't0': x['t0'], 'text': x['text'], 'old': old, 'sp': new}); st['retimed'] += 1
        continue
    new = []; ok = True
    for n, (a, b) in enumerate(phrases(x['text'])):
        if n == 0: new.append([x['t0'], a, b]); continue
        T = next(w[1] for w in W if w[2] >= a)
        if not conf(T): ok = False
        new.append([max(x['t0'], round(T - 0.08, 2)), a, b])
    new[-1][2] = len(x['text'])
    if not ok:   # the phrase starts are not confirmed: one phrase, the whole line, from its start
        new = [[x['t0'], 0, len(x['text'])]]; st['added (whole line)'] = st.get('added (whole line)', 0) + 1
        plan.append({'ch': x['ch'], 'clip': x['clip'], 'line': x['line'], 't0': x['t0'], 'text': x['text'], 'old': None, 'sp': new}); continue
    plan.append({'ch': x['ch'], 'clip': x['clip'], 'line': x['line'], 't0': x['t0'], 'text': x['text'], 'old': None, 'sp': new})
    st['added'] += 1
json.dump(plan, open('plan-open.json', 'w'), ensure_ascii=False, indent=0)
print(st)
for x, why in held: print('HELD', x['ch'], x['clip'], x['line'], why, '|', x['text'][:80], '| old', x['sp'])
for p in plan:
    if p['old']: print('RETIME', p['ch'], p['clip'], p['line'], p['old'], '->', p['sp'], '|', p['text'][:60])
