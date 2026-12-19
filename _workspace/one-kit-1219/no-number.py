#!/usr/bin/env python3
"""No page number on one-page sheets (her 19 Dec 17:07). python3 no-number.py <in folder> <out folder> [name.pdf ...]
Takes the plaque (four boxes and the figure 1) out of the page's drawing commands; the chequered band is drawn whole underneath, so it simply shows.
Nothing else in the file is touched. PDFs with more than one page are left alone. Run it last, after any generator of the shared sheet template."""
import sys, re, pathlib, pymupdf
src, dst = map(pathlib.Path, sys.argv[1:3]); names = sys.argv[3:] or sorted(p.name for p in src.glob('*.pdf'))
N = r'(-?\d+(?:\.\d+)?)'; BOX = re.compile(rf'^{N} {N} {N} {N} re\nf\n', re.M)
SIZES = [(34.4, 26.4), (33.2, 25.2), (30, 22), (28, 20)]
dst.mkdir(parents=True, exist_ok=True); done = []
for n in names:
    d = pymupdf.open(src / n)
    if len(d) != 1: print('left alone,', len(d), 'pages:', n); continue
    hit = []
    for x in d[0].get_contents():
        s = d.xref_stream(x).decode('latin1'); cut = []
        for m in BOX.finditer(s):
            w, h = float(m[3]), float(m[4])
            for i, (a, b) in enumerate(SIZES):
                if abs(w - a) < .01 and abs(h - b) < .01: cut.append((m.start(), m.end())); hit.append((i, float(m[1]), float(m[2])))
                if i == 3 and cut and cut[-1] == (m.start(), m.end()) and abs(w - 28) < .01 and abs(h - 20) < .01:
                    t = re.compile(r'BT\n/F\d+ 13 Tf\n1 0 0 -1 [\d.]+ [\d.]+ Tm\n<[0-9A-F]+> Tj\nET\n').search(s, m.end())
                    if not t or t.start() - m.end() > 80: sys.exit(f'STOP {n}: the figure was not found after its box')
                    cut.append((t.start(), t.end())); hit.append(('1',))
        if cut:
            for a, b in sorted(cut, reverse=True): s = s[:a] + s[b:]
            d.update_stream(x, s.encode('latin1'))
    if not hit: print('no plaque:', n); continue
    if [h[0] for h in hit] != [0, 1, 2, 3, '1'] or max(h[1] for h in hit[:4]) - min(h[1] for h in hit[:4]) > 4: sys.exit(f'STOP {n}: plaque not as expected {hit}')
    d.save(dst / n, garbage=1, deflate=True); done.append(n)
print('done:', len(done))
