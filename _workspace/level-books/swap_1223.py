#!/usr/bin/env python3
"""Put the fixed whole-book pages into every live copy (as swap_1216.py / swap_1221c.py did), 23 Dec 2026.

    python3 swap_1223.py <staged root> <old hb> <old wb> <new dir> <live.json> <out root> [report name]

live.json comes from find_copies.py on the Mac (a page whose words are the old whole-book page's words). Here each such
page is swapped only if its PICTURE is the old page's too (40 dpi), so a copy that is already different is left alone.
After each file: same page count, every other page the same words and picture, the swapped pages equal to the new ones.
"""
import sys, os, json, pymupdf as fitz
ROOT, OHB, OWB, NEWDIR, LIVE, OUT = sys.argv[1:7]
REPORT = sys.argv[7] if len(sys.argv) > 7 else 'swap-1223-report.json'      # 24 Dec: the record's name may be given
OLD = {'hb': fitz.open(OHB), 'wb': fitz.open(OWB)}; NEW = {'hb': fitz.open(NEWDIR + '/hb.pdf'), 'wb': fitz.open(NEWDIR + '/wb.pdf')}
WHOLE = {'Claude outputs/Books - latest/1 Handbook/The Piano Butler Handbook (whole).pdf': 'hb', 'Claude outputs/Books - latest/2 Workbook/The Piano Butler Workbook (whole).pdf': 'wb'}
def diff(a, b, dpi=40, thr=40):
    pa = a.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY); pb = b.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY)
    if (pa.width, pa.height) != (pb.width, pb.height): return 999999
    return sum(1 for x, y in zip(pa.samples, pb.samples) if abs(x - y) > thr)
L = json.load(open(LIVE)); by = {}
for h in L['hits']: by.setdefault(h['file'], []).append((h['page'] - 1, h['is']))
ok = True; report = []
for f in L['files']:
    src_path = os.path.join(ROOT, f); o = os.path.join(OUT, f); os.makedirs(os.path.dirname(o), exist_ok=True)
    if f in WHOLE:
        b = WHOLE[f]
        assert open(src_path, 'rb').read() == open(OHB if b == 'hb' else OWB, 'rb').read(), 'the shelf whole book is not the one that was fixed'
        open(o, 'wb').write(open(f'{NEWDIR}/{b}.pdf', 'rb').read()); report.append((f, 'whole book replaced', len(by[f]))); print('WHOLE', f); continue
    src = fitz.open(src_path); out = fitz.open(src_path); hits = []; skipped = []
    for i, tag in sorted(by[f]):
        b, n = tag.split(':'); n = int(n)
        if src[i].get_text() == OLD[b][n - 1].get_text() and diff(src[i], OLD[b][n - 1]) <= 30:
            out.delete_page(i); out.insert_pdf(NEW[b], from_page=n - 1, to_page=n - 1, start_at=i); hits.append((i, b, n))
        else: skipped.append((i + 1, tag, diff(src[i], OLD[b][n - 1])))
    out.set_toc(src.get_toc())
    out.save(o, garbage=3, deflate=True)
    chk = fitz.open(o); h = {i: (b, n) for i, b, n in hits}
    bad = [] if len(chk) == len(src) else ['page count']
    for i in range(len(src)):
        if i in h:
            b, n = h[i]
            if diff(chk[i], NEW[b][n - 1], 60, 0) or chk[i].get_text() != NEW[b][n - 1].get_text(): bad.append(f'p{i+1} is not the new page')
        elif diff(src[i], chk[i], 60, 0) or src[i].get_text() != chk[i].get_text(): bad.append(f'p{i+1} changed')
    if src.get_toc() != chk.get_toc(): bad.append('bookmarks changed')
    if src.metadata.get('title') != chk.metadata.get('title'): bad.append('title changed')
    if bad or skipped: ok = False if bad else ok
    print('SWAP' if not bad else 'BAD ', [(i + 1, f'{b}:{n}') for i, b, n in hits], len(src), 'pages', '| skipped', skipped, '| bad', bad, '|', f)
    report.append((f, [(i + 1, f'{b}:{n}') for i, b, n in hits], skipped, bad))
json.dump(report, open(os.path.join(OUT, REPORT), 'w'), indent=1)
print('RESULT:', 'ALL OK' if ok else 'PROBLEMS')
