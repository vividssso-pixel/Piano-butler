#!/usr/bin/env python3
"""Cuts the pictures of chapter 1 for the lesson screen from the Handbook's own page (the print PDF), so they stay
sharp when they fill the screen. Library, 23 Dec 2026.

  pdftoppm -r 290.4 -png learn/print/hb-p1.pdf /tmp/hi      # 2400 x 3396 px a page (the reader's page images are 1000 x 1416)
  python3 _workspace/learn-screen-1223/make_figs.py /tmp/hi-1.png /tmp/hi-2.png learn/scr

The boxes are [x, y, w, h] as parts of the page, the same numbers as FIG.P1 in learn/lesson-screen.js. They were found
by measuring where each picture's ink starts and stops (rows with no ink between blocks), then set by hand:
a = the two families with their labels and 'start / end' (not the handwritten line under them: it is wider than the picture),
b = the long keyboard with its C and F labels, c = the lettered keyboard with its handwritten line, d = 'walk left' with its keyboard.
Checked: the PDF page and the reader's page image p022 / p023 are the same page (difference only in the anti-aliasing of
text rows; the keyboards are identical), so a box measured on one fits the other.
"""
import sys, os
from PIL import Image
BOX = [('a', 0, [0.221, 0.2752, 0.5451, 0.1434]), ('b', 0, [0.2368, 0.5632, 0.5263, 0.0939]),
       ('c', 0, [0.1981, 0.7976, 0.6076, 0.1237]), ('d', 1, [0.1672, 0.2322, 0.6672, 0.2011])]
pages = [Image.open(sys.argv[1]).convert('RGB'), Image.open(sys.argv[2]).convert('RGB')]
out = sys.argv[3]; os.makedirs(out, exist_ok=True)
for n, pg, (x, y, w, h) in BOX:
    im = pages[pg]; W, H = im.size
    c = im.crop((round(x * W), round(y * H), round((x + w) * W), round((y + h) * H)))
    f = os.path.join(out, 'P1-%s.webp' % n); c.save(f, 'WEBP', quality=88, method=6)
    print(f, c.size, os.path.getsize(f) // 1024, 'KB')
