#!/usr/bin/env python3
"""The steps of apply.sh (and how the two md5 lists were made).
  kit.py state <root>          0 = every file as before; 10 = already applied; 1 = something changed (named)
  kit.py make <root> <tmp>     copies the files to <tmp> and runs ref-shelf-1219 and open-sheets-1219 there
  kit.py put <root> <tmp>      compares <tmp> with md5-after.txt, then copies the changed files back
  kit.py lists <root> <tmp>    (maker) writes md5-before.txt and md5-after.txt"""
import sys, os, re, hashlib, shutil, subprocess, glob
K = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(K); cmd, R = sys.argv[1], os.path.abspath(sys.argv[2]); T = os.path.abspath(sys.argv[3]) if len(sys.argv) > 3 else ''
sys.path.insert(0, os.path.join(W, 'ref-one-page-1219')); sys.dont_write_bytecode = True
from sheets import SHEETS, ORDER
PAGES = [SHEETS[k]['page'] for k in ORDER]; DONE = ['staff-and-clefs', 'notes-rests-and-rhythm', 'time-signatures-chart']; NEW = [p for p in PAGES if p not in DONE]; assert len(PAGES) == 24 and len(NEW) == 21
def md(f):
    b = open(f, 'rb').read()
    if f.endswith('sitemap.xml'):      # the day she runs it is written into the new lines
        b = re.sub(rb'(/printables/(?:' + '|'.join(NEW).encode() + rb')\.html</loc>\s*<lastmod>)[\d-]+', rb'\1DAY', b)
    return hashlib.md5(b).hexdigest()
def rd(n): return {f: h for h, f in (l.split() for l in open(os.path.join(K, n)))}
def files(): return sorted(['printables.html', 'sitemap.xml'] + [os.path.relpath(f, R) for f in glob.glob(R + '/printables/*.html') if b'class="minis"' in open(f, 'rb').read()]
    + ['printables/view.html'] + [f'printables/pdf/sheets/{k}.pdf' for k in ORDER] + [f'printables/img/sheets/{k}.jpg' for k in ORDER] + [f'printables/img/sheets/{p}-page-1.jpg' for p in PAGES])
def make(fs):
    for f in fs: os.makedirs(os.path.dirname(os.path.join(T, f)), exist_ok=True); shutil.copyfile(os.path.join(R, f), os.path.join(T, f))
    O = os.path.join(W, 'ref-shelf-1219')
    b, a = [{f: h for h, f in (l.split() for l in open(f'{O}/{n}'))} for n in ('md5-before.txt', 'md5-after.txt')]
    for f in a:
        assert md(f'{O}/out/{f}') == a[f] and md(os.path.join(T, f)) == b[f], f; shutil.copyfile(f'{O}/out/{f}', os.path.join(T, f))
    subprocess.run([sys.executable, f'{O}/shelf.py', T], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, f'{W}/open-sheets-1219/open.py', T] + NEW, check=True, stdout=subprocess.DEVNULL)
if cmd == 'state':
    b, a = rd('md5-before.txt'), rd('md5-after.txt'); now = {f: md(os.path.join(R, f)) if os.path.isfile(os.path.join(R, f)) else 'missing' for f in b}
    if all(now[f] == a[f] for f in a): sys.exit(10)
    bad = [f for f in b if now[f] != b[f]]; print('\n'.join('changed: ' + f for f in bad)); sys.exit(1 if bad else 0)
elif cmd == 'make': make(rd('md5-before.txt'))
elif cmd == 'put':
    b, a = rd('md5-before.txt'), rd('md5-after.txt')
    bad = [f for f in b if md(os.path.join(T, f)) != a.get(f, b[f])]
    if bad: sys.exit('not as tested: ' + ' '.join(bad))
    for f in a: shutil.copyfile(os.path.join(T, f), os.path.join(R, f))
elif cmd == 'lists':
    fs = files(); make(fs); b = {f: md(os.path.join(R, f)) for f in fs}; a = {f: md(os.path.join(T, f)) for f in fs}
    open(os.path.join(K, 'md5-before.txt'), 'w').write(''.join(f'{b[f]}  {f}\n' for f in fs)); open(os.path.join(K, 'md5-after.txt'), 'w').write(''.join(f'{a[f]}  {f}\n' for f in fs if a[f] != b[f]))
    print(len(fs), 'files looked at,', sum(a[f] != b[f] for f in fs), 'change')
