#!/usr/bin/env python3
"""Handbook p. 44: how the counts are said, her own words (25 Dec 2026, 19:23, "원이앤다" = one ee and a).
    python3 say_1225z.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of books_1225y.py)"""
import sys, os, json, shutil
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pbtext as T
from fix_1225w import cut, find
from hb_1225x import SLATE
out = sys.argv[3]; os.makedirs(out, exist_ok=True); d = fitz.open(sys.argv[1]); p = d[43]; p.wrap_contents()
r = find(p, 'When you count, + is said'); cut(p, r); new = 'Say “one and”, “one and a”, “one ee and a”.'
a, b = T.write(p, 551.5, 504.7, new, 'R', 12.67, SLATE, align='R'); assert a > 150
d.save(out + '/hb.pdf', garbage=3, deflate=True); shutil.copyfile(sys.argv[2], out + '/wb.pdf')
json.dump([{'book': 'hb', 'page': 44, 'old': r[3], 'new': new, 'boxes': [[round(min(a, r[1]) - 1, 1), 492, 552.6, 509]]}], open(out + '/fix-1225z.json', 'w'), ensure_ascii=False, indent=1)
