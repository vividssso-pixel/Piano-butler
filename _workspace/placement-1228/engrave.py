"""Small engraver for the placement test: LilyPond's Emmentaler outlines drawn straight into a reportlab canvas."""
import glob, os
from fontTools.ttLib import TTFont as FT
from fontTools.pens.basePen import BasePen
from fontTools.pens.boundsPen import BoundsPen
from reportlab.lib.colors import HexColor
NAVY, CORAL, PALE, LINE, MUTE = (HexColor(x) for x in ('#26296b', '#e4572e', '#fce9e2', '#d4d5e4', '#6d6f9c'))
_o = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'emmentaler-20.otf')
GS = FT(_o).getGlyphSet()
class P(BasePen):
    def __init__(s, p, x, y, k): super().__init__(GS); s.p, s.x, s.y, s.k = p, x, y, k
    def t(s, q): return s.x + q[0] * s.k, s.y + q[1] * s.k
    def _moveTo(s, a): s.p.moveTo(*s.t(a))
    def _lineTo(s, a): s.p.lineTo(*s.t(a))
    def _curveToOne(s, a, b, c): s.p.curveTo(*s.t(a), *s.t(b), *s.t(c))
    def _closePath(s): s.p.close()
def box(g):
    b = BoundsPen(GS); GS[g].draw(b); return [v / 250 for v in b.bounds]
def glyph(c, g, x, y, sp, col=NAVY):
    p = c.beginPath(); GS[g].draw(P(p, x, y, sp / 250)); c.setFillColor(col); c.drawPath(p, stroke=0, fill=1)
def width(g): b = box(g); return b[2] - b[0]
def glyph_c(c, g, cx, cy, sp, col=NAVY):
    b = box(g); glyph(c, g, cx - (b[0] + b[2]) / 2 * sp, cy - (b[1] + b[3]) / 2 * sp, sp, col)
def word_c(c, gs, cx, cy, sp, col=NAVY):   # dynamics: m, p, f
    ws = [GS[g].width / 250 * sp for g in gs]; x = cx - sum(ws) / 2
    for g, w in zip(gs, ws): glyph(c, g, x, cy, sp, col); x += w
class Staff:
    def __init__(s, c, x, y, w, sp, end=None):
        s.c, s.x, s.y, s.w, s.sp = c, x, y, w, sp
        c.setStrokeColor(NAVY); c.setLineWidth(.1 * sp)
        for i in range(5): c.line(x, y + i * sp, x + w, y + i * sp)
        if end == 'double': s.bar(x + w - .75 * sp); s.thick(x + w - .25 * sp)
        if end == 'repeat':
            s.bar(x + w - .75 * sp); s.thick(x + w - .25 * sp)
            for q in (3, 5): glyph_c(c, 'dots.dot', x + w - 1.35 * sp, y + q * sp / 2, sp)
        if end == 'bar': s.bar(x + w)
    def at(s, q): return s.y + q * s.sp / 2
    def bar(s, x): s.c.setStrokeColor(NAVY); s.c.setLineWidth(.16 * s.sp); s.c.line(x, s.y, x, s.y + 4 * s.sp)
    def thick(s, x): s.c.setStrokeColor(NAVY); s.c.setLineWidth(.5 * s.sp); s.c.line(x, s.y, x, s.y + 4 * s.sp)
    def clef(s, k): glyph(s.c, 'clefs.' + k, s.x + .5 * s.sp, s.at(2 if k == 'G' else 6), s.sp); return s.x + (3.7 if k == 'G' else 3.9) * s.sp
    def time(s, a, b, x):
        n = {2: 'two', 3: 'three', 4: 'four', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine'}; w = max(width(n[a]), width(n[b])) * s.sp
        for v, q in ((a, 6), (b, 2)): glyph_c(s.c, n[v], x + w / 2, s.at(q), s.sp)
        return x + w + .9 * s.sp
    def acc(s, g, x, q, col=NAVY): bb = box('accidentals.' + g); glyph(s.c, 'accidentals.' + g, x - (bb[0] + bb[2]) / 2 * s.sp, s.at(q), s.sp, col)
    def head(s, x, q, kind=2, col=NAVY):
        g = 'noteheads.s%d' % kind; b = box(g); w = (b[2] - b[0]) * s.sp
        s.c.setStrokeColor(NAVY); s.c.setLineWidth(.16 * s.sp)
        for l in list(range(-2, q - 1, -2)) + list(range(10, q + 1, 2)): s.c.line(x - w / 2 - .42 * s.sp, s.at(l), x + w / 2 + .42 * s.sp, s.at(l))
        glyph(s.c, g, x - w / 2 - b[0] * s.sp, s.at(q), s.sp, col); return w
    def stem(s, x, q, w, top=None, up=True, col=NAVY):
        t = .13 * s.sp; sx = x + (w / 2 - t / 2) * (1 if up else -1); y1 = top if top is not None else s.at(q) + (3.5 if up else -3.5) * s.sp
        s.c.setStrokeColor(col); s.c.setLineWidth(t); s.c.line(sx, s.at(q) + (.18 if up else -.18) * s.sp, sx, y1); return sx, y1
    def note(s, x, q, kind=2, dot=False, flag=0, up=None, col=NAVY):
        w = s.head(x, q, kind, col); up = q < 4 if up is None else up
        if kind: sx, y1 = s.stem(x, q, w, up=up, col=col)
        if flag: glyph(s.c, 'flags.%s%d' % ('u' if up else 'd', flag + 2), sx, y1, s.sp, col)
        if dot: glyph_c(s.c, 'dots.dot', x + w / 2 + (.55 if not flag else 1.05) * s.sp, s.at(q + (1 if q % 2 == 0 and not flag else 0)), s.sp, col)
        return w
    def beam(s, xs, qs, n=1, extra=None):   # stems up, level beam
        top = s.at(max(qs)) + 3.5 * s.sp; ws = [s.head(x, q) for x, q in zip(xs, qs)]; sx = [s.stem(x, q, w, top)[0] for x, q, w in zip(xs, qs, ws)]
        t = .065 * s.sp; s.c.setFillColor(NAVY)
        for i in range(n): s.c.rect(sx[0] - t, top - .5 * s.sp - i * .75 * s.sp, sx[-1] - sx[0] + 2 * t, .5 * s.sp, stroke=0, fill=1)
        if extra: s.c.rect(sx[-1] + t - 1.1 * s.sp, top - 1.25 * s.sp, 1.1 * s.sp, .5 * s.sp, stroke=0, fill=1)
        return top
    def rest(s, x, n): b = box('rests.%d' % n); glyph(s.c, 'rests.%d' % n, x - (b[0] + b[2]) / 2 * s.sp, s.at(4), s.sp)
    def curve(s, x1, x2, y, h, up=False):
        d = -1 if not up else 1; p = s.c.beginPath(); k = (x2 - x1) * .28
        p.moveTo(x1, y); p.curveTo(x1 + k, y + d * h, x2 - k, y + d * h, x2, y); p.curveTo(x2 - k, y + d * (h - .28 * s.sp), x1 + k, y + d * (h - .28 * s.sp), x1, y); p.close()
        s.c.setFillColor(NAVY); s.c.drawPath(p, stroke=0, fill=1)
def keyboard(c, x, y, n, kw, h, dots=(), start=0, labels=()):
    """n white keys from start (0 = C). dots: (white index or index+.5 for the black key above it, text)."""
    c.setStrokeColor(NAVY); c.setLineWidth(.9); c.setFillColor(HexColor('#ffffff'))
    for i in range(n): c.rect(x + i * kw, y, kw, h, stroke=1, fill=1)
    c.setFillColor(NAVY)
    for i in range(n - 1):
        if (start + i) % 7 in (0, 1, 3, 4, 5): c.rect(x + (i + 1) * kw - .3 * kw, y + .4 * h, .6 * kw, .6 * h, stroke=0, fill=1)
    for k, t in dots:
        r = min(.33 * kw, .19 * h); X = x + (k + .5) * kw; Y = y + .2 * h
        c.setFillColor(CORAL); c.circle(X, Y, r, stroke=0, fill=1)
        if t: c.setFillColor(HexColor('#ffffff')); c.setFont('B', r * 1.35); c.drawCentredString(X, Y - r * .47, t)
