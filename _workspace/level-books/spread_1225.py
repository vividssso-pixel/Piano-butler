#!/usr/bin/env python3
"""No page heavy at the top, 25 Dec 2026 night (Library window 2; her 23:10 "전체적으로 위로 다 쏠리지 않게 ... 너의 소관이니").

    python3 spread_1225.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of lines_1225.py)

A Workbook page with more than 25 mm empty above its foot line gives that room to the child: every row of a table or list grows (more
room to write), then the space between exercises. No size, word, drawing or answer changes; nothing new is put in."""
import sys, os, json, shutil
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import reset as R
from blocks import blocks
MM = 2.835; FOOT = 772.0; ROW, BLOCK = 13.0, 30.0             # the most a row, and the space between exercises, may gain


def spread(p, n):
    B = blocks(p); size = [(s['origin'][1], s['size']) for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'].strip()]
    if not B: return None
    p = R.flatten(p) if [x for x in p.get_xobjects() if x[2] == 0] else p; src, O = R.objects(p); hold = []; W = {}; ink = []
    for o in O:
        while hold and o['low'] < hold[-1][0]: hold.pop()
        a, b = o['box'][1], o['box'][3]
        if o['kind'] == 'clip':
            if b - a < 600: W[id(o)] = hold[0][1] if hold else (a, b); hold.append((o['d'], W[id(o)]))
            continue
        if b - a > 600 or a > 786: continue
        W[id(o)] = hold[0][1] if hold else (a, b)
        if o['kind'] == 'text': ink.append((a - 8.5, b + 2.5, 't', o))
        else: ink.append((max(a, W[id(o)][0]) if hold else a, min(b, W[id(o)][1]) if hold else b, 'p', o))
    top = min(b[2] for b in B) - 26; body = [i for i in ink if i[0] > top and i[1] < 787]; end = max(i[1] for i in body); room = FOOT - end
    if room < 25 * MM - 13: return None
    heads = []
    for b in B: heads.append(max(o['box'][1] for o in O if o['kind'] == 'path' and o['op'] == 'f' and o['box'][2] - o['box'][0] > 500 and o['box'][3] - o['box'][1] < 1.2 and 8 < b[2] - o['box'][1] < 30))
    pale = sorted({round(o['box'][1], 1) for a, b, k, o in body if o['kind'] == 'path' and o['op'] == 'f' and o['n'] == 4 and o['box'][3] - o['box'][1] < 1.2 and o['box'][2] - o['box'][0] > 60 and min(abs(o['box'][1] - h) for h in heads) > 2 and k == 'p'})
    rules = []                                                    # row lines: full rows only, one per height
    for y in pale:
        w = sum(o['box'][2] - o['box'][0] for a, b, k, o in body if o['kind'] == 'path' and o['op'] == 'f' and abs(o['box'][1] - y) < 0.4 and o['box'][3] - o['box'][1] < 1.2)
        if w > 400 and (not rules or y - rules[-1] > 9): rules.append(y)
    cross = lambda y: any(a < y - 0.2 and b > y + 0.2 for a, b, k, o in body)
    # a row = the space from one line to the next inside one exercise; it grows by e: two thirds above what stands in it, one third below
    rows = [(a, b) for a, b in zip(rules, rules[1:]) if 15 < b - a < 60 and not any(a < h < b for h in heads)]
    e = min(ROW, room * 0.55 / (len(rows) + 1.5)) if rows else 0.0; cap = BLOCK if room - e * len(rows) - BLOCK * (len(B) - 1) < 30 * MM else BLOCK * 1.45; g = min(cap, (room - e * len(rows)) / max(1, len(B) - 1 + 0.6)) if len(B) > 1 else 0.0
    steps = []
    for a, b in rows:                                             # a list's first row has no line above it: it grows as the others do
        if any(abs(b0 - a) < 0.5 for _, b0 in rows): continue
        t = [(y, z) for y, z in size if 2 < a - y < 13]
        if t and min(z for _, z in t) > 9.5: y = min(y for y, _ in t); steps += [(y - 9.5, e * 0.35), (a - 0.6, e * 0.35)]
    for a, b in rows:
        inside = [i for i in body if i[0] > a + 1.2 and i[1] < b + 0.3 and i[3]['box'][3] - i[3]['box'][1] >= 0 and not (i[3]['kind'] == 'path' and i[3]['box'][3] - i[3]['box'][1] < 1.2)]
        lo = max([i[1] for i in inside] + [a + 2]); under = [i[3]['box'][1] for i in body if a + 5 < i[3]['box'][1] < b - 0.6 and i[3]['box'][3] - i[3]['box'][1] < 1.2 and i[3]['kind'] == 'path']
        steps.append((a + 1.0, e * (1.0 if under else 0.5)))      # above the words and boxes; a line to write on keeps its words beside it
        if not under: steps.append((min(b - 0.3, lo), e * 0.5))
    for h in heads[1:]: steps.append((h - 0.5, g))
    steps.sort()
    def f(o):
        if id(o) not in W or o['box'][3] > 787: return None
        a, b = W[id(o)]; held = W[id(o)] != (o['box'][1], o['box'][3]); y = (a + b) / 2 if o['kind'] != 'text' or held else b - 0.5
        if b - a > 36: y = a + 1.0
        d = sum(v for s, v in steps if s < y); return (1.0, 0, 0, 0, d) if d > 0.01 else None
    # what stood side by side must have moved together
    M = [(a, b, o, (f(o) or (0, 0, 0, 0, 0))[4]) for a, b, k, o in body if o['box'][3] - o['box'][1] > 1.2 or k == 't']; bad = set()
    for i, (a, b, o, d) in enumerate(M):
        for a2, b2, o2, d2 in M[i + 1:]:
            if abs(d - d2) > 0.3 and min(b, b2) - max(a, a2) > 3.0 and max(o['box'][0], o2['box'][0]) - min(o['box'][2], o2['box'][2]) < 60: bad.add((round(a), round(a2), round(d - d2, 1)))
    if bad: print('   p.', n, 'moved apart:', sorted(bad)[:8])
    R.place(p, src, O, f); return dict(room=round(room / MM), rows=len(rows), e=round(e, 1), g=round(g, 1), left=round((room - sum(v for s, v in steps)) / MM))


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); w = fitz.open(sys.argv[2]); LOG = []; only = [int(x) for x in sys.argv[4:]]
    for n in only or range(1, len(w) + 1):
        r = spread(w[n - 1], n)
        if r: LOG.append({'book': 'wb', 'page': n, 'old': f'{r["room"]} mm empty at the foot', 'new': f'rows {r["e"]} pt taller, exercises {r["g"]} pt further apart; {r["left"]} mm left', 'boxes': [[30, 60, 565, 789]]}); print(n, r)
    w.save(out + '/wb.pdf', garbage=3, deflate=True); shutil.copyfile(sys.argv[1], out + '/hb.pdf'); json.dump(LOG, open(out + '/fix-1225p.json', 'w'), ensure_ascii=False, indent=1); print(len(LOG), 'pages')
