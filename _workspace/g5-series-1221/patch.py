#!/usr/bin/env python3
"""G5 series fix (Director's note 21 Dec 14:30; her 14:27 "고쳐줘").
Source: AMEB Piano Syllabus 2026 (AMEB Syllabus/Piano Syllabus 2026.pdf):
  printed p. 67 (PDF p. 46): List D "From AMEB Piano Australian anthology (Fifth - Eighth Grades) (2001): BENJAMIN, A. March; EAGLES, M. Pastorale"
  printed p. 68 (PDF p. 47): Grade 5 (collaborative): "all collaborative repertoire options are for piano duet and must be
  selected from the following Manual Lists"; MOSZKOWSKI ... [Primo or Secondo]; CORNICK, M. Ringing the changes [Secondo].
Changes ONLY data lines (series "s" and two titles), exact-once; never the page's code.
Usage: patch.py <repo> [--check]   (--check: report state, write nothing)"""
import sys, os, re, json
repo = sys.argv[1]; check = '--check' in sys.argv
DATA = os.path.join(repo, 'G5/data_g5_1.js'); PAGE = os.path.join(repo, 'G5/piano-repertoire_g5.html')
COLLAB = ['GRIEG, E.', 'MOSZKOWSKI, M.', 'SCHUBERT, F.', 'SCHUMANN, R.', 'CORNICK, M.', 'MILNE, E.', 'RAVEL, M.']
def edits_for(text):
    """list of (old, new) pairs that must each occur exactly once"""
    out = []
    for c in ('BENJAMIN, A.', 'EAGLES, M.'):
        out.append(('"s": "Anthology", "c": "%s"' % c, '"s": "AustAnth", "c": "%s"' % c))
    for line in text.split('\n'):
        m = re.search(r'"l": "Collab", "s": "List [CD]", "c": "([^"]+)", "t": "([^"]+)"', line)
        if m:
            out.append((m.group(0), m.group(0).replace(re.search(r'"s": "List [CD]"', m.group(0)).group(0), '"s": "Manual"')))
    return out
TITLES = [('"t": "Spanish dance No 2 Op. 12"', '"t": "Spanish dance No 2 [Primo or Secondo] Op. 12"'),
          ('"t": "Ringing the changes"', '"t": "Ringing the changes [Secondo]"')]
NOSCRIPT = [('MOSZKOWSKI, M.</strong> — Spanish dance No 2 Op. 12 <em>', 'MOSZKOWSKI, M.</strong> — Spanish dance No 2 [Primo or Secondo] Op. 12 <em>'),
            ('CORNICK, M.</strong> — Ringing the changes <em>', 'CORNICK, M.</strong> — Ringing the changes [Secondo] <em>')]
def apply(text, pairs, name):
    done = 0
    for old, new in pairs:
        n = text.count(old)
        if n == 1: text = text.replace(old, new); done += 1
        elif n == 0 and text.count(new) == 1: pass          # already applied
        else: sys.exit('STOP %s: %r found %d times' % (name, old, n))
    return text, done
def rows(text, const):
    m = re.search(r'const %s = (\[.*?\n\]);' % const, text, re.S)
    return json.loads(m.group(1))
def summary(rs):
    c = {}
    for r in rs: c[r['l']] = c.get(r['l'], 0) + 1
    s = {}
    for r in rs: s[r['s']] = s.get(r['s'], 0) + 1
    return len(rs), c, s
results = {}
for path, const, extra in ((DATA, 'DATA_G5', []), (PAGE, 'DATA_G5', NOSCRIPT)):
    t0 = open(path, encoding='utf-8').read()
    b = summary(rows(t0, const))
    pairs = edits_for(t0) + TITLES + extra
    t1, n = apply(t0, pairs, os.path.basename(path))
    a = summary(rows(t1, const))
    assert a[0] == 168 and a[1] == b[1] == {'A': 41, 'B': 33, 'C': 38, 'D': 48, 'Collab': 8}, (b, a)
    assert a[2].get('AustAnth') == 2 and 'Anthology' not in a[2] and not any(k.startswith('List') for k in a[2]), a[2]
    # only the lines we meant changed
    L0, L1 = t0.split('\n'), t1.split('\n')
    assert len(L0) == len(L1)
    d = [i for i, (x, y) in enumerate(zip(L0, L1)) if x != y]
    assert all(L0[i].startswith('  { "g": 5, "type": "General"') or L0[i].startswith('<li><strong>') for i in d), d
    n = len(d)
    results[path] = (t1, n, b, a)
    print('%s: %d lines change; before %d %s %s; after %d %s %s' % (os.path.relpath(path, repo), n, b[0], b[1], b[2], a[0], a[1], a[2]))
# the two copies agree on list and series, row by row (composer / title spellings already differ: counted, not changed)
ra = rows(results[DATA][0], 'DATA_G5'); rb = rows(results[PAGE][0], 'DATA_G5')
assert [(r['l'], r['s']) for r in ra] == [(r['l'], r['s']) for r in rb]
dc = sum(1 for x, y in zip(ra, rb) if x['c'] != y['c']); dt = sum(1 for x, y in zip(ra, rb) if x['t'] != y['t'])
print('the two copies agree on list and series for all 168 rows; composer spelling differs in %d rows, title in %d (before this kit too; not changed)' % (dc, dt))
if not check:
    for path, (t1, n, b, a) in results.items():
        if n: open(path, 'w', encoding='utf-8').write(t1)
    print('written')
