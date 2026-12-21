#!/usr/bin/env python3
"""The steps of apply.sh: open three piece pages (analysis + practice): Für Elise, Minuet in F K. 2, Gymnopédie No. 1 (Director's note 21 Dec 2026 11:52; her 21 Dec 10:21 OK on the top).
  kit.py state <root>          0 = every file as when the kit was made; 10 = already applied; 1 = something changed (named)
  kit.py make <root> <tmp>     copies the files to <tmp> and makes the changes there (each replacement must match exactly once)
  kit.py put <root> <tmp>      compares <tmp> with md5-after.txt and checks the links, then copies the changed files back
  kit.py lists <root> <tmp>    (maker) writes md5-before.txt and md5-after.txt
What it changes: the six pages' robots line (noindex, nofollow -> index, follow) and their GA flag (held=true -> false); onepage/open.json (so a rebuild keeps them open);
six lines in sitemap.xml; one line on Learn & Practise (practise.html) with the three links. Nothing else."""
import sys, os, re, json, hashlib, shutil, datetime
K = os.path.dirname(os.path.abspath(__file__)); cmd, R = sys.argv[1], os.path.abspath(sys.argv[2]); T = os.path.abspath(sys.argv[3]) if len(sys.argv) > 3 else ''
SLUGS = ['beethoven-fur-elise', 'mozart-minuet-f-major-k2', 'satie-gymnopedie-1']
PAGES = [f'analysis/{s}{k}.html' for s in SLUGS for k in ('', '-practice')]
OJ = '_workspace/piece-analysis-1215/onepage/open.json'
FILES = PAGES + [OJ, 'sitemap.xml', 'practise.html']
SITE = 'https://thepianobutler.com/'
LINE = ('<p class="soon">Piece by piece, with our own score and sound: <a href="/analysis/beethoven-fur-elise.html?from=practise">Für Elise</a> · '
        '<a href="/analysis/mozart-minuet-f-major-k2.html?from=practise">Mozart, Minuet in F</a> · <a href="/analysis/satie-gymnopedie-1.html?from=practise">Satie, Gymnopédie No. 1</a>.</p>\n')
def md(f):
    b = open(f, 'rb').read()
    if f.endswith('sitemap.xml'): b = re.sub(rb'(/analysis/[a-z0-9-]+\.html</loc>\s*<lastmod>)[\d-]+', rb'\1DAY', b)      # the day she runs it is written into the new lines
    return hashlib.md5(b).hexdigest()
def rd(n): return {f: h for h, f in (l.split() for l in open(os.path.join(K, n)))}
def one(s, a, b, f):
    if s.count(a) != 1: sys.exit(f'{f}: expected once, found {s.count(a)}: {a[:70]}')
    return s.replace(a, b)
def make():
    for f in FILES: os.makedirs(os.path.dirname(os.path.join(T, f)) or T, exist_ok=True); shutil.copyfile(os.path.join(R, f), os.path.join(T, f))
    for f in PAGES:
        p = os.path.join(T, f); s = open(p, encoding='utf-8').read()
        s = one(s, '<meta name="robots" content="noindex, nofollow">', '<meta name="robots" content="index, follow">', f); s = one(s, 'p.held=true;', 'p.held=false;', f)
        open(p, 'w', encoding='utf-8').write(s)
    o = json.load(open(os.path.join(T, OJ)))
    if any(x in o for x in SLUGS): sys.exit('open.json already names one of the pages')
    open(os.path.join(T, OJ), 'w').write(json.dumps(sorted(o + SLUGS)) + '\n')
    p = os.path.join(T, 'sitemap.xml'); s = open(p, encoding='utf-8').read(); day = datetime.date.today().isoformat()
    if '/analysis/' in s: sys.exit('sitemap.xml already has an analysis page')
    add = '\n  <!-- Piece pages: analysis and practice (opened ' + day + ') -->\n' + ''.join(f'  <url>\n    <loc>{SITE}{f}</loc>\n    <lastmod>{day}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n' for f in PAGES)
    s = one(s, '\n</urlset>', add + '\n</urlset>', 'sitemap.xml'); open(p, 'w', encoding='utf-8').write(s)
    p = os.path.join(T, 'practise.html'); s = open(p, encoding='utf-8').read()
    s = one(s, '<p class="soon">New tools are added here', LINE + '<p class="soon">New tools are added here', 'practise.html'); open(p, 'w', encoding='utf-8').write(s)
def links(root):
    """every page of ours that the six pages and the new line link to must be open (lesson of f360c5b)"""
    bad = []
    for f in PAGES + ['practise.html']:
        s = open(os.path.join(root, f), encoding='utf-8').read()
        if f == 'practise.html': s = LINE
        for u in set(re.findall(r'href="([^"#]+)', s)):
            if u.startswith('http') and not u.startswith(SITE): continue
            u = u.split('?')[0]; t = u[len(SITE):] if u.startswith(SITE) else u.lstrip('/') if u.startswith('/') else os.path.normpath(os.path.join(os.path.dirname(f), u))
            q = os.path.join(root, t) if os.path.isfile(os.path.join(root, t)) else os.path.join(R, t)      # the kit's own files from <tmp>, every other page from the folder
            if not os.path.isfile(q): bad.append(f'{f} -> {u}: no such file'); continue
            if t.endswith('.html') and re.search(r'<meta name="robots" content="[^"]*noindex', open(q, encoding='utf-8', errors='ignore').read()): bad.append(f'{f} -> {u}: a held page')
    return bad
if cmd == 'state':
    b, a = rd('md5-before.txt'), rd('md5-after.txt'); now = {f: md(os.path.join(R, f)) if os.path.isfile(os.path.join(R, f)) else 'missing' for f in b}
    if all(now[f] == a[f] for f in a): sys.exit(10)
    bad = [f for f in b if now[f] != b[f]]; print('\n'.join('changed: ' + f for f in bad)); sys.exit(1 if bad else 0)
elif cmd == 'make': make()
elif cmd == 'put':
    b, a = rd('md5-before.txt'), rd('md5-after.txt')
    bad = [f for f in b if md(os.path.join(T, f)) != a.get(f, b[f])]
    if bad: sys.exit('not as tested: ' + ' '.join(bad))
    L = links(T)
    if L: sys.exit('links to pages that are not open:\n' + '\n'.join(L))
    for f in a: shutil.copyfile(os.path.join(T, f), os.path.join(R, f))
elif cmd == 'lists':
    make(); b = {f: md(os.path.join(R, f)) for f in FILES}; a = {f: md(os.path.join(T, f)) for f in FILES}
    open(os.path.join(K, 'md5-before.txt'), 'w').write(''.join(f'{b[f]}  {f}\n' for f in FILES)); open(os.path.join(K, 'md5-after.txt'), 'w').write(''.join(f'{a[f]}  {f}\n' for f in FILES if a[f] != b[f]))
    L = links(T); print(len(FILES), 'files,', sum(a[f] != b[f] for f in FILES), 'change; links to pages not open:', L or 'none')
