#!/usr/bin/env python3
"""Even top to foot, and the last small drawings, 25 Dec 2026 night (Library window 2; her 23:25 "위아래 어디로 쏠림 없이").

    python3 balance_1225.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of spread_1225.py)

Workbook p. 40 ex. 3 and p. 47 ex. 1 and 2: bigger notes and count boxes. P. 78: the clock and the words in it bigger. Then the pages that still
had 25 mm or more over at the foot share that room evenly between their exercises. No word, note or answer changes."""
import sys, os, json, shutil
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import reset as R, spread_1225 as S, bigger2_1225 as G


def p40(O): return G.same(O, (100, 402, 500, 468), 1.32)
def p47(O):
    s = {}
    for b in ((44, 128, 551, 187), (44, 280, 551, 340)): 
        a = G.axis(O, b); ks = G.inside(O, b); q = [O[k]['box'] for k in ks if O[k]['kind'] == 'path']; s.update(R.strip(O, ks, a, (min(v[0] for v in q), max(v[2] for v in q), 53.0, 540.0), a + 1.0, 1.2, 1.0))
    return s
def p78(O):
    ks = [k for k, o in enumerate(O) if 170 < o['box'][0] and o['box'][2] < 425 and 524 < o['box'][1] and o['box'][3] < 685]; f = [O[k]['box'] for k in ks if O[k]['kind'] == 'path']
    x, y = (min(b[0] for b in f) + max(b[2] for b in f)) / 2, (min(b[1] for b in f) + max(b[3] for b in f)) / 2; s = {}
    for k in ks:
        o = O[k]; b = o['box']; mid = o['kind'] == 'text' and abs(b[1] - y) < 15 and 260 < b[0] < 335; g = 1.17 * (1.55 if mid else 1.0); s[k] = (g, x, y, x, y + 3)
    return s


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); w = fitz.open(sys.argv[2])
    for n, f in ((40, p40), (47, p47), (78, p78)): G.page(w[n - 1], n, f, 'small notes, small words in the clock', 'bigger')
    S.BLOCK = 60.0; S.ROW = 5.0; LOG = G.LOG
    for n in (30, 45, 52, 88, 90, 109, 116, 122, 124, 127):
        r = S.spread(w[n - 1], n); print(n, r)
        if r: LOG.append({'book': 'wb', 'page': n, 'old': f'{r["room"]} mm over at the foot', 'new': f'rows {r["e"]} pt, exercises {r["g"]} pt further apart; {r["left"]} mm left', 'boxes': [[30, 60, 565, 789]]})
    w.save(out + '/wb.pdf', garbage=3, deflate=True); shutil.copyfile(sys.argv[1], out + '/hb.pdf'); json.dump(LOG, open(out + '/fix-1225q.json', 'w'), ensure_ascii=False, indent=1); print(len(LOG), 'pages')
