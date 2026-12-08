#!/usr/bin/env python3
"""Re-cut Learn's print PDFs (learn/print/wb-*.pdf and hb-*.pdf) from the whole Workbook and Handbook
(Library, rooms run 9 Dec 2026).

Why: the January plan run fixed Workbook pages on 7-8 Dec (feedback-inbox, 45775a9), and the Handbook whole PDF was
rebuilt on 7 Dec; learn/print was last cut on 5 Dec (08add5f). Some fixes are drawings only (staff sizes), which the
5 Dec text check cannot see, so this compares every page as a picture (pdftoppm, 40 dpi). Each file keeps its printed
page numbers; only pages that differ are brought up to the whole book. Dry run by default; --go writes.
"""
import re, subprocess, sys, glob, os, tempfile, hashlib
BOOKS = {'wb': 'Claude outputs/Books - latest/2 Workbook/The Piano Butler Workbook (whole).pdf',
         'hb': 'Claude outputs/Books - latest/1 Handbook/The Piano Butler Handbook (whole).pdf'}
def npages(pdf): return int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
def num(pdf, i):
    lay = [l.strip() for l in subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), '-layout', pdf, '-'], capture_output=True, text=True).stdout.splitlines() if l.strip()]
    return int(lay[-1]) if lay and lay[-1].isdigit() else None
def pic(pdf, i):
    r = subprocess.run(['pdftoppm', '-f', str(i), '-l', str(i), '-r', '40', '-gray', pdf], capture_output=True, check=True)
    return hashlib.md5(r.stdout).hexdigest()
go = '--go' in sys.argv; changed = 0
for kind, book in BOOKS.items():
    whole = {}
    for i in range(1, npages(book) + 1):
        p = num(book, i)
        if p and p not in whole: whole[p] = i
    for f in sorted(glob.glob(f'learn/print/{kind}-*.pdf')):
        nums = [num(f, i) for i in range(1, npages(f) + 1)]
        if None in nums or any(p not in whole for p in nums): print('SKIP (page number not found)', f, nums); continue
        diff = [p for k, p in enumerate(nums, 1) if pic(f, k) != pic(book, whole[p])]
        if not diff: continue
        idx = ','.join(str(whole[p]) for p in nums)
        changed += 1; print(('WRITE ' if go else 'would write ') + f, 'pages', nums, 'differ', diff)
        if go:
            tmp = f + '.new'
            subprocess.run(['qpdf', '--empty', '--pages', book, idx, '--', tmp], check=True)
            assert [num(tmp, i) for i in range(1, npages(tmp) + 1)] == nums
            os.replace(tmp, f)
print(changed, 'file(s)', 'written' if go else 'to write (dry run)')
