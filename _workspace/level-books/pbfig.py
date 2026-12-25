#!/usr/bin/env python3
"""Line drawings for the posture and fingering pages (Handbook pp. 18-20, 127; Workbook p. 5), 24-25 Dec 2026.

Her 24 Dec 23:05: "자세랑 손가락 번호 너무 어색한데 너가 다시 손봐줘". The old drawings were a jointed mannequin (a circle at
every joint, a blank box for the piano) and two mitten hands. These are built instead from smooth body shapes: a
skeleton of points, a rounded shape round each bone, the shapes joined and their corners rounded (shapely), then
drawn as plain vector paths in the book's navy line, with hatching for cloth and wood and coral for what the page
talks about. Nothing here is a picture file: every drawing is computed, so the same person sits on every page.

Units: centimetres of the real thing, y up. A Canvas maps them to page points.
"""
import math
import pymupdf as fitz
from shapely.geometry import Point, Polygon, LineString, MultiPolygon, MultiLineString, GeometryCollection, box
from shapely.ops import unary_union, linemerge
from shapely import affinity

NAVY = (38 / 255, 41 / 255, 107 / 255)
CORAL = (228 / 255, 87 / 255, 46 / 255)
WHITE = (1, 1, 1)
Q = 20                                            # arc segments per quarter circle


def pol(p, length, deg):
    """The point `length` away from p in direction `deg` (0 = +x, 90 = up)."""
    a = math.radians(deg); return (p[0] + length * math.cos(a), p[1] + length * math.sin(a))


def ang(p, q): return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
def dist(p, q): return math.hypot(q[0] - p[0], q[1] - p[1])
def mid(p, q, t=0.5): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def disc(p, r): return Point(p).buffer(r, quad_segs=Q)


def cap(p0, p1, r0, r1=None):
    """A rounded bone: the hull of two discs (the radii may differ)."""
    r1 = r0 if r1 is None else r1
    return unary_union([disc(p0, r0), disc(p1, r1)]).convex_hull


def chain(pts, radii):
    return unary_union([cap(pts[i], pts[i + 1], radii[i], radii[i + 1]) for i in range(len(pts) - 1)])


def smooth(g, close=0.0, open_=0.0):
    """Round the hollows (close) and then the points (open) of a shape."""
    if close: g = g.buffer(close, quad_segs=Q).buffer(-close, quad_segs=Q)
    if open_: g = g.buffer(-open_, quad_segs=Q).buffer(open_, quad_segs=Q)
    return g


def spline(pts, n=10):
    """A smooth line through the points (Catmull-Rom), as a list of points."""
    P = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * (2 * p1[j] + (p2[j] - p0[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(tuple(pts[-1]))
    return out


def rrect(x0, y0, x1, y1, r):
    r = min(r, (x1 - x0) / 2 - 1e-6, (y1 - y0) / 2 - 1e-6)
    return box(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r, quad_segs=Q) if r > 0 else box(x0, y0, x1, y1)


def ellipse(c, rx, ry, rot=0.0):
    e = affinity.scale(Point(0, 0).buffer(1.0, quad_segs=Q * 2), rx, ry)
    return affinity.translate(affinity.rotate(e, rot, origin=(0, 0)), c[0], c[1])


def two_link(a, b, l1, l2, side=1):
    """The joint between a bone of length l1 (from a) and one of length l2 (to b). side +1: the joint lies to the
    left of the way from a to b; -1: to its right."""
    d0 = dist(a, b); d = max(min(d0, l1 + l2 - 1e-6), abs(l1 - l2) + 1e-6)
    x = (l1 * l1 - l2 * l2 + d * d) / (2 * d); h = math.sqrt(max(l1 * l1 - x * x, 0.0))
    ux, uy = (b[0] - a[0]) / d0, (b[1] - a[1]) / d0
    return (a[0] + ux * x - uy * h * side, a[1] + uy * x + ux * h * side)


class Canvas:
    """Collects shapes in drawing units and draws them on a PDF page. scale = points per unit; (ox, oy) = the page
    point of the drawing's origin; y grows upwards in the drawing and downwards on the page."""

    def __init__(self, scale=1.0, ox=0.0, oy=0.0, flip=False):
        self.s, self.ox, self.oy, self.flip, self.items, self.clip = scale, ox, oy, flip, [], None

    def P(self, p):
        x = -p[0] if self.flip else p[0]
        return fitz.Point(self.ox + self.s * x, self.oy - self.s * p[1])

    # ---- adding
    def shape(self, g, fill=WHITE, stroke=NAVY, width=1.1, hatch=None, fill_opacity=1.0, stroke_opacity=1.0, dashes=None):
        if self.clip is not None and not self.clip.contains(g):
            cut = g.intersection(self.clip)
            if cut.is_empty: return
            self.items.append(('shape', cut, dict(fill=fill, stroke=None, width=0, hatch=hatch, fo=fill_opacity, so=stroke_opacity, dashes=None)))
            if stroke is not None and width > 0:
                edge = g.boundary.intersection(self.clip.buffer(-1e-4))
                for ln in ([edge] if isinstance(edge, LineString) else list(getattr(edge, 'geoms', []))):
                    if isinstance(ln, LineString) and not ln.is_empty and ln.length > 0: self.items.append(('line', list(ln.coords), dict(stroke=stroke, width=width, dashes=dashes, so=stroke_opacity, cap=1)))
            return
        self.items.append(('shape', g, dict(fill=fill, stroke=stroke, width=width, hatch=hatch, fo=fill_opacity, so=stroke_opacity, dashes=dashes)))

    def line(self, pts, stroke=NAVY, width=1.1, dashes=None, opacity=1.0, cap=1):
        pts = list(pts)
        if self.clip is not None and len(pts) > 1:
            g = LineString(pts).intersection(self.clip)
            for ln in ([g] if isinstance(g, LineString) else list(getattr(g, 'geoms', []))):
                if isinstance(ln, LineString) and not ln.is_empty and ln.length > 0: self.items.append(('line', list(ln.coords), dict(stroke=stroke, width=width, dashes=dashes, so=opacity, cap=cap)))
            return
        self.items.append(('line', pts, dict(stroke=stroke, width=width, dashes=dashes, so=opacity, cap=cap)))

    def geomline(self, g, **kw):
        for ln in ([g] if isinstance(g, LineString) else list(getattr(g, 'geoms', []))):
            if isinstance(ln, LineString) and not ln.is_empty and ln.length > 0.3: self.line(list(ln.coords), **kw)

    def arrow(self, p0, p1, color=CORAL, width=1.0, head=2.4):
        a = ang(p0, p1); tip = p1; b = pol(tip, head, a + 180)
        self.line([p0, pol(tip, head * 0.7, a + 180)], stroke=color, width=width, cap=1)
        self.shape(Polygon([tip, pol(b, head * 0.46, a + 90), pol(b, head * 0.46, a - 90)]), fill=color, stroke=color, width=width * 0.4)

    def text(self, p, s, size=7.0, color=NAVY, font=None, align='C'):
        self.items.append(('text', p, dict(s=s, size=size, color=color, font=font, align=align)))

    def bounds(self):
        """The box of everything collected so far, in page points."""
        xs, ys = [], []
        for kind, g, o in self.items:
            if kind == 'shape': b = g.bounds; pts = [(b[0], b[1]), (b[2], b[3]), (b[0], b[3]), (b[2], b[1])]; pad = (o['width'] or 0) / 2
            elif kind == 'line': pts = g; pad = o['width'] / 2
            else: pts = [(g[0] - 0.3 * o['size'] * len(o['s']) / self.s * 0.5, g[1]), (g[0] + 0.3 * o['size'] * len(o['s']) / self.s * 0.5, g[1])]; pad = o['size'] * 0.55
            for q in pts:
                P = self.P(q); xs += [P.x - pad, P.x + pad]; ys += [P.y - pad, P.y + pad]
        return (min(xs), min(ys), max(xs), max(ys))

    def place(self, box, ax=0.5, ay=1.0):
        """Move the drawing so that it sits in this page box: ax 0 left, 0.5 centred, 1 right; ay 0 top, 1 bottom."""
        b = self.bounds()
        self.ox += box[0] + ax * ((box[2] - box[0]) - (b[2] - b[0])) - b[0]
        self.oy += box[1] + ay * ((box[3] - box[1]) - (b[3] - b[1])) - b[1]
        return self.bounds()

    # ---- drawing
    def _rings(self, g):
        if g.is_empty: return []
        if isinstance(g, Polygon): return [g]
        return [p for p in getattr(g, 'geoms', []) if isinstance(p, Polygon) and not p.is_empty]

    def draw(self, page, writer=None):
        for kind, g, o in self.items:
            sh = page.new_shape()
            if kind == 'shape':
                polys = self._rings(g.simplify(0.03 / self.s, preserve_topology=True))      # the curves are many short lines: 0.03 pt is far below what print shows
                if not polys: continue
                if o['fill'] is not None:
                    for p in polys:
                        sh.draw_polyline([self.P(q) for q in p.exterior.coords])
                        for r in p.interiors: sh.draw_polyline([self.P(q) for q in r.coords])
                    sh.finish(color=None, fill=o['fill'], width=0, closePath=True, even_odd=True, fill_opacity=o['fo'])
                if o['hatch']:
                    h = o['hatch']; ang_, gap, w, op = h.get('angle', 45), h.get('gap', 2.2), h.get('width', 0.45), h.get('opacity', 0.75)
                    gapu = gap / self.s; minx, miny, maxx, maxy = g.bounds; L = (maxx - minx) + (maxy - miny) + 2
                    cx, cy = (minx + maxx) / 2, (miny + maxy) / 2; a = math.radians(ang_ if not self.flip else 180 - ang_)
                    dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx; n = int(L / gapu) + 2; segs = []
                    inner = g.buffer(-h.get('inset', 0.0)) if h.get('inset') else g
                    for i in range(-n, n + 1):
                        px, py = cx + nx * i * gapu, cy + ny * i * gapu
                        ln = LineString([(px - dx * L, py - dy * L), (px + dx * L, py + dy * L)]).intersection(inner)
                        for s_ in ([ln] if isinstance(ln, LineString) else list(getattr(ln, 'geoms', []))):
                            if isinstance(s_, LineString) and not s_.is_empty and s_.length > 0.15 / self.s: segs.append(s_)
                    for s_ in segs: sh.draw_line(self.P(s_.coords[0]), self.P(s_.coords[-1]))
                    if segs: sh.finish(color=h.get('color', NAVY), width=w, stroke_opacity=op, lineCap=0)
                if o['stroke'] is not None and o['width'] > 0:
                    for p in polys:
                        sh.draw_polyline([self.P(q) for q in p.exterior.coords])
                        for r in p.interiors: sh.draw_polyline([self.P(q) for q in r.coords])
                    sh.finish(color=o['stroke'], fill=None, width=o['width'], closePath=True, lineJoin=1, lineCap=1, stroke_opacity=o['so'], dashes=o['dashes'])
            elif kind == 'line':
                sh.draw_polyline([self.P(q) for q in g])
                sh.finish(color=o['stroke'], fill=None, width=o['width'], closePath=False, lineJoin=1, lineCap=o['cap'], dashes=o['dashes'], stroke_opacity=o['so'])
            elif kind == 'text' and writer is not None:
                writer(page, self.P(g), o)
            sh.commit()


HATCH = dict(angle=45, gap=2.0, width=0.42, opacity=0.62)
HATCH_WOOD = dict(angle=45, gap=1.7, width=0.42, opacity=0.62)
HATCH_SLEEVE = dict(angle=135, gap=2.0, width=0.42, opacity=0.62)   # a sleeve is hatched the other way, so that an arm shows in front of its shirt


# ---------------------------------------------------------------- the person at the piano (side view, facing right)
BODY = dict(torso=47.0, upper_arm=31.0, forearm=25.5, thigh=42.0, shin=45.5, ankle=8.0, hip_up=9.0)
KEY_TOP = 73.5


def hand_side(tip, key_y=None):
    """The playing hand seen from the side, placed by its fingertip (which stands on the key). Returns the points."""
    T = tip
    DIP = pol(T, 2.4, 100); PIP = pol(DIP, 3.2, 125); MCP = pol(PIP, 4.6, 160); W = pol(MCP, 8.8, 194)
    return dict(T=T, DIP=DIP, PIP=PIP, MCP=MCP, W=W)


def head_shapes(C, face=0.0, hair='bob', scale=1.0):
    """The head and its hair for a face that looks in direction `face` (0 = to the right). Built upright, then turned."""
    c0 = (0.0, 0.0)
    head = smooth(unary_union([ellipse(c0, 10.9, 12.4, -8), disc((10.8, -1.8), 1.35)]), 2.4, 0.8)
    if hair == 'bob':
        cut = Polygon([(8.8, 30), (8.2, 6.4), (2.0, 2.8), (-0.4, -5.5), (-1.4, -15.0), (-30, -15.0), (-30, 30)])
        hg = smooth(ellipse((-1.4, 0.2), 12.2, 13.9, -8).intersection(cut), 1.4, 1.5)
    else:
        cut = Polygon([(8.4, 30), (7.8, 6.4), (0.8, 4.0), (-3.4, -1.5), (-6.0, -6.5), (-30, -6.5), (-30, 30)])
        hg = smooth(ellipse((-1.0, 1.0), 11.3, 12.8, -8).intersection(cut), 1.4, 1.3)
    out = []
    for g in (head, hg):
        g = affinity.scale(g, scale, scale, origin=(0, 0)); g = affinity.rotate(g, face, origin=(0, 0)); out.append(affinity.translate(g, C[0], C[1]))
    return out


def shoe_flat(A_):
    g = unary_union([cap((A_[0] - 2.6, 2.7), (A_[0] + 13.6, 2.4), 2.7, 2.4), cap((A_[0] - 0.6, 4.6), (A_[0] + 6.5, 3.6), 4.2, 2.9)])
    return smooth(g.intersection(box(-1e3, 0.0, 1e3, 1e3)), 1.6, 0.5)


def shoe_hang(A_, d):
    g = unary_union([cap(pol(A_, 3.6, d + 200), pol(A_, 14.0, d - 16), 2.7, 2.4), cap(pol(A_, 0.8, d + 90), pol(A_, 6.0, d + 8), 4.2, 2.9)])
    return smooth(g, 1.6, 0.5)


def person_seated(c, hip, seat_h, wrist, lean=6.0, hair='bob', stroke=1.05, feet='floor', key_top=KEY_TOP, hand=None, far_leg=True):
    """Draw the seated player. hip = the hip joint; wrist = where the wrist is (the hand is drawn from `hand`)."""
    B = BODY; H = hip
    S = pol(H, B['torso'], 90 - lean)                                   # shoulder
    E = two_link(S, wrist, B['upper_arm'], B['forearm'], side=-1)       # elbow: behind and below the line shoulder-wrist
    hang = feet != 'floor'
    if not hang:
        A = (H[0] + 35.0, B['ankle'])                                    # the near (right) foot, forward by the pedal (white paper between them)
        K = two_link(H, A, B['thigh'], B['shin'], side=+1)
        A2 = (H[0] + 25.5, B['ankle']); K2 = two_link(H, A2, B['thigh'], B['shin'], side=+1)
    else:                                                                # the stool is too high: the feet leave the floor
        K = pol(H, B['thigh'], -8); A = pol(K, B['shin'], -107)
        K2 = pol(H, B['thigh'], -10); A2 = pol(K2, B['shin'], -116)

    def leg(K_, A_, pelvis):
        parts = [cap(H, K_, 7.9, 6.2), cap(K_, A_, 5.8, 3.9)]
        if pelvis: parts.append(ellipse((H[0] - 0.8, seat_h + 8.2), 9.9, 8.8).intersection(box(-1e3, seat_h - 0.3, 1e3, 1e3)))
        g = smooth(unary_union(parts), 5.0, 1.2)
        return g, (shoe_hang(A_, -13.0 if pelvis else -18.0) if hang else shoe_flat(A_))

    if far_leg:
        g2, shoe2 = leg(K2, A2, False); c.shape(shoe2, fill=NAVY, stroke=NAVY, width=stroke * 0.6); c.shape(g2, width=stroke)
    return dict(S=S, E=E, K=K, A=A, H=H, K2=K2, A2=A2, hang=hang, leg=leg, wrist=wrist, hand=hand, lean=lean, hair=hair, stroke=stroke, key_top=key_top, seat_h=seat_h)


def join_arm(c, body, arm, S, r, width, clear=0.0):
    """An arm that grows out of the shirt (her 25 Dec 17:01: no shoulder pads, no hatching on the body): inside the
    circle of radius r round the shoulder S only the outline of shirt and arm together is drawn, so nothing sits on the
    shoulder like a ball; from there on the arm shows its own two edges."""
    R = disc(S, r); far = arm.difference(R)
    c.geomline(body.boundary.intersection(arm.buffer(clear)), stroke=WHITE, width=width * 1.6, cap=0)     # a chest line that runs just beside the arm would read as one thick line
    c.shape(far, stroke=None, width=0); c.geomline(arm.boundary.difference(R), stroke=NAVY, width=width, cap=1)
    U = unary_union([body, arm]); near = U.intersection(R)
    c.geomline(body.boundary.intersection(R), stroke=WHITE, width=width * 1.5, cap=0)
    c.shape(near, stroke=None, width=0); e = U.boundary.intersection(R.buffer(1.0)); e = e if isinstance(e, LineString) else linemerge(e)
    for ln in ([e] if isinstance(e, LineString) else list(getattr(e, 'geoms', []))):
        if ln.length > 2.0: c.geomline(ln, stroke=NAVY, width=width, cap=1)      # not the crumbs where the two outlines cross at the circle's edge


def cuff(c, arm, at, n, width):
    """The sleeve's edge: one line across the arm at `at`; n = the arm's direction."""
    c.geomline(LineString([pol(at, 40, n + 90), pol(at, 40, n - 90)]).intersection(arm), stroke=NAVY, width=width, cap=1)


def person_upper(c, j):
    """The rest of the player, drawn after the bench: shirt, neck, head, hair, the near leg, the near arm and hand."""
    B = BODY; H, S, E, lean, stroke, wrist, key_top = j['H'], j['S'], j['E'], j['lean'], j['stroke'], j['wrist'], j['key_top']
    up = 90 - lean
    Tl = B['torso']
    def Qs(u, v): return pol(pol(H, u, up), v, up - 90)                 # u along the spine from the hip, v towards the keys
    shirt = smooth(Polygon([Qs(1.0, -9.3), Qs(Tl - 9.0, -9.0), Qs(Tl + 2.4, -4.4), Qs(Tl + 2.4, 3.4), Qs(Tl - 9.0, 7.2), Qs(Tl * 0.56, 10.4), Qs(9.0, 9.3), Qs(1.0, 9.2)]), 0.0, 4.4)
    N1 = pol(pol(S, 10.6, up), 1.0, up - 90); neck = cap(pol(S, 1.0, up), N1, 4.7, 4.2)
    C = pol(pol(N1, 9.3, up), 1.5, up - 90)                              # centre of the head: over the shoulders
    head, hairg = head_shapes(C, 0.0, j['hair'])
    c.shape(neck, width=stroke)
    c.shape(shirt, width=stroke)
    c.shape(head, width=stroke)
    c.shape(hairg, fill=NAVY, stroke=NAVY, width=stroke * 0.6)
    g1, shoe1 = j['leg'](j['K'], j['A'], True); c.shape(shoe1, fill=NAVY, stroke=NAVY, width=stroke * 0.6); c.shape(g1, width=stroke)
    upper = cap(pol(S, 2.0, up + 180), E, 4.6, 4.1); fore = cap(E, wrist, 4.1, 3.0)
    arm = smooth(unary_union([upper, fore]), 2.4, 2.4)
    hd = j['hand']
    if hd is not None:
        a0 = ang(hd['W'], hd['MCP'])
        th0 = pol(hd['W'], 3.0, a0 - 40); th1 = pol(th0, 5.2, a0 - 36); th2 = (th1[0] + 3.2, key_top + 1.1)
        hand = smooth(unary_union([cap(wrist, hd['W'], 3.0, 2.9), cap(hd['W'], hd['MCP'], 2.9, 2.5), chain([hd['MCP'], hd['PIP'], hd['DIP'], hd['T']], [2.3, 1.75, 1.4, 1.15]), chain([th0, th1, th2], [2.0, 1.6, 1.15])]), 1.4, 0.5)
        arm = smooth(unary_union([arm, hand]), 1.2, 0.0)
    join_arm(c, shirt, arm, S, 7.0, stroke, clear=2.2)
    n = ang(E, wrist); cu = pol(wrist, 3.2, n + 180)                    # the cuff's edge, across the forearm
    keep = Polygon([pol(pol(cu, 40, n + 90), 200, n + 180), pol(pol(cu, 40, n - 90), 200, n + 180), pol(cu, 40, n - 90), pol(cu, 40, n + 90)])
    sleeve = smooth(unary_union([upper, fore, disc(S, 4.6)]), 2.4, 0.6).intersection(keep).intersection(arm.buffer(1.4) if hd is None else unary_union([arm, disc(S, 6.3)]).buffer(0.01))
    cuff(c, arm, cu, n, stroke)
    j['C'] = C; j['hatched'] = unary_union([shirt, sleeve])
    return j


def bench(c, x0, x1, seat_h, stroke=1.05):
    top = rrect(x0, seat_h - 6.0, x1, seat_h, 2.2)
    for x in (x0 + 4.5, x1 - 4.5):
        c.shape(Polygon([(x - 2.0, seat_h - 5.5), (x + 2.0, seat_h - 5.5), (x + 1.3, 0), (x - 1.3, 0)]), width=stroke)
    c.shape(top, width=stroke, hatch=dict(HATCH, angle=135))


def upright(c, xk, stroke=1.05, key_top=KEY_TOP, pedal=True):
    """An upright piano from the side; xk = the front edge of the keys. The keys are shown (the cheek is left out)."""
    xb = xk + 58.0                                                      # the back of the case
    body = Polygon([(xk + 17.0, 10.0), (xk + 17.0, 64.5), (xk + 15.5, 64.5), (xk + 15.5, key_top + 1.6), (xk + 17.5, key_top + 13.0), (xk + 17.5, 123.0), (xb, 123.0), (xb, 0.0), (xk + 4.0, 0.0), (xk + 4.0, 10.0)])
    c.shape(smooth(body, 0.0, 1.2), width=stroke)
    lid = rrect(xk + 14.5, 123.0, xb + 1.8, 126.6, 1.4); c.shape(lid, width=stroke)
    c.line([(xk + 17.5, 104.0), (xb, 104.0)], width=stroke * 0.55, opacity=0.55)          # the top door's lower edge
    c.line([(xk + 17.0, 12.0), (xb, 12.0)], width=stroke * 0.55, opacity=0.55)            # the plinth
    desk = Polygon([(xk + 17.5, key_top + 14.5), (xk + 13.2, key_top + 15.6), (xk + 13.2, key_top + 17.0), (xk + 17.5, key_top + 17.0)]); c.shape(desk, width=stroke * 0.9)
    leg = unary_union([box(xk + 1.6, 12.5, xk + 5.6, 62.0), rrect(xk + 0.6, 61.5, xk + 6.6, 64.5, 0.6), rrect(xk + 0.8, 10.0, xk + 6.4, 13.0, 0.6)])
    c.shape(leg, width=stroke)
    bed = rrect(xk - 1.2, 64.5, xk + 17.0, key_top - 2.5, 0.9); c.shape(bed, width=stroke, hatch=HATCH_WOOD)
    key = box(xk, key_top - 2.5, xk + 15.5, key_top); c.shape(key, width=stroke)
    blk = rrect(xk + 5.2, key_top, xk + 15.5, key_top + 1.3, 0.3); c.shape(blk, fill=NAVY, stroke=NAVY, width=stroke * 0.5)
    if pedal:
        ped = smooth(Polygon([(xk + 17.5, 8.2), (xk + 9.5, 6.6), (xk + 8.6, 5.6), (xk + 9.6, 4.8), (xk + 17.5, 5.6)]), 0.0, 0.5)
        c.shape(ped, width=stroke * 0.9)
    return xb


def posture_scene(c, seat_h=50.0, stroke=1.05, hair='bob', key_line=True, key_from=None, floor=True, floor_x=None, far_leg=True, feet=None, badges=None, badge_r=3.75, badge_size=8.0):
    """The whole picture: the key-level line, piano, bench, player and the floor. Origin: the floor under the hip."""
    xk = 50.0                                                            # front edge of the keys
    tip = (xk + 5.6, KEY_TOP + 1.15); hd = hand_side(tip)
    hip = (0.0, seat_h + BODY['hip_up'])
    xb = xk + 58.0
    if floor:
        fx = floor_x or (-34.0, xb + 6.0); c.line([(fx[0], -0.9), (fx[1], -0.9)], stroke=NAVY, width=stroke * 1.25, opacity=0.38, cap=1)
    upright(c, xk, stroke)
    feet = feet or ('floor' if seat_h <= 56 else 'hang')
    j = person_seated(c, hip, seat_h, hd['W'], hair=hair, stroke=stroke, hand=hd, feet=feet, far_leg=far_leg)
    # the stool: its front end 13 cm before the hip, unless the thigh slopes down so far that it would pass through the
    # seat there (a high stool with the feet on the floor): then the stool stands back until the thigh only rests on its
    # front corner, as it does on the stool of the right height (review 9)
    x1 = 13.0; Hj, Kj = j['H'], j['K']
    if Kj[1] < Hj[1] - 12.0:
        t = (Hj[1] - Kj[1]) / (Kj[0] - Hj[0]); under = lambda x: Hj[1] - x * t - 7.4 * math.hypot(1.0, t)      # the thigh's underside at x
        while x1 > 0.0 and under(x1) < seat_h - 1.9: x1 -= 0.25
    bench(c, x1 - 40.0, x1, seat_h, stroke)
    person_upper(c, j)
    if key_line:
        x0 = key_from if key_from is not None else -62.0
        c.line([(x0, KEY_TOP), (xk - 1.6, KEY_TOP)], stroke=CORAL, width=stroke * 1.0, dashes='[3 2.4] 0', cap=0)
    if badges:                                                          # the list's numbers, each in the clear beside what it names
        E, Wr, H, A = j['E'], j['wrist'], j['H'], j['A']
        back = pol(pol(H, BODY['torso'] * 0.60, 90 - j['lean']), 9.6 + badge_r + 2.4, 180 - j['lean'])
        at = {1: (mid(E, Wr, 0.56)[0], max(E[1], Wr[1]) + 4.6 + badge_r + 2.6),         # above the forearm
              2: E,                                                                     # on the elbow
              3: (x1 - 14.8, seat_h - 6.0 - badge_r - 2.4),                              # under the seat's front half
              4: (A[0] + 10.4, BODY['ankle'] + 4.0),                                     # just above the toes
              5: back}                                                                  # behind the back
        for n in badges:
            c.shape(disc(at[n], badge_r), fill=CORAL, stroke=WHITE, width=stroke * 0.9)
            c.text(at[n], str(n), size=badge_size, color=WHITE, font='B', align='M')
        j['badges'] = at
    return dict(j, xk=xk, xb=xb, bench=(x1 - 40.0, x1))


# ---------------------------------------------------------------- the two hands from above (finger numbers)
def hand_top(c, right=True, origin=(0.0, 0.0), stroke=1.05, numbers=True, num_r=1.02, cuff=True, nails=True, spread=1.0):
    """A hand seen from above, as you see your own on the keys: fingers away from you, the thumb towards the other
    hand. Built as the right hand and mirrored for the left. Returns the fingertips (1..5) in drawing units.
    The little-finger side runs from the fingertip to the sleeve in one line: no step at the knuckle, none at the
    wrist (her 25 Dec 10:20)."""
    sx = 1.0 if right else -1.0
    ox, oy = origin
    def M(p): return (ox + sx * p[0], oy + p[1])
    def Mg(g): return affinity.translate(affinity.scale(g, sx, 1.0, origin=(0, 0)), ox, oy)
    # knuckles (MCP), lengths, radii, directions (degrees from straight up, + = towards the little finger)
    F = {2: dict(m=(-2.95, 9.55), L=7.5, r0=0.98, r1=0.80, d=-13.0 * spread),
         3: dict(m=(-0.85, 10.2), L=8.5, r0=1.00, r1=0.82, d=-3.0 * spread),
         4: dict(m=(1.25, 9.8), L=7.9, r0=0.95, r1=0.78, d=8.0 * spread),
         5: dict(m=(3.15, 8.6), L=6.1, r0=0.84, r1=0.69, d=21.0 * spread)}
    fingers = {}; tips = {}; nailsg = []
    for k, f in F.items():
        m = f['m']; a = 90 - f['d']; t = pol(m, f['L'], a)
        fingers[k] = cap(pol(m, 0.6, a + 180), t, f['r0'], f['r1']); tips[k] = (M(t), a if right else 180 - a, f['r1'])
        nailsg.append((M(pol(t, 0.62, a + 180)), f['r1'] * 0.60, a if right else 180 - a))
    th = [(-2.7, 2.9), (-5.15, 5.45), (-6.98, 7.9), (-8.25, 10.25)]; thr = [1.9, 1.28, 1.03, 0.87]
    thumb = chain(th, thr); ta = ang(th[2], th[3]); tips[1] = (M(th[3]), ta if right else 180 - ta, thr[3])
    nailsg.append((M(pol(th[3], 0.62, ta + 180)), thr[3] * 0.60, ta if right else 180 - ta))
    # the outline of the palm and the arm, drawn as two smooth lines. The little-finger side: down the finger's own edge,
    # round the knuckle without a step, a slight swell along the palm, narrowing to the wrist, and on down the arm.
    ulnar = spline([(4.27, 9.46), (4.03, 8.6), (4.02, 7.5), (4.06, 6.3), (4.06, 5.1), (3.98, 3.8), (3.8, 2.5), (3.55, 1.2), (3.33, 0.0), (3.2, -1.3), (3.15, -2.8), (3.17, -6.0), (3.2, -10.0)])
    # the thumb side: up the arm, out round the ball of the thumb to the thumb's own outer edge
    # the thumb side: straight up the arm, then one round turn onto the thumb's own outer edge (an arc that touches both
    # lines, so no corner where they meet: review 11), and on along that edge, a hair inside it
    tdir = ang(th[0], th[1]) - math.degrees(math.asin((thr[0] - thr[1]) / dist(th[0], th[1]))); t0 = pol(th[0], thr[0], tdir + 90); ax = -3.2      # the thumb's outer edge (the line that touches its first two joints) and where it leaves the root
    ti = (ax, t0[1] + (ax - t0[0]) * math.tan(math.radians(tdir)))                          # where that edge's line meets the arm's
    turn = tdir - 90.0; d_ = 1.9; R_ = d_ / math.tan(math.radians(turn / 2)); cc = (ax - R_, ti[1] - d_)
    radial = [(ax, -10.0)] + [pol(cc, R_, a_ * turn / 12.0) for a_ in range(13)] + [pol(pol(ti, d_ + k_, tdir), 0.03, tdir - 90) for k_ in (0.7, 1.5)]
    inner = unary_union([disc(p_, r_) for p_, r_ in (((3.05, 4.4), 0.9), ((3.15, 8.6), 0.84), ((1.25, 9.8), 0.95), ((-0.85, 10.2), 1.0), ((-2.95, 9.55), 0.98), ((-3.3, 8.2), 0.65), ((-3.45, 3.3), 1.45), ((0.0, 0.0), 2.6))]).convex_hull
    base = unary_union([inner, Polygon(ulnar + radial + [(-2.7, 2.9), (-0.85, 9.0), (3.15, 8.6)]).buffer(0)])
    web = smooth(unary_union([thumb, base, fingers[2]]), 0.9, 0.0).intersection(box(-7.9, 4.4, -3.2, 9.6))      # the skin between thumb and finger 2: one round hollow
    a5 = 90 - F[5]['d']; m5 = F[5]['m']; q0 = pol(m5, 6.0, a5 + 180); q1 = pol(m5, 4.6, a5)
    outer5 = Polygon([q0, q1, pol(q1, 6.0, a5 - 90), pol(q0, 6.0, a5 - 90)])                                # outside the little finger's own line
    fil = smooth(unary_union([fingers[5], base]), 3.5, 0.0).intersection(outer5)                               # the finger's edge turns into the palm's in one curve
    g = smooth(unary_union(list(fingers.values()) + [base, thumb, web, fil]), 0.3, 0.25)
    g = Mg(g).intersection(box(ox - 40, oy - 3.8, ox + 40, oy + 40))
    c.shape(g, width=stroke)
    if cuff:
        cf = g.intersection(box(ox - 40, oy - 3.8, ox + 40, oy - 1.5))
        c.shape(cf, width=stroke, hatch=HATCH_SLEEVE if right else dict(HATCH_SLEEVE, angle=45))
    if nails:
        for (p, r, a) in nailsg:
            nl = smooth(cap(pol(p, 0.38, a + 180), pol(p, 0.34, a), r, r * 0.92), 0, 0)
            c.shape(nl, fill=None, width=stroke * 0.55, stroke_opacity=0.55)
    return tips


def finger_numbers(c, gap=11.0, stroke=1.05, labels=True, num_r=1.25, num_size=None, number_pos='tip'):
    """Both hands, thumbs towards each other, with the finger numbers. The origin is midway between the wrists."""
    out = {}
    for right in (False, True):
        o = (gap if right else -gap, 0.0)
        tips = hand_top(c, right=right, origin=o, stroke=stroke)
        for k, (t, a, r) in tips.items():
            p = pol(t, r + num_r + 0.55, a)
            c.shape(disc(p, num_r), fill=CORAL, stroke=None, width=0)
            c.text(p, str(k), size=num_size or num_r * c.s * 1.42, color=WHITE, font='B', align='M')
        out['R' if right else 'L'] = tips
    return out


# ---------------------------------------------------------------- the playing hand from the side, close up
POSES = {
    # directions in degrees (0 = towards the fallboard, 90 = up): palm (wrist to knuckle), then the three finger bones
    'round': dict(palm=17, f=(-20, -56, -82), fore=2, lift=0.0),
    'flat': dict(palm=-10, f=(-5, -7, -9), fore=5, lift=0.0),                  # the fingers lie along the key; the wrist is the highest point
    'caved': dict(palm=-15, f=(37, -55, -72), fore=2, lift=0.0),               # the forearm as level as the round hand's; the knuckle sags below the wrist and the finger joints (review 7, S1)
    'above': dict(palm=17, f=(-20, -56, -82), fore=2, lift=3.6),
}
HAND = dict(palm=8.6, bones=(4.5, 3.0, 2.3), r_w=2.05, r_k=1.5, r=(1.12, 1.0, 0.92))


def hand_close(c, pose='round', stroke=1.1, sleeve=True, fore_len=26.0, others=True, key=True, key_len=17.5, key_x0=-6.0, bed=True, level=True, level_x0=None, thumb=True, ball=None, sleeve_at=0.5, ball_front=False, cut=None, sleeve_from=3.2, thumb_dx=-4.4, ball_dashed=True):
    """The right hand from the thumb side, fingertips on a white key whose top is y = 0. Origin: where finger 2
    touches the key. The forearm runs out of the picture to the left (set the canvas clip). Returns the joints."""
    P = POSES[pose] if isinstance(pose, str) else pose; Hn = HAND
    def build(dx=0.0, scale=1.0):
        # backwards from the fingertip, so that the tip stands on the key whatever the pose
        T = (dx, Hn['r'][2] * scale * (0.92 if pose == 'flat' else 1.0) + P['lift'])
        DIP = pol(T, Hn['bones'][2] * scale, P['f'][2] + 180); PIP = pol(DIP, Hn['bones'][1] * scale, P['f'][1] + 180); MCP = pol(PIP, Hn['bones'][0] * scale, P['f'][0] + 180)
        return dict(T=T, DIP=DIP, PIP=PIP, MCP=MCP)
    j = build(); W = pol(j['MCP'], Hn['palm'], P['palm'] + 180); j['W'] = W
    EL = pol(W, fore_len, P['fore'] + 180); j['EL'] = EL
    # ---- behind: the key and its bed, the level line, then fingers 3 and 4 (a little further in)
    if key:
        if bed: c.shape(rrect(key_x0 - 3.2, -5.0, key_x0 + key_len + 1.6, -2.3, 0.3), width=stroke, hatch=HATCH_WOOD)
        c.shape(box(key_x0, -2.3, key_x0 + key_len, 0.0), width=stroke)
        c.shape(rrect(key_x0 + key_len * 0.56, 0.0, key_x0 + key_len, 1.25, 0.25), fill=NAVY, stroke=NAVY, width=stroke * 0.5)
    if level:
        x0 = level_x0 if level_x0 is not None else -60.0
        c.line([(x0, 0.0), (key_x0 - 0.9, 0.0)], stroke=CORAL, width=stroke * 0.95, dashes='[3 2.4] 0', cap=0)
    if others:
        for dx, sc in ((1.75, 1.0), (0.95, 1.04)):
            o = build(dx, sc)
            g = chain([o['MCP'], o['PIP'], o['DIP'], o['T']], [Hn['r_k'] * 0.82, Hn['r'][0], Hn['r'][1], Hn['r'][2]])
            c.shape(smooth(g, 0.8, 0.35), width=stroke)
    if ball is not None and not ball_front:                            # a ball under the palm: behind the thumb and finger 2, in front of the other fingers
        c.shape(disc(ball[0], ball[1]), fill=(0.984, 0.890, 0.855), stroke=CORAL, width=stroke * 0.95, dashes='[2.6 2.2] 0' if ball_dashed else None)
    # ---- the forearm, the hand and finger 2; the thumb lies in front, on its side, its tip on the key
    fore = cap(EL, W, 3.25, Hn['r_w'])
    palm = cap(W, j['MCP'], Hn['r_w'], Hn['r_k'])
    f2 = chain([j['MCP'], j['PIP'], j['DIP'], j['T']], [Hn['r_k'], Hn['r'][0], Hn['r'][1], Hn['r'][2]])
    body = smooth(unary_union([smooth(unary_union([fore, palm]), 3.0, 1.2), f2]), 1.5, 0.4)
    th = None
    if thumb:
        a0 = P['palm']
        t0 = pol(pol(W, 3.0, a0), 1.0, a0 - 90)
        if pose == 'flat':                                             # the thumb lies forward beside the fingers, in front of the palm's edge
            t0 = pol(pol(W, 2.2, a0), 0.7, a0 - 90); tip = (j['T'][0] - 5.6, 0.84); t1 = (mid(t0, tip, 0.52)[0], mid(t0, tip, 0.52)[1] + 0.2)
        elif pose == 'caved':                                           # a plain short thumb from under the sunk palm to the key
            t0 = pol(pol(W, 3.2, a0), 0.8, a0 - 90); tip = (j['T'][0] - 7.4, 0.84); t1 = mid(t0, tip, 0.5)
        else:                                                           # the thumb lies on its side: its last joint along the key
            tip = (j['T'][0] + thumb_dx, 0.86 + P['lift'])
            t1 = (tip[0] - 3.1, tip[1] + 1.25) if ball is None else (tip[0] - 1.9, tip[1] + 2.6)
        th = smooth(chain([t0, t1, tip], [1.3, 1.02, 0.8]), 0.9, 0.3)
        j['thumb'] = (t0, t1, tip)
    thumb_own = th is not None and pose == 'flat'                      # there the thumb lies along the hand: one line shows its upper edge
    whole = smooth(unary_union([body, th]), 0.6, 0.0) if th is not None else body
    if cut is not None:                                                # the forearm ends in a straight edge, `cut` cm from the wrist
        n = P['fore']; ce = pol(W, cut, n + 180)
        whole = whole.intersection(Polygon([pol(ce, 40, n + 90), pol(ce, 40, n - 90), pol(pol(ce, 40, n - 90), 90, n), pol(pol(ce, 40, n + 90), 90, n)]))
        j['cut'] = ce
    c.shape(whole, width=stroke)
    if thumb_own:
        edge = th.boundary.intersection(body.buffer(-0.45)).intersection(box(j['thumb'][0][0] + 1.6, -1e3, 1e3, 1e3))
        c.geomline(edge, width=stroke * 0.85)
    if sleeve:
        n = P['fore']; se = pol(W, sleeve_from if sleeve_from is not None else fore_len * sleeve_at, n + 180)
        cutter = Polygon([pol(pol(se, 30, n + 90), 60, n + 180), pol(pol(se, 30, n - 90), 60, n + 180), pol(se, 30, n - 90), pol(se, 30, n + 90)])
        c.shape(whole.intersection(cutter), width=stroke, hatch=HATCH_SLEEVE)
    if ball is not None and ball_front:                                # an imagined ball: seen through the hand
        c.shape(disc(ball[0], ball[1]), fill=(0.984, 0.890, 0.855), stroke=CORAL, width=stroke * 0.95, dashes='[2.6 2.2] 0', fill_opacity=0.72)
    j['whole'] = whole
    return j


def toy_car(c, p, a=0.0, s=1.0, stroke=0.9):
    """A little car that drives over the knuckle bridge; p = where its wheels stand, a = the slope there."""
    def R(q): return pol(pol(p, q[0] * s, a), q[1] * s, a + 90)
    bodyc = smooth(Polygon([R((-2.5, 0.9)), R((2.5, 0.9)), R((2.5, 1.9)), R((1.1, 2.0)), R((0.6, 3.0)), R((-1.1, 3.0)), R((-1.5, 2.0)), R((-2.5, 1.9))]), 0.0, 0.3 * s)
    c.shape(bodyc, fill=CORAL, stroke=CORAL, width=stroke * 0.5)
    for x in (-1.45, 1.45): c.shape(disc(R((x, 0.72)), 0.72 * s), fill=NAVY, stroke=NAVY, width=stroke * 0.4)


def balloon(c, tie, top, r=2.6, stroke=0.9):
    """A balloon whose string is tied at `tie` (on the wrist); its body is centred at `top`."""
    c.line([tie, (tie[0] + 0.5, (tie[1] + top[1]) / 2), (top[0], top[1] - r * 1.12)], width=stroke * 0.75)
    c.shape(ellipse(top, r * 0.86, r * 1.05), fill=CORAL, stroke=CORAL, width=stroke * 0.5)
    c.shape(Polygon([(top[0], top[1] - r * 1.0), (top[0] - 0.42, top[1] - r * 1.3), (top[0] + 0.42, top[1] - r * 1.3)]), fill=CORAL, stroke=CORAL, width=stroke * 0.4)


# ---------------------------------------------------------------- the small standing figures and the arm glide
def zigzag(c, p, s=1.0, color=CORAL, width=0.9, n=3):
    """A small shake mark: a zig-zag that runs down from p."""
    pts = [(p[0] + (1.25 if i % 2 else -1.25) * s, p[1] - i * 1.6 * s) for i in range(n + 1)]
    c.line(pts, stroke=color, width=width)


def arc_arrow(c, centre, r, a0, a1, color=CORAL, width=1.0, head=3.0, both=True):
    """A curved arrow along a circle round `centre`, from angle a0 to a1 (degrees); a head at a1, and at a0 too if both."""
    n = max(8, int(abs(a1 - a0) / 4)); pts = [pol(centre, r, a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    c.line(pts, stroke=color, width=width)
    def tip(p, q):                                                      # a head at q, coming from p
        a = ang(p, q); b_ = pol(q, head, a + 180)
        c.shape(Polygon([pol(q, head * 0.25, a), pol(b_, head * 0.5, a + 90), pol(b_, head * 0.5, a - 90)]), fill=color, stroke=color, width=width * 0.4)
    tip(pts[-2], pts[-1])
    if both: tip(pts[1], pts[0])


def person_ragdoll(c, stroke=0.8, shake=True, head=1.1):
    """Warm-up 1: flopped forward from the hips like a rag doll: the back curves down, the head hangs between the
    hanging arms, the knees are soft. Origin: the floor under the heels."""
    B = BODY
    A = (0.0, B['ankle']); K = (9.5, A[1] + B['shin'] - 3.0); H = (-8.5, K[1] + B['thigh'] - 6.5)      # the knees give
    P1 = pol(H, 21.0, 8); S = pol(P1, B['torso'] - 21.0, -30)           # the back in two parts: out, then down
    N1 = pol(S, 8.5, -66); C = pol(N1, 9.6 * head, -76)
    def arm_at(S_, a1, a2):
        E = pol(S_, B['upper_arm'], a1); Wr = pol(E, B['forearm'], a2); Hd = pol(Wr, 8.0, a2)
        return E, Wr, Hd, smooth(unary_union([cap(S_, E, 5.4, 4.4), cap(E, Wr, 4.4, 3.0)]), 2.2, 1.0), cap(Wr, Hd, 3.0, 2.5)
    # behind: the far arm, hanging a little further forward
    E2, W2, H2, far, farh = arm_at((S[0] + 6.5, S[1] + 1.0), -80, -86)
    c.shape(smooth(unary_union([far, farh]), 1.4, 0.6), width=stroke); c.shape(far.intersection(Polygon([pol(pol(W2, 3.2, 94), 30, 4), pol(pol(W2, 3.2, 94), 30, 184), pol(pol(W2, 90, 94), 30, 184), pol(pol(W2, 90, 94), 30, 4)])), width=stroke, hatch=HATCH_SLEEVE)
    c.shape(shoe_flat(A), fill=NAVY, stroke=NAVY, width=stroke * 0.6)
    leg = smooth(unary_union([cap(H, K, 8.0, 6.0), cap(K, A, 5.7, 3.9), disc((H[0] - 0.8, H[1] + 0.2), 9.4)]), 4.0, 1.2)
    shirt = smooth(unary_union([cap(pol(H, 5.0, -4), P1, 9.4, 10.4), cap(P1, pol(S, 1.5, 128), 10.4, 8.6)]), 6.0, 2.0)
    hd, hairg = head_shapes(C, -166, scale=head)                       # the face looks back at the knees
    c.shape(cap(S, N1, 4.6, 4.2), width=stroke)
    c.shape(hd, width=stroke); c.shape(hairg, fill=NAVY, stroke=NAVY, width=stroke * 0.6)
    c.shape(shirt, width=stroke, hatch=HATCH)
    c.shape(leg, width=stroke)
    E, Wr, Hd, arm, hand = arm_at((S[0] - 1.0, S[1]), -97, -92)
    c.shape(smooth(unary_union([arm, hand]), 1.4, 0.6), width=stroke)
    c.shape(smooth(unary_union([arm, disc((S[0] - 1.0, S[1]), 6.0)]), 2.0, 0.6).intersection(Polygon([pol(pol(Wr, 3.2, 88), 30, -2), pol(pol(Wr, 3.2, 88), 30, 178), pol(pol(Wr, 90, 88), 30, 178), pol(pol(Wr, 90, 88), 30, -2)])), width=stroke, hatch=HATCH_SLEEVE)
    if shake:
        zigzag(c, (W2[0] + 13.0, W2[1] + 12.0), s=4.6, width=stroke * 1.45); zigzag(c, (W2[0] + 25.5, W2[1] + 17.0), s=4.6, width=stroke * 1.45)     # both in the clear, in front of the hands
    return dict(hand=Hd, H=H, S=S, C=C)


def bird(c, p, s=1.0, stroke=0.9):
    """A far-off bird: two wings that meet in a dip."""
    for sx in (-1, 1):
        P0, P1, P2 = (p[0], p[1]), (p[0] + sx * 2.6 * s, p[1] + 3.4 * s), (p[0] + sx * 6.2 * s, p[1] + 0.9 * s)
        pts = [((1 - t) ** 2 * P0[0] + 2 * t * (1 - t) * P1[0] + t * t * P2[0], (1 - t) ** 2 * P0[1] + 2 * t * (1 - t) * P1[1] + t * t * P2[1]) for t in [i / 10 for i in range(11)]]
        c.line(pts, width=stroke)


def person_front(c, stroke=0.8, arrows=True, head=1.1):
    """Warm-up 2: seen from the front, the elbows floated out like wings: clear of the body, the forearms hanging.
    Origin: the floor between the feet."""
    hip_y = BODY['ankle'] + BODY['shin'] + BODY['thigh'] - 2.0; sh_y = hip_y + BODY['torso'] - 2.0
    for sx in (-1, 1):
        c.shape(ellipse((sx * 9.6, 3.3), 6.4, 3.3, 0), fill=NAVY, stroke=NAVY, width=stroke * 0.6)
    legs = smooth(unary_union([cap((-8.0, hip_y - 2), (-8.6, 9.0), 7.6, 4.2), cap((8.0, hip_y - 2), (8.6, 9.0), 7.6, 4.2), rrect(-15.2, hip_y - 6, 15.2, hip_y + 7, 5.0)]), 1.2, 1.0)
    c.shape(legs, width=stroke)
    shirt = smooth(Polygon([(-17.5, sh_y + 2.5), (17.5, sh_y + 2.5), (15.0, hip_y + 16), (15.6, hip_y + 4.5), (-15.6, hip_y + 4.5), (-15.0, hip_y + 16)]), 0.0, 4.2)
    c.shape(cap((0, sh_y + 1), (0, sh_y + 9.5), 4.6, 4.3), width=stroke)
    c.shape(shirt, width=stroke, hatch=HATCH)
    Cc = (0.0, sh_y + 8.0 + 11.5 * head)
    face = affinity.scale(ellipse(Cc, 10.4, 12.2), head, head, origin=Cc)
    hair = smooth(ellipse((0, Cc[1] + 1.2), 12.0, 13.6).intersection(box(-40, Cc[1] - 9.5, 40, Cc[1] + 40)).difference(unary_union([ellipse((0, Cc[1] - 3.6), 7.9, 10.2), box(-6.6, Cc[1] - 30, 6.6, Cc[1] - 4)])), 0.6, 0.9)
    hair = affinity.scale(hair, head, head, origin=Cc)
    c.shape(face, width=stroke); c.shape(hair, fill=NAVY, stroke=NAVY, width=stroke * 0.6)
    out = {}
    for sx in (-1, 1):
        S = (sx * 16.4, sh_y - 1.5); E = pol(S, BODY['upper_arm'] - 4.0, -90 + sx * 52); Wr = pol(E, BODY['forearm'] - 3.0, -90 - sx * 14); Hd = pol(Wr, 7.0, -90 - sx * 10)
        arm = smooth(unary_union([cap(S, E, 5.2, 4.3), cap(E, Wr, 4.3, 3.0)]), 2.2, 1.2); hand = cap(Wr, Hd, 3.0, 2.5)
        c.shape(smooth(unary_union([arm, hand]), 1.4, 0.6), width=stroke)
        n = ang(E, Wr); cu = pol(Wr, 3.2, n + 180)
        keep = Polygon([pol(pol(cu, 40, n + 90), 200, n + 180), pol(pol(cu, 40, n - 90), 200, n + 180), pol(cu, 40, n - 90), pol(cu, 40, n + 90)])
        c.shape(smooth(unary_union([arm, disc(S, 5.9)]), 2.0, 0.6).intersection(keep), width=stroke, hatch=HATCH_SLEEVE if sx > 0 else dict(HATCH_SLEEVE, angle=45))
        if arrows:                                                      # out like wings, then back: a curved arrow outside each elbow
            a_el = ang(S, E); r = dist(S, E) + 14.0
            arc_arrow(c, S, r + 2.0, a_el - sx * 13, a_el + sx * 30, width=stroke * 1.35, head=7.5, both=True)
        out[sx] = dict(S=S, E=E, W=Wr)
    out['top'] = Cc[1] + 14.0 * head
    return out


def shake_ticks(c, at, r0=5.0, step=4.2, n=2, facing=0.0, half=34.0, width=1.1):
    """Movement marks beside a hand: n short arcs, one outside the other, centred on the hand, opening away from it."""
    for i in range(n):
        r = r0 + i * step
        c.line([pol(at, r, facing + a_) for a_ in range(int(-half), int(half) + 1, 4)], stroke=CORAL, width=width, cap=1)


def ragdoll_seated(c, stroke=0.8, seat_h=50.0, shake=True, head=1.1):
    """Warm-up 1, on the stool (her 25 Dec 10:20): flopped forward from the hips like a rag doll: the back one arc
    over the thighs, the head hanging in front of the knees, the feet a little back, both arms hanging heavy in front
    of the shins. Each hand ends in white: clear of the shin, of the other hand, of the shoes and of the marks
    (reviews 9 and 10: a hand that touches a shoe or a shin reads as a leg). Origin: the floor under the hips; the
    stool is the player's own, a little further back."""
    B = BODY
    H = (0.0, seat_h + B['hip_up'])
    A = (H[0] + 21.0, B['ankle']); K = two_link(H, A, B['thigh'], B['shin'], side=+1)        # the feet back under the knees
    A2 = (H[0] + 15.0, B['ankle']); K2 = two_link(H, A2, B['thigh'], B['shin'], side=+1)
    T1 = pol(H, 11.9, 68); T2 = pol(T1, 11.9, 46); T3 = pol(T2, 11.9, 22); S = pol(T3, 11.9, 0)     # the back: one arc
    N1 = pol(S, 8.0, -20); C = pol(N1, 11.6 * head, -44)
    def leg(K_, A_, pelvis):
        parts = [cap(H, K_, 8.2, 6.2), cap(K_, A_, 5.9, 4.0)]
        if pelvis: parts.append(ellipse((H[0] - 0.8, seat_h + 8.2), 9.9, 8.8, 0))
        return smooth(unary_union(parts), 4.0, 1.2)
    def arm_at(S_, a1, a2):
        E = pol(S_, B['upper_arm'], a1); Wr = pol(E, B['forearm'], a2); Hd = pol(Wr, 8.0, a2)
        return E, Wr, Hd, smooth(unary_union([cap(S_, E, 5.4, 4.4), cap(E, Wr, 4.4, 3.0)]), 2.2, 1.0), cap(Wr, Hd, 3.0, 2.5)
    def sleeve(arm, S_, Wr, a2):
        q = pol(Wr, 3.2, a2 + 180)
        keep = Polygon([pol(q, 30, a2 + 90), pol(q, 30, a2 - 90), pol(pol(q, 90, a2 + 180), 30, a2 - 90), pol(pol(q, 90, a2 + 180), 30, a2 + 90)])
        return smooth(unary_union([arm, disc(S_, 6.0)]), 2.0, 0.6).intersection(keep)
    # behind: the far leg, the stool, the far arm (it swings a little further forward than the near one)
    c.shape(shoe_flat(A2), fill=NAVY, stroke=NAVY, width=stroke * 0.6); c.shape(leg(K2, A2, False), width=stroke)
    bench(c, -33.0, 7.0, seat_h, stroke)
    S1 = (S[0] + 3.5, S[1] - 1.0)
    S2 = (S1[0] + 1.5, S1[1] - 0.3); E2, W2, H2, far, farh = arm_at(S2, -72, -71)
    c.shape(smooth(unary_union([far, farh]), 1.4, 0.6), width=stroke); c.shape(sleeve(far, S2, W2, -71), width=stroke, hatch=HATCH_SLEEVE)
    c.shape(shoe_flat(A), fill=NAVY, stroke=NAVY, width=stroke * 0.6); c.shape(leg(K, A, True), width=stroke)
    hd, hairg = head_shapes(C, -97, scale=head)                         # the face looks down at the floor
    c.shape(cap(S, N1, 4.6, 4.2), width=stroke)
    c.shape(hd, width=stroke); c.shape(hairg, fill=NAVY, stroke=NAVY, width=stroke * 0.6)
    shirt = smooth(chain([pol(H, 4.0, 68), T1, T2, T3, pol(S, 1.0, 180)], [9.4, 10.2, 10.3, 9.8, 8.6]), 6.0, 2.0)
    c.shape(shirt, width=stroke, hatch=HATCH)
    E, Wr, Hd, arm, hand = arm_at(S1, -84, -83)
    c.shape(smooth(unary_union([arm, hand]), 1.4, 0.6), width=stroke); c.shape(sleeve(arm, S1, Wr, -83), width=stroke, hatch=HATCH_SLEEVE)
    if shake:                                                           # in front of the front hand, clear of it and of the floor
        shake_ticks(c, (H2[0], H2[1] + 1.0), r0=10.0, step=5.2, n=2, facing=4.0, half=30.0, width=stroke * 1.45)
    return dict(hand=Hd, hand2=H2, H=H, S=S, C=C, K=K, A=A, A2=A2)


def armswing_seated(c, stroke=0.85, seat_h=50.0, solid=-90, ghosts=(-41, -127)):
    """Warm-up 1 (her 25 Dec 16:36: "이거 그냥 앉아있는 상태에서 허리랑 고개 숙이지 않고 ㅎㅎ 팔의 회전축만 느끼도록"; 16:37:
    forward and back, not a full circle): the player sits tall on the stool, back and head upright; the arm hangs
    straight and swings from the shoulder. The coral dot is the axis, the dashed arms are the two ends of the swing.
    Origin: the floor under the hips. Replaces ragdoll_seated, which stays in the file, unused."""
    B=BODY; H=(0.0,seat_h+B['hip_up'])
    j=person_seated(c,H,seat_h,(30,80),lean=1.0,stroke=stroke)
    bench(c,-27,13,seat_h,stroke)
    up=89.0; S=j['S']; Tl=B['torso']
    def Qs(u,v): return pol(pol(H,u,up),v,up-90)
    shirt=smooth(Polygon([Qs(1,-9.3),Qs(Tl-9,-9.0),Qs(Tl+2.4,-4.4),Qs(Tl+2.4,3.8),Qs(Tl-9,8.8),Qs(Tl*.56,10.4),Qs(9,9.3),Qs(1,9.2)]),0,4.4)
    N1=pol(S,10.6,up); C=pol(pol(N1,9.3,up),1.5,up-90)
    head,hair=head_shapes(C,0.0)
    P=pol(S,2.0,-90)
    def arm(a):
        E=pol(P,B['upper_arm'],a); W=pol(E,B['forearm'],a+3); D=pol(W,8,a+3)
        return E,W,D,smooth(unary_union([cap(P,E,4.6,4.0),cap(E,W,4.0,3.0),cap(W,D,3.0,2.5)]),1.6,.8)
    for a in ghosts:
        g=arm(a)[3]
        c.shape(g,stroke=WHITE,width=stroke*1.6)                       # drawn before the body, so the back and the shoulder stay whole
        c.line(list(g.exterior.coords),stroke=NAVY,width=stroke*.8,dashes='[2 1.6] 0',opacity=.7)
    c.shape(cap(pol(S,1,up),N1,4.7,4.2),width=stroke); c.shape(shirt,width=stroke)
    c.shape(head,width=stroke); c.shape(hair,fill=NAVY,stroke=NAVY,width=stroke*.6)
    g,sh=j['leg'](j['K'],j['A'],True); c.shape(sh,fill=NAVY,stroke=NAVY,width=stroke*.6); c.shape(g,width=stroke)
    E,W,D,g=arm(solid); join_arm(c,shirt,g,S,7.0,stroke)
    q=pol(W,8.5,solid+183); n=solid+3
    cuff(c,g,q,n,stroke)
    c.shape(disc(P,3.7),fill=CORAL,stroke=WHITE,width=stroke*1.0)
    c.line([pol(P,75.5,a) for a in range(-124,-43,3)],stroke=WHITE,width=stroke*5.0,cap=0)      # the arrow in the clear: the stool and the legs break around it
    arc_arrow(c,P,75.5,-127,-41,width=stroke*1.35,head=7.0,both=True)
    return j


def wings_seated(c, stroke=0.8, seat_h=50.0, arrows=True, head=1.1):
    """Warm-up 2, on the stool, seen from the front (her 25 Dec 10:20): the elbows floated out like wings, clear of
    the body, each hand resting on its knee (reviews 9 to 11: hanging hands ended at the stool's
    corners and read as holding it; lifting the elbows to clear them made the movement too big; hands at the top of
    the thighs read as arms akimbo). The stool is wider than the player, so both ends of the seat show; the knees
    come towards you, the shins hang down to feet flat on the floor. Origin: the floor between the feet."""
    hip_y = seat_h + 9.0; sh_y = hip_y + BODY['torso'] - 2.0
    # the stool: the seat's long side, a leg at each end
    for sx in (-1, 1):
        x = sx * 26.5
        c.shape(Polygon([(x - 2.0, seat_h - 5.5), (x + 2.0, seat_h - 5.5), (x + 1.3, 0), (x - 1.3, 0)]), width=stroke)
    c.shape(rrect(-31.0, seat_h - 6.0, 31.0, seat_h, 2.2), width=stroke, hatch=dict(HATCH, angle=135))
    for sx in (-1, 1):
        c.shape(ellipse((sx * 10.4, 3.3), 6.2, 3.3, 0), fill=NAVY, stroke=NAVY, width=stroke * 0.6)
    # the lap on the seat, and in front of it the two knees with their shins
    lap = rrect(-17.0, seat_h - 0.4, 17.0, seat_h + 15.0, 6.5)
    c.shape(lap, width=stroke)
    shirt = smooth(Polygon([(-5.0, sh_y + 3.6), (5.0, sh_y + 3.6), (15.0, sh_y - 0.6), (14.2, hip_y + 16), (15.6, hip_y + 3.0), (-15.6, hip_y + 3.0), (-14.2, hip_y + 16), (-15.0, sh_y - 0.6)]), 0.0, 4.2)
    c.shape(cap((0, sh_y + 1), (0, sh_y + 9.5), 4.6, 4.3), width=stroke)
    c.shape(shirt, width=stroke)
    for sx in (-1, 1):
        knee = smooth(unary_union([rrect(sx * 10.2 - 7.2, seat_h - 2.6, sx * 10.2 + 7.2, seat_h + 12.6, 6.4), cap((sx * 10.3, seat_h + 2.0), (sx * 10.4, 9.0), 6.2, 4.1)]), 3.0, 1.0)
        c.shape(knee, width=stroke)
    Cc = (0.0, sh_y + 8.0 + 11.5 * head)
    face = affinity.scale(ellipse(Cc, 10.4, 12.2), head, head, origin=Cc)
    hair = smooth(ellipse((0, Cc[1] + 1.2), 12.0, 13.6).intersection(box(-40, Cc[1] - 9.5, 40, Cc[1] + 40)).difference(unary_union([ellipse((0, Cc[1] - 3.6), 7.9, 10.2), box(-6.6, Cc[1] - 30, 6.6, Cc[1] - 4)])), 0.6, 0.9)
    hair = affinity.scale(hair, head, head, origin=Cc)
    c.shape(face, width=stroke); c.shape(hair, fill=NAVY, stroke=NAVY, width=stroke * 0.6)
    out = {}
    for sx in (-1, 1):                                                  # the elbows out like wings, each hand resting on its knee
        S = (sx * 13.2, sh_y - 4.4); E = pol(S, BODY['upper_arm'] - 4.0, -90 + sx * 34)
        Wr = (sx * 12.3, seat_h + 13.2); Hd = (sx * 10.9, seat_h + 5.6); n = ang(E, Wr)                # the hand lies over the knee, fingers down
        arm = smooth(unary_union([cap(S, E, 4.5, 4.0), cap(E, Wr, 4.0, 3.0)]), 2.2, 1.2); hand = cap(Wr, Hd, 3.0, 2.6)
        whole = smooth(unary_union([arm, hand]), 1.4, 0.6); join_arm(c, shirt, whole, S, 6.4, stroke)
        cu = pol(Wr, 3.2, n + 180)
        cuff(c, whole, cu, n, stroke)
        if arrows:                                                      # out like wings, then back: a curved arrow outside each elbow
            a_el = ang(S, E); r = dist(S, E) + 16.0
            arc_arrow(c, S, r, a_el - sx * 13, a_el + sx * 30, width=stroke * 1.35, head=7.5, both=True)
        out[sx] = dict(S=S, E=E, W=Wr, hand=Hd)
    out['top'] = Cc[1] + 14.0 * head
    return out


def keyboard_top(c, x0, y0, n_white=14, kw=5.2, depth=17.0, stroke=0.8, start='C'):
    """A strip of keys seen from above: the front edge is y0, the keys run up to y0 + depth."""
    names = 'CDEFGAB'; i0 = names.index(start)
    c.shape(box(x0, y0, x0 + n_white * kw, y0 + depth), width=stroke)
    for i in range(1, n_white): c.line([(x0 + i * kw, y0), (x0 + i * kw, y0 + depth)], width=stroke * 0.7)
    for i in range(n_white - 1):
        if names[(i0 + i) % 7] in 'CDFGA':
            c.shape(rrect(x0 + (i + 1) * kw - kw * 0.29, y0 + depth * 0.40, x0 + (i + 1) * kw + kw * 0.29, y0 + depth, 0.25), fill=NAVY, stroke=NAVY, width=stroke * 0.4)


def mini_hand(c, p, a=90.0, s=1.0, stroke=0.8, fill=WHITE, dashed=False, left=False):
    """A small round hand seen from above (for the arm glide): the wrist at p, the fingers pointing in direction a."""
    parts = [disc(pol(p, 3.6 * s, a), 3.5 * s)]
    for off, L in ((-2.5, 6.6), (-0.9, 7.6), (0.8, 7.3), (2.4, 6.2)):
        b = pol(pol(p, 3.0 * s, a), off * s, a - 90); parts.append(cap(b, pol(b, L * s * 0.62, a), 1.05 * s, 0.95 * s))
    q = -1 if left else 1
    t0 = pol(pol(p, 2.4 * s, a), 3.2 * s, a + 90 * q); parts.append(cap(t0, pol(t0, 3.6 * s, a + 35 * q), 1.2 * s, 1.0 * s))
    g = smooth(unary_union(parts), 0.5 * s, 0.25 * s)
    c.shape(g, width=stroke, fill=fill, dashes='[2 1.8] 0' if dashed else None, stroke_opacity=0.75 if dashed else 1.0)
    return g


def arm_glide(c, stroke=0.8, kw=2.9, n_white=29):
    """Warm-up 3, seen from above: the whole arm skates along the keys and the elbow leads. Origin: the player's spine.
    Both arms are the same two lengths and lie over the shoulders, so each is seen whole: shoulder, elbow, hand. The
    right arm is drawn where it starts (dashed) and where it has skated to; a ring marks its elbow."""
    x0 = -n_white * kw / 2; ky = 36.0; L1, L2 = 20.0, 22.0
    keyboard_top(c, x0, ky, n_white=n_white, kw=kw, depth=11.5, stroke=stroke, start='C')
    shirt = ellipse((0.0, 0.0), 17.5, 9.0); c.shape(shirt, width=stroke)
    def arm(S, Wr, side, dashed=False):
        E = two_link(S, Wr, L1, L2, side=side)
        g = smooth(unary_union([cap(S, E, 4.6, 4.0), cap(E, Wr, 4.0, 2.9)]), 2.0, 1.6)
        if dashed: c.shape(g, fill=None, width=stroke, dashes='[2 1.8] 0', stroke_opacity=0.75)
        else:
            join_arm(c, shirt, g, S, 7.5, stroke)
            n = ang(E, Wr); cu = pol(Wr, 3.0, n + 180)
            cuff(c, g, cu, n, stroke)
        return E
    wy = ky - 4.6
    SL, WL = (-12.5, 0.5), (-15.0, wy); SR = (12.5, 0.5); W0, W1 = (10.5, wy), (31.5, wy)
    arm(SR, W0, -1, dashed=True); mini_hand(c, W0, 90, stroke=stroke, fill=None, dashed=True)
    arm(SL, WL, +1); mini_hand(c, WL, 90, stroke=stroke, left=True)
    E1 = arm(SR, W1, -1); mini_hand(c, W1, 90, stroke=stroke)
    c.shape(disc((0.0, 1.6), 8.6), fill=NAVY, stroke=NAVY, width=stroke * 0.6)
    c.shape(disc(E1, 2.5), fill=WHITE, stroke=CORAL, width=stroke * 1.5)
    ya = ky + 11.5 + 5.0
    c.arrow((W0[0], ya), (W1[0], ya), width=stroke * 1.3, head=4.2)
    return dict(E=E1, W0=W0, W1=W1, ky=ky, x0=x0, top=ya + 2.5)
