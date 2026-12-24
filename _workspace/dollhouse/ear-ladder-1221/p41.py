#!/usr/bin/env python3
# p41 (on top of p40 + the note-names letters, 6a39acc): found by computing after p40.
# Two rhythms can be written differently and clap the same: a dotted crotchet + quaver and a crotchet + quaver rest + quaver
# have the same note starts. The Grade 4 pool has 87 such groups (651 passages, 204 with rests), the Grade 5 pool 18 (210);
# Grades 1 to 3 and the Prelim echo have none. "Clap it back. Which rhythm was it?" must never offer two of them together:
# the three rhythms offered now differ in what the hands clap (their note starts), not only in how they are written.
# Usage: python3 p41.py drills.src.html      (then tools/precompile.js)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(P, encoding='utf-8').read()
n0 = len(s)
def rep(old, new, count=1):
    global s
    c = s.count(old)
    if c != count:
        raise SystemExit('p41: expected %d of %r, found %d' % (count, old[:90], c))
    s = s.replace(old, new)

rep("""const whichPool = (N, it, a) => { const sig = (i) => clapBarsOf(it(i)).map(clapBarKey).join('|'), m = it(a)[0][1],""",
    """// what the hands clap: where the notes start (p41: a dotted crotchet and a crotchet with a quaver rest clap the same, so they are never offered together)
const clapOnsets = (items) => rqTied(items).filter(x => !x.rest).map(x => Math.round(x.b * 1000)).join(',');
const whichPool = (N, it, a) => { const sig = (i) => clapOnsets(it(i)), m = it(a)[0][1],""")
rep("""  const W = WHICH[g], N = W.n(), sig = (i) => clapBarsOf(W.it(i)).map(clapBarKey).join('|'); let a, k = 0;""",
    """  const W = WHICH[g], N = W.n(), sig = (i) => clapOnsets(W.it(i)); let a, k = 0;""")
rep("""const [opts] = useState(() => { const key = (c) => c.join(' '), seen = { [key(cells)]: 1 }, others = [];""",
    """const [opts] = useState(() => { const key = (c) => c.map(x => (x === 'w' ? 'x' : x === 'r' ? 'xx' : '_')).join(' '), seen = { [key(cells)]: 1 }, others = [];""")

open(P, 'w', encoding='utf-8').write(s)
print('p41 ok: %d -> %d chars' % (n0, len(s)))
