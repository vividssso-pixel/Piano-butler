#!/usr/bin/env python3
# Measure every read-along mark against the picture the player draws it on (drawMarks in books/read/index.html):
# m.pop set -> the pop-up picture pops/<pop>.webp; otherwise the book page pages/pNNN.webp (m.p).
# For each rectangle: the share of dark pixels under it (the player's drawn area: hi as drawn, nt as its ring 2.1x).
# python3 measure.py <index.html> [--json out.json]
import json, sys, os
from PIL import Image
src = sys.argv[1]; base = os.path.dirname(src)
s = open(src, encoding='utf-8').read()
i = s.index('const CH = ') + len('const CH = ')
CH, _ = json.JSONDecoder().raw_decode(s[i:])
cache = {}
def img(path):
    if path not in cache:
        cache[path] = Image.open(path).convert('L') if os.path.exists(path) else None
    return cache[path]
def drawn(m, r):
    x, y, w, h = r
    if m['k'] == 'nt': return [x - w * .55, y - h * .55, w * 2.1, h * 2.1]
    return [x, y, w, h]
def dark(im, r, thr=160):
    W, H = im.size; x, y, w, h = r
    x0, y0, x1, y1 = max(0, int(x * W)), max(0, int(y * H)), min(W, int((x + w) * W + .999)), min(H, int((y + h) * H + .999))
    if x1 <= x0 or y1 <= y0: return 0.0, 0
    c = im.crop((x0, y0, x1, y1)); hist = c.histogram(); n = sum(hist)
    return sum(hist[:thr]) / n, n
out = []
for ch in CH:
    for ci, k in enumerate(ch.get('clips') or []):
        for li, l in enumerate(k.get('l') or []):
            for mi, m in enumerate(l.get('mk') or []):
                tgt = ('pops/%s.webp' % m['pop']) if m.get('pop') else ('pages/p%03d.webp' % m['p']) if m.get('p') else None
                im = img(os.path.join(base, tgt)) if tgt else None
                for ri, r in enumerate(m['r']):
                    d = drawn(m, r)
                    outside = d[0] < -0.01 or d[1] < -0.01 or d[0] + d[2] > 1.01 or d[1] + d[3] > 1.01
                    share, n = dark(im, d) if im else (None, 0)
                    out.append(dict(ch=ch['k'], clip=ci, line=li, mi=mi, ri=ri, k=m['k'], tgt=tgt, r=r, share=share, outside=outside, missing=im is None,
                                    who=l.get('who'), text=(l.get('text') or '')[:60], t=m['t'], e=m['e']))
bad = [o for o in out if o['missing'] or o['outside'] or (o['share'] is not None and o['share'] < 0.02)]
print('boxes', len(out), 'empty/outside/missing', len(bad))
for o in bad: print('%s clip %d line %d mk %d r %d %s on %s share %s%s | %s: %s' % (o['ch'], o['clip'], o['line'], o['mi'], o['ri'], o['k'], o['tgt'], 'n/a' if o['share'] is None else '%.3f' % o['share'], ' OUTSIDE' if o['outside'] else '', o['who'], o['text']))
if '--json' in sys.argv: json.dump(out, open(sys.argv[sys.argv.index('--json') + 1], 'w'))
