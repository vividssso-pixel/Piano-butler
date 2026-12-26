#!/usr/bin/env python3
"""The 3/4 train of Learn's Time signatures (learn/scr/T6-c.webp). The voice asks for "three crotchet seats in every carriage"; the page's train is 4/4.
Made from the Handbook's own train (p. 49): the fourth seat taken out, the top number the 3 of page 51.
    pdftoppm -r 290.4 -png learn/print/hb-t6.pdf /tmp/t6 ; the same for hb-t7
    python3 _workspace/learn-screen-1223/train34.py /tmp/t6-1.png /tmp/t7-1.png learn/scr/T6-c.webp"""
import sys
import numpy as np
from PIL import Image
a = np.array(Image.open(sys.argv[1]).convert('RGB')); b = Image.open(sys.argv[2]).convert('RGB'); H, W = a.shape[:2]
P = round(.11565 * W); X = lambda v: round(v * W); Y = lambda v: round(v * H)
src = a.copy()
a[Y(.428):Y(.45), X(.72):X(.82)] = 255                                                             # the number 4 over the seat
cut = X(.8175); r = X(.86)                                                                          # from the gap after seat 4 to past the carriage's edge
a[Y(.45):Y(.549), cut - P:r - P] = src[Y(.45):Y(.549), cut:r]; a[Y(.45):Y(.549), r - P:r] = 255
a[Y(.549):Y(.575), X(.7):r] = 255; a[Y(.5475):Y(.575), X(.765) - P:X(.812) - P] = src[Y(.5475):Y(.575), X(.765):X(.812)]
g = 255 - np.array(b.crop((X(.12), Y(.388), X(.156), Y(.4165))).convert('L')).astype(float); g = np.clip(g / g.max(), 0, 1)
ys, xs = np.where(g > .4); g = g[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
old = src[Y(.472):Y(.5095), X(.2):X(.28)]; oy, ox = np.where(old[..., 0] > 150); h = oy.max() - oy.min() + 1; cx = X(.2) + (ox.min() + ox.max()) // 2; y0 = Y(.472) + oy.min()
navy = src[Y(.47), X(.19)].astype(float); a[Y(.472):Y(.5095), X(.2):X(.28)] = navy
w = round(g.shape[1] * h / g.shape[0]); g = np.array(Image.fromarray((g * 255).astype('uint8')).resize((w, h), Image.LANCZOS)) / 255.
a[y0:y0 + h, cx - w // 2:cx - w // 2 + w] = (navy + (255 - navy) * g[..., None]).round()
Image.fromarray(a).crop((X(.15), Y(.428), X(.15 + .5844), Y(.428 + .148))).save(sys.argv[3], 'WEBP', quality=88, method=6)
