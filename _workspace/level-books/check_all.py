"""python3 check_all.py <all.pdf> <handbook.pdf> <workbook.pdf>: is the all-in-one book in order? Every page of the two books once; each page the same picture outside the lines
that carry a number; every page number at the foot; every 'p. N' names the page that holds the Handbook page it named before."""
import sys, re, json
import pymupdf as fitz, numpy as np
O, H, W = map(fitz.open, sys.argv[1:4]); J = json.load(open(sys.argv[1][:-4] + '.json')); seq = J['seq']; bad = 0; refs = 0
new = {('h' if k in ('hb', 'gloss') else 'w', p): i + 1 for i, (k, p) in enumerate(seq) if k in ('hb', 'gloss', 'wb', 'back')}
R = re.compile(r'pp?\.\s?(\d+)(?:–(\d+))?')
def lines(pg):   # words in reading order by their place: a number written again stands last in the file
    W2 = sorted((w for w in pg.get_text('words') if 80 < w[3] and w[1] < 803), key=lambda w: (round((w[1] + w[3]) / 2), w[0])); L = []
    for w in W2:
        m = (w[1] + w[3]) / 2
        if L and abs(L[-1][0] - m) < 3: L[-1][1].append(w)
        else: L.append((m, [w]))
    return ' '.join(' '.join(w[4] for w in sorted(r, key=lambda w: w[0])) for _, r in L).replace('\u200a', ' ').replace('\u2009', ' ')
def pic(pg): x = pg.get_pixmap(dpi=60, colorspace=fitz.csGRAY, clip=fitz.Rect(0, 0, 594, 841)); return np.frombuffer(x.samples, np.uint8).reshape(x.h, x.w).astype(int)
for i, (k, p) in enumerate(seq):
    if k not in ('hb', 'gloss', 'wb', 'back'): continue
    src = (H if k in ('hb', 'gloss') else W)[p - 1]; o = O[i]; a, b = pic(src), pic(o); h, w = min(a.shape[0], b.shape[0]), min(a.shape[1], b.shape[1]); d = abs(a[:h, :w] - b[:h, :w]) > 40
    for x0, y0, x1, y1 in J['touched'].get(str(i + 1), []): d[max(0, int(y0 * 60 / 72) - 2):int(y1 * 60 / 72) + 3, max(0, int(x0 * 60 / 72) - 3):int(x1 * 60 / 72) + 4] = False
    if d.sum(): print('PICTURE', i + 1, k, p, int(d.sum())); bad += 1
    foot = [t for t in o.get_text('words') if t[1] > 800 and t[4].isdigit()]
    if [t[4] for t in foot] != [str(i + 1)]: print('FOOT', i + 1, foot); bad += 1
    ta, tb = lines(src), lines(o); ra = [m for m in R.finditer(ta)]; rb = [m for m in R.finditer(tb)]
    ra = [m for m in ra if ta[max(0, m.start() - 12):m.start()].strip()[-1:] != '§']
    A = [new.get(('h', int(m[1]))) for m in ra]; Bn = [int(m[1]) for m in rb]
    rm = sorted(x for x in A if x); pr = [x for x in Bn]
    room = [new[('w', q)] for q in range(1, len(W) + 1) if ('w', q) in new]
    left = list(pr)
    for x in rm:
        if x in left: left.remove(x); refs += 1
        else: print('REF missing', i + 1, k, p, x, 'have', pr); bad += 1
    left = [x for x in left if not (k == 'hb' and x in room)]
    if left: print('REF extra', i + 1, k, p, left); bad += 1
miss = [('H', p) for p in range(18, 148) if ('h', p) not in new and p not in (21, 38, 47, 58, 74, 84, 103, 114, 126, 138)] + [('W', p) for p in range(5, len(W) + 1) if ('w', p) not in new and p not in (27, 28, 42, 56, 72, 81, 112, 113, 129, 144)]
print(len(O), 'pages', refs, 'references right', 'missing', miss, 'problems', bad)
