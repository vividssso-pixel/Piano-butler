"""Lights for Read & listen, shared by the marks scripts from bt_marks.py on: blk, nt, run, KEEP and write(NEW, what)."""
import copy, io, json, os, sys
root = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--root=')), '.')


def blk(t, e, p, rs, pop=None):
    if not isinstance(rs[0], (list, tuple)): rs = [rs]
    m = {'k': 'blk', 't': t, 'e': e, 'p': p, 'r': [[round(v, 4) for v in r] for r in rs]}
    if pop: m['pop'] = pop
    return m


def nt(t, e, c, p, s=(.0135, .009)): return {'k': 'nt', 't': t, 'e': e, 'p': p, 'r': [[round(c[0] - s[0] / 2, 4), round(c[1] - s[1] / 2, 4), s[0], s[1]]]}


def run(t0, step, last, p, rs, pop=None):      # one after another, each until the next; the last until `last`
    ts = [round(t0 + step * i, 2) for i in range(len(rs))] + [last]
    return [blk(ts[i], ts[i + 1], p, r, pop) for i, r in enumerate(rs)]


KEEP = [{'keep': 1}]      # the line's own lights stay, these are added


def with_marks(ln, new):
    if new and new[0].get('keep'):
        new = new[1:]; own = [m for m in ln.get('mk', []) if m not in new]; new = own + new
    else: new = [m for m in ln.get('mk', []) if m['k'] == 'hi'] + new
    if 'mk' in ln: ln['mk'] = new; return
    it = list(ln.items()); ln.clear()
    for k, v in it:
        if k == 'sp': ln['mk'] = new
        ln[k] = v
    ln.setdefault('mk', new)


def dump(o): return json.dumps(o, ensure_ascii=False)


def write(NEW, what):
    for p in ('books/read/index.html', 'books/read/index-preview.html'):
        path = root + '/' + p
        if not os.path.exists(path): print('not here:', p); continue
        s = io.open(path, encoding='utf8', newline='').read(); j = s.index('[', s.index('const CH')); CH, _ = json.JSONDecoder().raw_decode(s[j:]); n = 0; want = copy.deepcopy(CH)
        for ch, w in zip(CH, want):
            for (ci, li), mk in NEW.get(ch.get('k'), {}).items():
                a, b = ch['clips'][ci]['l'][li], w['clips'][ci]['l'][li]; with_marks(b, copy.deepcopy(mk)); t0, t1 = a['t0'], a['t1']
                assert all(t0 - .01 <= m['t'] < m['e'] <= t1 + .01 for m in mk if 'keep' not in m), (ch['k'], ci, li, t0, t1, [(m['t'], m['e']) for m in mk if 'keep' not in m])
                old, new = dump(a), dump(b)
                if old == new: continue
                assert s.count(old) == 1, (p, ch['k'], ci, li, s.count(old)); s = s.replace(old, new); n += 1
        if not n: print('already done:', p); continue
        CH2, _ = json.JSONDecoder().raw_decode(s[j:]); assert CH2 == want
        io.open(path, 'w', encoding='utf8', newline='').write(s); print(n, 'lines of', what, 'written in', p)


def phrases(key):
    """A phrase start (sp: [time, from, to]) that falls inside an abbreviation such as D.C. or D.S. is not one: it goes into the phrase before it."""
    for p in ('books/read/index.html', 'books/read/index-preview.html'):
        path = root + '/' + p
        if not os.path.exists(path): continue
        s = io.open(path, encoding='utf8', newline='').read(); j = s.index('[', s.index('const CH')); CH, _ = json.JSONDecoder().raw_decode(s[j:]); n = 0
        for c in next(c for c in CH if c.get('k') == key)['clips']:
            for l in c['l']:
                if not l.get('sp'): continue
                t, out = l['text'], []
                for q in l['sp']:
                    a = int(q[1]); w = t[max(0, a - 2):a].strip(); nxt = t[a:].lstrip()
                    if out and (nxt[:1] in ',.;' or (w == 'D.' and nxt[:2] in ('C.', 'S.')) or t[:a].rstrip()[-4:] in ('D.C.', 'D.S.') and nxt[:2] == 'al'): out[-1] = [out[-1][0], out[-1][1], q[2]]
                    else: out.append(list(q))
                if out != l['sp']:
                    old = dump(l); l['sp'] = out; assert s.count(old) == 1; s = s.replace(old, dump(l)); n += 1
        if n: io.open(path, 'w', encoding='utf8', newline='').write(s)
        print(n, 'phrase lists put right in', key, p)
