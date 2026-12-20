# 21 Dec 2026: swap the new Workbook pp. 59, 73, 79 into the shelf PDFs and the January bundles, only where the page
# there is the old one (same text, same picture at 40 dpi). swap_1221.py <src root> <out root>
import pymupdf as fitz, glob, os, sys
ROOT, OUT = map(os.path.abspath, sys.argv[1:3]); os.chdir(ROOT)
W = fitz.open('Books - latest/2 Workbook/The Piano Butler Workbook (whole).pdf')
def num(p):
    t = [x.strip() for x in p.get_text().split('\n') if x.strip()]
    return next((int(x) for x in reversed(t) if x.isdigit()), None)
def diff(a, b, dpi=40):
    pa = a.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY); pb = b.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY)
    if (pa.width, pa.height) != (pb.width, pb.height): return 999999
    return sum(1 for x, y in zip(pa.samples, pb.samples) if abs(x - y) > 40)
NEW = {}
for part, pages in (('scales', (73, 79)), ('expression', (59,))):
    d = fitz.open(f'/tmp/wbs/out-{part}.pdf')
    for n in pages:
        k = [i for i, p in enumerate(d) if num(p) == n]; assert len(k) == 1 and num(W[n - 1]) == n; NEW[n] = (d, k[0])
for f in sorted(glob.glob('**/*.pdf', recursive=True)):
    src = fitz.open(f); out = fitz.open(f); hits = []
    for i in range(len(src)):
        for n, (d, k) in NEW.items():
            if src[i].get_text() == W[n - 1].get_text() and diff(src[i], W[n - 1]) <= 30:
                out.delete_page(i); out.insert_pdf(d, from_page=k, to_page=k, start_at=i); hits.append((i, n))
    if not hits: print('  -', f, len(src)); continue
    o = os.path.join(OUT, f); os.makedirs(os.path.dirname(o), exist_ok=True); out.save(o, garbage=3, deflate=True)
    chk = fitz.open(o); assert len(chk) == len(src)
    h = dict(hits); bad = [i + 1 for i in range(len(src)) if i not in h and (diff(src[i], chk[i], 60) or src[i].get_text() != chk[i].get_text())]
    bad += [i + 1 for i, n in hits if diff(chk[i], NEW[n][0][NEW[n][1]], 60)]
    print('SWAP', [(i + 1, n) for i, n in hits], len(src), 'pages; bad', bad, 'toc', len(src.get_toc()), len(chk.get_toc()), f, os.path.getsize(f), os.path.getsize(o))
