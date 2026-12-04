#!/usr/bin/env python3
# Opening the Learn section (prepared 4 Dec 2026; NOT run yet: opening is Sohyun's word).
# Run from the site folder:   python3 _workspace/learn-open-1204.py        (dry run: prints what it would do)
#                             python3 _workspace/learn-open-1204.py --go   (does it)
# What it does:
#   1. Copies learn-preview/ to learn/ (the 74 pages, print/ and the font pf.woff2; not cover/ or the old drafts, which no page uses).
#   2. In learn/: the hub and the open chapters lose the search block (noindex) and get a canonical link.
#      Locked chapters keep "noindex, follow" until their part opens.
#   3. learn-preview/ pages become short redirects to the same page in learn/ (still noindex).
#   4. sitemap.xml gets /learn/ and the open chapters.
#   5. The home page's plain link row gets a Learn link.
# It changes nothing else, and it never pushes. After it runs: look at /learn/ locally, commit, then push.
import os, re, sys, shutil, datetime
GO = '--go' in sys.argv
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if '_workspace' in os.path.abspath(__file__) else os.getcwd()
SRC, DST, SITE = R + '/learn-preview/', R + '/learn/', 'https://thepianobutler.com/learn/'
NOIDX = '<meta name="robots" content="noindex, nofollow">'
pages = sorted(f for f in os.listdir(SRC) if re.fullmatch(r'(index|[a-z]\d+)\.html', f))   # not the old drafts (index.v2.html, post-p1.html)
assert 'index.html' in pages and len(pages) > 20, 'learn-preview looks wrong'
if os.path.exists(DST): sys.exit('learn/ already exists: stop (already opened?)')
out = {}; opened = []
for f in pages:
    h = open(SRC + f, encoding='utf-8').read(); assert h.count(NOIDX) == 1, (f, 'noindex tag not found once')
    is_open = f == 'index.html' or 'class="dlg"' in h
    url = SITE + ('' if f == 'index.html' else f)
    if is_open: h = h.replace(NOIDX, f'<link rel="canonical" href="{url}">'); opened.append(url)
    else: h = h.replace(NOIDX, '<meta name="robots" content="noindex, follow">')
    assert 'learn-preview' not in h, (f, 'a link still points at learn-preview')
    out[f] = h
stub = lambda f: ('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex, follow"><title>Piano Butler · Learn</title>'
                  f'<meta http-equiv="refresh" content="0; url=/learn/{"" if f == "index.html" else f}"><p><a href="/learn/{"" if f == "index.html" else f}">This page has moved.</a></p>')
sm = open(R + '/sitemap.xml', encoding='utf-8').read(); assert '/learn/' not in sm and sm.rstrip().endswith('</urlset>')
today = datetime.date.today().isoformat()
add = '\n  <!-- Learn: the card deck and the open chapters -->\n' + ''.join(
    f'  <url>\n    <loc>{u}</loc>\n    <lastmod>{today}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{"0.9" if u == SITE else "0.7"}</priority>\n  </url>\n' for u in opened)
sm2 = sm.rstrip()[:-len('</urlset>')].rstrip() + '\n' + add + '\n</urlset>\n'
home = open(R + '/index.html', encoding='utf-8').read(); a = '<a href="/">Home</a> | '
assert home.count(a) == 1 and '/learn/' not in home, 'home link row not found once'
home2 = home.replace(a, a + '<a href="/learn/">Learn piano theory</a> | ')
print(f'{"DOING" if GO else "DRY RUN"}: {len(pages)} pages -> learn/ ; open (indexable): {len(opened)} ; locked (noindex): {len(pages) - len(opened)}')
print(f'sitemap: +{len(opened)} urls ; home: +1 link ; learn-preview: {len(pages)} redirects')
if GO:
    os.makedirs(DST); shutil.copytree(SRC + 'print', DST + 'print'); shutil.copy(SRC + 'pf.woff2', DST + 'pf.woff2')   # the pages' font
    for f, h in out.items(): open(DST + f, 'w', encoding='utf-8').write(h)
    for f in pages: open(SRC + f, 'w', encoding='utf-8').write(stub(f))
    open(R + '/sitemap.xml', 'w', encoding='utf-8').write(sm2); open(R + '/index.html', 'w', encoding='utf-8').write(home2)
    print('done. Next: look at learn/ locally, then  git add learn learn-preview sitemap.xml index.html  and commit; push when ready.')
