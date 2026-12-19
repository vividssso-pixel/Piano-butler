#!/usr/bin/env python3
"""python3 measure.py <before pdf dir> <after pdf dir> : pages and how full each page is (her 19 Dec 16:41), measured on the PDFs.
Usable area: 27 mm to 265 mm from the top of the A4 page (under the head, above the foot line and the QR).
filled = lowest ink in that area / its height; bands = share of its 5 mm bands that hold any ink (so a gap in the middle counts too)."""
import sys, os, json, subprocess, pymupdf
BEF = 'aural cadences-and-melody chords chromatic-and-transposition composers form-and-texture how-to-play instruments keys kinds-of-pieces non-chord-notes ornaments periods related-keys-and-modes rhythm scales-and-intervals signs staff-and-notes technique time-signatures words-about-music'.split()
from sheets import SHEETS
AFT = list(SHEETS) + ['time-signatures', 'related-keys-and-modes', 'cadences-and-melody', 'non-chord-notes', 'chromatic-and-transposition']
def m(f):
    out = []
    for p in pymupdf.open(f):
        z = 100 / 25.4 ; px = p.get_pixmap(dpi=100, colorspace=pymupdf.csGRAY); w, h, st, s = px.width, px.height, px.stride, px.samples
        y0, y1 = int(27 * z), int(265 * z); ink = [any(v < 200 for v in s[y * st:y * st + w]) for y in range(y0, y1)]
        low = max(i for i, v in enumerate(ink) if v) + 1; b = round(5 * z); bands = [any(ink[i:i + b]) for i in range(0, len(ink), b)]
        out.append((round(100 * low / len(ink)), round(100 * sum(bands) / len(bands))))
    return out
B = {k: m(f'{sys.argv[1]}/{k}.pdf') for k in BEF}; A = {k: m(f'{sys.argv[2]}/{k}.pdf') for k in AFT}
for n, d in (('BEFORE', B), ('AFTER', A)):
    pg = [x for v in d.values() for x in v]
    print(n, 'sheets', len(d), 'pages', len(pg), 'pages more than 25% empty', sum(x[0] < 75 for x in pg), 'mean filled', round(sum(x[0] for x in pg) / len(pg)), 'mean bands', round(sum(x[1] for x in pg) / len(pg)))
    for k, v in d.items(): print('  ', k, v)
json.dump(dict(before=B, after=A), open('measure.json', 'w'), indent=1)
