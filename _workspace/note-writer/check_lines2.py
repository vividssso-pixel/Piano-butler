# Checks every reading line of Note Writer Book 2 (nw2.py's nw2-letters-lines.json): bars add up; only notes, rhythms and
# time signatures met by that week; every note inside the line's hand position; no move bigger than the week's largest
# interval; the ring count; quaver pairs inside one beat, a 3rd at most; no known tune (nw1.KNOWN); no line twice, here or in Book 1.
import json, sys
import nw2
from gen import dnum
L = json.load(open('nw2-letters-lines.json')); B1 = json.load(open('nw1-letters-lines.json'))
seen = [l['notes'] for v in B1.values() for l in v]; bad = []; n = 0
def met(w):
    ns, rs, ts = set(), set(), set()
    for wk in nw2.WEEKS[:w]: ns |= set(wk['pool']); rs |= set(wk['rh']); ts |= set(wk['ts'])
    return ns, rs, ts
for w, lines in L.items():
    w = int(w); ns, rs, ts = met(w); wk = nw2.WEEKS[w - 1]
    for i, l in enumerate(lines):
        n += 1; tag = f'week {w} line {i + 1}'; beats = int(l['ts'].split('/')[0])
        p_ = l['pos']; win = set(nw2.win(p_[1]) + (nw2.win(p_[2]) if p_[0] == 'LR' else []))
        if l['ts'] not in ts: bad.append((tag, 'time signature not met', l['ts']))
        for bar in l['bars']:
            if abs(sum(d for p, d in bar) - beats) > 1e-9: bad.append((tag, 'bar sum', bar))
            pos = 0; k = 0
            while k < len(bar):
                p, d = bar[k]
                if d == .5:
                    q, e = bar[k + 1]
                    if e != .5 or int(pos) != pos: bad.append((tag, 'quaver pair not on one beat', bar))
                    if 'qq' not in rs: bad.append((tag, 'quavers not met'))
                    if abs(dnum(p) - dnum(q)) > 2: bad.append((tag, 'quaver pair leaps', p, q))
                    if (dnum(p) >= 28) != (dnum(q) >= 28) and wk['cl'] == 'G': bad.append((tag, 'quaver pair across staves'))
                    for x in (p, q):
                        if x not in ns or x not in win: bad.append((tag, 'note outside', x))
                    pos += 1; k += 2; continue
                v = ('r' if d == 1 else 'r2') if p == 'r' else d
                if v not in rs: bad.append((tag, 'rhythm not met', v))
                if p != 'r' and (p not in ns or p not in wk['pool'] or p not in win): bad.append((tag, 'note outside', p))
                pos += d; k += 1
        ps = l['notes']; mv = [dnum(b) - dnum(a) for a, b in zip(ps, ps[1:])]
        if any(abs(m) > wk['ivmax'] - 1 for m in mv): bad.append((tag, 'a move bigger than the week allows', mv))
        if sum(1 for m in mv if abs(m) == wk['ring'] - 1) != l['skips']: bad.append((tag, 'ring count'))
        k = nw2.M.known_match(ps)
        if k: bad.append((tag, 'like a known tune', k))
        if ps in seen: bad.append((tag, 'twice'))
        seen.append(ps)
        for v in wk.get('rnew', []):
            vv = [('qq' if d == .5 else ('r' if d == 1 else 'r2') if p == 'r' else d) for bar in l['bars'] for p, d in bar]
            if v not in vv: bad.append((tag, 'the week\'s new rhythm missing', v))
        nw_ = [q for q in wk['new'] if q in win]
        if nw_ and not any(q in ps for q in nw_): bad.append((tag, 'no new note in a window that has one'))
        if l['bars'][-1][-1][1] < 2 or l['bars'][-1][-1][0] == 'r': bad.append((tag, 'does not end on a long note'))
print('lines', n, 'problems', len(bad)); [print(b) for b in bad]
