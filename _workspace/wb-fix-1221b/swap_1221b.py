# 21 Dec 2026 (second nightly run): swap the new Workbook pp. 15 and 63 into the shelf PDFs and the January bundles, only where
# the page there is the old one (same text, same picture at 40 dpi). swap_1221b.py <src root> <out root> <new pdf dir> [list of pdfs]
import pymupdf as fitz, glob, os, sys
ROOT, OUT, NEWDIR = map(os.path.abspath, sys.argv[1:4]); os.chdir(ROOT)
W = fitz.open('Books - latest/2 Workbook/The Piano Butler Workbook (whole).pdf')
def num(p):
    t = [x.strip() for x in p.get_text().split('\n') if x.strip()]
    return next((int(x) for x in reversed(t) if x.isdigit()), None)
def diff(a, b, dpi=40):
    pa = a.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY); pb = b.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY)
    if (pa.width, pa.height) != (pb.width, pb.height): return 999999
    return sum(1 for x, y in zip(pa.samples, pb.samples) if abs(x - y) > 40)
NEW = {}
for part, pages in (('pitch', (15,)), ('expression', (63,))):
    d = fitz.open(f'{NEWDIR}/out-{part}.pdf')
    for n in pages:
        k = [i for i, p in enumerate(d) if num(p) == n]; assert len(k) == 1 and num(W[n - 1]) == n; NEW[n] = (d, k[0])
FILES = [l.strip()[2:] if l.startswith('./') else l.strip() for l in open(sys.argv[4]) if l.strip()] if len(sys.argv) > 4 else sorted(glob.glob('**/*.pdf', recursive=True))
for f in FILES:
    if f.startswith('_nightly') or '.bak' in f: continue
    try: src = fitz.open(f); out = fitz.open(f)
    except Exception as e: print('  ! skip', f, e); continue
    hits = []
    for i in range(len(src)):
        for n, (d, k) in NEW.items():
            if src[i].get_text() == W[n - 1].get_text() and diff(src[i], W[n - 1]) <= 30:
                out.delete_page(i); out.insert_pdf(d, from_page=k, to_page=k, start_at=i); hits.append((i, n))
    if not hits: continue
    o = os.path.join(OUT, f); os.makedirs(os.path.dirname(o), exist_ok=True); out.save(o, garbage=3, deflate=True)
    chk = fitz.open(o); assert len(chk) == len(src)
    h = dict(hits); bad = [i + 1 for i in range(len(src)) if i not in h and (diff(src[i], chk[i], 60) or src[i].get_text() != chk[i].get_text())]
    bad += [i + 1 for i, n in hits if diff(chk[i], NEW[n][0][NEW[n][1]], 60)]
    print('SWAP', [(i + 1, n) for i, n in hits], len(src), 'pages; bad', bad, 'toc', len(src.get_toc()), len(chk.get_toc()), f)
