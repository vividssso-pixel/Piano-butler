#!/usr/bin/env python3
"""The last step for every finished PDF: written strictly by the PDF rules (26 Dec 2026; pikepdf).

    python3 glyphs.py <in.pdf> <out.pdf>

1. A drawn sign (Type 3 glyph) begins with d0 or d1 and every q in it has its Q. MuPDF's clean_contents wraps glyphs in q ... Q (sometimes with an
   empty q Q behind it); the first repair (26 Dec, 01:15) cut off the outer pair as text and left "Q q" at the end: poppler and MuPDF drew it, but the
   owner's phone showed Workbook pages empty.
2. In a page, no colour or line width between the start of a path and its painting: such operators go before the path."""
import sys
import pikepdf
STATE = {'rg', 'RG', 'g', 'G', 'k', 'K', 'w', 'J', 'j', 'd', 'M', 'gs', 'cs', 'CS', 'sc', 'SC', 'scn', 'SCN', 'i', 'ri'}
MAKE, PAINT = {'m', 'l', 'c', 'v', 'y', 'h', 're', 'W', 'W*'}, {'f', 'F', 'f*', 'S', 's', 'B', 'B*', 'b', 'b*', 'n'}
op = lambda i: str(i.operator)


def balance(I):
    """Q without q out; q never closed out; empty q Q out."""
    out, st = [], []
    for i in I:
        if op(i) == 'q': st.append(len(out)); out.append(i)
        elif op(i) == 'Q':
            if not st: continue
            k = st.pop()
            if k == len(out) - 1: out.pop()
            else: out.append(i)
        else: out.append(i)
    for k in reversed(st): del out[k]
    return out


def glyph(I):
    I = list(I); k = next(k for k, i in enumerate(I) if op(i) in ('d0', 'd1')); assert all(op(i) == 'q' for i in I[:k])
    return [I[k]] + balance(I[k + 1:])


def paths(I):
    out, buf = [], []
    for i in I:
        o = op(i)
        if o in MAKE: buf.append(i)
        elif buf and o in STATE: out.append(i)
        else: out += buf + [i]; buf = []
    return out + buf


def same(a, b): return len(a) == len(b) and all(op(x) == op(y) and list(x.operands) == list(y.operands) for x, y in zip(a, b))


def fix(d):
    n = m = 0
    for o in list(d.objects):
        if isinstance(o, pikepdf.Dictionary) and o.get('/Subtype') == '/Type3':
            for k in list(o.CharProcs.keys()):
                s = o.CharProcs[k]; I = list(pikepdf.parse_content_stream(s)); J = glyph(I)
                if not same(I, J): s.write(pikepdf.unparse_content_stream(J)); n += 1
    for g in d.pages:
        I = list(pikepdf.parse_content_stream(g)); J = paths(I)
        if not same(I, J): g.Contents = d.make_stream(pikepdf.unparse_content_stream(J)); m += 1
    return n, m


if __name__ == '__main__':
    with pikepdf.open(sys.argv[1]) as d: print(*fix(d), 'signs, pages'); d.save(sys.argv[2], object_stream_mode=pikepdf.ObjectStreamMode.generate)
