#!/usr/bin/env python3
"""Whole Handbook, 25 Dec 2026 night: the pages with something unclear or untrue (Library window 2; her 18:08 "딱떨어지게 ... 쉽게").

    python3 hb_1225x.py <handbook.pdf> <out dir>

p. 27 what Middle C really has; p. 57 where to jump back, what D.C. al Fine says, which sign is the segno;
p. 59 the six bars whole (the tallest was cut flat); p. 85 no green (it means "correct"), no line through a word."""
import sys, os, json
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pbtext as T
import fix_1225w as W
from fix_1225w import runs, cut, find
from fix_1225 import take_out
NAVY, CORAL, SLATE = T.rgb(0x26296b), T.rgb(0xe4572e), T.rgb(0x6d6f9c)
LOG = []


def note(n, old, new, *boxes): LOG.append({'book': 'hb', 'page': n, 'old': old, 'new': new, 'boxes': [[round(v, 1) for v in b] for b in boxes]})


def line(p, n, y, parts, x=None, old=None):
    r = find(p, old or '', y=y, x=x); s = r[4][0]; cut(p, r); q = r[1]
    for t, k, c in parts: q = T.write(p, q, s['origin'][1], t, k, s['size'], c)[1]
    assert q < 553, (n, y, q); note(n, r[3], ''.join(t for t, _, _ in parts), [r[1] - 1, r[0] - s['size'], max(q, r[2]) + 1, r[0] + s['size'] * 0.4])


def main(doc):
    p = doc[26]; p.wrap_contents()
    line(p, 27, 691.0, [('One step on the staff, line to space or space to line, is the very next ', 'R', NAVY), ('white', 'B', NAVY), (' key. Only', 'R', NAVY)])
    line(p, 27, 711.9, [('Middle C has a short line of its own between the two staves.', 'R', NAVY)])
    p = doc[56]; p.wrap_contents()
    line(p, 57, 255.1, [('Follow the map: jump back at D.C. or D.S., stop at Fine, or', 'B', CORAL)]); line(p, 57, 277.5, [('jump to the Coda.', 'B', CORAL)])
    line(p, 57, 370.1, [('“from the sign”: go back to this sign, the segno', 'R', NAVY)], x=229.3)
    line(p, 57, 399.4, [('“the end”: D.C. al Fine = go back, then stop here', 'R', NAVY)], x=229.3)
    p = doc[58]; p.wrap_contents(); B = sorted((d for d in p.get_drawings() if d['type'] == 'f' and 300 < d['rect'].y0 < 410 and 59 < d['rect'].width < 60 and abs(d['rect'].y1 - 427) < 0.2), key=lambda d: d['rect'].x0); assert len(B) == 6
    h0, h1 = 22.0, 114.5
    for d in B: take_out(p, [d['rect']], pad=2.0)
    for k, d in enumerate(B):
        r = d['rect']; h = h0 + (h1 - h0) * k / 5; sh = p.new_shape(); sh.draw_rect(fitz.Rect(r.x0, r.y1 - h, r.x1, r.y1), radius=0.057 if h >= r.width else 3.4 / h); sh.finish(fill=d['fill'], color=None, width=0); sh.commit()
    note(59, 'six bars, the tallest cut off flat', 'six whole bars, round tops, even steps', [77, 301, 515, 428])
    line(doc[84], 85, 232.9, [('Play one, skip one, play one, skip one, play one: a triad.', 'B', CORAL)])
    p = doc[84]; p.wrap_contents(); D = [d for d in p.get_drawings() if d['fill'] and abs(d['fill'][0] - 0.18) < 0.01 and abs(d['fill'][1] - 0.62) < 0.01]; assert len(D) == 1, len(D); r = D[0]['rect']
    e = find(p, 'E', y=336.4); cut(p, e); take_out(p, [r], pad=2.0); c = fitz.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
    sh = p.new_shape(); sh.draw_circle(c, r.width / 2); sh.finish(fill=SLATE, color=None, width=0); sh.commit(); T.write(p, c.x, e[4][0]['origin'][1], 'E', 'B', e[4][0]['size'], (1, 1, 1), align='C')
    for y, ly, t, col in ((308.3, 303.8, '5th', NAVY), (335.4, 330.9, '3rd', SLATE), (362.5, 358.0, 'root', CORAL)):
        q = find(p, t, y=y); s = q[4][0]; cut(p, q); sh = p.new_shape(); sh.draw_rect(fitz.Rect(q[1] - 3, ly - 1.2, q[2] + 3, ly + 1.2)); sh.finish(fill=(1, 1, 1), color=None, width=0); sh.commit(); T.write(p, q[1], s['origin'][1], t, 'B', s['size'], col)
    q = find(p, 'E, the 3rd', y=452.8); s = next(s for s in q[4] if s['text'].startswith('E, the')); b = s['bbox']
    cut(p, [q[0], b[0] + 0.5, b[2] - 0.5, s['text'], [s]]); T.write(p, s['origin'][0], s['origin'][1], 'E, the 3rd', 'B', s['size'], SLATE)
    note(85, 'the 3rd in green; staff lines through "5th", "3rd", "root"', 'the 3rd in slate; the lines stop at the words', [97, 289, 158, 372], [b[0] - 1, 440, b[2] + 1.5, 457])


if __name__ == '__main__':
    doc = fitz.open(sys.argv[1]); os.makedirs(sys.argv[2], exist_ok=True); main(doc)
    doc.save(os.path.join(sys.argv[2], 'hb.pdf'), garbage=3, deflate=True); print(len(LOG), 'changes on', len({e['page'] for e in LOG}), 'pages')
    f = os.path.join(sys.argv[2], 'fix-1225x.json'); L = [e for e in (json.load(open(f)) if os.path.exists(f) else []) if e['book'] != 'hb']; json.dump(LOG + L, open(f, 'w'), ensure_ascii=False, indent=1)
