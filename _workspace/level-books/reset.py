#!/usr/bin/env python3
"""Move and scale parts of a finished page (Library window 2, 25 Dec 2026).

objects(page) reads the page's content stream into tokens and lists every thing it paints (a path with its paint operator, a text
block BT..ET, a picture) with its box on the page. place(page, objs, f) writes the stream again; f(obj) gives None (leave it), 'cut'
(take it out) or (scale, x0, y0, x1, y1), or two scales, across and down, in front: the point (x0, y0) goes to (x1, y1) and everything about it grows by scale. Fonts, glyphs,
colours and order stay as they were, so a page set again carries exactly the same words and drawings."""
import re
import pymupdf as fitz

TOK = re.compile(rb"\((?:\\.|[^\\()]|\((?:\\.|[^\\()])*\))*\)|<<|>>|<[0-9A-Fa-f\s]*>|[\[\]]|/[^\s/\[\]()<>]*|[^\s/\[\]()<>]+", re.S)
NUM = re.compile(rb'^[+-]?(\d+\.?\d*|\.\d+)$')
PAINT = {b'S', b's', b'f', b'F', b'f*', b'B', b'B*', b'b', b'b*'}
PATH = {b'm', b'l', b'c', b'v', b'y', b'h', b're'}


def mul(a, b):
    return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3], a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3], a[4]*b[0]+a[5]*b[2]+b[4], a[4]*b[1]+a[5]*b[3]+b[5])


def inv(m):
    d = m[0]*m[3]-m[1]*m[2]; return (m[3]/d, -m[1]/d, -m[2]/d, m[0]/d, (m[2]*m[5]-m[3]*m[4])/d, (m[1]*m[4]-m[0]*m[5])/d)


def objects(page):
    page.clean_contents(); src = page.read_contents(); H = page.rect.height; assert b' ID ' not in src or b'BI ' not in src
    low = [0]; O, st, ctm, args, start = [], [], (1, 0, 0, 1, 0, 0), [], None; pts, tm, lm, cur, bt, clip = [], None, None, None, None, False
    def since(): v = low[0]; low[0] = len(st); return v                # the lowest q depth since the last object: which clips are over
    P = lambda x, y, m: (x*m[0]+y*m[2]+m[4], H-(x*m[1]+y*m[3]+m[5]))
    for t in TOK.finditer(src):
        w = t.group(0)
        if NUM.match(w) or w[:1] in b'(<[]>/' or w in (b'true', b'false', b'null'):
            if start is None: start = t.start()
            if NUM.match(w): args.append(float(w))
            continue
        a, s0 = args, t.start() if start is None else start; args, start = [], None
        if w == b'q': st.append(ctm)
        elif w == b'Q': ctm = st.pop(); low[0] = min(low[0], len(st))
        elif w == b'cm': ctm = mul(tuple(a[-6:]), ctm)
        elif w in PATH:
            if cur is None: cur = s0
            if w == b're':
                x, y, ww, h = a[-4:]; pts += [P(*q, ctm) for q in ((x, y), (x+ww, y), (x, y+h), (x+ww, y+h))]
            else: pts += [P(a[i], a[i+1], ctm) for i in range(0, len(a)-1, 2)]
        elif w in (b'W', b'W*'): clip = True
        elif w in PAINT or w == b'n':
            if pts: O.append(dict(d=len(st), low=since(), kind='clip' if clip else 'path', op=w.decode(), a=cur, b=t.end(), ctm=ctm, box=(min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)), n=len(pts)))
            pts, cur, clip = [], None, False
        elif w == b'BT': bt, tm, pts = t.start(), (1, 0, 0, 1, 0, 0), []
        elif w == b'Tm': tm = tuple(a[-6:]); pts.append(P(tm[4], tm[5], ctm))
        elif w in (b'Td', b'TD') and bt is not None: tm = mul((1, 0, 0, 1, a[-2], a[-1]), tm); pts.append(P(tm[4], tm[5], ctm))
        elif w == b'ET':
            O.append(dict(d=len(st), low=since(), kind='text', op='T', a=bt, b=t.end(), ctm=ctm, box=(min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)), n=len(pts))); pts, bt = [], None
        elif w == b'Do':
            q = [P(x, y, ctm) for x in (0, 1) for y in (0, 1)]; O.append(dict(d=len(st), low=since(), kind='do', op='Do', a=s0, b=t.end(), ctm=ctm, box=(min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)), n=4))
    assert not st; return src, O


def place(page, src, O, f):
    H, out, at = page.rect.height, [], 0
    for o in O:
        r = f(o); out.append(src[at:o['a']]); at = o['b']; body = src[o['a']:o['b']]
        if r == 'cut': continue
        if r is None: out.append(body); continue
        r = r if len(r) == 6 else (r[0],) + tuple(r); g, h, x0, y0, x1, y1 = r; T = (g, 0, 0, h, x1-g*x0, (H-y1)-h*(H-y0)); m = mul(mul(o['ctm'], T), inv(o['ctm'])); cm = b' '.join(b'%.6f' % v for v in m)
        out.append(cm + b' cm ' + body if o['kind'] == 'clip' else b'q ' + cm + b' cm ' + body + b' Q')
        if o['kind'] == 'clip': out.append(b' ' + b' '.join(b'%.6f' % v for v in inv(m)) + b' cm')
    out.append(src[at:]); xs = page.get_contents(); page.parent.update_stream(xs[0], b''.join(out)); assert len(xs) == 1
    page.clean_contents()                                  # the rounding a later redaction would do is done here


def flatten(page):
    """A page whose body is one form (the pages drawn smaller in one piece): the form's own content set into the page, its fonts and
    states under new names, so that objects() sees every thing in it. The page looks the same."""
    doc = page.parent; page.clean_contents(); src = page.read_contents(); X = [x for x in page.get_xobjects() if x[2] == 0]
    for xref, name, *_ in X:
        body = doc.xref_stream(xref); keys = {}
        for kind in ('ExtGState', 'Font', 'XObject', 'Pattern', 'Shading', 'ColorSpace'):
            t, v = doc.xref_get_key(xref, 'Resources/' + kind)
            if t == 'null': continue
            if t == 'xref': v = doc.xref_object(int(v.split()[0]))
            for k, r in re.findall(r'/([^\s/<>\[\]]+)\s+(\d+ 0 R)', v): keys[k] = 'z' + name + k; doc.xref_set_key(page.xref, 'Resources/%s/%s' % (kind, keys[k]), r)
        b = [float(v) for v in re.findall(r'[-\d.]+', doc.xref_get_key(xref, 'BBox')[1])]; t, m = doc.xref_get_key(xref, 'Matrix'); m = '' if t == 'null' else m.strip('[] ') + ' cm '
        body = TOK.sub(lambda t: b'/' + keys[t.group(0)[1:].decode('latin1')].encode() if t.group(0)[:1] == b'/' and t.group(0)[1:].decode('latin1') in keys else t.group(0), body)
        new = ('q %s%g %g %g %g re W n ' % (m, b[0], b[1], b[2] - b[0], b[3] - b[1])).encode() + body + b' Q'; k = re.compile(rb'/' + name.encode() + rb'\s+Do'); assert len(k.findall(src)) == 1, name; i = k.search(src); src = src[:i.start()] + new + src[i.end():]
    doc.update_stream(page.get_contents()[0], src); return doc.reload_page(page)


def strip(O, ks, axis, X, new_axis, g, dx=5.0, end=0.0, gap=3.7):
    """A rhythm line with its symbols grown by g about their own middles. X = (old x0, old x1, new x0, new x1) sets the places again;
    notes stand dx further right (room after a bar line), the last bar line end further. Returns {object number: transform}."""
    k = (X[3]-X[2])/(X[1]-X[0]); at = lambda x: X[2]+(x-X[0])*k; out, C = {}, []
    flat = [i for i in ks if O[i]['kind'] == 'path' and O[i]['box'][3]-O[i]['box'][1] < 0.2 and abs(O[i]['box'][1]-axis) < 0.6]; last = max(O[i]['box'][2] for i in flat)
    for i in flat:
        b = O[i]['box']; e = end if abs(b[2]-last) < 0.5 else 0; kk = (at(b[2])+e-at(b[0]))/(b[2]-b[0]); out[i] = (kk, 1.0, b[0], axis, at(b[0]), new_axis)
    for i in sorted((i for i in ks if i not in flat), key=lambda i: O[i]['box'][0]):
        b = O[i]['box']
        if O[i]['kind'] == 'clip': out[i] = 'cut' if b[2]-b[0] < 580 else None; continue
        if C and b[0] <= C[-1][2]+(6.0 if O[i]['op'] == 'S' and all(O[j]['op'] == 'S' for j in C[-1][0]) else gap): C[-1][0].append(i); C[-1][2] = max(C[-1][2], b[2])
        else: C.append([[i], b[0], b[2]])
    for n, (I, a, b) in enumerate(C):
        m = (a+b)/2; bar = all(O[i]['op'] == 'S' for i in I); d = (end if n == len(C)-1 else 0) if bar else 0 if n == 0 else dx
        for i in I: out[i] = (g, m, axis, at(m)+d, new_axis)
    return out


if __name__ == '__main__':
    import sys
    d = fitz.open(sys.argv[1])
    for n in sys.argv[2:]:
        s, O = objects(d[int(n)-1]); print('page', n, len(O))
        for k, o in enumerate(O): print(k, o['kind'], o['op'], o['n'], ' '.join('%.1f' % v for v in o['box']))
