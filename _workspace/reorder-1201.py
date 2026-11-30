# 1 Dec 2026: Read & listen review fixes that need no new voice, only a new order or a cut.
#  H6  Clara's "That last one is spooky. Mwa-ha-ha!" moved after the diminished-seventh chord (it came before any chord sounded).
#  L3  "Like a pilot checking the plane before take-off!" moved after the thirty-second scan (the checks it refers to).
#  T5  March or waltz: "Quite right." now answers Clara first, then the birthday joke, then the march.
#  L2  Four tools: Clara's "nearly three" and Butler's reply cut; the joke stays once, in Example 2, where it is acted out.
# Usage: python3 reorder-1201.py <books/read dir> <out dir>   (writes index.html and the changed mp3s to <out dir>)
import sys, json, os, subprocess, copy, numpy as np
SRC, OUT = sys.argv[1], sys.argv[2]; SR = 24000; V = '1201'
h = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read(); i = h.index('const CH = ') + 11
CH, n1 = json.JSONDecoder().raw_decode(h[i:])
def load(p):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def quiet(a, t, w=.12):
    """Move a cut point to the quietest 10 ms within +-w s."""
    lo, hi = int((t - w) * SR), int((t + w) * SR); best, bt = 9, t
    for s in range(max(lo, 0), min(hi, len(a) - 240), 48):
        e = float(np.sqrt(np.mean(a[s:s + 240] ** 2)))
        if e < best - 1e-6: best, bt = e, (s + 120) / SR
    return round(bt, 3), best
def shift(l, d, a, b):
    l = copy.deepcopy(l)
    l['t0'] = round(max(l['t0'], a) + d, 2); l['t1'] = round(min(l['t1'], b) + d, 2)
    if 'notes' in l: l['notes'] = [round(v + d, 2) for v in l['notes'] if a - .01 <= v < b]
    if 'mk' in l:
        l['mk'] = [dict(q, t=round(max(q['t'], a) + d, 2), e=round(min(q['e'], b) + d, 2)) for q in l['mk'] if q['e'] > a and q['t'] < b]
        if not l['mk']: l.pop('mk')
    if 'sp' in l: l['sp'] = [[round(s[0] + d, 2)] + list(s[1:]) for s in l['sp']]
    return l
def rebuild(k, ci, plan, tail=.35):
    """plan: list of (a, b, line-or-None, edits). Audio [a,b) is laid down in this order."""
    cl = next(c for c in CH if c['k'] == k)['clips'][ci]; f = cl['f'].split('?')[0]
    a = load(os.path.join(SRC, f)); fade = int(.012 * SR); parts, L, pos = [], [], 0.0
    for (s, e, ln, ed) in plan:
        if s is None: parts.append(np.zeros(int(e * SR), np.float32)); pos += e; continue  # a pause of e seconds
        seg = a[int(s * SR):int(e * SR)].copy()
        if len(seg) > 2 * fade: seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
        if ln is not None:
            m = shift(ln, pos - s, s, e)
            for kk, vv in (ed or {}).items():
                if vv is None: m.pop(kk, None)
                else: m[kk] = vv
            if 'sp' in m and 'text' in m:  # keep phrase spans inside the (possibly shortened) text
                m['sp'] = [x for x in m['sp'] if x[1] < len(m['text'])] or None
                if m['sp'] is None: m.pop('sp')
            L.append(m)
        parts.append(seg); pos += len(seg) / SR
    parts.append(np.zeros(int(tail * SR), np.float32)); y = np.concatenate(parts)
    p = os.path.join(OUT, f); os.makedirs(os.path.dirname(p), exist_ok=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-codec:a', 'libmp3lame', '-b:a', '64k', p], input=y.tobytes(), check=True)
    cl['l'] = L; cl['s'] = round(len(y) / SR); cl['f'] = f + '?v=' + V
    print(k, cl['t'], 'old', round(len(a) / SR, 2), 'new', round(len(y) / SR, 2))
    return a
def bounds(L, n, dur):
    return L[n]['t0'], (L[n + 1]['t0'] if n + 1 < len(L) else dur)
def clip(k, ci): return next(c for c in CH if c['k'] == k)['clips'][ci]
def dur(k, ci): return len(load(os.path.join(SRC, clip(k, ci)['f'].split('?')[0]))) / SR

# H6, clip 0: order 0..2, 4..14, 3
L = clip('H6', 0)['l']; D = dur('H6', 0)
assert L[3]['text'].startswith('That last one is spooky') and L[14]['who'] == 'piano'
plan = [(0, L[0]['t0'], None, None)] + [(*bounds(L, n, D), L[n], None) for n in [0, 1, 2] + list(range(4, 15))]
s3, e3 = bounds(L, 3, D); plan.append((s3, e3, L[3], {'cue': {'p': 92, 'r': 'picture'}}))
rebuild('H6', 0, plan)

# L3, clip 0: order 0,1,2,4,5,3,6
L = clip('L3', 0)['l']; D = dur('L3', 0)
assert L[3]['text'].startswith('Like a pilot') and L[5]['text'].startswith('The thirty-second scan')
plan = [(0, L[0]['t0'], None, None)] + [(*bounds(L, n, D), L[n], {'cue': {'p': 131, 'r': 'table'}} if n == 3 else None) for n in [0, 1, 2, 4, 5, 3, 6]]
rebuild('L3', 0, plan)

# T5, clip 3: 0,1,2,3, "Quite right." (5a), birthday joke (4), "Heavy every two..." (5b), 6
L = clip('T5', 3)['l']; D = dur('T5', 3); a = load(os.path.join(SRC, clip('T5', 3)['f'].split('?')[0]))
assert L[4]['text'].startswith('Which means every birthday') and L[5]['text'].startswith('Quite right.')
cut, e = quiet(a, L[5]['sp'][1][0]); print('T5 cut', cut, 'rms', round(e, 4))
t5a = dict(L[5], text='Quite right.', lens=L[4]['lens'], sp=[[L[5]['t0'], 0, 12]]); t5a.pop('mk', None)
t5b = dict(L[5], text='Heavy every two would be a march. Listen.', sp=[[cut, 0, 34], [L[5]['sp'][2][0], 34, 41]])
s5, e5 = bounds(L, 5, D)
plan = [(0, L[0]['t0'], None, None)] + [(*bounds(L, n, D), L[n], None) for n in [0, 1, 2, 3]]
plan += [(s5, cut, t5a, None), (None, .3, None, None), (*bounds(L, 4, D), L[4], None), (cut, e5, t5b, None), (*bounds(L, 6, D), L[6], None)]
rebuild('T5', 3, plan)

# L2, clip 1: line 0, then only "Three right in a row, then faster." from line 2
L = clip('L2', 1)['l']; D = dur('L2', 1); a = load(os.path.join(SRC, clip('L2', 1)['f'].split('?')[0]))
assert L[1]['text'].startswith('I played it right twice') and L[2]['text'].startswith('Three right in a row')
c1, e1 = quiet(a, L[2]['t0']); c2, e2 = quiet(a, L[2]['sp'][1][0]); print('L2 cuts', c1, c2, 'rms', round(e1, 4), round(e2, 4))
l2 = dict(L[2], text='Three right in a row, then faster.', sp=[[L[2]['t0'], 0, 35]])
plan = [(0, L[0]['t0'], None, None), (L[0]['t0'], L[1]['t0'], L[0], None), (c1, c2, l2, None)]
rebuild('L2', 1, plan)

open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(h[:i] + json.dumps(CH, ensure_ascii=False) + h[i + n1:])
print('ok')
