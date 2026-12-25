#!/usr/bin/env python3
"""Handbook p. 121: the four bars ran out of their frame and the two key names touched the stems (26 Dec 2026, Library window 2).

    python3 hb121_1226.py <hb.pdf> <wb.pdf> <out dir>

The music stands 5 % smaller inside its frame, the names on one line under the stems. No note or word changes."""
import sys, os, json, shutil
import pymupdf as fitz
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reset as R
out = sys.argv[3]; os.makedirs(out, exist_ok=True); h = fitz.open(sys.argv[1]); p = R.flatten(h[120]); src, O = R.objects(p); G, X, Y = 0.955, 57.2, 591.3
def f(o):
    a, b, c, d = o['box']
    if not (550 < b and d < 632 and a > 53.55): return None
    if o['kind'] == 'clip': return 'cut'
    if o['kind'] == 'text': return (1.0, 0, 0, X + (a - X) * G - a, 623.5 - d)
    return (G, X, Y, X, Y)
R.place(p, src, O, f); h.save(out + '/hb.pdf', garbage=3, deflate=True); shutil.copyfile(sys.argv[2], out + '/wb.pdf')
json.dump([{'book': 'hb', 'page': 121, 'old': 'the music runs out of its frame', 'new': 'inside it, 5 % smaller; the key names clear of the stems', 'boxes': [[43, 544, 567, 645]]}], open(out + '/fix-1226h.json', 'w'), indent=1)
