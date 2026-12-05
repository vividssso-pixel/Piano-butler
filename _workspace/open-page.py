#!/usr/bin/env python3
# Open ONE hidden page to search, without opening anything else (Library, 5 Dec 2026).
# Written for the Practice Diary on Sun 20 Dec (board request, D7-D8); works for any page held with a noindex tag.
# Opening is Sohyun's yes: run the dry run, show her the plan, and use --go only after she says "공개".
#
#   python3 _workspace/open-page.py printables/practice-diary.html                    dry run (changes nothing)
#   python3 _workspace/open-page.py printables/practice-diary.html --go               does it
#   options:  --link "Free practice diary"   also add a plain link to the home page's crawlable link row
#                                            (the row after "Home |" in index.html; idea D brings the visible menu later)
#             --title "The free practice diary"   comment above the sitemap entry
#             --root <folder>                     a copy of the site to work on (for tests); default: this site
#
# What --go changes, and nothing else:
#   1. the page: removes its robots noindex tag (the "held" line); the canonical link must already be there
#   2. sitemap.xml: adds the page's <url> (today's date) before </urlset>, unless it is already listed
#   3. index.html: only with --link, one link in the crawlable row, unless the page is already linked there
# Then: git add <page> sitemap.xml [index.html], commit, she pushes, and submit the sitemap in Search Console.
# Learn pages: the Learn generator writes them with the hold tag while HELD = True, so a re-run would hide them again;
# open Learn chapters through the generator, not with this script.
import os, re, sys, datetime

def arg(name, default=None):
    if name in sys.argv:
        i = sys.argv.index(name)
        if i + 1 < len(sys.argv): return sys.argv[i + 1]
        sys.exit(f'{name} needs a value')
    return default

GO = '--go' in sys.argv
ROOT = os.path.abspath(arg('--root') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LINK = arg('--link'); TITLE = arg('--title')
vals = {arg(k) for k in ('--root', '--link', '--title')}
pos = [a for a in sys.argv[1:] if not a.startswith('--') and a not in vals]
if len(pos) != 1: sys.exit(__doc__ or 'usage: open-page.py <page> [--go] [--link TEXT] [--title TEXT] [--root DIR]')
rel = pos[0].lstrip('./')
SITE = 'https://thepianobutler.com/'
url = SITE + rel
path = os.path.join(ROOT, rel)
if not os.path.isfile(path): sys.exit(f'not found: {path}')
if rel.startswith('learn/'): sys.exit('Learn pages open through the Learn generator (HELD), not this script.')

page = open(path, encoding='utf-8').read()
robots = re.compile(r'[ \t]*<meta name="robots" content="noindex[^"]*">(?:<!--[^>]*-->)?[ \t]*\n?')
hits = robots.findall(page)
problems = []
if len(hits) != 1: problems.append(f'expected exactly one noindex tag in the page, found {len(hits)}')
if f'<link rel="canonical" href="{url}">' not in page: problems.append(f'no canonical link to {url}')
page2 = robots.sub('', page, count=1)

sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
today = datetime.date.today().isoformat()
in_sm = f'<loc>{url}</loc>' in sm
if not sm.rstrip().endswith('</urlset>'): problems.append('sitemap.xml does not end with </urlset>')
entry = (f'  <!-- {TITLE} -->\n' if TITLE else '') + (f'  <url>\n    <loc>{url}</loc>\n    <lastmod>{today}</lastmod>\n'
         '    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n')
sm2 = sm if in_sm else sm.rstrip()[:-len('</urlset>')].rstrip() + '\n\n' + entry + '\n</urlset>\n'

home = home2 = None
ROW = '<a href="/">Home</a> | '
if LINK:
    home = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    if home.count(ROW) != 1: problems.append('index.html: the crawlable link row ("Home |") was not found exactly once')
    elif f'href="/{rel}"' in home.split(ROW, 1)[1].split('</nav>', 1)[0]: home2 = home   # already linked in the row
    else: home2 = home.replace(ROW, ROW + f'<a href="/{rel}">{LINK}</a> | ')

print(('DOING' if GO else 'DRY RUN') + f': open {rel} (site folder {ROOT})')
print(f'  1. page: remove {hits[0].strip() if hits else "(no tag found)"}')
print(f'  2. sitemap.xml: ' + ('already lists it; unchanged' if in_sm else f'add {url} (lastmod {today})'))
print(f'  3. index.html: ' + ('no link asked (--link)' if not LINK else ('already linked; unchanged' if home2 == home else f'add <a href="/{rel}">{LINK}</a> to the link row')))
if problems:
    print('STOPPED, nothing changed:'); [print('  - ' + p) for p in problems]; sys.exit(1)
if GO:
    open(path, 'w', encoding='utf-8').write(page2)
    if sm2 != sm: open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm2)
    if LINK and home2 != home: open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(home2)
    files = [rel] + (['sitemap.xml'] if sm2 != sm else []) + (['index.html'] if LINK and home2 != home else [])
    print('done. Next: git add ' + ' '.join(files) + ', commit; she pushes; then submit the sitemap in Search Console.')
else:
    print('Nothing changed. Add --go to do it (only after her yes).')
