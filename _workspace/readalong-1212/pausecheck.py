# Independent check of the alignment: every clear pause (>=0.15 s) inside a line must end where an aligned word starts.
import json, subprocess, numpy as np, collections
A = json.load(open('align.json')); src = open('books/read/index.html', encoding='utf-8').read()
i = src.index('const CH = ') + 11; CH, _ = json.JSONDecoder().raw_decode(src[i:])
F = {(c['k'], ci): k['f'].split('?')[0] for c in CH for ci, k in enumerate(c.get('clips', []))}
env = {}
def E(f):
    if f not in env:
        p = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'books/read/' + f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(float)
        env[f] = np.array([np.sqrt((p[j:j + 160] ** 2).mean()) for j in range(0, len(p) - 160, 160)])
    return env[f]
st = collections.Counter(); bad = []
for x in A:
    e = E(F[(x['ch'], x['clip'])]); a, b = int(x['t0'] * 100), int(x['t1'] * 100)
    seg = e[a:b]
    if len(seg) < 20: continue
    thr = np.percentile(seg, 60) * 0.12; q = seg < thr
    starts = [w[1] for w in x['words']]
    j = 0
    while j < len(q):
        if q[j]:
            k = j
            while k < len(q) and q[k]: k += 1
            g0, g1 = (a + j) / 100, (a + k) / 100
            if k - j >= 15 and g0 > starts[0] + 0.1 and g1 < x['t1'] - 0.1:
                st['pauses'] += 1
                if any(abs(s - g1) <= 0.15 for s in starts): st['pause ends at a word start'] += 1
                else: st['no word start at pause end'] += 1; bad.append((x['ch'], x['clip'], x['line'], g0, g1, x['text'][:50]))
            j = k
        else: j += 1
print(dict(st))
for r in bad: print(r)
