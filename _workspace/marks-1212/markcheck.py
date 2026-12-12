# 8. every page or pop-up mark sits on something (her 12 Dec 20:44-20:50: "하이라이트가 빈곳에 켜지는 듯")
# A mark is drawn on its pop-up picture when it names one (m.pop), otherwise on its book page (drawMarks in index.html).
# A word highlight ('hi') needs ink under it (at least 2% of its area darker than 160); a key, note or glow mark needs
# anything that is not plain paper (at least 2% darker than 235: pale keys and shaded bars count). Rectangles must also stay
# inside their picture. Needs PIL; skipped with a note if PIL is missing.
try:
    from PIL import Image
except ImportError:
    Image = None
    print('note: PIL not installed, mark placement not checked')
if Image:
    _im = {}
    def _pic(f):
        if f not in _im: _im[f] = Image.open(f).convert('L') if os.path.exists(f) else None
        return _im[f]
    def _share(im, r, thr):
        W, H = im.size; x, y, w, h = r
        box = (max(0, int(x * W)), max(0, int(y * H)), min(W, int((x + w) * W + .999)), min(H, int((y + h) * H + .999)))
        if box[2] <= box[0] or box[3] <= box[1]: return 0.0
        hist = im.crop(box).histogram(); return sum(hist[:thr]) / max(1, sum(hist))
    nmk = 0
    for c in CH:
        for ci, k in enumerate(c.get('clips') or []):
            for li, l in enumerate(k.get('l') or []):
                for mi, m in enumerate(l.get('mk') or []):
                    f = f'pops/{m["pop"]}.webp' if m.get('pop') else f'pages/p{m["p"]:03d}.webp' if m.get('p') else None
                    im = _pic(f) if f else None
                    if im is None: bad(f'{c["k"]} clip {ci + 1} line {li + 1} mark {mi + 1}: no picture to draw on ({f})'); continue
                    for ri, r in enumerate(m['r']):
                        nmk += 1; x, y, w, h = r
                        if m['k'] == 'nt': x, y, w, h = x - w * .55, y - h * .55, w * 2.1, h * 2.1
                        where = f'{c["k"]} clip {ci + 1} line {li + 1} mark {mi + 1} ({m["k"]}) rect {ri + 1} {[round(v, 4) for v in r]} on {f}'
                        if x < -0.01 or y < -0.01 or x + w > 1.01 or y + h > 1.01: bad(f'{where}: outside its picture')
                        elif _share(im, (x, y, w, h), 160 if m['k'] == 'hi' else 235) < 0.02: bad(f'{where}: on empty paper')
