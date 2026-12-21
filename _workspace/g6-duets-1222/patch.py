#!/usr/bin/env python3
"""G6 duets into the Collaboration tab, as G5 (nightly rooms run 22 Dec 2026; board, For the Library, found by the Director 21 Dec 15:05).
Source: AMEB Piano Syllabus 2026 (AMEB Syllabus/Piano Syllabus 2026.pdf), Grade 6 (collaborative), printed p. 70:
  "In Grade 6, all collaborative repertoire options are for piano duet and must be selected from the following Manual Lists ...
   List C - Collaborative Piano: BIZET La poupee No 3 [Secondo]; FAURE Berceuse No 1 [Secondo]; RACHMANINOFF Theme russe No 3 [Primo or Secondo];
   SCHUMANN Trauer No 6 [Secondo]. List D - Collaborative Piano: CORNICK Blues in F [Secondo]; GRAINGER Country gardens No 22 [Primo];
   NORTON Mambo [Primo or Secondo]; PETER-HORAS Tabasco [Primo or Secondo]; POULENC Prelude 1st movement [Primo]"
Today the nine rows are "l": "C"/"D", "s": "Collab", so the page's Collaboration tab counts 0 and List C / List D (solo exam lists)
show the duets. G5 (after cb4ffc6 / kit 167b2c7) has "l": "Collab", "s": "Manual". This does the same for G6:
  - G6/piano-repertoire_g6.html: the nine DATA_G6 rows; the <noscript> list moves the nine items into "List Collab - 9 pieces"
    (List C 37 -> 33, List D 47 -> 42); the page's code untouched.
  - G6/data_g6_comp.js (home search, timeline, recommend): the nine rows and its header count line.
G6/data_g6.js is marked DEPRECATED and loaded by no page: not touched. Titles, parts, composers unchanged (they already match p. 70).
Usage: patch.py <repo> [--check]"""
import sys, os, re, json
from collections import Counter
repo = sys.argv[1]; check = '--check' in sys.argv
PAGE = os.path.join(repo, 'G6/piano-repertoire_g6.html'); COMP = os.path.join(repo, 'G6/data_g6_comp.js')
DUETS = [('C', 'BIZET, G.'), ('C', 'FAURÉ, G.'), ('C', 'RACHMANINOFF, S.'), ('C', 'SCHUMANN, R.'),
         ('D', 'CORNICK, M.'), ('D', 'GRAINGER, P.'), ('D', 'NORTON, C.'), ('D', 'PETER-HORAS, T.'), ('D', 'POULENC, F.')]
def block(t): return re.search(r'const DATA_G6 = \[.*?\n\];', t, re.S).group(0)
def rows(t):
    s = block(t)[len('const DATA_G6 = '):-1]
    s = re.sub(r'//[^\n]*', '', s); s = re.sub(r',(\s*[\]}])', r'\1', s)
    return json.loads(s)
def once(t, old, new, name):
    n = t.count(old)
    if n != 1: sys.exit('STOP %s: %r found %d times' % (name, old[:80], n))
    return t.replace(old, new)
def fix_rows(t, name):
    for l, c in DUETS:
        t = once(t, '{ "l": "%s", "s": "Collab", "c": "%s"' % (l, c), '{ "l": "Collab", "s": "Manual", "c": "%s"' % c, name)
    return t
def counts(rs): return dict(Counter(r['l'] for r in rs))
out = {}
# --- page
t0 = open(PAGE, encoding='utf-8').read()
if counts(rows(t0)).get('Collab') == 9: print('Already applied.'); sys.exit(0)
t1 = fix_rows(t0, 'page')
ns = re.search(r'<noscript>.*?</noscript>', t1, re.S).group(0)
items = [l for l in ns.split('\n') if l.startswith('<li><strong>') and '[Primo' in l or l.startswith('<li><strong>') and '[Secondo' in l]
assert len(items) == 9, items
ns1 = ns
for it in items: ns1 = once(ns1, it + '\n', '', 'noscript')
ns1 = once(ns1, '<h2>List C — 37 pieces</h2>', '<h2>List C — 33 pieces</h2>', 'noscript')
ns1 = once(ns1, '<h2>List D — 47 pieces</h2>', '<h2>List D — 42 pieces</h2>', 'noscript')
assert ns1.endswith('</ul>\n</div>\n</noscript>'), ns1[-60:]
ns1 = ns1[:-len('</div>\n</noscript>')] + '<h2>List Collab — 9 pieces</h2><ul>\n' + '\n'.join(items) + '\n</ul>\n</div>\n</noscript>'
t1 = once(t1, ns, ns1, 'page')
r0, r1 = rows(t0), rows(t1)
assert counts(r0) == {'A': 41, 'B': 35, 'C': 37, 'D': 47}, counts(r0)
assert counts(r1) == {'A': 41, 'B': 35, 'C': 33, 'D': 42, 'Collab': 9}, counts(r1)
assert [(r['c'], r['t']) for r in r0] == [(r['c'], r['t']) for r in r1]   # same pieces, same order
for h, n in (('List A', 41), ('List B', 35), ('List C', 33), ('List D', 42), ('List Collab', 9)):
    sec = re.search(r'<h2>%s — %d pieces</h2><ul>\n(.*?)</ul>' % (h, n), ns1, re.S); assert sec, h
    assert sec.group(1).count('<li>') == n, (h, sec.group(1).count('<li>'))
# page code outside DATA_G6 and <noscript> unchanged
strip = lambda t: t.replace(block(t), '').replace(re.search(r'<noscript>.*?</noscript>', t, re.S).group(0), '')
assert strip(t0) == strip(t1)
out[PAGE] = t1
# --- home data
c0 = open(COMP, encoding='utf-8').read()
c1 = fix_rows(c0, 'comp')
c1 = once(c1, '// Total: 160 pieces — A:41, B:35, C:37, D:47', '// Total: 160 pieces — A:41, B:35, C:33, D:42, Collab:9 (duets, Manual Lists, Piano Syllabus 2026 p. 70)', 'comp')
assert counts(rows(c1)) == counts(r1)
assert Counter((r['l'], r['s'], r['c'], r['t']) for r in rows(c1) if r['l'] == 'Collab') == Counter((r['l'], r['s'], r['c'], r['t']) for r in r1 if r['l'] == 'Collab')
out[COMP] = c1
print('page', counts(r0), '->', counts(r1)); print('comp', counts(rows(c0)), '->', counts(rows(c1)))
if not check:
    for p, t in out.items(): open(p, 'w', encoding='utf-8').write(t); print('written', p)
