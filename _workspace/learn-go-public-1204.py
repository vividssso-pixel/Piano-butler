#!/usr/bin/env python3
# Going public with Learn and the Practice Diary. Prepared 4 Dec 2026; NOT run: Sohyun checks the pages first, then says go.
# Everything is already in place at its final address (learn/, printables/practice-diary.html), but hidden:
# the pages carry a "noindex" tag, the sitemap does not list them, and the home page does not link to them.
# Run from the site folder:   python3 _workspace/learn-go-public-1204.py        (dry run)
#                             python3 _workspace/learn-go-public-1204.py --go   (does it; then commit and push)
import os, sys, glob, datetime
GO = '--go' in sys.argv; R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NO = '<meta name="robots" content="noindex, nofollow"><!-- held: her check first (4 Dec) -->'
pages = [p for p in sorted(glob.glob(R + '/learn/*.html')) + [R + '/printables/practice-diary.html'] if NO in open(p, encoding='utf-8').read()]
sm = open(R + '/sitemap.xml', encoding='utf-8').read(); block = open(R + '/_workspace/learn-sitemap-block-1204.xml', encoding='utf-8').read()
assert '/learn/' not in sm and sm.rstrip().endswith('</urlset>'), 'sitemap already lists Learn?'
today = datetime.date.today().isoformat()
import re
block = re.sub(r'<lastmod>[^<]*</lastmod>', f'<lastmod>{today}</lastmod>', block)
sm2 = sm.rstrip()[:-len('</urlset>')].rstrip() + '\n' + block.rstrip('\n') + '\n\n</urlset>\n'
home = open(R + '/index.html', encoding='utf-8').read(); a = '<a href="/">Home</a> | '
assert home.count(a) == 1 and '/learn/' not in home, 'home link row not found once'
print(f'{"DOING" if GO else "DRY RUN"}: {len(pages)} pages lose the search block (expected 27: the deck, 25 chapters, the diary page); sitemap +{block.count("<loc>")} urls; home +1 link')
if GO:
    for p in pages:
        h = open(p, encoding='utf-8').read(); open(p, 'w', encoding='utf-8').write(h.replace(NO + '\n', '').replace(NO, ''))
    open(R + '/sitemap.xml', 'w', encoding='utf-8').write(sm2)
    open(R + '/index.html', 'w', encoding='utf-8').write(home.replace(a, a + '<a href="/learn/">Learn piano theory</a> | '))
    print('done. Next: git add learn printables/practice-diary.html sitemap.xml index.html, commit, then push.')
