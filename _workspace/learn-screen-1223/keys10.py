#!/usr/bin/env python3
"""S4-e.webp: the white keys from A up to C (A B C D E F G A B C), for "Play C major, then A natural minor": the example card the voice has there is
another one (Find the minor inside D). Made from the Handbook's own C major keyboard, p. 76: its A and B keys are set in front, the numbers taken out.
    pdftoppm -r 290.4 -png learn/print/hb-s2.pdf /tmp/s2
    python3 _workspace/learn-screen-1223/keys10.py /tmp/s2-1.png learn/scr/S4-e.webp"""
import sys
import numpy as np
from PIL import Image
a = np.array(Image.open(sys.argv[1]).convert('RGB')); H, W = a.shape[:2]
x0, w, y0, y1 = .2558 * W, .0611 * W, round(.4085 * H), round(.5525 * H)
X = lambda i: round(x0 + w * i)
k = a[y0:y1, X(0) - 6:X(8) + 6].copy(); o = X(0) - 6; n = k.shape[0]
for i in range(8):                                                    # the ringed numbers out (they stand on white, over the letters)
    c = X(i) - o; k[round(n * .69):round(n * .855), c + 12:c + round(w) - 12] = 255
ab = k[:, X(5) - o:X(7) - o].copy()                                  # A and B
ab[9:round(n * .62), :round(w * .5)] = 255                          # half of G sharp, left of the A: out
ab[:, -8:] = np.where(ab[:, -8:] < 250, 255, ab[:, -8:]); ab[:9] = k[:9, X(3) - o + 40:X(3) - o + 41]; ab[-9:] = k[-9:, X(3) - o + 40:X(3) - o + 41]; ab[:, :7] = k[n // 2, 6]      # the frame: top, foot, left side
navy = np.array([38, 41, 107]); ab[:, :6] = navy
body = k.copy(); body[8:-8, :9] = 255; body[8:-8, 3:7] = navy         # the old left side becomes a line between B and C
out = np.hstack([np.full((n, 6, 3), 255, 'uint8'), ab, body[:, 6:]])
im = Image.fromarray(out); print(im.size, round(im.width / (10 * w), 3)); im.save(sys.argv[2], 'WEBP', quality=90, method=6)
