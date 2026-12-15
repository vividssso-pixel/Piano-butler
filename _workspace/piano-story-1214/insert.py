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
# 15 Dec (Director's note 01:01; her 01:00 "이렇게 하이라이트 겹치는건 뭐지"): marks used to hold the block's element box AND the line
# boxes inside it (painted twice), and lit the whole block for every phrase. Now each phrase ('sp': start, first and last
# character of the phrase in the line's text) lights only the page lines that say it, read from the words on the rendered
# page (f8-words.json by words.js: one fragment per text block and line, so no two boxes overlap).
W = {int(s['foot']): s['frag'] for s in json.load(open('f8-words.json'))}
import re
STOP = set('a an and the of to in on is it its that this with for as at by be are was were or but so if not no you your i my we he his she her they them their there here what how when one two do does did can cannot from up down out than then too very just also only all more most much each every'.split())
def toks(t): return [w for w in re.findall(r"[a-z0-9]+", t.lower().replace('’', "'").replace("'s", '')) if w not in STOP and len(w) > 1]
def frags(p, r):
    fr = W[p]
    if r[0] == 'c' and r[1:].isdigit(): out = fr.get('h-' + r, []) + fr[r]
    elif r[0] == 'e' and r[1:].isdigit():
        cl = {json.dumps(f['r']) for f in fr.get('clara' + r[1:], [])}; out = [f for f in fr[r] if json.dumps(f['r']) not in cl]
    else: out = fr[r]
    return out
def phrase_marks(l, p, r):
    fs = frags(p, r); assert fs, (p, r)
    sp = l.get('sp') or [[l['t0'], 0, len(l['text'])]]
    phs = [(t, set(toks(l['text'][a:b]))) for t, a, b in sp]
    def qual(f, ph):   # shared words count only when they are a real part of the line: two or more and at least 40 % of its words, or one of a line of at most three
        ft = set(toks(f['t'])); n = len(ft & ph)
        return n if (n >= 2 and n >= .4 * len(ft)) or (n == 1 and len(ft) <= 3) else 0
    sc = [[qual(f, ph) for _, ph in phs] for f in fs]
    raw = [[len(set(toks(f['t'])) & ph) for _, ph in phs] for f in fs]
    # monotone assignment: each fragment to one phrase (in order) or to none, best total score
    NP = len(phs); best = {(-1, 0): (0, [])}
    for j in range(len(fs)):
        nxt = {}
        for (pi, _), (v, path) in best.items():
            for q in range(max(pi, 0), NP):
                if sc[j][q] > 0:
                    cand = (v + sc[j][q], path + [q])
                    if (q, 0) not in nxt or cand[0] > nxt[(q, 0)][0]: nxt[(q, 0)] = cand
            cand = (v, path + [None])
            if (pi, 0) not in nxt or cand[0] > nxt[(pi, 0)][0]: nxt[(pi, 0)] = cand
        best = nxt
    _, path = max(best.values(), key=lambda x: x[0])
    sets = [[j for j, q in enumerate(path) if q == i] for i in range(NP)]
    for i, js in enumerate(sets):   # a phrase is said in one place: keep its best group of neighbouring lines
        if js and not (r[0] == 't' and r[1:].isdigit()):   # (not in a table: its cells are read across the rows)
            groups = [[js[0]]]
            for j in js[1:]:
                (groups[-1].append(j) if j - groups[-1][-1] <= 1 else groups.append([j]))
            js[:] = max(groups, key=lambda g: (sum(raw[j][i] for j in g), -g[0]))
    for i, js in enumerate(sets):   # a sentence that runs on from the line before or into the next one lights that line too
        if not js:   # no line is mostly this phrase: the one line sharing the most words with it (two at least)
            j = max(range(len(fs)), key=lambda j: raw[j][i])
            if raw[j][i] >= 2: js.append(j)
        if js:
            for j in (js[0] - 1, js[-1] + 1):
                if 0 <= j < len(fs) and j not in js and raw[j][i] >= 2: js.append(j)
            js.sort()
            strong = [j for j in js if raw[j][i] >= 2]   # one run of lines, no gaps, between the lines that share two words or more;
            if strong:                                    # a short line (a heading) only when it touches that run
                run = set(range(strong[0], strong[-1] + 1))
                js[:] = sorted(run | {j for j in js if j + 1 in run or j - 1 in run})
            else: js[:] = list(range(js[0], js[-1] + 1))
    mk = []
    for i, js in enumerate(sets):
        if not js: continue
        e = sp[i + 1][0] if i + 1 < NP else round(l['t1'] + .4, 2)
        mk.append({'k': 'hi', 't': sp[i][0], 'e': e, 'p': p, 'r': [[round(v, 4) for v in fs[j]['r']] for j in js]})
    if not mk and r.startswith('clara'):   # "Exactly." beside Clara's bubble: light the bubble while it is said
        mk = [{'k': 'hi', 't': l['t0'], 'e': round(l['t1'] + .4, 2), 'p': p, 'r': [[round(v, 4) for v in f['r']] for f in fs]}]
    return mk
REG = {}
import hashlib
def V(f):   # 15 Dec (Director's note 13:17): each clip's URL carries its own file's hash, so a new recording is heard by everyone at once
    return '?v=' + hashlib.md5(open(os.path.join(D, f), 'rb').read()).hexdigest()[:8]
used = {}
for ci, k in enumerate(clips):
    k['f'] += V(k['f'])
    for l in k['l']:
        cue = l.get('cue') or {}
        p, r = cue.get('p'), cue.get('r')
        if p is None or r == 'body': continue
        used.setdefault(p, set()).add(r)
        if l['who'] in ('B', 'P'):
            if r in PICS:   # a picture: one box while the line is said
                l['mk'] = [{'k': 'hi', 't': l['t0'], 'e': round(l['t1'] + .4, 2), 'p': p, 'r': [box(p, r)]}]
            else:
                l['mk'] = phrase_marks(l, p, r)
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
