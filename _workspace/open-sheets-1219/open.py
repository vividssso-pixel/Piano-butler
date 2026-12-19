#!/usr/bin/env python3
"""Open reference sheets: python3 open.py <site folder> <page> [<page> ...]   (page = file name without .html)
Per page: the robots noindex line out; its card on printables.html shown (with its group and the group's button); its sitemap entry.
"More single pages" never links a held page from an open one: such a link is hidden here, and shown again when its page opens.
Everything is checked first; on any surprise nothing is written. A page that is already open is skipped."""
import sys, re, pathlib, datetime
R = pathlib.Path(sys.argv[1]); pages = sys.argv[2:]; P = R / 'printables'
if not pages: sys.exit(__doc__)
rd = lambda f: f.read_bytes().decode('utf-8')
stop = lambda m: sys.exit('STOP, nothing written: ' + m)
ROB = re.compile(r'<meta name="robots" content="noindex[^"]*">(?:<!--[^>]*-->)?\n')
shelf0 = shelf = rd(R / 'printables.html'); sm0 = sm = rd(R / 'sitemap.xml'); out = {}; HID = ' hidden data-held style="display:none"'
for p in pages:
    f = P / (p + '.html')
    if not f.is_file(): stop('no page ' + p)
    s = rd(f); url = f'https://thepianobutler.com/printables/{p}.html'
    if not ROB.search(s):
        print('already open:', p); out[p] = s; continue
    if len(ROB.findall(s)) != 1 or f'<link rel="canonical" href="{url}">' not in s: stop(p + ': robots or canonical line not as expected')
    card = f'<a class="sh" hidden data-held href="/printables/{p}.html?from=print">'
    if shelf.count(card) != 1: stop(p + ': its card on printables.html was not found once')
    shelf = shelf.replace(card, card.replace(' hidden data-held', ''))
    out[p] = ROB.sub('', s)
    if f'<loc>{url}</loc>' not in sm:
        sm = sm.rstrip()
        if not sm.endswith('</urlset>'): stop('sitemap.xml does not end with </urlset>')
        sm = sm[:-9].rstrip() + f'\n\n  <url>\n    <loc>{url}</loc>\n    <lastmod>{datetime.date.today()}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n\n</urlset>\n'
# a group and its button show when the group has an open card
for sec in re.findall(r'<section class="grp" id="g-\w+" data-grp="\w+" hidden>.*?</section>', shelf, re.S):
    g = re.search(r'data-grp="(\w+)"', sec)[1]
    if re.search(r'<a class="sh" href=', sec):
        shelf = shelf.replace(f'data-grp="{g}" hidden>', f'data-grp="{g}">').replace(f'data-grp-btn="{g}" hidden>', f'data-grp-btn="{g}">')
# the links between the sheets: every open template page, against what is open after this step
for f in sorted(P.glob('*.html')):
    s = out.get(f.stem) or rd(f)
    if '<div class="minis">' in s and not ROB.search(s): out[f.stem] = s
isopen = lambda t: t in out or ((P / (t + '.html')).is_file() and not ROB.search(rd(P / (t + '.html'))))
for k, s in out.items():
    s = re.sub(r'<a class="mini"(?: hidden data-held style="display:none")? href="([\w-]+)\.html\?', lambda m: f'<a class="mini"{"" if isopen(m[1]) else HID} href="{m[1]}.html?', s)
    out[k] = s
n = 0
for f, s in [(P / (k + '.html'), s) for k, s in out.items()] + [(R / 'printables.html', shelf), (R / 'sitemap.xml', sm)]:
    if rd(f) != s: f.write_bytes(s.encode('utf-8')); n += 1; print('changed', f.relative_to(R))
if not n: print('Already applied.')
