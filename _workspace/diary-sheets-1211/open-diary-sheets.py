#!/usr/bin/env python3
# Opens the Practice Diary's four single sheets (her 11 Dec 20:07-20:09: "다이어리를 낱장으로 먼저 공개하는건?", "응", "2,3,4 다 올려도 되지 않나").
# python3 open-diary-sheets.py <repo root>   (dry run: prints what it would change)   ... --go  (writes)
# 1. robots "index, follow" on the four pages; 2. printables.html: the Single pages heading, line and shelf become visible, showing ONLY
#    these four cards (every other sheet card hidden + data-held; ?preview=1 still shows all); 3. sitemap.xml gains the four addresses.
# The four are not in printables-doors/inventory.json, so the list bands (make-bands.py) do not change.
import os, re, sys
ROOT = sys.argv[1]; GO = '--go' in sys.argv
FOUR = ['weekly-practice-sheet', 'staff-and-keyboard-paper', 'one-key-a-day', 'circle-of-fifths-to-colour']
out = {}
for slug in FOUR:
    p = os.path.join(ROOT, 'printables', slug + '.html'); s = open(p).read()
    s2, n = re.subn(r'<meta name="robots" content="noindex, nofollow">(<!--.*?-->)?', '<meta name="robots" content="index, follow">', s, count=1)
    assert n == 1 or 'content="index, follow"' in s, slug
    out[p] = s2
p = os.path.join(ROOT, 'printables.html'); s = open(p).read()
for old, new in [('<h2 class="shh" hidden data-held>Single pages</h2>', '<h2 class="shh">Single pages</h2>'),
                 ('<p class="sub" hidden data-held>Everything on one or two pages, to keep on the piano.</p>', '<p class="sub">Everything on one or two pages, to keep on the piano.</p>'),
                 ('<div class="shelf sheets" hidden data-held>', '<div class="shelf sheets">')]:
    if new in s and old not in s: continue
    assert s.count(old) == 1, old; s = s.replace(old, new)
a = s.index('<div class="shelf sheets">'); b = s.index('</div>\n<div class="note">', a)
shelf = s[a:b]
def card(m):
    t = m.group(0); href = re.search(r'href="/printables/([^".?]+)\.html', t).group(1)
    t = t.replace(' hidden data-held', '')
    return t.replace('<a class="sh"', '<a class="sh"' + ('' if href in FOUR else ' hidden data-held'), 1)
shelf2 = re.sub(r'<a class="sh"[^>]*>', card, shelf)
shown = re.findall(r'<a class="sh" href="/printables/([^".?]+)\.html', shelf2)
assert sorted(shown) == sorted(FOUR), shown
s = s[:a] + shelf2.replace('  <!-- Held cards (nightly run 11 Dec): each stays hidden until she opens its page; remove hidden from a card with its page (one at a time, D18). -->\n',
    '  <!-- Open (her 11 Dec 20:07-20:09): the Practice Diary\'s four single sheets. Every other card stays hidden until its own page opens (D18). -->\n') + s[b:]
out[p] = s
p = os.path.join(ROOT, 'sitemap.xml'); s = open(p).read()
add = ''.join('  <url>\n    <loc>https://thepianobutler.com/printables/%s.html</loc>\n    <lastmod>2026-12-11</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>\n' % f
              for f in FOUR if 'printables/%s.html' % f not in s)
if add:
    s = s.replace('\n</urlset>', '\n  <!-- The Practice Diary as single sheets (her 11 Dec) -->\n' + add + '\n</urlset>', 1); assert add in s
out[p] = s
for p, s in out.items():
    print(('write ' if GO else 'would change ') + p if open(p).read() != s else 'unchanged ' + p)
    if GO: open(p, 'w').write(s)
