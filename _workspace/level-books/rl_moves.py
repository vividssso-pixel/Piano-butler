#!/usr/bin/env python3
"""Read & listen: the lights follow a Handbook page whose parts moved (25 Dec 2026, after hbtrim_1225.py).

    python3 _workspace/level-books/rl_moves.py <moves.json> [--go]        (writes books/read/index.html and index-preview.html)

moves.json: page -> height, zones [from, to, down by | null = taken out] in points. Every mark on the page's picture and every named
part of the page moves with its zone; marks on pop-ups stay. A light on something taken out goes to the place in MARK, or goes out.
Run _workspace/book-v3/check_read.py afterwards."""
import sys, io, json, re
MV = json.load(open(sys.argv[1])); GO = '--go' in sys.argv; FILES = ['books/read/index.html', 'books/read/index-preview.html']; D = json.JSONDecoder()
MARK = MV.pop('MARK', {}); GONE = MV.pop('GONE', {})


def zone(p, y):
    for a, b, v in MV[p]['zones']:
        if a <= y < b: return a, b, v
    return None


def to(p, y):
    z = zone(p, y)
    if z is None: return y
    if z[2] is not None: return y + z[2]
    before = [v for a, b, v in MV[p]['zones'] if b <= z[0] + 0.01 and v is not None and abs(b - z[0]) < 0.02]; return z[0] + (before[-1] if before else 0)


def box(p, r):                                     # None: it stood on something taken out
    H = MV[p]['h']; z = zone(p, (r[1] + r[3] / 2) * H)
    if z is None: return r
    return None if z[2] is None else [r[0], round(r[1] + z[2] / H, 4), r[2], r[3]]


def work(s):
    n = dict(marks=0, out=0, parts=0); i = s.index('const CH = ') + 11; CH, e = D.raw_decode(s[i:]);
    for c in CH:
        for cl in c.get('clips', []):
            for l in cl.get('l', []):
                keep = []; last = {str(m.get('p')): i for i, m in enumerate(l.get('mk', [])) if str(m.get('p')) in MV and not m.get('pop') and 'r' in m and all(box(str(m['p']), r) is None for r in m['r'])}
                for mi, m in enumerate(l.get('mk', [])):
                    p = str(m.get('p'))
                    if p not in MV or m.get('pop') or 'r' not in m: keep.append(m); continue
                    new = [box(p, r) for r in m['r']]; got = [r for r in new if r]
                    if len(got) < len(new):
                        n['out'] += 1; to_ = MARK.get(p) if not got else None; print('  on a part taken out: p.', p, m['k'], round(m['r'][0][1] * 842), l.get('text', '')[:60], '->', 'the new place' if to_ and last.get(p) == mi else 'out')
                        if to_ and last.get(p) == mi: got = to_
                    if got:
                        if got != m['r']: n['marks'] += 1
                        m['r'] = got; keep.append(m)
                if 'mk' in l: l['mk'] = keep
                cu = l.get('cue') or {}
                if str(cu.get('p')) in GONE and cu.get('r') in GONE[str(cu['p'])]: raise SystemExit(('a cue names a part taken out', cu))
    s = s[:i] + json.dumps(CH, ensure_ascii=False) + s[i + e:]; i = re.search(r'\bREG = ', s).end(); REG, e = D.raw_decode(s[i:]); form = next((k for k in ((', ', ': '), (',', ':')) if json.dumps(REG, ensure_ascii=False, separators=k) == s[i:i + e]), None); assert form, 'REG would be written another way'
    for p in MV:
        if p not in REG: continue
        H = MV[p]['h']
        for k in GONE.get(p, []): REG[p].pop(k, None)
        for k, v in REG[p].items():
            b = v['b']; y0, y1 = to(p, b[1] * H), to(p, (b[1] + b[3]) * H - 0.5) + 0.5
            if k == 'lead' and MV[p].get('quote'): y1 = max(y1, MV[p]['quote'][1])
            new = [b[0], round(y0 / H, 4), b[2], round((y1 - y0) / H, 4)]; assert y1 - y0 > 8, (p, k, y0, y1); n['parts'] += new != b; v['b'] = new; v['l'] = [x for x in ([t, box(p, r), *w] for t, r, *w in v['l']) if x[1]]
            if v.get('r'): v['r'] = box(p, v['r']) if isinstance(v['r'][0], (int, float)) else v['r']
    return s[:i] + json.dumps(REG, ensure_ascii=False, separators=form) + s[i + e:], n


OUT = []
for f in FILES: s = io.open(f, encoding='utf-8', newline='').read(); t, n = work(s); print(f, n); OUT.append((f, t))
if GO:
    for f, t in OUT: io.open(f, 'w', encoding='utf-8', newline='').write(t)
print('written' if GO else 'dry run: add --go')
