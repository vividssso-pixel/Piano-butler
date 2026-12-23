#!/usr/bin/env python3
"""Read & listen page pictures (books/read/pages/pNNN.webp, 1000 px wide): paste only the changed places from the fixed
Handbook page, after checking that the old picture and the old page agree there (as rl_patch.py of 16 Dec did).

    python3 rl_1223.py <pages dir> <old hb.pdf> <new hb.pdf> <fix-1223.json> <out dir>
"""
import sys, os, json, io
import pymupdf as fitz
from PIL import Image, ImageChops
PAGES, OHB, NHB, LOG, OUT = sys.argv[1:6]
old, new = fitz.open(OHB), fitz.open(NHB); os.makedirs(OUT, exist_ok=True)
S = 1000 / 595.5
def render(doc, n):
    pm = doc[n - 1].get_pixmap(matrix=fitz.Matrix(S, S), colorspace=fitz.csRGB, alpha=False)
    return Image.frombytes('RGB', (pm.width, pm.height), pm.samples)
boxes = {}
for e in json.load(open(LOG)):
    if e['book'] == 'hb': boxes.setdefault(e['page'], []).extend(e['boxes'])
def merge(bs):
    bs = [list(b) for b in bs]; ch = True
    while ch:
        ch = False
        for i in range(len(bs)):
            for j in range(i + 1, len(bs)):
                a, b = bs[i], bs[j]
                if a[0] <= b[2] + 4 and b[0] <= a[2] + 4 and a[1] <= b[3] + 2 and b[1] <= a[3] + 2:
                    bs[i] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]; del bs[j]; ch = True; break
            if ch: break
    return bs
ok = True
for n in sorted(boxes):
    pic = Image.open(f'{PAGES}/p{n:03d}.webp').convert('RGB'); o = render(old, n); nw = render(new, n)
    for r in merge(boxes[n]):
        b = (int(r[0] * S) - 2, int(r[1] * S) - 2, int(r[2] * S) + 3, int(r[3] * S) + 3)
        best = None
        for dx in range(-4, 5):
            for dy in range(-4, 5):
                pb = (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)
                d = ImageChops.difference(pic.crop(pb).convert('L'), o.crop(b).convert('L')).point(lambda v: 255 if v > 90 else 0)
                bad = sum(1 for v in d.getdata() if v)
                if best is None or bad < best[0]: best = (bad, dx, dy)
        bad, dx, dy = best
        chg = sum(1 for v in ImageChops.difference(o.crop(b).convert('L'), nw.crop(b).convert('L')).point(lambda v: 255 if v > 90 else 0).getdata() if v)
        area = (b[2] - b[0]) * (b[3] - b[1]); agree = bad <= max(40, area * 0.004)
        print(f'p{n:03d} box {b} shift ({dx},{dy}) old picture vs old page: {bad} px of {area} | change: {chg} px', '' if agree else '  <-- DISAGREE, left as it is')
        if not agree: ok = False; continue
        pic.paste(nw.crop(b), (b[0] + dx, b[1] + dy))
    pic.save(f'{OUT}/p{n:03d}.webp', 'WEBP', quality=72, method=5)
print('RESULT:', 'ALL OK' if ok else 'SOME PLACES LEFT')
