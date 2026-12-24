#!/usr/bin/env python3
"""Read & listen page pictures (books/read/pages/pNNN.webp, 1000 x 1416): draw whole pages again from the fixed Handbook.

    python3 rl_whole.py <pages dir> <old hb.pdf> <new hb.pdf> <out dir> <page> [<page> ...]

For a page whose change a paste cannot carry well (a place with too little ink to line up by, or a page already pasted
into once: each paste writes the whole lossy picture again). The old page is drawn the same way first and must agree
with the picture that is there (same place within one pixel, mean difference under 6 of 255), so a picture that shows
something other than the old page is never overwritten by this script. Send the results to the Mac inside a .tgz.
"""
import sys, os
import numpy as np, pymupdf as fitz
from PIL import Image
PAGES, OHB, NHB, OUT = sys.argv[1:5]; nums = [int(a) for a in sys.argv[5:]]; os.makedirs(OUT, exist_ok=True)
W, H = 1000, 1416
def draw(path, n):
    pg = fitz.open(path)[n - 1]
    pm = pg.get_pixmap(matrix=fitz.Matrix(W / pg.rect.width, H / pg.rect.height), colorspace=fitz.csRGB, alpha=False)
    im = Image.frombytes('RGB', (pm.width, pm.height), pm.samples)
    return im if im.size == (W, H) else im.resize((W, H), Image.LANCZOS)
ok = True
for n in nums:
    pic = Image.open(f'{PAGES}/p{n:03d}.webp').convert('RGB'); assert pic.size == (W, H), pic.size
    o = np.asarray(draw(OHB, n).convert('L'), dtype=np.int16); p = np.asarray(pic.convert('L'), dtype=np.int16)
    best = None
    for dy in range(-3, 4):
        for dx in range(-3, 4):
            a = p[8 + dy:H - 8 + dy, 8 + dx:W - 8 + dx]; b = o[8:H - 8, 8:W - 8]
            m = float(np.abs(a - b).mean())
            if best is None or m < best[0]: best = (m, dx, dy)
    m, dx, dy = best; fine = m < 6.0 and abs(dx) <= 1 and abs(dy) <= 1
    print(f'p{n:03d}: the picture that is there against the old page drawn this way: shift ({dx},{dy}), mean difference {m:.2f} of 255', '' if fine else '  <-- NOT the old page: left as it is')
    if not fine: ok = False; continue
    draw(NHB, n).save(f'{OUT}/p{n:03d}.webp', 'WEBP', quality=72, method=5)
print('RESULT:', 'ALL OK' if ok else 'SOME PAGES LEFT')
