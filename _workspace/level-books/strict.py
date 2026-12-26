#!/usr/bin/env python3
"""Is every page's drawing program written by the PDF rules?  (26 Dec 2026; pikepdf)

    python3 strict.py <pdf> [...]          counts, page by page: Q without q, q left open, q/Q/cm/re/Do inside BT..ET, unknown operators, missing resources"""
import sys, collections
import pikepdf
OPS = set("b B b* B* BDC BI BMC BT BX c cm CS cs d d0 d1 Do DP EI EMC ET EX f F f* G g gs h i ID INLINE IMAGE j J K k l m M MP n q Q re RG rg ri s S SC sc SCN scn sh T* Tc Td TD Tf Tj TJ TL Tm Tr Ts Tw Tz v w W W* y ' \"".split()) | {'INLINE IMAGE'}
INBT = set("q Q cm re m l c v y h S s f F f* B B* b b* n W W* Do sh BT".split())


def look(obj, res):
    C = collections.Counter(); d = 0; bt = False; used = collections.Counter()
    try: I = pikepdf.parse_content_stream(obj)
    except Exception as e: return {'does not parse': str(e)[:80]}
    path = False
    for ins in I:
        o = str(ins.operator)
        if o not in OPS: C['unknown ' + o[:12]] += 1
        if bt and o in INBT: C['in text: ' + o] += 1
        if o == 'q': d += 1
        elif o == 'Q':
            d -= 1
            if d < 0: C['Q too many'] += 1; d = 0
        elif o == 'BT': bt = True
        elif o == 'ET':
            if not bt: C['ET alone'] += 1
            bt = False
        elif o in ('Tj', 'TJ', 'Tm', 'Td', 'TD', "'") and not bt: C['text outside BT'] += 1
        elif o in ('re', 'm'): path = True
        elif o in ('f', 'F', 'f*', 'S', 's', 'B', 'B*', 'b', 'b*', 'n'): path = False
        if o in ('cm', 'q', 'Q', 'gs', 'rg', 'RG', 'w') and path: C['in a path: ' + o] += 1
        k = {'Tf': '/Font', 'gs': '/ExtGState', 'Do': '/XObject', 'cs': '/ColorSpace', 'sh': '/Shading'}.get(o)
        if k and str(ins.operands[0]) not in ('/DeviceRGB', '/DeviceGray', '/Pattern', '/DeviceCMYK'):
            if res is None or k not in res or str(ins.operands[0]) not in res[k]: C['no ' + k + str(ins.operands[0])] += 1
    if d: C['q left open'] = d
    if bt: C['BT left open'] = 1
    return dict(C)


if __name__ == '__main__':
    for p in sys.argv[1:]:
        d = pikepdf.open(p); bad = []
        for o in d.objects:
            if isinstance(o, pikepdf.Dictionary) and o.get('/Subtype') == '/Type3':
                for k, x in o.CharProcs.items():
                    r = look(x, o.get('/Resources')); I = list(pikepdf.parse_content_stream(x))
                    if not I or str(I[0].operator) not in ('d0', 'd1'): r['does not begin with d0 or d1'] = 1
                    if r: bad.append(('sign ' + k, r))
        for i, g in enumerate(d.pages, 1):
            r = look(g, g.get('/Resources')); 
            if r: bad.append((i, r))
            for n, x in (g.Resources.get('/XObject', {}) or {}).items():
                if x.get('/Subtype') == '/Form':
                    r = look(x, x.get('/Resources', g.Resources))
                    if r: bad.append((f'{i}{n}', r))
        print(p.split('/')[-1], len(d.pages), 'pages,', len(bad), 'not by the rules'); [print('   ', *b) for b in bad[:14]]
