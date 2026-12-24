"""Outside the places the build wrote on, every body page must be the whole book's page, pixel for pixel."""
import sys, json, numpy as np, pymupdf as fitz
from cmp import arr, diff
def run(out, rep, hbp, wbp, dpi=110, quiet=False):
    """Self-test: the build wrote every line again with its own old words, so the page must be the whole book's page.
    Outside the written places: pixel for pixel. Inside them: the same letters in the same places (antialiasing aside;
    a baseline that falls on half a pixel may land a pixel higher, so one pixel of shift is allowed)."""
    R = json.load(open(rep)); O = fitz.open(out); src = {'hb': fitz.open(hbp), 'wb': fitz.open(wbp)}
    k_ = dpi / 72; total = 0; pages = 0; inside_worst = 0; wrong = []
    for i, (k, s, n) in enumerate(R['seq']):
        if k not in src: continue
        pages += 1
        A = arr(O[i], dpi); B = arr(src[k][s - 1], dpi)
        d = diff(A, B)
        m = np.ones_like(d, dtype=bool)
        for x0, y0, x1, y1 in R['touched'].get(str(i + 1), []):
            m[max(0, int(y0 * k_) - 1):int(y1 * k_) + 2, max(0, int(x0 * k_) - 1):int(x1 * k_) + 2] = False
        outside = d * m
        inside_worst = max(inside_worst, int((d * ~m).max()))
        nz = int((outside > 0).sum()); total += nz
        if nz and not quiet:
            ys, xs = np.nonzero(outside > 0)
            print(f'  new p{i+1} ({k} {s}): {nz} px differ OUTSIDE the written places, max {int(outside.max())}; y {ys.min()/k_:.0f}-{ys.max()/k_:.0f} x {xs.min()/k_:.0f}-{xs.max()/k_:.0f}')
        if (d * ~m).max() > 70:                                       # letters that are not the original's? Or a baseline on half a pixel,
            f = 4                                                     # which the renderer may round either way: drawn four times finer and
            def fine(pg):                                             # brought back to this size, such a page gives its original back
                a4 = arr(pg, dpi * f); h, w = min(d.shape[0], a4.shape[0] // f), min(d.shape[1], a4.shape[1] // f)
                return a4[:h * f, :w * f].reshape(h, f, w, f, 3).mean(axis=(1, 3))
            fa, fb = fine(O[i]), fine(src[k][s - 1]); h, w = min(fa.shape[0], fb.shape[0]), min(fa.shape[1], fb.shape[1])
            d4 = np.abs(fa[:h, :w] - fb[:h, :w]).max(axis=2)
            worst = int(((d4 * ~m[:h, :w]) > 70).sum())
            if worst > 20:
                wrong.append((i + 1, k, s, worst))
                if not quiet: print(f'  new p{i+1} ({k} {s}): a written place does NOT give back the original ({worst} px differ strongly)')
    print(f'{pages} body pages | pixels that differ outside the written places: {total} | largest difference inside them: {inside_worst} | written places that do not give back the original: {len(wrong)}')
    return total + len(wrong)
if __name__ == '__main__':
    sys.exit(1 if run(*sys.argv[1:5]) else 0)
