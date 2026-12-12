import json, sys
sys.argv = ['x', 'index.html', 'pages', 'old', 'ocr']
exec(open('realign.py').read().split('moves = []')[0])
rows = []
for ch in CH:
    for ci, k in enumerate(ch.get('clips') or []):
        for li, l in enumerate(k.get('l') or []):
            for mi, m in enumerate(l.get('mk') or []):
                if m['k'] != 'hi' or m.get('pop') or not m.get('p'): continue
                for ri, r in enumerate(m['r']):
                    f0 = fit_hi(m['p'], r)
                    if f0[0] >= 0.5 and f0[2] <= 0.35: continue
                    best = (f0, 0, 0)
                    for dy in [d / 1416 for d in range(-45, 46)]:
                        for dx in [d / 1000 for d in range(-20, 21, 2)]:
                            f = fit_hi(m['p'], [r[0] + dx, r[1] + dy, r[2], r[3]])
                            if f[0] > best[0][0] + 1e-9 or (abs(f[0]-best[0][0])<1e-9 and abs(dy)+abs(dx) < abs(best[2])+abs(best[1])): best = (f, dx, dy)
                    rows.append(dict(ch=ch['k'], ci=ci, li=li, mi=mi, ri=ri, p=m['p'], r=r, f0=f0, f1=best[0], dx=best[1], dy=best[2], text=l.get('text','')[:60]))
json.dump(rows, open('hifix.json', 'w'))
ok = [x for x in rows if x['f1'][0] >= 0.75 and x['f1'][0] - x['f0'][0] >= 0.3]
print('bad hi rects', len(rows), 'fixable by a small shift', len(ok))
for x in rows: print(x['ch'], x['ci'], x['li'], x['mi'], x['ri'], 'p%d' % x['p'], 'fit %.2f cov %.2f dy %.2f -> %.2f cov %.2f dy %.2f  shift %+.3f %+.3f %s' % (*x['f0'], *x['f1'], x['dx'], x['dy'], 'OK' if x in ok else '--'))
