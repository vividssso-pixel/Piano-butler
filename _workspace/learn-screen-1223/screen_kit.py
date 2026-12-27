"""Writing a chapter's screen settings (chapters.json) by its words: used by chords_screen.py and the parts after it (Library, 27 Dec 2026).
  c = Chapter('H1', 'h1', hook=..., idea=..., ...)      figures: c.fig('a', page, b, pg=1, ...)
  c.show(n, m, 'a' or [(when, 'a'), ...], cam)          which picture a line has, and the camera: a box (Z), 'whole', or [(when, box), ...]
  c.say(n, m, (word, boxes), ...)                       a light from each word to the next; None = dark; a number = seconds; ('word', 2) = the second time it is said
  c.notes(n, m, [boxes, ...])                           a light for each note the piano plays
Times come from when.py. Every light carries the page the reader is on (it draws no other)."""
import io, json, os
from when import when, line, CH
here = os.path.dirname(os.path.abspath(__file__)); path = os.path.join(here, 'chapters.json')
def Z(cx, cy, w): return [round(cx - w / 2, 4), round(cy - w / 5.664, 4), w, round(w / 2.832, 4)]
def at(x, y, w, h): return [x - w / 2, y - h / 2, w, h]
def span(*rs):      # one ring round several boxes
    x, y = min(r[0] for r in rs), min(r[1] for r in rs); return [x, y, max(r[0] + r[2] for r in rs) - x, max(r[1] + r[3] for r in rs) - y]
def many(r): return r if isinstance(r[0], (list, tuple)) else [r]
class Chapter:
    def __init__(s, key, **kw):
        s.key = key; s.o = dict(kw); s.o.setdefault('pass', 8); s.figs = []; s.names = []; s.pic, s.cam, s.li, s.pop = {}, {}, {}, {}; s.new = {}; s.wide = False      # wide: the parts of pictures named by line are used on a wide screen too
    def fig(s, n, p, b, pg=1, **kw): s.names.append(n); s.figs.append(dict(p=p, pg=pg, n=n, b=[round(v, 4) for v in b], **kw))
    def t(s, n, m, w):
        l = line(s.key, n, m)
        if w is None: return l['t0']
        if isinstance(w, (int, float)): return w
        w, nth = w if isinstance(w, tuple) else (w, 1); return max(l['t0'], round(when(s.key, n, m, w, nth) - .06, 2))
    def show(s, n, m, f, cam='whole'):
        for q in ([m] if isinstance(m, int) else m):
            k = '%d:%d' % (n, q); s.pic[k] = [[0 if i == 0 else s.t(n, q, a), s.names.index(b)] for i, (a, b) in enumerate(f if isinstance(f, list) else [(0, f)])]
            s.cam[k] = [[0 if i == 0 else s.t(n, q, a), b] for i, (a, b) in enumerate(cam if isinstance(cam, list) and isinstance(cam[0], tuple) else [(0, cam)])]
    def _put(s, n, m, items, pop, reader=False):
        l = line(s.key, n, m); L = s.new.setdefault((n, m), []) if reader else s.li.setdefault('%d:%d' % (n, m), [])
        for i, (t, r) in enumerate(items):
            e = items[i + 1][0] if i + 1 < len(items) else l['t1']
            if not r or e <= t: continue
            q = {'k': 'blk', 't': round(t, 2), 'e': round(e, 2), 'p': l['cue']['p'], 'r': [[round(v, 4) for v in b] for b in many(r)]}
            if pop: q['pop'] = pop
            L.append(q)
    def say(s, n, m, *items, pop=None): s._put(n, m, [(s.t(n, m, w), r) for w, r in items], pop)
    def notes(s, n, m, rs, pop=None):
        N = line(s.key, n, m)['notes']; assert len(rs) == len(N), (s.key, n, m, len(rs), len(N)); s._put(n, m, list(zip(N, rs)), pop)
    def say_r(s, n, m, *items, pop=None): s._put(n, m, [(s.t(n, m, w), r) for w, r in items], pop, True)       # the same, but in Read & listen itself: these lights take the place of the line's own (wrong or ugly) ones
    def notes_r(s, n, m, rs, pop=None):
        N = line(s.key, n, m)['notes']; assert len(rs) == len(N), (s.key, n, m, len(rs), len(N)); s._put(n, m, list(zip(N, rs)), pop, True)
    def cut(s, names, box):
        for a in names.split(): s.pop[a] = box; s.pop.setdefault(a + '-q', box)
    def entry(s, nx, pv):
        k = s.key.lower(); p = dict(s.pop); d = {'key': s.key, 'src': 'learn/%s.html' % k, 'out': 'learn/%s-player-preview.html' % k, 'pdf': 'learn/print/hb-%s.pdf' % k,
            'screen_title': 'Listen and watch: ' + s.o.pop('name'), 'next': [nx[0] + '.html', nx[1]], 'prev': [pv[0] + '.html', pv[1]], 'poster': {'fig': 0, 'box': None}}
        d.update(s.o); d.update(figs=s.figs, pic=s.pic, cam=s.cam, lights=s.li, popcam=p, popwide={a: b for a, b in p.items() if ':' not in a or s.wide}); return d
def write(chs, links):
    """The entries of these chapters are taken out of chapters.json if they are there and set at its end; every other chapter stays as it is written."""
    t = io.open(path, encoding='utf8').read(); C = json.loads(t); mine = [c.key.lower() for c in chs]; cut = min([t.find(',\n "%s": {' % k) for k in mine if t.find(',\n "%s": {' % k) > 0] or [0])
    later = []
    if cut:
        ks = list(C); later = [k for k in ks[ks.index([k for k in ks if k in mine][0]):] if k not in mine]; t = t[:cut]
    else: t = t.rstrip()[:-1].rstrip()
    name = dict(links); order = [a for a, _ in links]
    E = [(k, C[k]) for k in later] + [(c.key.lower(), c.entry((lambda a: (a, name[a]))(order[order.index(c.key.lower()) + 1]), (lambda a: (a, name[a]))(order[order.index(c.key.lower()) - 1]))) for c in chs]
    for k, e in E: t += ',\n "%s": {\n%s\n }' % (k, ',\n'.join('  %s: %s' % (json.dumps(a), json.dumps(b, ensure_ascii=False)) for a, b in e.items()))
    t += '\n}\n'; json.loads(t); io.open(path, 'w', encoding='utf8').write(t); print('chapters.json:', len(json.loads(t)), 'chapters')
def reader(chs, what):
    """--marks: writes the say_r / notes_r lights into both copies of Read & listen. Then: python3 _workspace/book-v3/check_read.py"""
    import marks_kit; marks_kit.root = os.path.join(here, '..', '..'); marks_kit.write({c.key: c.new for c in chs if c.new}, what)
