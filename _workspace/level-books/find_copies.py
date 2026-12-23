#!/usr/bin/env python3
"""Where do copies of these whole-book pages live?  (Mac side: pdftotext only.)

    python3 _workspace/level-books/find_copies.py hb:9,10,44,45,52,54,136 wb:35,36,37,38,42 [seconds]

Every PDF under 'Claude outputs/', learn/print/, books/ and printables/ is read page by page; a page whose words are
exactly the words of one of the named whole-book pages is a copy. Resumable: results in _workspace/level-books/scan/.
"""
import sys, os, re, json, subprocess, time, hashlib, glob
WHOLE = {'hb': 'Claude outputs/Books - latest/1 Handbook/The Piano Butler Handbook (whole).pdf',
         'wb': 'Claude outputs/Books - latest/2 Workbook/The Piano Butler Workbook (whole).pdf'}
def pages(pdf):
    r = subprocess.run(['pdftotext', pdf, '-'], capture_output=True)
    if r.returncode: return None
    return r.stdout.decode('utf8', 'replace').split('\f')
def key(t): return hashlib.md5(re.sub(r'\s+', ' ', t).strip().encode()).hexdigest()
want = {}
for a in sys.argv[1:]:
    if ':' not in a: continue
    b, ns = a.split(':'); P = pages(WHOLE[b])
    for n in ns.split(','): want[key(P[int(n) - 1])] = f'{b}:{n}'
budget = float(next((a for a in sys.argv[1:] if ':' not in a), 150)); t0 = time.time()
D = '_workspace/level-books/scan'; done_f = f'{D}/done.txt'; hits_f = f'{D}/hits.jsonl'
done = set(open(done_f).read().split('\n')) if os.path.exists(done_f) else set()
files = sorted(set(glob.glob('Claude outputs/**/*.pdf', recursive=True) + glob.glob('learn/**/*.pdf', recursive=True) + glob.glob('books/**/*.pdf', recursive=True) + glob.glob('printables/**/*.pdf', recursive=True)))
left = [f for f in files if f not in done]
with open(done_f, 'a') as df, open(hits_f, 'a') as hf:
    for f in left:
        if time.time() - t0 > budget: break
        P = pages(f)
        if P is not None:
            for i, t in enumerate(P):
                k = key(t)
                if k in want: hf.write(json.dumps({'file': f, 'page': i + 1, 'is': want[k], 'mtime': os.path.getmtime(f), 'size': os.path.getsize(f)}) + '\n')
        df.write(f + '\n'); done.add(f)
print(len(files), 'PDFs;', len([f for f in files if f in done]), 'read;', len(files) - len([f for f in files if f in done]), 'left')
