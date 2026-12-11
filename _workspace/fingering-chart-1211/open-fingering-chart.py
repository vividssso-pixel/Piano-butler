#!/usr/bin/env python3
# Opens the scale fingering chart ("All 24 scales: the fingers"), her 11 Dec ("이건 지금 공개할거니까", relayed by the Director 20:53).
# python3 open-fingering-chart.py <repo root>          dry run: prints what it would change
# python3 open-fingering-chart.py <repo root> --go     writes
# 1. robots "index, follow" on printables/scale-fingering-chart.html;
# 2. printables.html: its card on the Single pages shelf shown (hidden / data-held removed on this card only);
# 3. sitemap.xml gains its address.
import os, re, sys
ROOT = sys.argv[1]; GO = '--go' in sys.argv
SLUG = 'scale-fingering-chart'
out = {}
p = os.path.join(ROOT, 'printables', SLUG + '.html'); s = open(p, encoding='utf-8').read()
s2, n = re.subn(r'<meta name="robots" content="noindex, nofollow">(<!--.*?-->)?', '<meta name="robots" content="index, follow">', s, count=1)
assert n == 1 or 'content="index, follow"' in s, 'robots line not found'
out[p] = s2
p = os.path.join(ROOT, 'printables.html'); s = open(p, encoding='utf-8').read()
assert '<div class="shelf sheets">' in s, 'Single pages shelf is not open yet (open the diary sheets first)'
old = '<a class="sh" hidden data-held href="/printables/%s.html?from=print">' % SLUG
new = '<a class="sh" href="/printables/%s.html?from=print">' % SLUG
if new not in s:
    assert s.count(old) == 1, 'card not found once'
    s = s.replace(old, new)
a = s.index('<div class="shelf sheets">'); b = s.index('</div>\n<div class="note">', a)
shown = re.findall(r'<a class="sh" href="/printables/([^".?]+)\.html', s[a:b])
print('cards shown on the Single pages shelf:', shown)
assert SLUG in shown
out[p] = s
p = os.path.join(ROOT, 'sitemap.xml'); s = open(p, encoding='utf-8').read()
if 'printables/%s.html' % SLUG not in s:
    add = ('  <!-- The scale fingering chart (her 11 Dec) -->\n  <url>\n    <loc>https://thepianobutler.com/printables/%s.html</loc>\n'
           '    <lastmod>2026-12-11</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>\n' % SLUG)
    assert s.count('\n</urlset>') == 1
    s = s.replace('\n</urlset>', '\n' + add + '\n</urlset>', 1)
out[p] = s
for p, s in out.items():
    print(('write ' if GO else 'would change ') + p if open(p, encoding='utf-8').read() != s else 'unchanged ' + p)
    if GO: open(p, 'w', encoding='utf-8').write(s)
