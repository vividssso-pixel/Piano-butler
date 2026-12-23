"""Outside the places the build wrote on, every body page must be the whole book's page, pixel for pixel."""
import sys, json, numpy as np, pymupdf as fitz
from cmp import arr, diff
def run(out, rep, hbp, wbp, dpi=110, quiet=False):
    R = json.load(open(rep)); O = fitz.open(out); src = {'hb': fitz.open(hbp), 'wb': fitz.open(wbp)}
    k_ = dpi / 72; total = 0; pages = 0; inside_worst = 0
    for i, (k, s, n) in enumerate(R['seq']):
        if k not in src: continue
        pages += 1
        d = diff(arr(O[i], dpi), arr(src[k][s - 1], dpi))
        m = np.ones_like(d, dtype=bool)
        for x0, y0, x1, y1 in R['touched'].get(str(i + 1), []):
            m[max(0, int(y0 * k_) - 1):int(y1 * k_) + 2, max(0, int(x0 * k_) - 1):int(x1 * k_) + 2] = False
        outside = d * m
        inside_worst = max(inside_worst, int((d * ~m).max()))
        nz = int((outside > 0).sum()); total += nz
        if nz and not quiet:
            ys, xs = np.nonzero(outside > 0)
            print(f'  new p{i+1} ({k} {s}): {nz} px differ OUTSIDE the written places, max {int(outside.max())}; y {ys.min()/k_:.0f}-{ys.max()/k_:.0f} x {xs.min()/k_:.0f}-{xs.max()/k_:.0f}')
    print(f'{pages} body pages | pixels that differ outside the written places: {total} | largest difference inside them: {inside_worst}')
    return total
if __name__ == '__main__':
    sys.exit(1 if run(*sys.argv[1:5]) else 0)
