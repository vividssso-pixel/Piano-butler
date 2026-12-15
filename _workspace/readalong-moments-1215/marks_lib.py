"""The phrase-marks rule of _workspace/piano-story-1214/insert.py (15 Dec 01:01), copied unchanged so F8 and Baroque 1 use one
rule: each spoken phrase lights only the page lines that say it. W: {page: {block id: [fragments]}} from words.js."""
import json, re
W = {}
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
