#!/usr/bin/env python3
# Open the free book Scales (Library + Dollhouse, 9 Dec 2026). Her 9 Dec: "직접 검사만 끝나면 하나씩 오픈".
# Run it only after she has checked the book herself and said to open it.
#
#   python3 _workspace/open-scales-1209.py          dry run: shows every step, changes nothing
#   python3 _workspace/open-scales-1209.py --go     does it
#
# Steps (each is one existing, tested tool; nothing else is touched):
#   1. printables/scales.html  -> open to search, into sitemap.xml, one plain link on the home page ("Free scale book")
#   2. printables.html (Print) and practise.html (Practise) -> open to search, into sitemap.xml (no home links)
#   3. drills: the Scale finder's book line on (SFD_BOOK_ON = true), rebuilt with tools/precompile.js
# Not in it (each needs its own yes): the measuring kit band on the repertoire lists (_workspace/measure-kit-1205.py --go),
# the Chords book, the Practice Diary.
# Then: git add the files it lists, commit, she pushes, and she submits the sitemap in Search Console.
import os, re, subprocess, sys
GO = '--go' in sys.argv
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
py = sys.executable
steps = [
    [py, '_workspace/open-page.py', 'printables/scales.html', '--link', 'Free scale book', '--title', 'Scales, a free printable book'],
    [py, '_workspace/open-page.py', 'printables.html', '--title', 'Print: free printables'],
    [py, '_workspace/open-page.py', 'practise.html', '--title', 'Practise: free tools on screen'],
]
for s in steps:
    r = subprocess.run(s + (['--go'] if GO else []), capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    if r.returncode != 0: sys.exit('stopped: ' + ' '.join(s[1:3]))
src = open('drills.src.html', encoding='utf-8').read()
n = src.count('const SFD_BOOK_ON = false;')
print(('DOING' if GO else 'DRY RUN') + ': drills.src.html SFD_BOOK_ON false -> true' + ('' if n == 1 else f' (STOP: found {n} times)'))
if n != 1: sys.exit(1)
if GO:
    open('drills.src.html', 'w', encoding='utf-8').write(src.replace('const SFD_BOOK_ON = false;', 'const SFD_BOOK_ON = true;'))
    r = subprocess.run(['node', '--stack-size=8000', '--max-old-space-size=3300', 'tools/precompile.js'], capture_output=True, text=True)
    print(r.stdout.strip()[-200:] or r.stderr.strip()[-400:])
    if r.returncode != 0: sys.exit('precompile failed: drills.src.html changed but drills.html not rebuilt')
    print('done. Next: check in a browser, then git add printables/scales.html printables.html practise.html sitemap.xml index.html '
          'drills.src.html drills.html drills.app.js, commit; she pushes.')
else:
    print('Nothing changed. Add --go after her yes.')
