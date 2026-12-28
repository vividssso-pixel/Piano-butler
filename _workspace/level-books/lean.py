"""Which letters of a book's page lean? The books have no italic font: a slanted word is upright letters under a leaning text matrix. Some builds of MuPDF do not show it in
get_texttrace (29 Dec 2026: 'Extra' in the Grade 1 book came out upright), so it is read here from the page's own drawing program (pikepdf)."""
import pikepdf
def _mul(m, n):
    a, b, c, d, e, f = m; A, B, C, D, E, F = n
    return (a*A + b*C, a*B + b*D, c*A + d*C, c*B + d*D, e*A + f*C + E, e*B + f*D + F)
def lean_map(path):
    out = {}; pdf = pikepdf.open(path)
    for i, p in enumerate(pdf.pages):
        H = float(p.mediabox[3]); got = {}
        def walk(obj, ctm, dep=0):
            st = []; tm = tl = (1, 0, 0, 1, 0, 0)
            for ins in pikepdf.parse_content_stream(obj):
                o = str(ins.operator); a = ins.operands
                if o == 'q': st.append(ctm)
                elif o == 'Q' and st: ctm = st.pop()
                elif o == 'cm': ctm = _mul(tuple(map(float, a)), ctm)
                elif o == 'BT': tm = tl = (1, 0, 0, 1, 0, 0)
                elif o == 'Tm': tm = tl = tuple(map(float, a))
                elif o in ('Td', 'TD'): tl = _mul((1, 0, 0, 1, float(a[0]), float(a[1])), tl); tm = tl
                elif o in ('Tj', 'TJ'):
                    m = _mul(tm, ctm)
                    if abs(m[1]) < 1e-3 and abs(m[2]) > .05 * abs(m[0]): got[(m[4], H - m[5])] = round(m[2] / m[0], 3)
                elif o == 'Do' and dep < 4:
                    x = obj.Resources.XObject.get(str(a[0])) if '/Resources' in obj and '/XObject' in obj.Resources else None
                    if x is not None and x.Subtype == '/Form': walk(x, _mul(tuple(map(float, x.get('/Matrix', [1, 0, 0, 1, 0, 0]))), ctm), dep + 1)
        walk(p.obj, (1, 0, 0, 1, 0, 0))
        if got: out[i + 1] = got
    return out
