#!/usr/bin/env python3
"""The last small music, 25 Dec 2026 night (Library window 2; her 21:25 "다음건").

    python3 bigger2_1225.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of trim_1225.py)

Workbook pp. 44, 45, 49, 54, 59: the notes 1.3 to 1.5 times as big in the room they have; p. 54's score box no longer stands on the
foot line. No word, note or answer changes."""
import sys, os, json
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import reset as R
LOG = []


def page(p, n, spec, old, new):
    src, O = R.objects(p); S = spec(O); R.place(p, src, O, lambda o: S.get(O.index(o))); LOG.append({'book': 'wb', 'page': n, 'old': old, 'new': new, 'boxes': [[36, 80, 560, 792]]})


def inside(O, b): return [k for k, o in enumerate(O) if o['kind'] in ('path', 'clip') and b[0] - 1 < o['box'][0] and o['box'][2] < b[2] + 1 and b[1] - 1 < o['box'][1] and o['box'][3] < b[3] + 1 and not (o['op'] == 'S' and o['n'] == 4) and not (o['op'] == 'f' and o['n'] == 4 and o['box'][2] - o['box'][0] > 300)]


def line(O, b, axis, new, g, dx=4.0, end=0.0, X=None):
    ks = inside(O, b); f = [O[k]['box'] for k in ks if O[k]['kind'] == 'path']; x = X or (min(q[0] for q in f), max(q[2] for q in f)) * 2; return R.strip(O, ks, axis, x, new, g, dx, end)


def same(O, b, g, dy=0.0):
    ks = inside(O, b); f = [O[k]['box'] for k in ks if O[k]['kind'] == 'path']; x, y = (min(q[0] for q in f) + max(q[2] for q in f)) / 2, (min(q[1] for q in f) + max(q[3] for q in f)) / 2; return {k: (g, x, y, x, y + dy) for k in ks}


def axis(O, b): return [O[k]['box'][1] for k in inside(O, b) if O[k]['op'] == 'S' and O[k]['box'][3] - O[k]['box'][1] < 0.2 and O[k]['box'][2] - O[k]['box'][0] > 40][0]


def p44(O):
    s = {}
    for b in ((101, 209, 237, 263), (377, 209, 476, 263), (82, 291, 255, 345), (340, 291, 513, 345), (129, 373, 209, 427), (303, 373, 550, 427)): a = axis(O, b); s.update(line(O, b, a, a + 1, 1.4, 0.0, 9.0 if b[1] == 373 and b[0] == 129 else 0.0))
    return s


def p45(O):
    s = {}
    for b in ((44, 130, 551, 191), (44, 199, 551, 261)): a = axis(O, b); s.update(line(O, b, a, a + 8, 1.5, 5.0, 0.0))
    s.update(same(O, (84, 319, 252, 379), 1.4, 6.0)); s.update(same(O, (363, 319, 489, 379), 1.4, 6.0)); return s


def p49(O): return {**same(O, (79, 182, 257, 234), 1.3, 1.0), **same(O, (337, 182, 515, 234), 1.3, 1.0), **same(O, (97, 269, 240, 321), 1.3, 1.0), **same(O, (355, 269, 498, 321), 1.3, 1.0)}


def p54(O):
    s = {}
    for b in ((214, 182, 380, 230), (386, 182, 553, 230)): a = axis(O, b); s.update(line(O, b, a, 204.0, 1.4, 3.0))
    for k, o in enumerate(O):
        if o['box'][3] - o['box'][1] < 400 and 250 < o['box'][3] and (o['box'][3] < 785 or (o['box'][0] > 440 and o['box'][3] < 792 and o['box'][2] - o['box'][0] < 60)) and k not in s: s[k] = (1.0, 0, 0, 0, -13.0)
    return s


def p59(O):
    s, top, old, new = {}, 196.7, 27.75, 36.0
    for k, o in enumerate(O):
        b = o['box']
        if b[3] - b[1] > 400 or b[3] > 785 or b[3] < 198: continue
        if b[1] > 391.5: s[k] = (1.0, 0, 0, 0, 7 * (new - old)); continue
        r = int((b[3] - top - 0.9) // old) if not (o['op'] == 'f' and o['n'] == 4 and b[0] < 340 and abs((b[1] - top) / old - round((b[1] - top) / old)) < 0.02) else round((b[1] - top) / old) - 1
        if o['kind'] == 'clip' or (o['kind'] == 'path' and b[2] < 90 and b[0] > 48): r = int(((b[1] + b[3]) / 2 - top) // old); s[k] = 'cut' if o['kind'] == 'clip' else (1.35, 66.0, top + (r + 0.5) * old, 66.0, top + (r + 0.5) * new); continue
        if o['kind'] == 'text': r = int((b[3] - top) // old); s[k] = (1.0, 0, 0, 0, r * (new - old) + 4); continue
        r = round((b[1] - top) / old); s[k] = (1.0, 0, 0, 0, r * (new - old))
    return s


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); h, w = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
    for n, f in ((44, p44), (45, p45), (49, p49), (54, p54), (59, p59)): page(w[n - 1], n, f, 'notes 2 mm high or less', '1.3 to 1.5 times as big')
    h.save(out + '/hb.pdf', garbage=3, deflate=True); w.save(out + '/wb.pdf', garbage=3, deflate=True); json.dump(LOG, open(out + '/fix-1225v.json', 'w'), ensure_ascii=False, indent=1); print(len(LOG), 'pages')
