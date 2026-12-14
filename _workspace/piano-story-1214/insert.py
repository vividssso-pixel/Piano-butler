#!/usr/bin/env python3
"""Put chapter F8 (The piano's story) into Read & listen: page regions (REG) and highlight marks (mk) from the
rendered pages' measured boxes (f8-boxes.json), the clips from f8-clips.json; inserted right after F7 in both
books/read/index.html and index-preview.html (the Learn preview's copy). The data blocks are re-serialised in the
files' own JSON style; everything else in each file is left byte for byte. Usage: insert.py <books/read dir> [--write]"""
import json, sys, os
D = sys.argv[1]; WRITE = '--write' in sys.argv
B = json.load(open('f8-boxes.json')); clips = json.load(open('f8-clips.json'))
pg = {int(s['foot']): s for s in B}
def box(p, *ids):
    bs = [pg[p]['ids'][i]['b'] for i in ids]; x0 = min(b[0] for b in bs); y0 = min(b[1] for b in bs); x1 = max(b[0] + b[2] for b in bs); y1 = max(b[1] + b[3] for b in bs)
    return [round(x0, 4), round(y0, 4), round(x1 - x0, 4), round(y1 - y0, 4)]
def R(b): return {'b': b, 'l': [], 'r': None}
REG = {'148': {'body': R(pg[148]['body']), 'lead': R(box(148, 'lead')), 'clara': R(box(148, 'clara')), 'remember': R(box(148, 'remember')),
               'picture': R(box(148, 'picture')), 'table': R(box(148, 'table')), 'r-h': R(box(148, 'r-h')), 'r-c': R(box(148, 'r-c')),
               'r-p': R(box(148, 'r-p')), 'name': R(box(148, 'h-name', 'name'))},
       '149': {'body': R(pg[149]['body']), 'keys': R(box(149, 'h-grew', 'keys')), 'grew': R(box(149, 'grew')), 'why': R(box(149, 'why')), 'trap': R(box(149, 'trap'))}}
def L(p, i): return pg[p]['lines'][i]
lead = [r for r in L(148, 'lead') if r not in L(148, 'clara')]
def row(p, i): return L(p, i)
# (clip, line) -> (page, rects)
MK = {(0, 0): (148, lead[:2]), (0, 2): (148, row(148, 'r-h')), (0, 4): (148, row(148, 'r-h')), (0, 5): (148, row(148, 'r-c')), (0, 6): (148, row(148, 'r-p')),
      (0, 8): (148, L(148, 'clara')), (0, 9): (148, L(148, 'remember')),
      (1, 0): (148, L(148, 'name')[0:2]), (1, 1): (148, L(148, 'name')[1:4]), (1, 3): (148, L(148, 'name')[3:]),
      (2, 2): (148, row(148, 'r-c')),
      (3, 0): (149, row(149, 'g-61')), (3, 1): (149, row(149, 'g-88')), (3, 4): (149, row(149, 'g-knee') + row(149, 'g-ped')),
      (3, 9): (149, row(149, 'g-felt') + row(149, 'g-iron')), (3, 10): (149, row(149, 'g-esc')),
      (4, 0): (149, L(149, 'why')), (4, 1): (149, L(149, 'why')), (4, 3): (149, L(149, 'why')), (4, 4): (149, L(149, 'trap'))}
V = '?v=1214'
for ci, k in enumerate(clips):
    k['f'] += V
    for li, l in enumerate(k['l']):
        if (ci, li) in MK:
            p, rs = MK[(ci, li)]; assert rs, (ci, li)
            l['mk'] = [{'k': 'hi', 't': l['t0'], 'e': round(l['t1'] + .4, 2), 'p': p, 'r': [[round(v, 4) for v in r] for r in rs]}]
CH8 = {'k': 'F8', 'part': 'Part VIII · Shape and style', 't': '8 · The piano’s story', 'pages': [148, 149], 'clips': clips}
for name in ('index.html', 'index-preview.html'):
    f = os.path.join(D, name); s = open(f, encoding='utf-8').read()
    i = s.index('const CH = ') + len('const CH = '); CH, n = json.JSONDecoder().raw_decode(s[i:])
    # the file's own serialisation must round-trip, so only the new chapter changes
    for sep in ((', ', ': '),):
        if json.dumps(CH, ensure_ascii=False, separators=sep) == s[i:i + n]: break
    else: raise SystemExit(f'{name}: CH does not round-trip')
    assert 'F8' not in [c['k'] for c in CH]
    j = [c['k'] for c in CH].index('F7'); CH.insert(j + 1, CH8)
    s = s[:i] + json.dumps(CH, ensure_ascii=False, separators=(', ', ': ')) + s[i + n:]
    ri = s.index('const REG = ') + len('const REG = '); RG, rn = json.JSONDecoder().raw_decode(s[ri:])
    if json.dumps(RG, ensure_ascii=False, separators=(', ', ': ')) != s[ri:ri + rn]: raise SystemExit(f'{name}: REG does not round-trip')
    assert '148' not in RG and '149' not in RG; RG.update(REG)
    s = s[:ri] + json.dumps(RG, ensure_ascii=False, separators=(', ', ': ')) + s[ri + rn:]
    print(name, 'chapters', len(CH), 'REG pages', len(RG))
    if WRITE: open(f, 'w', encoding='utf-8').write(s)
