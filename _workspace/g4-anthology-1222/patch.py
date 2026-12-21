#!/usr/bin/env python3
"""G4 Australian anthology rows on the page (nightly rooms run 22 Dec 2026; board, For the Library, found 21 Dec 14:26).
Source: AMEB Piano Syllabus 2026 (AMEB Syllabus/Piano Syllabus 2026.pdf), Grade 4 List C, printed p. 64:
  "From AMEB Piano Australian anthology (Preliminary - Fourth Grade) (2003): EDWARDS, R. Emily's song; JUN YU, J. The puppet; LEEK, S. As you like it"
G4/data_g4.js (home search) already has these three rows, and the page's own <noscript> list and description already count them
(List C 56, 156 pieces). Only the page's inline DATA_G4 lacks them, so the list a visitor sees shows List C 53.
This adds the three rows, copied byte for byte from G4/data_g4.js, after List C's Series 17 rows. Data lines only; never the page's code.
Usage: patch.py <repo> [--check]"""
import sys, os, re, json
repo = sys.argv[1]; check = '--check' in sys.argv
DATA = os.path.join(repo, 'G4/data_g4.js'); PAGE = os.path.join(repo, 'G4/piano-repertoire_g4.html')
KEYS = [('EDWARDS, R.', "Emily's song"), ('JUN YU', 'The puppet'), ('LEEK, S.', 'As you like it')]
def block(t):
    return re.search(r'const DATA_G4 = \[.*?\n\];', t, re.S).group(0)
def rows(t):
    s = block(t)[len('const DATA_G4 = '):-1]
    s = re.sub(r'//[^\n]*', '', s); s = re.sub(r',(\s*[\]}])', r'\1', s)
    return json.loads(s)
d = open(DATA, encoding='utf-8').read(); t0 = open(PAGE, encoding='utf-8').read()
lines = []
for c, ti in KEYS:
    hit = [l for l in d.split('\n') if ('"c":"%s"' % c) in l and ('"t":"%s"' % ti) in l]
    assert len(hit) == 1 and '"l":"C"' in hit[0] and '"s":"Aust Anthology"' in hit[0], (c, ti, hit)
    lines.append(hit[0])
r0 = rows(t0); have = {(r['c'], r['t']) for r in r0}
if all(k in have for k in KEYS):
    print('Already applied.'); sys.exit(0)
assert not any(k in have for k in KEYS), 'STOP: some but not all rows are there'
ANCHOR = '\n  // --- List C · Manual ---\n'
assert block(t0).count(ANCHOR) == 1 and t0.count(ANCHOR) == 1, 'STOP: anchor not found exactly once'
NEW = '\n  // --- List C · Aust Anthology ---\n' + '\n'.join(lines) + '\n' + ANCHOR
t1 = t0.replace(ANCHOR, NEW)
r1 = rows(t1)
from collections import Counter
b, a = Counter(r['l'] for r in r0), Counter(r['l'] for r in r1)
assert len(r0) == 153 and len(r1) == 156 and a == {'A': 49, 'B': 51, 'C': 56} and b == {'A': 49, 'B': 51, 'C': 53}, (b, a)
# the page's code outside the DATA_G4 block is untouched
assert t0.replace(block(t0), '') == t1.replace(block(t1), '')
dr = rows(d); assert Counter((r['l'], r['s']) for r in dr) == Counter((r['l'], r['s']) for r in r1)
print('rows', len(r0), '->', len(r1), dict(a))
if not check:
    open(PAGE, 'w', encoding='utf-8').write(t1); print('written', PAGE)
