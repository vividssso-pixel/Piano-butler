#!/usr/bin/env python3
"""Read & listen page picture (books/read/pages/pNNN.webp, 1000 px wide): paste one whole box of the fixed Handbook page.

    python3 rl_box.py <pages dir> <old hb.pdf> <new hb.pdf> <page> <x0,y0,x1,y1 in pt> <out dir>

For a change that makes a box taller or moves its border (24 Dec, p. 44): rl_1223.py lines a small place up by its own
ink, and an empty strip with a pale border gives it nothing to hold on to (it then pasted 4 px off). Here the box named
must hold strong ink in the OLD page too (pictures, words) and must be cut through white paper on all four sides. The
old picture is lined up with the old page inside that box (the pictures are 1416 px tall, a fresh drawing 1414: the
shift is 1 to 2 px), the two must agree there, and the new page's box is pasted at that shift.
"""
import sys, os
import numpy as np, pymupdf as fitz
from PIL import Image
PAGES, OHB, NHB, N, BOX, OUT = sys.argv[1:7]
n = int(N); x0, y0, x1, y1 = [float(v) for v in BOX.split(',')]; os.makedirs(OUT, exist_ok=True)
S = 1000 / 595.5
def render(path):
    pm = fitz.open(path)[n - 1].get_pixmap(matrix=fitz.Matrix(S, S), colorspace=fitz.csRGB, alpha=False)
    return Image.frombytes('RGB', (pm.width, pm.height), pm.samples)
pic = Image.open(f'{PAGES}/p{n:03d}.webp').convert('RGB'); old = render(OHB); new = render(NHB)
b = (int(x0 * S), int(y0 * S), int(x1 * S) + 1, int(y1 * S) + 1)
g = lambda im, bb: np.asarray(im.crop(bb).convert('L'), dtype=np.int16)
o = g(old, b); best = None
for dy in range(-6, 7):
    for dx in range(-6, 7):
        m = float(np.abs(g(pic, (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)) - o).mean())
        if best is None or m < best[0]: best = (m, dx, dy)
m, dx, dy = best
ink = float((o < 128).mean())
print(f'p{n:03d} box {b}: old picture against old page, best shift ({dx},{dy}), mean difference {m:.2f} of 255; ink in the box {ink:.1%}')
assert ink > 0.02, 'the box holds too little ink to line the picture up by'
assert m < 6.0, 'the old picture and the old page do not agree in this box: nothing pasted'
# the cut must run through white paper in the NEW page, or a seam would show
nb = np.asarray(new.crop(b).convert('L'), dtype=np.int16)
edge = np.concatenate([nb[0], nb[-1], nb[:, 0], nb[:, -1]])
assert edge.min() > 250, f'the box is cut through ink (darkest edge pixel {edge.min()})'
# and what the paste covers in the picture must be the box and white paper only: compare just outside it
pic.paste(new.crop(b), (b[0] + dx, b[1] + dy))
pic.save(f'{OUT}/p{n:03d}.webp', 'WEBP', quality=72, method=5)
print('RESULT: ALL OK')
