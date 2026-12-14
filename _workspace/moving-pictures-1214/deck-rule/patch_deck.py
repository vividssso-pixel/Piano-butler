#!/usr/bin/env python3
"""Deck rule (held): writes a COPY of learn/index.html with a still picture on each open card face, moving only on screen.
Never writes learn/index.html itself.
Usage: patch_deck.py <repo root> <out html> <stills url prefix> <site url prefix>
  e.g. for the held sample in this folder: patch_deck.py ROOT index-sample.html stills/ ../../../
The card -> picture list is ../scenes.json (reuse rows) and each chapter page's own top picture (learn/<k>.html)."""
import json, os, re, sys
root, out, stills, site = sys.argv[1:5]
here = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(root, 'learn/index.html'), encoding='utf-8').read()
pic = {}
for f in os.listdir(os.path.join(root, 'learn')):
    if re.fullmatch(r'[a-z]\d+\.html', f):
        m = re.search(r'<img class="media" src="\.\./(books/pictures/[^"]+\.webp)"', open(os.path.join(root, 'learn', f), encoding='utf-8').read())
        if m: pic[f[:-5].upper()] = m.group(1)
for x in json.load(open(os.path.join(here, '..', 'scenes.json'))):
    if x['do'] == 'reuse' and x['picture']: pic[x['k']] = x['picture']
n = 0
def card(m):
    global n
    a = m.group(0); k = re.search(r'data-k="([A-Z0-9]+)"', a)
    if not k or k.group(1) not in pic: return a
    p = pic[k.group(1)]; n += 1
    return a.replace('<a class="card"', f'<a class="card" data-pic="{site}{p}" data-still="{stills}{os.path.basename(p)}"', 1)
s2 = re.sub(r'<a class="card" [^>]*data-k="[A-Z0-9]+"[^>]*>', card, s)
css = open(os.path.join(here, 'deck-moving.css')).read().replace('\n', '')
js = open(os.path.join(here, 'deck-moving.js')).read()
assert s2.count('</style></head>') == 1 and s2.count('</body></html>') == 1
s2 = s2.replace('</style></head>', css + '</style></head>', 1).replace('</body></html>', '<script>' + js + '</script></body></html>', 1)
if site:  # the sample lives outside learn/: point the cards' own links and fonts back at the site
    s2 = s2.replace('href="', 'href="' + site + 'learn/').replace('href="' + site + 'learn/http', 'href="http').replace('href="' + site + 'learn//', 'href="/').replace('url(pf.woff2)', 'url(' + site + 'learn/pf.woff2)')
    s2 = s2.replace('<!-- held: her check first (4 Dec) -->', '<!-- held SAMPLE of the deck rule (14 Dec): not linked -->')
open(out, 'w', encoding='utf-8').write(s2)
print(out, 'cards with a picture:', n, 'pictures', sorted(set(os.path.basename(v) for v in pic.values())))
json.dump(sorted(set(pic.values())), open(os.path.join(os.path.dirname(os.path.abspath(out)), 'stills-needed.json'), 'w'))
