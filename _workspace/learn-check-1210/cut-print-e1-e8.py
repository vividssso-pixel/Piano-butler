#!/usr/bin/env python3
"""Cut Learn's print PDFs for Part IV chapters E1-E8 (learn/print/hb-e<n>.pdf, wb-e<n>.pdf) from the whole Handbook and
Workbook (Library, nightly rooms run 10 Dec 2026; board: 'Prepare locked Learn chapters for her check, E1-E8 first').
Page ranges are the match table's (_workspace/director/learn-match-table.md, from the Workbook's 'HANDBOOK P.' headers and
Read & listen's nx.wb). The files are not linked from anywhere until a chapter opens (OPEN_CHAPTERS in learn-gen-1203.py).
Dry run by default; --go writes. Re-run learn-print-recut-1209.py afterwards to keep them in step with the books."""
import re, subprocess, sys, os
BOOKS = {'hb': 'Claude outputs/Books - latest/1 Handbook/The Piano Butler Handbook (whole).pdf',
         'wb': 'Claude outputs/Books - latest/2 Workbook/The Piano Butler Workbook (whole).pdf'}
PAGES = {'E1': ([59], [57]), 'E2': ([60], [58]), 'E3': ([61], [59, 60]), 'E4': ([62, 63], [61]),
         'E5': ([64], [62]), 'E6': ([65, 66], [63]), 'E7': ([67], [64]), 'E8': ([68, 69], [65, 66])}
def npages(pdf): return int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
def num(pdf, i):
    lay = [l.strip() for l in subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), '-layout', pdf, '-'], capture_output=True, text=True).stdout.splitlines() if l.strip()]
    return int(lay[-1]) if lay and lay[-1].isdigit() else None
go = '--go' in sys.argv
idx = {}
for kind, book in BOOKS.items():
    idx[kind] = {}
    for i in range(1, npages(book) + 1):
        p = num(book, i)
        if p and p not in idx[kind]: idx[kind][p] = i
for k, (hb, wb) in PAGES.items():
    for kind, nums in (('hb', hb), ('wb', wb)):
        f = f'learn/print/{kind}-{k.lower()}.pdf'
        assert not os.path.exists(f) or '--force' in sys.argv, f'{f} exists'
        sel = ','.join(str(idx[kind][p]) for p in nums)
        print(('WRITE ' if go else 'would write ') + f, 'printed pages', nums)
        if go:
            subprocess.run(['qpdf', '--empty', '--pages', BOOKS[kind], sel, '--', f], check=True)
            assert [num(f, i) for i in range(1, npages(f) + 1)] == nums, f
