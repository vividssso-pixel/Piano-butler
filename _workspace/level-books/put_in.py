#!/usr/bin/env python3
"""Mac side: put a pack from the cloud into every live copy, then prove it (25 Dec 2026).

    python3 _workspace/level-books/put_in.py <pack.tgz> <live.json> <name>

The pack: live/… (the swapped PDFs, paths from 'Claude outputs/'), lev/ (level books), pages/ (Read & listen pictures), kit/,
records/. What was there goes to 'Claude outputs/_books-<name>/before/' first. Refused: a live file that changed since the scan,
a file the scan did not name, a level book with no place. At the end every shelf file's pages are compared with the two whole books."""
import sys, os, json, glob, re, shutil, subprocess, tempfile, hashlib
PACK, LIVE, NAME = sys.argv[1:4]; K = '_workspace/level-books/'; R = 'Claude outputs/Books - latest/'
L = json.load(open(LIVE)); F = set(L['files']); W = tempfile.mkdtemp(); subprocess.run(['tar', 'xzf', PACK, '-C', W], check=True)
moved = sorted({h['file'] for h in L['hits'] if os.path.getsize(h['file']) != h['size'] or abs(os.path.getmtime(h['file']) - h['mtime']) > 1}); assert not moved, ('changed since the scan', moved)
got = {'Claude outputs/' + os.path.relpath(f, W + '/live'): f for f in glob.glob(W + '/live/**/*.pdf', recursive=True)}; assert set(got) == F, ('not the same files', set(got) ^ F)
lev = {}
for f in glob.glob(W + '/lev/*.pdf'):
    n = os.path.basename(f); d = [x for x in glob.glob(R + '5 Level books/*(new*') if os.path.basename(x).startswith(n.split(' - ')[1] + ' (')]; assert len(d) == 1 and os.path.exists(d[0] + '/' + n), n; lev[d[0] + '/' + n] = f
pic = {'books/read/pages/' + os.path.basename(f): f for f in glob.glob(W + '/pages/*.webp')}; assert all(os.path.exists(p) for p in pic)
B = f'Claude outputs/_books-{NAME}/before'; assert not os.path.exists(B), B
for p in [*got, *lev, *pic]: os.makedirs(os.path.dirname(f'{B}/{p}'), exist_ok=True); shutil.copyfile(p, f'{B}/{p}')
m = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
for p, f in [*got.items(), *lev.items(), *pic.items()]: shutil.copyfile(f, p); assert m(p) == m(f), p
for f in glob.glob(W + '/kit/**/*', recursive=True) + glob.glob(W + '/records/*'):
    if os.path.isfile(f): shutil.copyfile(f, K + os.path.relpath(f, W + '/kit') if '/kit/' in f else K + 'records/' + os.path.basename(f))
print(len(got), 'live PDFs,', len(lev), 'level books,', len(pic), 'pictures')
pg = lambda f: [re.sub(r'\s+', ' ', t).strip() for t in subprocess.run(['pdftotext', f, '-'], capture_output=True).stdout.decode('utf8', 'replace').split('\f')][:-1]
T = set(pg(R + '1 Handbook/The Piano Butler Handbook (whole).pdf')) | set(pg(R + '2 Workbook/The Piano Butler Workbook (whole).pdf'))
S = [f for f in glob.glob(R + '1 Handbook/**/*.pdf', recursive=True) + glob.glob(R + '2 Workbook/**/*.pdf', recursive=True) if '.bak' not in f]
bad = [f for f in S if any(t not in T for t in pg(f))]; print(len(S), 'shelf files; not like the whole books:', bad); sys.exit(1 if bad else 0)
