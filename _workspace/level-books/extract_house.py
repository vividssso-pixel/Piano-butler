#!/usr/bin/env python3
"""Which room is in which level: copied out of the house (drills.src.html), never typed by hand.

    python3 _workspace/level-books/extract_house.py        (from the repo root; reads drills.src.html, writes house.json here)

drills.src.html belongs to the Dollhouse: this only READS it. house.json = HB_GRADE_FLOORS (levels, in order, with their
room ids) + HB_ROOMS (each room's name, Handbook pages, Workbook pages). The level books are built from house.json alone.
Prints what changed against the house.json that was there, so a moved room is seen before the books are built again.
"""
import re, json, hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..')
s = open(os.path.join(ROOT, 'drills.src.html'), encoding='utf8').read()
def grab(name):
    m = re.search(r'const ' + name + r'\s*=\s*', s)
    obj, _ = json.JSONDecoder().raw_decode(s[m.end():]); return obj
new = {'from': 'drills.src.html HB_GRADE_FLOORS + HB_ROOMS', 'src_md5': hashlib.md5(s.encode()).hexdigest(), 'floors': grab('HB_GRADE_FLOORS'), 'rooms': grab('HB_ROOMS')}
p = os.path.join(HERE, 'house.json')
if os.path.exists(p):
    old = json.load(open(p)); R0 = {r['id']: r for r in old['rooms']}; R1 = {r['id']: r for r in new['rooms']}; n = 0
    if len(old['floors']) != len(new['floors']): n += 1; print('LEVELS:', len(old['floors']), '->', len(new['floors']))
    for f0, f1 in zip(old['floors'], new['floors']):
        if f0['ids'] != f1['ids']: n += 1; print('ROOMS MOVED in', f1['en'][0], ':', [R0.get(i, {}).get('en', i) for i in f0['ids']], '->', [R1[i]['en'] for i in f1['ids']])
        if f0['en'] != f1['en']: n += 1; print('SENTENCE CHANGED in', f1['en'][0], ':', f0['en'][1], '->', f1['en'][1])      # printed on the covers, the contents and Handbook pp. 9-10
    for i in R1:
        a, b = R0.get(i), R1[i]
        if not a: n += 1; print('NEW ROOM', b['en']); continue
        for k in ('en', 'pages'):
            if a.get(k) != b.get(k): n += 1; print('CHANGED', b['en'], k, a.get(k), '->', b.get(k))
        if (a.get('wb') or [0, 0])[1] != (b.get('wb') or [0, 0])[1]: n += 1; print('CHANGED', b['en'], 'workbook pages', (a.get('wb') or [0, 0])[1], '->', (b.get('wb') or [0, 0])[1])
    print(n, 'difference(s) against the house.json that was here' + ('' if n else ': nothing to rebuild for the house'))
json.dump(new, open(p, 'w'), ensure_ascii=False, indent=0)
print(len(new['floors']), 'levels,', len(new['rooms']), 'rooms ->', os.path.relpath(p, ROOT))
