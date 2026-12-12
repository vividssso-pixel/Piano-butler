#!/usr/bin/env python3
"""Find page marks (mk with a page, no pop) whose rectangle no longer sits on what it was drawn for, because the page
image was re-rendered after the marks were made (e.g. 6debc1a refreshed 23 pages from the current Handbook), and work out
where that content is now. For each rectangle: cut the padded area out of every older version of the page, find it in
the current page (OpenCV normalised correlation), and score each candidate position on the current page:
  hi  -> words under the box (tesseract word boxes): share of the box's width covered x how well the words sit in the box
  key/nt/blk -> taken from the latest older version that differs at the box's place and is found again with score >= .95
Writes moves.json. Run: python3 realign.py index.html pages old ocr"""
import json, sys, os, glob, csv
import numpy as np, cv2
from PIL import Image
src, PG, OLD, OCR = sys.argv[1:5]
s = open(src, encoding='utf-8').read(); i = s.index('const CH = ') + 11; CH, _ = json.JSONDecoder().raw_decode(s[i:])
def load(f):
    im = Image.open(f).convert('L')
    if im.size != (1000, 1416): im = im.resize((1000, 1416))
    return np.array(im)
CUR, OLDS, WORDS = {}, {}, {}
def cur(p):
    if p not in CUR: CUR[p] = load(f'{PG}/p{p:03d}.webp')
    return CUR[p]
def olds(p):
    if p not in OLDS: OLDS[p] = [(os.path.basename(f), load(f)) for f in sorted(glob.glob(f'{OLD}/p{p:03d}@*.webp'))]
    return OLDS[p]
def words(p):
    if p not in WORDS:
        out = []
        for r in csv.DictReader(open(f'{OCR}/p{p:03d}.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE):
            t = (r.get('text') or '').strip()
            if r['level'] == '5' and t and float(r['conf']) > 20: out.append((int(r['left']) / 1000, int(r['top']) / 1416, int(r['width']) / 1000, int(r['height']) / 1416))
        WORDS[p] = out
    return WORDS[p]
def fit_hi(p, r):
    x, y, w, h = r; segs = []; dys = []
    for (a, b, c, d) in words(p):
        vo = min(y + h, b + d) - max(y, b)
        lo, hi = max(x, a), min(x + w, a + c)
        if vo > 0.3 * d and hi > lo: segs.append((lo, hi)); dys.append(abs((b + d / 2) - (y + h / 2)) / max(h, 1e-6))
    if not segs: return 0.0, 0.0, 9.0
    segs.sort(); tot = 0; cs = None
    for lo, hi in segs:
        if cs is None or lo > cs[1]:
            if cs: tot += cs[1] - cs[0]
            cs = [lo, hi]
        else: cs[1] = max(cs[1], hi)
    tot += cs[1] - cs[0]; cov = tot / w; dy = float(np.median(dys))
    return cov * max(0.0, 1 - max(0.0, dy - 0.15) / 0.5), cov, dy
def crop(a, r, px=0.012, py=0.012):
    x, y, w, h = r; X0, Y0 = int(max(0, (x - px) * 1000)), int(max(0, (y - py) * 1416)); X1, Y1 = int(min(1000, (x + w + px) * 1000)), int(min(1416, (y + h + py) * 1416))
    return a[Y0:Y1, X0:X1], X0, Y0
def find(C, T, X0, Y0):
    if T.size == 0 or T.std() < 8: return None
    wy, wx = 220, 140
    a0, b0 = max(0, Y0 - wy), max(0, X0 - wx); a1, b1 = min(C.shape[0], Y0 + T.shape[0] + wy), min(C.shape[1], X0 + T.shape[1] + wx)
    S = C[a0:a1, b0:b1]
    if S.shape[0] < T.shape[0] or S.shape[1] < T.shape[1]: return None
    R = cv2.matchTemplate(S.astype(np.float32), T.astype(np.float32), cv2.TM_CCOEFF_NORMED)
    _, mx, _, loc = cv2.minMaxLoc(R)
    return mx, (b0 + loc[0] - X0) / 1000, (a0 + loc[1] - Y0) / 1416
moves = []
for ch in CH:
    for ci, k in enumerate(ch.get('clips') or []):
        for li, l in enumerate(k.get('l') or []):
            for mi, m in enumerate(l.get('mk') or []):
                if m.get('pop') or not m.get('p'): continue
                p = m['p']; C = cur(p)
                for ri, r in enumerate(m['r']):
                    Tc, X0, Y0 = crop(C, r)
                    cands = [(0.0, 0.0, 1.0, 'current')]
                    for name, O in olds(p):
                        To, _, _ = crop(O, r)
                        if To.shape != Tc.shape: continue
                        same = np.abs(To.astype(int) - Tc.astype(int)).mean() < 2
                        if same: continue
                        f = find(C, To, X0, Y0)
                        if f and f[0] >= 0.9 and (abs(f[1]) > 0.002 or abs(f[2]) > 0.002): cands.append((f[1], f[2], f[0], name))
                    if len(cands) == 1: continue
                    if m['k'] == 'hi':
                        sc = [(fit_hi(p, [r[0] + dx, r[1] + dy, r[2], r[3]]), dx, dy, s_, n) for dx, dy, s_, n in cands]
                        best = max(sc, key=lambda z: z[0][0]); base = sc[0]
                        if best[1:3] != (0.0, 0.0) and best[0][0] >= 0.6 and best[0][0] - base[0][0] >= 0.25:
                            moves.append(dict(ch=ch['k'], ci=ci, li=li, mi=mi, ri=ri, p=p, k='hi', r=r, dx=best[1], dy=best[2], score=best[3], ver=best[4], fit0=base[0], fit1=best[0]))
                        elif base[0][0] < 0.5:
                            moves.append(dict(ch=ch['k'], ci=ci, li=li, mi=mi, ri=ri, p=p, k='hi', r=r, dx=None, dy=None, fit0=base[0], note='no good place found', cands=[(c[1], c[2], c[0]) for c in sc]))
                    else:
                        c2 = [c for c in cands[1:] if c[2] >= 0.95]
                        if c2:
                            c2.sort(key=lambda c: c[3])   # file names sort by commit hash, not date: keep all, pick the highest score
                            b = max(c2, key=lambda c: c[2])
                            moves.append(dict(ch=ch['k'], ci=ci, li=li, mi=mi, ri=ri, p=p, k=m['k'], r=r, dx=b[0], dy=b[1], score=b[2], ver=b[3], alts=[(c[0], c[1], c[2]) for c in c2]))
json.dump(moves, open('moves.json', 'w'), indent=0)
from collections import Counter
print('moves', sum(1 for x in moves if x.get('dx') is not None), 'unplaced hi', sum(1 for x in moves if x.get('dx') is None))
print(Counter((x['p'], x['k']) for x in moves if x.get('dx') is not None))
print(Counter(x['p'] for x in moves if x.get('dx') is None))
