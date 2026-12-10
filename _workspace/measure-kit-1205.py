#!/usr/bin/env python3
"""Measuring kit on the repertoire lists (Library, 5 Dec 2026). Board: "The measuring kit" and "Measure who the repertoire visitors are".

  python3 _workspace/measure-kit-1205.py --preview   writes the hidden preview G8/piano-repertoire_g8-preview.html (noindex)
  python3 _workspace/measure-kit-1205.py             dry run: lists the repertoire list pages that would get lib/pb-measure.js
  python3 _workspace/measure-kit-1205.py --go        ONLY on Sohyun's yes: adds the script (band + who_am_i + download events) to every list

--go refuses while printables/scales.html does not exist (the band would point at a missing page).
Nothing else on the pages changes; running it twice changes nothing more.
"""
import glob, os, re, sys
TAG = '<script src="{up}lib/pb-measure.js?v=1210b" data-band="1" data-who="1" data-sheets="1" defer></script>'
# 10 Dec (nightly run): data-sheets="1" adds the free sheets band (_workspace/list-bands-1210/make-bands.py); a sheet
# shows on a public list only once its own page is open, so --go can run before or after the sheets open.
pages = sorted(p for p in glob.glob('**/piano-repertoire*.html', recursive=True)
               if not p.startswith(('_workspace', 'Claude outputs', 'node_modules', '_drafts')) and '-preview' not in p)

def with_tag(src, path):
    up = '../' * path.count('/')
    if 'lib/pb-measure.js' in src: return re.sub(r'<script src="[./]*lib/pb-measure\.js[^>]*></script>', TAG.format(up=up), src, count=1)
    i = src.rindex('</body>')
    return src[:i] + TAG.format(up=up) + '\n' + src[i:]

if '--preview' in sys.argv:
    src = open('G8/piano-repertoire_g8.html', encoding='utf-8').read()
    out = src.replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex, nofollow"><!-- hidden preview of the measuring kit (5 Dec); not for search -->', 1)
    assert out != src, 'robots line not found'
    out = with_tag(out, 'G8/piano-repertoire_g8-preview.html')
    open('G8/piano-repertoire_g8-preview.html', 'w', encoding='utf-8').write(out)
    print('wrote G8/piano-repertoire_g8-preview.html')
    sys.exit()

go = '--go' in sys.argv
if go and not os.path.exists('printables/scales.html'):
    sys.exit('Refused: printables/scales.html does not exist yet; the band would point at a missing page.')
n = 0
for p in pages:
    src = open(p, encoding='utf-8').read()
    new = with_tag(src, p)
    if new == src: continue
    n += 1
    print(('WRITE ' if go else 'would add the kit to ') + p)
    if go: open(p, 'w', encoding='utf-8').write(new)
print(n, 'page(s)', 'changed' if go else '(dry run; nothing written)')
