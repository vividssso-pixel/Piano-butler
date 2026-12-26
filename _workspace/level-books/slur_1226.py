#!/usr/bin/env python3
"""Slurs on the heads' side (her 26 Dec 2026, 20:40: "슬러는 머리 아래쪽으로 하는게 낫고"): stems up, so the curve stands under the heads. Library window 2.

    python3 slur_1226.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of align_1226.py)

Handbook pp. 62, 63, 116 (the Workbook's were below already). "Under the curve" and "over the notes" would now be untrue: "on the curve", "on the notes"
(Handbook pp. 62, 145; Workbook pp. 60, 61, 70). Read & listen still says over / under: with the next recording."""
import sys, os, json, shutil
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import reset as R, pbtext as T, hb_1225x as H, fix_1225w as W, align_1226 as A
SL = {62: ([(117.0, 508.4, 230.6, 515.6, 11.5), (325.4, 508.4, 439.0, 515.6, 11.5)], (462, 516)),
      63: ([(114.6, 196.2, 167.6, 199.6, 7.5), (222.0, 189.2, 275.0, 192.6, 7.5), (336.9, 196.2, 389.9, 199.6, 7.5)], (150, 202)),
      116: ([(107.4, 529.4, 296.6, 533.4, 15.0), (321.8, 529.4, 511.2, 536.4, 13.0)], (478, 535))}


def slur(sh, x0, y0, x1, y1, d):
    w = x1 - x0; P = fitz.Point
    a, b = P(x0 + w * 0.25, y0 + d + (y1 - y0) * 0.25), P(x1 - w * 0.25, y1 + d - (y1 - y0) * 0.25); t = 1.9
    sh.draw_bezier(P(x0, y0), a, b, P(x1, y1)); sh.draw_bezier(P(x1, y1), b + (0, t), a + (0, t), P(x0, y0))


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); h, w = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
    A.say('hb', h[61], 'A curve over different notes', [('A curve on different notes is a ', 'R'), ('slur', 'B'), (': join them, then lift at its end, like', 'R')]); A.say('hb', h[61], 'Join everything under', 'Join everything on the curve; lift where it ends.')
    r = W.find(h[144], 'a curve over different notes'); assert r[3].startswith('slur'); g = r[4][-1]; W.cut(h[144], r); x = T.write(h[144], r[1], r[0], 'slur', 'B', r[4][0]['size'], H.NAVY)[1]; x = T.write(h[144], x + 3.2, r[0], 'a curve on different notes: join them', 'R', r[4][0]['size'], H.NAVY)[1]; T.write(h[144], x + 3.2, g['origin'][1], g['text'].strip(), 'B', g['size'], T.rgb(g['color'])); A.log('hb', 145, 'over', 'on', [40, r[0] - 12, 290, r[0] + 5])
    A.say('wb', w[59], 'A curve over the notes means', 'A curve on the notes means play them short.'); A.say('wb', w[59], 'a curve over the notes:', 'a curve on the notes:'); A.say('wb', w[60], 'Join everything under', 'Join everything on the curve; lift where it ends.')
    A.say('wb', w[69], 'A curve over different notes is a', 'A curve on different notes is a')
    for n, (S, (y0, y1)) in SL.items():
        p = h[n - 1]
        if n == 62:
            for r in [r for r in W.runs(p) if abs(r[0] - 535.7) < 0.6 and r[3].strip() in 'EDC']: W.cut(p, r); T.write(p, r[1], r[4][0]['origin'][1] + 6.0, r[3].strip(), 'B', r[4][0]['size'], T.rgb(r[4][0]['color']))
        p = R.flatten(p) if p.get_xobjects() else p; src, O = R.objects(p); cut = [id(o) for o in O if o['kind'] == 'path' and o['n'] == 7 and y0 < o['box'][1] < y1 and o['box'][2] - o['box'][0] > 40]; assert len(cut) == 2 * len(S), (n, len(cut))
        R.place(p, src, O, lambda o: 'cut' if id(o) in cut else None); p = h.reload_page(p); p.wrap_contents(); sh = p.new_shape()
        for s in S: slur(sh, *s); sh.finish(fill=H.NAVY, color=H.NAVY, width=0.5, closePath=True)
        sh.commit(); A.log('hb', n, 'the slurs above the stems', 'under the heads', [55, y0 - 4, 545, y1 + 32])
    # words centred under their drawings (her 20:44: "인터벌은 그림이랑 글씨 배열이 안맞아"): Handbook pp. 35, 91, Workbook p. 21
    def centre(n, want, y0, dy, kind='B'):
        p = h[n - 1]; got = 0
        for r in [r for r in W.runs(p) if abs(r[0] - y0) < 0.6 and r[3].strip() in want]: g = r[4][0]; W.cut(p, r); T.write(p, want[r[3].strip()], g['origin'][1] + dy, r[3].strip(), kind, g['size'], T.rgb(g['color']), align='C'); got += 1
        assert got == len(want), (n, got)
    centre(35, {'unison': 98.0, '2nd': 153.1, '3rd': 203.6, '4th': 258.7, '5th': 313.8, '6th': 368.9, '7th': 424.0, '8ve': 479.1}, 741.9, 4.5); centre(35, {'C to E: count the notes, 1 2 3: a 3rd': 297.0}, 462.8, 0, 'R')
    A.log('hb', 35, 'the words left of their notes', 'centred under them', [43, 445, 553, 758]); centre(91, {'root position': 155.0, '1st inversion': 281.8, '2nd inversion': 408.5}, 529.2, 2.0); A.log('hb', 91, 'the words right of their chords', 'centred under them', [95, 510, 520, 538])
    p = w[20]
    Q = [r for r in W.runs(p) if 256 < r[0] < 258 and r[1] < 165]
    for r in Q: W.cut(p, r)
    for r in Q: g = r[4][0]; T.write(p, r[1] + 12.0, g['origin'][1], r[3], 'B' if 'Bol' in g['font'] else 'R', g['size'], T.rgb(g['color']))
    p = w.reload_page(p); src, O = R.objects(p); ring = [id(o) for o in O if o['kind'] == 'path' and abs(o['box'][0] - 90.0) < 0.6 and abs(o['box'][1] - 244.5) < 0.6]; assert len(ring) == 1; R.place(p, src, O, lambda o: (1.0, 0, 0, 12.0, 0) if id(o) in ring else None); A.log('wb', 21, 'the first answer left of its staff', 'under it', [85, 240, 180, 265])
    h.save(out + '/hb.pdf', garbage=3, deflate=True); w.save(out + '/wb.pdf', garbage=3, deflate=True); d = os.path.dirname(os.path.abspath(sys.argv[2])); shutil.copyfile(d + '/answers.json', out + '/answers.json')
    json.dump(json.load(open(d + '/fix-1226n.json')) + A.LOG, open(out + '/fix-1226n.json', 'w'), ensure_ascii=False, indent=1)
