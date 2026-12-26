#!/usr/bin/env python3
"""Her 26 Dec 2026, 21:13: "건반 너무 긴거 즐 정돈좀 이게 아마 런에도 있었어" (Library window 2).

    python3 keys_1226.py <hb.pdf> <out.pdf>
    python3 keys_1226.py --rl <index.html> ... [--go]     Read & listen: the lights on the two pages follow

Handbook p. 24: the whole piano's keys were 10 times as long as wide; now 6.4 times, as on a real piano (150 mm to 23.5 mm).
The keyboard is 88 pt high before, 57 pt after; the marks, names and caption follow it. Handbook p. 22, the second keyboard:
62 pt high before, 46 after (4.3 times, now 3.1). No word changes."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
# page: old top, old bottom, new top, new bottom, [from, to, moved by] under it
K = {22: (477.2, 539.6, 482.2, 528.2, ((539.7, 556, -11.4), (556, 588, -4))), 24: (419.9, 507.9, 431.4, 488.6, ((508.1, 540, -19.3), (540, 612, -10)))}
FRAME = {22: 300, 24: 400}
def newy(n, y):
    t0, b0, t1, b1, z = K[n]
    return t1 + (y - t0) * (b1 - t1) / (b0 - t0) if t0 - 1.5 <= y <= b0 + 0.09 else y
def book(a, out):
    import pymupdf as fitz, reset as R
    h = fitz.open(a)
    for n, (t0, b0, t1, b1, Z) in K.items():
        p = h[n - 1]; words = sorted(x[4] for x in p.get_text('words')); v = (b1 - t1) / (b0 - t0)
        if p.get_xobjects(): p = R.flatten(p)
        src, O = R.objects(p); C = {}
        def f(o):
            x0, y0, x1, y1 = o['box']; w, hh = x1 - x0, y1 - y0
            def c(k, r): C[k] = C.get(k, 0) + 1; return r
            if o['kind'] == 'clip': return None
            if o['kind'] == 'path' and y0 > t0 - 0.6 and y1 < b0 + 0.6:
                if w > FRAME[n]: return c('frame', 'cut')
                if hh < 8: return c('dot', (1.0, x0, (y0 + y1) / 2, x0, newy(n, (y0 + y1) / 2)))
                return c('key', (1.0, v, x0, t0, x0, t1))
            for a_, b_, d in Z:
                if a_ <= y0 and y1 <= b_: return c('under', (1.0, 0, 0, 0, d))
        fr = [g for g in p.get_drawings() if g['type'] == 's' and g['rect'].width > FRAME[n] and abs(g['rect'].y0 - t0) < 0.5 and abs(g['rect'].y1 - b0) < 0.5]; assert len(fr) == 1, len(fr); fr = fr[0]
        R.place(p, src, O, f); print('p.', n, C); assert C.get('frame') == 1; p = h.reload_page(p); p.wrap_contents(); sh = p.new_shape()
        r = fr['rect']; sh.draw_rect(fitz.Rect(r.x0, t1, r.x1, b1), radius=min(1.6 / (b1 - t1), 0.5)); sh.finish(color=fr['color'], width=fr['width'], fill=None); sh.commit(); assert words == sorted(x[4] for x in p.get_text('words')), 'words'
    h.save(out, garbage=3, deflate=True)
def lights(files, go):
    import io, json; D = json.JSONDecoder(); H = 841.92; done = []
    for fn in files:
        s = io.open(fn, encoding='utf-8', newline='').read(); i = s.index('const CH = ') + 11; CH, e = D.raw_decode(s[i:]); assert abs(len(json.dumps(CH, ensure_ascii=False)) - e) < 20; k = 0
        for c in CH:
            for cl in c.get('clips', []):
                for l in cl.get('l', []):
                    for m in l.get('mk', []):
                        n = m.get('p')
                        if n not in K or m.get('pop') or 'r' not in m: continue
                        t0, b0, t1, b1, Z = K[n]; new = []
                        for x, y, w, hh in m['r']:
                            a, b = y * H, (y + hh) * H
                            if a >= t0 - 1.5 and b <= b0 + 1.5: a, b = (t1 + (q - t0) * (b1 - t1) / (b0 - t0) for q in (a, b))
                            else:
                                mid = (a + b) / 2
                                for a_, b_, d in Z:
                                    if a_ <= mid <= b_: a += d; b += d
                            new.append([x, round(a / H, 4), w, round((b - a) / H, 4)] if abs(a - y * H) + abs(b - (y + hh) * H) > 0.2 else [x, y, w, hh])
                        k += new != m['r']; m['r'] = new
        done.append((fn, s[:i] + json.dumps(CH, ensure_ascii=False) + s[i + e:])); print(fn, 'lights moved', k)
    if go:
        for fn, t in done: io.open(fn, 'w', encoding='utf-8', newline='').write(t)
if __name__ == '__main__':
    if sys.argv[1] == '--rl': lights([a for a in sys.argv[2:] if a != '--go'], '--go' in sys.argv)
    else: book(sys.argv[1], sys.argv[2])
