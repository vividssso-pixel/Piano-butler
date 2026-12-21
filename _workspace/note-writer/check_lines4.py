# Checks every reading line of Note Writer Book 4 (nw4.py's nw3-letters-lines.json): bars add up; only notes, rhythms and
# time signatures met; every note inside the line's hand position; moves up to a 5th; ties join the same pitch over a bar
# line; quaver pairs and dotted pairs inside their beats; the circle count; no known tune; no line twice (Books 1-4); single quavers and quaver rests on half a beat; the semibreve rest fills a whole bar.
import json, sys
import nw4 as nw3
from gen import dnum
L = json.load(open('nw4-letters-lines.json'))
seen = [l['notes'] for f in ('nw1-letters-lines.json', 'nw2-letters-lines.json', 'nw3-letters-lines.json') for v in json.load(open(f)).values() for l in v]
bad = []; n = 0
for w, lines in L.items():
    w = int(w); wk = nw3.WEEKS[w - 1]; beats_ts = set(t for x in nw3.WEEKS[:w] for t in x['ts'])
    rs = set(v for x in nw3.WEEKS[:w] for v in x['rh'])
    for i, l in enumerate(lines):
        n += 1; tag = f'week {w} line {i + 1}'; beats = int(l['ts'].split('/')[0])
        pos = l['pos']; win = set(pos[1] + (pos[2] if pos[0] == 'LR' else []))
        if l['ts'] not in beats_ts: bad.append((tag, 'time signature not met'))
        flat = [el for bar in l['bars'] for el in bar]
        for bi, bar in enumerate(l['bars']):
            if abs(sum(el[1] for el in bar) - beats) > 1e-9: bad.append((tag, 'bar sum', bar))
            p_ = 0.0; k = 0
            while k < len(bar):
                el = bar[k]; p, d = el[0], el[1]
                if d == .5 and (p == 'r' or bar[k + 1][0] == 'r'):   # a single quaver with a quaver rest, inside one beat
                    q = bar[k + 1][0]
                    if bar[k + 1][1] != .5 or int(p_) != p_: bad.append((tag, 'quaver and rest not on one beat', bar))
                    if not ({'q_r', 'r_q'} & rs): bad.append((tag, 'single quaver not met'))
                    for x in (p, q):
                        if x != 'r' and x not in win: bad.append((tag, 'note outside the hand', x))
                    p_ += 1; k += 2; continue
                if d in (.5, 1.5):
                    q, e = bar[k + 1][0], bar[k + 1][1]
                    kind = 'qq' if d == .5 else 'dq'
                    if (d, e) not in ((.5, .5), (1.5, .5)) or int(p_) != p_: bad.append((tag, 'pair not on its beat', bar))
                    if kind not in rs: bad.append((tag, kind + ' not met'))
                    if abs(dnum(p) - dnum(q)) > 2: bad.append((tag, 'pair leaps'))
                    for x in (p, q):
                        if x not in win: bad.append((tag, 'note outside the hand', x))
                    p_ += d + e; k += 2; continue
                if p == 'r': v = 'r' if d == 1 else 'r4' if (d == beats and len(bar) == 1) else 'r2'
                else: v = d
                if v not in rs: bad.append((tag, 'rhythm not met', v))
                if p != 'r' and p not in win: bad.append((tag, 'note outside the hand', p))
                if len(el) > 2:
                    if 'tie' not in rs: bad.append((tag, 'tie not met'))
                    if k != len(bar) - 1 or bi == len(l['bars']) - 1 or l['bars'][bi + 1][0][0] != p: bad.append((tag, 'tie not to the same pitch over the bar line'))
                p_ += d; k += 1
        ps = l['notes']; mv = [dnum(b) - dnum(a) for a, b in zip(ps, ps[1:])]
        if any(abs(m) > 4 for m in mv): bad.append((tag, 'a move bigger than a 5th', mv))
        if nw3.ring_count(wk, l['bars']) != l['skips']: bad.append((tag, 'circle count'))
        if l['skips'] < (2 if wk['ring'] == 'sign' else 2): bad.append((tag, 'fewer than 2 to circle'))
        for v in wk.get('rnew', []):
            have = any(len(el) > 2 for el in flat) if v == 'tie' else any(el[1] == 1.5 for el in flat) if v == 'dq' else any(el[0] == 'r' and el[1] == .5 for el in flat) if v == 'q1' else any(b_ == [['r', beats]] for b_ in l['bars']) if v == 'r4' else True
            if not have: bad.append((tag, "the week's new rhythm missing", v))
        k_ = nw3.M.known_match(ps)
        if k_: bad.append((tag, 'like a known tune', k_))
        if ps in seen: bad.append((tag, 'twice'))
        seen.append(ps)
        if wk.get('key') and ps[-1][0] != {'F': 'G', 'B': 'F'}[list(wk['key'])[0]]: bad.append((tag, 'does not end on the key note', ps[-1]))
        if sum(1 for b_ in l['bars'] if b_ == [['r', beats]]) > 1: bad.append((tag, 'two whole-bar rests'))
        last = l['bars'][-1][-1]
        if last[0] == 'r' or last[1] < 2: bad.append((tag, 'does not end on a long note'))
print('lines', n, 'problems', len(bad)); [print(b) for b in bad]
