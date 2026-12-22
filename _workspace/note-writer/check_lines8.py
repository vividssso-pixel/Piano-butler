# Checks every reading line of Note Writer Book 8 (nw6.py's nw5-letters-lines.json): bars add up (6/8 = 3 crotchets, and each
# half of a 6/8 bar is one group of three quavers); semiquavers come four to a beat; only time signatures met; every note inside
# the hand position; moves up to a 5th; ties join the same pitch; the colour count; the line ends on the key's home note and on
# a long note; no known tune; no line twice (Books 1-5).
import json, gen
import nw8 as nw5
from gen import dnum
L = json.load(open('nw8-letters-lines.json'))
seen = [l['notes'] for f in ('nw1-letters-lines.json', 'nw2-letters-lines.json', 'nw3-letters-lines.json', 'nw4-letters-lines.json', 'nw5-letters-lines.json', 'nw6-letters-lines.json', 'nw7-letters-lines.json') for v in json.load(open(f)).values() for l in v]
bad = []; n = 0
for w, lines in L.items():
    w = int(w); wk = nw5.WEEKS[w - 1]; tss = set(t for x in nw5.WEEKS[:w] for t in x['ts']) | {'4/4', '3/4', '6/8'}
    for i, l in enumerate(lines):
        n += 1; tag = f'week {w} line {i + 1}'; ts = l['ts']; bl = nw5.blen(ts)
        pos = l['pos']; win = set(pos[1] + (pos[2] if pos[0] == 'LR' else []))
        if ts not in tss: bad.append((tag, 'time signature not met'))
        if ts == '6/8' and '6/8' not in sum((x['ts'] for x in nw5.WEEKS[:w]), []): bad.append((tag, '6/8 before its week'))
        for bi, bar in enumerate(l['bars']):
            if abs(sum(el[1] for el in bar) - bl) > 1e-6: bad.append((tag, 'bar sum', bar))
            p_ = 0.0; edges = []
            for el in bar:
                edges.append(round(p_, 6)); p_ += el[1]
            if ts == '6/8' and 1.5 not in [round(e, 6) for e in edges] + [None] and not (len(bar) == 1 and bar[0][1] == 3): bad.append((tag, '6/8 bar not in two groups', bar))
            for k2, el in enumerate(bar):   # a triplet: three thirds starting on a beat; a dotted quaver is followed by a semiquaver in its beat
                if abs(el[1] - 1 / 3) < 1e-6 and (k2 == 0 or abs(bar[k2 - 1][1] - 1 / 3) > 1e-6):
                    g3 = bar[k2:k2 + 3]
                    if len(g3) < 3 or any(abs(e[1] - 1 / 3) > 1e-6 for e in g3) or abs(edges[k2] - round(edges[k2])) > 1e-6: bad.append((tag, 'triplet not on a beat', bar))
                    if 'trip' not in wk['rh']: bad.append((tag, 'triplet not met'))
                if el[1] == .75:
                    if k2 + 1 >= len(bar) or bar[k2 + 1][1] != .25 or abs(edges[k2] - round(edges[k2])) > 1e-6: bad.append((tag, 'dotted quaver without its semiquaver', bar))
                    if 'dqs' not in wk['rh']: bad.append((tag, 'dotted quaver not met'))
            k = 0
            while k < len(bar):
                if bar[k][1] == .25 and k and bar[k - 1][1] == .75: k += 1; continue
                if bar[k][1] == .25:
                    g = bar[k:k + 4]
                    if len(g) < 4 or any(e[1] != .25 for e in g) or edges[k] != int(edges[k]): bad.append((tag, 'semiquavers not four to a beat', bar))
                    if 'ssss' not in wk['rh']: bad.append((tag, 'semiquavers not met'))
                    k += 4; continue
                k += 1
            for el in bar:
                if el[0] != 'r' and el[0] not in win and not (wk.get('mel') and el[0][0] in wk['mel'] and el[0][0] + el[0][-1] in {w_[0] + w_[-1] for w_ in win}): bad.append((tag, 'note outside the hand', el[0]))
                if len(el) > 2 and (bi == len(l['bars']) - 1 or l['bars'][bi + 1][0][0] != el[0] or el is not bar[-1]): bad.append((tag, 'tie'))
        ps = l['notes']; mv = [dnum(b) - dnum(a) for a, b in zip(ps, ps[1:])]
        if any(abs(m) > 4 for m in mv): bad.append((tag, 'a move bigger than a 5th', mv))
        if nw5.ring_count(wk, l['bars']) != l['skips'] or l['skips'] < 2: bad.append((tag, 'colour count'))
        ks = {L_: L_ + {'': '', '#': '#', 'b': 'b'}[wk['key'].get(L_, '')] for L_ in 'CDEFGAB'}   # the natural minor: the key signature's notes
        if wk.get('sev'):
            hm = dict(ks); hm[wk['sev'][0]] = wk['sev']
            for q in ps:
                if q[:-1] != hm[q[0]]: bad.append((tag, 'not in the harmonic minor', q))
            if not any(q[:-1] == wk['sev'] for q in ps): bad.append((tag, 'no raised 7th'))
        else:
            rs = {L_: L_ + {'': '#', '#': 'x', 'b': 'n'}[wk['key'].get(L_, '')] for L_ in wk['mel']}
            for k, q in enumerate(ps):
                if q[0] in wk['mel']:
                    nx = next((r for r in ps[k + 1:] if r[:-1] != q[:-1] or r[-1] != q[-1]), None)
                    dd = gen.dnum(nx) - gen.dnum(q)
                    want = rs[q[0]] if dd == 1 else ks[q[0]] if dd == -1 else None
                    if q[:-1] != want: bad.append((tag, 'melodic minor', k, q, nx))
                elif q[:-1] != ks[q[0]]: bad.append((tag, 'not in the key', q))
            if not any(q[:-1] in rs.values() for q in ps): bad.append((tag, 'nothing raised'))
        if ps[-1][0] != wk['tonic']: bad.append((tag, 'does not end on the home note', ps[-1]))
        k_ = nw5.M.known_match(ps)
        if k_: bad.append((tag, 'like a known tune', k_))
        if ps in seen: bad.append((tag, 'twice'))
        seen.append(ps)
        last = l['bars'][-1][-1]
        if last[0] == 'r' or last[1] < 1.5: bad.append((tag, 'does not end on a long note'))
print('lines', n, 'problems', len(bad)); [print(b) for b in bad]

E_ = [el[0] for w, ls in L.items() for l in ls for bar in l['bars'] for el in bar if el[0][:2] in ('E#', 'Cb')]
print('E sharp / C flat notes:', len(E_))
