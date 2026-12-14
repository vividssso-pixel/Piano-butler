#!/usr/bin/env python3
"""Put chapter F8 (The piano's story, five episodes, pp. 148-152) into Read & listen, in place of 6c7fd6c's two-page
version: page regions (REG 148-152) and highlight marks (mk) from the rendered pages' measured boxes (f8-boxes.json), the
clips from f8-clips.json. The old F8 entry and REG 148/149 are replaced; F8 stays right after F7; everything else in
books/read/index.html and index-preview.html is left byte for byte. Usage: insert.py <books/read dir> [--write]"""
import json, sys, os
D = sys.argv[1]; WRITE = '--write' in sys.argv
B = json.load(open('f8-boxes.json')); clips = json.load(open('f8-clips.json'))
pg = {int(s['foot']): s for s in B}; PAGES = sorted(pg)
assert PAGES == [148, 149, 150, 151, 152], PAGES
def box(p, *ids):
    bs = [pg[p]['ids'][i]['b'] for i in ids]; x0 = min(b[0] for b in bs); y0 = min(b[1] for b in bs); x1 = max(b[0] + b[2] for b in bs); y1 = max(b[1] + b[3] for b in bs)
    return [round(x0, 4), round(y0, 4), round(x1 - x0, 4), round(y1 - y0, 4)]
def R(b): return {'b': b, 'l': [], 'r': None}
PICS = {'picture', 'keys', 'pedals'}
def lines(p, i):   # text lines of a block; a paragraph without its Clara bubble; a picture as one box
    if i in PICS: return [box(p, i)]
    ls = pg[p]['lines'][i]; n = i[1:] if i[0] == 'e' and i[1:].isdigit() else None
    if n: ls = [r for r in ls if r not in pg[p]['lines'].get('clara' + n, [])]
    if i[0] == 'c' and i[1:].isdigit(): ls = pg[p]['lines']['h-' + i] + ls
    return ls
REG = {}
V = '?v=1214e'
used = {}
for ci, k in enumerate(clips):
    k['f'] += V
    for l in k['l']:
        cue = l.get('cue') or {}
        p, r = cue.get('p'), cue.get('r')
        if p is None or r == 'body': continue
        used.setdefault(p, set()).add(r)
        if l['who'] in ('B', 'P'):
            rs = lines(p, r); assert rs, (ci, r)
            l['mk'] = [{'k': 'hi', 't': l['t0'], 'e': round(l['t1'] + .4, 2), 'p': p, 'r': [[round(v, 4) for v in x] for x in rs]}]
for p in PAGES:
    REG[str(p)] = {'body': R(pg[p]['body'])}
    for r in sorted(used.get(p, ())):
        ids = [r] + (['h-' + r] if r[0] == 'c' and r[1:].isdigit() else []) + (['h-' + r] if r[0] == 'e' and r[1:].isdigit() else [])
        REG[str(p)][r] = R(box(p, *ids))
CH8 = {'k': 'F8', 'part': 'Part VIII · Shape and style', 't': '8 · The piano’s story', 'pages': PAGES, 'clips': clips}
for name in ('index.html', 'index-preview.html'):
    f = os.path.join(D, name); s = open(f, encoding='utf-8').read()
    i = s.index('const CH = ') + len('const CH = '); CH, n = json.JSONDecoder().raw_decode(s[i:])
    if json.dumps(CH, ensure_ascii=False, separators=(', ', ': ')) != s[i:i + n]: raise SystemExit(f'{name}: CH does not round-trip')
    ks = [c['k'] for c in CH]; j = ks.index('F8'); assert ks[j - 1] == 'F7'
    CH[j] = CH8
    s = s[:i] + json.dumps(CH, ensure_ascii=False, separators=(', ', ': ')) + s[i + n:]
    ri = s.index('const REG = ') + len('const REG = '); RG, rn = json.JSONDecoder().raw_decode(s[ri:])
    if json.dumps(RG, ensure_ascii=False, separators=(', ', ': ')) != s[ri:ri + rn]: raise SystemExit(f'{name}: REG does not round-trip')
    for p in ('148', '149', '150', '151', '152'): RG.pop(p, None)
    RG.update(REG)
    s = s[:ri] + json.dumps(RG, ensure_ascii=False, separators=(', ', ': ')) + s[ri + rn:]
    print(name, 'chapters', len(CH), 'REG pages', len(RG), 'F8 clips', len(clips))
    if WRITE: open(f, 'w', encoding='utf-8').write(s)
