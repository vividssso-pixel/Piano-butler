# Checks every reading line of the rebuilt Note Writer, Book 1 (nw1.py's nw1-<names>-lines.json):
# bars add up; only notes, rhythms and time signatures met by that week; moves are repeats, steps or skips only;
# no 6 notes in a row move like a known tune (nw1.KNOWN); no line twice.
import json, sys
sys.argv = ['nw1.py', '--names', sys.argv[1] if len(sys.argv) > 1 else 'letters']
import nw1
from gen import dnum
L = json.load(open(f'nw1-{sys.argv[2]}-lines.json')); bad = []; seen = []; n = 0
for w, lines in L.items():
    w = int(w); ns, rs, ts = nw1.met(w); wk = nw1.WEEKS[w - 1]
    for i, l in enumerate(lines):
        n += 1; tag = f'week {w} line {i + 1}'
        beats = int(l['ts'].split('/')[0])
        if l['ts'] not in ts: bad.append((tag, 'time signature not met', l['ts']))
        for bar in l['bars']:
            if sum(1 if p == 'r' else d for p, d in bar) != beats: bad.append((tag, 'bar sum', bar))
            for p, d in bar:
                v = 'r' if p == 'r' else d
                if v not in rs: bad.append((tag, 'rhythm not met', v))
                if p != 'r' and p not in ns: bad.append((tag, 'note not met', p))
                if p != 'r' and p not in wk['pool']: bad.append((tag, 'note outside the week', p))
        ps = l['notes']; mv = [dnum(b) - dnum(a) for a, b in zip(ps, ps[1:])]
        if any(abs(m) > 2 for m in mv): bad.append((tag, 'a move bigger than a skip', mv))
        if sum(1 for m in mv if abs(m) == 2) != l['skips']: bad.append((tag, 'skip count'))
        k = nw1.known_match(ps)
        if k: bad.append((tag, 'like a known tune', k))
        if ps in seen: bad.append((tag, 'twice'))
        seen.append(ps)
        if l['bars'][-1][-1][1] < 2: bad.append((tag, 'does not end on a long note'))
print('lines', n, 'problems', len(bad)); [print(b) for b in bad]
