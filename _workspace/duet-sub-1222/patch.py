#!/usr/bin/env python3
"""G5 and G6 Collaboration tab (Director 22 Dec 13:02; her 15:09 "다음건").
Source: AMEB Piano Syllabus 2026 (AMEB Syllabus/Piano Syllabus 2026.pdf), Grade 5 (collaborative) printed p. 68 and
Grade 6 (collaborative) printed p. 70: candidates "substitute EITHER their List C OR List D repertoire selection for a
collaborative repertoire selection"; the duets are printed under "List C - Collaborative Piano" and "List D - Collaborative
Piano"; "all collaborative repertoire options are for piano duet"; played "with an associate artist"; the part "as stipulated".
Changes: each duet row gets "sub": "C" or "D" (data files and the pages' inline copies); a chip "In place of List C/D";
one line under the tabs when the tab is open; the tab says "Duets" (the word "Collaboration" was cut at 390 px);
the <noscript> list says the same. Exact-once; usage: patch.py <repo>"""
import sys, os, re, json
repo = sys.argv[1]
SUB = {5: {'C': ['GRIEG, E.', 'MOSZKOWSKI, M.', 'SCHUBERT, F.', 'SCHUMANN, R.'],
           'D': ['CORNICK, M.', 'MILNE, E.', 'RAVEL, M.']},
       6: {'C': ['BIZET, G.', 'FAURÉ, G.', 'RACHMANINOFF, S.', 'SCHUMANN, R.'],
           'D': ['CORNICK, M.', 'GRAINGER, P.', 'NORTON, C.', 'PETER-HORAS, T.', 'POULENC, F.']}}
def who(g, c):
    for k, v in SUB[g].items():
        if c in v: return k
    sys.exit('STOP: no list for %s %s' % (g, c))
def once(t, old, new, name):
    n = t.count(old)
    if n != 1: sys.exit('STOP %s: %r found %d times' % (name, old[:80], n))
    return t.replace(old, new)
def rows(t, g, name):
    out, n = [], 0
    def f(m):
        nonlocal n
        n += 1
        return m.group(1) + ', "sub": "%s"' % who(g, m.group(2)) + m.group(3)
    t2 = re.sub(r'("l": "Collab", "s": "Manual")(?=, "c": "([^"]+)")()', f, t)
    exp = 8 if g == 5 else 9
    if n != exp: sys.exit('STOP %s: %d duet rows, expected %d' % (name, n, exp))
    return t2
CHIP_OLD = "{pbSeriesLabel(p.s)}</span>}"
CHIP_NEW = CHIP_OLD + "\n                                            {p.sub && <span className=\"font-bold px-2.5 py-0.5 rounded-full\" style={{fontSize:12,lineHeight:'18px',background:p.sub==='C'?'#eff6ff':'#f0fdf4',color:p.sub==='C'?'#1e40af':'#065f46'}}>In place of List {p.sub}</span>}"
LINE_OLD = "{/* Era filter chips */}"
LINE_NEW = "{activeList === \"Collab\" && <p className=\"text-xs text-slate-600 mb-2 leading-snug\">Piano duets for the collaborative exam. One duet, played with a partner, takes the place of your List C or List D piece. Play the part named in [ ].</p>}\n\n                            " + LINE_OLD
LAB_OLD = 'if (l === "Collab") return "Collaboration";'
LAB_NEW = 'if (l === "Collab") return "Duets";'
for g, page, data in ((5, 'G5/piano-repertoire_g5.html', 'G5/data_g5_1.js'), (6, 'G6/piano-repertoire_g6.html', 'G6/data_g6_comp.js')):
    for path in (data, page):
        p = os.path.join(repo, path); t = open(p, encoding='utf-8').read()
        if '"sub": "' in t: print(path, 'already applied'); continue
        t = rows(t, g, path)
        if path == page:
            t = once(t, CHIP_OLD, CHIP_NEW, path)
            t = once(t, LINE_OLD, LINE_NEW, path)
            t = once(t, LAB_OLD, LAB_NEW, path)
            m = re.search(r'<h2>List Collab — (\d+) pieces</h2><ul>(.*?)</ul>', t, re.S)
            body = m.group(2)
            def li(mm):
                return mm.group(0)[:-5] + ' (in place of List %s)</li>' % who(g, mm.group(1))
            body2 = re.sub(r'<li><strong>([^<]+)</strong>.*?</li>', li, body)
            t = t.replace(m.group(0), '<h2>Duets (collaborative piano) — %s pieces</h2><ul>%s</ul>' % (m.group(1), body2), 1)
        open(p, 'w', encoding='utf-8').write(t)
        print(path, 'written')
