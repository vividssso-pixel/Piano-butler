#!/usr/bin/env python3
"""Music big enough to read and write on, 25 Dec 2026 night (Library window 2; her 20:01 "올릴 수 있을 정도의 퀄리티까지").

    python3 bigger_1225.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of secret_1225.py)

Workbook pp. 30, 33, 43, 48, 58, 61, 86 had notes and boxes far smaller than the page had room for, above an empty lower part. The
same drawings stand bigger (reset.py), everything below moves down; no word, note or answer changes. Two pages also change their
make-up: p. 58's sentence stands on one line (without its two "(sign)"), p. 61 shows the four curves instead of describing them, and its answers row (p. 72) follows their new order."""
import sys, os, json
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import reset as R, pbtext as T, hb_1225x as H, fix_1225w as W
NAVY, CORAL, LINE = H.NAVY, H.CORAL, (0.8863, 0.8667, 0.8157)
LOG = []


def log(n, old, new): LOG.append({'book': 'wb', 'page': n, 'old': old, 'new': new, 'boxes': [[40, 80, 556, 786]]})
def full(o): return o['kind'] == 'clip' and o['box'][2] - o['box'][0] > 580
def down(d): return (1.0, 0, 0, 0, d)


def frames(p, B):
    sh = p.new_shape()
    for b in B: sh.draw_rect(fitz.Rect(b))
    sh.finish(color=LINE, width=0.75); sh.commit()


def setpage(p, special, steps):
    """special: {object number: transform}; steps: [(from y, move down by)], the last one that fits a thing's foot counts; the foot of the page stays."""
    src, O = R.objects(p); S = special(O) if callable(special) else special; n = {id(o): k for k, o in enumerate(O)}
    def f(o):
        k = n[id(o)]
        if k in S: return S[k]
        if full(o) or o['box'][3] > 785 or o['box'][3] - o['box'][1] > 600: return None
        d = 0
        for y, v in steps:
            if o['box'][3] >= y: d = v
        return down(d) if d else None
    R.place(p, src, O, f)


def p30(p):
    def S(O):
        s = R.strip(O, [k for k in range(28, 57)], 167.0, (57.6, 534.6, 60.0, 535.0), 182.0, 1.75, 6.0); s.update({9: 'cut', 10: 'cut'}); return s
    setpage(p, S, [(200, 25), (240, 33), (380, 41), (470, 49)]); frames(p, [[43.9, 146.6, 551.6, 218.0]])
    log(30, 'the bar to clap with notes 2 mm high', 'the same bar 1.75 times as big')


def p33(p):
    def S(O):
        s = {}
        for ks, X, e in ((range(40, 48), (46, 155, 44, 153), 0), (range(50, 60), (175, 284, 173, 282), 0), (list(range(61, 69)) + [175, 176], (304, 413, 302, 411), 0), (list(range(70, 76)) + [181, 182, 183, 184, 185], (453, 522, 443, 512), 26)):
            s.update(R.strip(O, list(ks), 376.6, X, 385.0, 1.5, 12.0 if e else 6.0, e))
        rows = ((536.0, 84, 100), (567.0, 101, 118), (597.7, 119, 136), (628.4, 137, 161)); foot0, pitch = 554.0, 39.0
        s[82] = down(10); s[49] = (1.0, 0, 0, -7.5, 10.0)
        for r, (old, a, b) in enumerate(rows):
            new = foot0 + pitch * r + 2; mid0, mid1 = old - 15.0, new - 18.5; s[{0: 83, 1: 100, 2: 118, 3: 136}[r]] = down(new - old)
            for k in range(a, b + 1):
                o = O[k]; x = o['box'][0]
                if k in (100, 118, 136) or full(o): continue
                if o['kind'] == 'text' and x < 50: s[k] = (1.8, 46.0, mid0, 47.0, mid1)
                elif 160 < x < 300: s[k] = (1.27, 165.0, mid0, 165.0, mid1)
                elif x < 160: s[k] = (1.0, 0, 0, 10.0, mid1 - mid0)
                else: s[k] = (1.0, 0, 0, 0, mid1 - mid0)
        s.update({k: 'cut' for k in (87, 90, 93, 96)}); return s                       # the hatching is a pattern of fixed size: drawn again
    setpage(p, S, [(425, 10)]); sh = p.new_shape()
    for i in range(4):
        cx, cy, r = 165 + 1.27 * (178.6 + 32.8 * i - 165), 554.0 + 2 - 18.5 + 1.27 * 0.7, 12.9; t = -r + 1.7
        while t < r - 1:
            h = (r * r - t * t) ** 0.5; u = 0.7071; a, b = (cx + t * u - h * u, cy + t * u + h * u), (cx + t * u + h * u, cy + t * u - h * u); sh.draw_line(a, b); t += 3.4
    sh.finish(color=(0.66, 0.67, 0.8), width=1.1); sh.commit(); log(33, 'four bars and four rests 2 mm high; pizzas 8 mm', 'one and a half times as big; pizzas 10 mm')


def p43(p):
    def S(O):
        s = R.strip(O, list(range(60, 82)) + [158, 159], 365.3, (106.5, 484, 109, 545), 384.0, 1.7, 5.0)
        s.update(R.strip(O, range(82, 103), 423.8, (106.5, 484, 109, 545), 465.0, 1.7, 5.0)); s.update(R.strip(O, range(109, 142), 534.5, (56, 534, 58, 535), 594.0, 1.7, 6.0))
        s.update({k: 'cut' for k in (28, 29, 30, 31, 33, 34)}); s.update({161: down(13), 162: down(13), 163: down(36), 164: down(36)}); return s
    setpage(p, S, [(460, 45), (570, 71)]); frames(p, [[43.9, 343.8, 551.6, 419.0], [43.9, 425.0, 551.6, 500.0], [43.9, 556.0, 551.6, 629.0]])
    log(43, 'three lines of notes 2 mm high', '1.7 times as big')


def p48(p):
    g = 1.62
    def S(O):
        s = {k: 'cut' for k in (10, 11, 26, 27, 54, 55)}
        for ks, box, mid in ((range(28, 53), (56, 196, 270, 231), 224.0), (range(56, 92), (336, 198, 513, 237), 309.0), (range(99, 139), (194, 346, 394, 384), 465.5)):
            cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
            for k in ks: s[k] = (1.8 if mid == 224.0 else g, cx, cy, 297.75, mid)
        return s
    setpage(p, S, [(262, 91), (408, 101)]); frames(p, [[43.9, 185.6, 551.6, 262.0], [43.9, 268.0, 551.6, 350.0], [43.9, 424.6, 551.6, 506.0]])
    log(48, 'the count boxes 3.4 mm wide', '5.5 mm, the notes as much bigger; the two bars one under the other')


def p58(p):
    def S(O):
        s = {k: (1.27, 55.0, 189.0, 46.0, 192.0) for k in range(42, 126)}; d = 29.5
        s.update({k: down(d) for k in range(127, 131)}); s.update({131: 'cut', 142: 'cut'}); s.update({k: (1.0, 0, 0, -39.0, d) for k in range(132, 139)})
        s[139] = (1.0, 43.5, 352.5, 417.0, 321.0 + d); s[140] = s[141] = (1.0, 84.5, 338.0, 459.5, 306.5 + d); return s
    setpage(p, S, [(370, -4.0)]); T.write(p, 499.0, 350.5, '.', 'R', 11.25, NAVY); T.write(p, 126.0, 350.5, '.', 'R', 11.25, NAVY)
    log(58, 'a staff 8 mm high; the sentence on two lines', '10 mm; on one line')


def p61(p, clefpage, headpage):
    s86, O86 = R.objects(clefpage); s58, O58 = R.objects(headpage); clef, head = O86[86], O58[51]; H0 = p.rect.height; G = 5.65
    cells = {0: (43.5, 180.0), 1: (307.5, 180.0), 2: (43.5, 246.0), 3: (307.5, 246.0)}; words = {0: (46, 47, 48), 1: (50,), 2: (52,), 3: (54,)}; olds = (195, 216.7, 238.4, 260)
    def S(O):
        s = {k: 'cut' for k in (9, 10, 11, 12, 45, 49, 51, 53)}
        for c, ks in words.items():
            for k in ks: s[k] = (1.0, 552.0, olds[c], cells[c][0] + 244.5, cells[c][1] + 35.0)
        return s
    setpage(p, S, [(270, 48)]); raw = [b'.149 .1608 .4196 rg .149 .1608 .4196 RG']
    def stamp(src, o, g, x0, y0, x1, y1): raw.append(b'q ' + b' '.join(b'%.6f' % v for v in R.mul(o['ctm'], (g, 0, 0, g, x1 - g * x0, (H0 - y1) - g * (H0 - y0)))) + b' cm ' + src[o['a']:o['b']] + b' Q')
    sh = p.new_shape(); lines, stems, curves, hair = [], [], [], []
    for c, notes in enumerate((('C4', 'D4', 'E4'), ('G4', 'G4'), ('B4', 'B4'), ('E4', 'F4'))):
        X, Y = cells[c]; yb = Y + 42.0; x0, x1 = X + 2, X + 158; lines += [(x0, yb - G * i, x1, yb - G * i) for i in range(5)]; hair.append((X, Y + 62.0, X + 244.5))
        stamp(s86, clef, G / 10.0, 69.8, 480.4, x0 + 4, yb); P = []
        for i, nt in enumerate(notes):
            y = yb - ('CDEFGAB'.index(nt[0]) - 2) * G / 2; x = x0 + (52 + 38 * i if len(notes) == 3 else 60 + 52 * i); b = head['box']; stamp(s58, head, 1.0, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2, x, y); P.append((x, y)); w = (b[2] - b[0]) / 2 - 0.4
            stems.append((x - w, y + 1, x - w, y + 3.5 * G) if nt == 'B4' else (x + w, y - 1, x + w, y - 3.5 * G))
            if nt == 'C4': lines.append((x - 6, y, x + 6, y))
        up = notes[0] == 'B4'; sg = -1 if up else 1; (ax, ay), (bx, by) = P[0], P[-1]; low = min(ay, by) if up else max(ay, by); ay, by = (ay, by) if len(P) < 3 else (ay, by + 2.5); tie = notes[0] == notes[-1]; o, h = (4.3, 5.6) if tie else (5.4, 9.0); curves.append((ax + 1.5 * tie, ay + sg * o, bx - 1.5 * tie, by + sg * o, low + sg * (o + h), sg))
    for a in lines: sh.draw_line(a[:2], a[2:])
    sh.finish(color=NAVY, width=0.55)
    for a in stems: sh.draw_line(a[:2], a[2:])
    sh.finish(color=NAVY, width=0.75)
    for ax, ay, bx, by, m, sg in curves:
        q = (bx - ax) * 0.25; sh.draw_bezier((ax, ay), (ax + q, m), (bx - q, m), (bx, by)); sh.draw_bezier((bx, by), (bx - q, m - sg * 1.7), (ax + q, m - sg * 1.7), (ax, ay)); sh.finish(color=NAVY, fill=NAVY, width=0.4, closePath=True)
    for x, y, x1 in hair: sh.draw_rect(fitz.Rect(x, y, x1, y + 0.75))
    sh.finish(fill=(0.8863, 0.8667, 0.8157), color=None, width=0); sh.commit()
    xs = p.get_contents(); doc = p.parent; doc.update_stream(xs[-1], doc.xref_stream(xs[-1]) + b'\nq ' + b' '.join(raw) + b' Q\n')
    for new in ('Look at the curve. Circle slur or tie. The first is done.',):
        r = [s for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'].startswith('Circle slur or tie')][0]
        p.add_redact_annot(fitz.Rect(r['bbox'][0] - 0.5, r['origin'][1] - 8, r['bbox'][2] + 0.5, r['origin'][1] + 2)); p.apply_redactions(images=0, graphics=0, text=0); T.write(p, 43.5, r['origin'][1], new, 'R', 11.25, NAVY)
    log(61, 'four curves described in words ("a curve over C D E")', 'the four curves drawn on the staff')


def p86(p):
    g = 1.5
    def S(O):
        s = {}
        for ks, x0, X, top, ln in ((range(80, 90), 64.0, 99.0, 428.0, 91), (range(93, 103), 193.5, 358.0, 428.0, 104), (range(105, 115), 322.0, 99.0, 582.0, 116), (range(117, 127), 451.0, 358.0, 582.0, 128)):
            for k in ks:
                if not full(O[k]): s[k] = (g, x0, 427.0, X, top)
            b = O[ln]['box']; s[ln] = (1.0, (b[0] + b[2]) / 2, 0, X + 82.0, top + 136.0 - 531.7)
            if ln == 91: s[92] = (1.0, (b[0] + b[2]) / 2, 0, X + 82.0, top + 136.0 - 531.7)
        return s
    setpage(p, S, []); log(86, 'four small staves in a row', 'one and a half times as big, two and two')


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); h, w = fitz.open(sys.argv[1]), fitz.open(sys.argv[2]); src = fitz.open(sys.argv[2])
    for n, f in ((30, p30), (33, p33), (43, p43), (48, p48), (58, p58), (86, p86)): f(w[n - 1])
    p61(w[60], src[85], src[57]); w[71].wrap_contents(); W.say(w, 72, 'slur · tie · slur · tie', 'slur · tie · tie · slur'); LOG.extend(W.LOG)
    A = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[2])), 'answers.json'))); assert A['61'][0][1] == 'slur · tie · slur · tie'; A['61'][0][1] = 'slur · tie · tie · slur'; json.dump(A, open(out + '/answers.json', 'w'), ensure_ascii=False, indent=1)
    h.save(out + '/hb.pdf', garbage=3, deflate=True); w.save(out + '/wb.pdf', garbage=3, deflate=True)
    json.dump(LOG, open(out + '/fix-1225b.json', 'w'), ensure_ascii=False, indent=1); print(len(LOG), 'pages')
