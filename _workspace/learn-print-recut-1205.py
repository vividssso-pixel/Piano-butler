#!/usr/bin/env python3
"""Re-cut Learn's Workbook print PDFs (learn/print/wb-*.pdf) from the whole Workbook (Library, nightly run 5 Dec 2026).

Why: the learn/print copies were cut on 3 Dec, before the 4 Dec Workbook rebuild (67 fixes); the match table
(_workspace/learn-match-table-1205.py) found 17 of them with old text. Each file keeps the same printed pages;
only the content is brought up to the whole Workbook. Dry run by default; --go writes.
"""
import re, subprocess, sys, glob, os, tempfile
WB = 'Claude outputs/Books - latest/2 Workbook/The Piano Butler Workbook (whole).pdf'
def npages(pdf): return int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
def printed(pdf):
    out = []
    for i in range(1, npages(pdf) + 1):
        lay = [l.strip() for l in subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), '-layout', pdf, '-'], capture_output=True, text=True).stdout.splitlines() if l.strip()]
        txt = re.sub(r'\s+', '', subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), pdf, '-'], capture_output=True, text=True).stdout)
        out.append((i, int(lay[-1]) if lay and lay[-1].isdigit() else None, txt))
    return out
whole = {p: (i, txt) for i, p, txt in printed(WB) if p}
go = '--go' in sys.argv; changed = 0
for f in sorted(glob.glob('learn/print/wb-*.pdf')):
    pages = printed(f)
    nums = [p for _, p, _ in pages]
    if None in nums or any(p not in whole for p in nums): print('SKIP (page number not found)', f, nums); continue
    if all(txt == whole[p][1] for _, p, txt in pages): continue
    idx = ','.join(str(whole[p][0]) for p in nums)
    changed += 1; print(('WRITE ' if go else 'would write ') + f, 'pages', nums, '(whole Workbook pdf pages', idx + ')')
    if go:
        tmp = f + '.new'
        subprocess.run(['qpdf', '--empty', '--pages', WB, idx, '--', tmp], check=True)
        assert [p for _, p, _ in printed(tmp)] == nums
        os.replace(tmp, f)
print(changed, 'file(s)', 'written' if go else 'to write (dry run)')
