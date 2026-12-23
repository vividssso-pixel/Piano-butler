import sys, json, numpy as np, pymupdf as fitz
def arr(pg, dpi=110):
    pm = pg.get_pixmap(dpi=dpi, colorspace=fitz.csRGB, alpha=False)
    return np.frombuffer(pm.samples, dtype=np.uint8).reshape(pm.height, pm.width, 3).astype(np.int16)
def diff(a, b):
    h = min(a.shape[0], b.shape[0]); w = min(a.shape[1], b.shape[1])
    return np.abs(a[:h, :w] - b[:h, :w]).max(axis=2)
if __name__ == '__main__':
    out, rep, hbp, wbp = sys.argv[1:5]
    R = json.load(open(rep)); O = fitz.open(out); src = {'hb': fitz.open(hbp), 'wb': fitz.open(wbp)}
    worst = 0; bad = 0
    for i, (k, s, n) in enumerate(R['seq']):
        if k not in src: continue
        d = diff(arr(O[i]), arr(src[k][s - 1]))
        big = int((d > 40).sum()); mx = int(d.max()); worst = max(worst, mx); bad += big
        if big or mx > 40:
            ys, xs = np.nonzero(d > 40)
            print(f'  new p{i+1} ({k} {s}): max {mx}, {big} px over 40; y {ys.min()*72/110:.0f}-{ys.max()*72/110:.0f} x {xs.min()*72/110:.0f}-{xs.max()*72/110:.0f}')
    print('pages compared', sum(1 for k, s, n in R['seq'] if k in src), '| worst difference', worst, '| pixels over 40:', bad)
