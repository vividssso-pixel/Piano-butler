#!/usr/bin/env python3
"""Only what is needed, 25 Dec 2026 night (Library window 2; her 20:38 "꼭 필요한것만 남기고 필요없는건 과감히 버리는 일도 중요한 것 같아",
her yes 20:42 "1,2ok", and "복잡한거 딱 질색 간결하게").

    python3 trim_1225.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of bigger_1225.py)

At most four exercises on a Workbook page (the Reviews apart), one "play it, tick a circle", one Secret word. What says the same thing
twice goes (CUT below, by the old exercise number); the rest moves up, is numbered again, and takes a little more air. Nothing is
put in the empty place. The answers pages are set again from the new answers.json."""
import sys, os, json
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import reset as R, pbtext as T, hb_1225x as H, fix_1225w as W, fix_1225x as X
import early_1225 as E
from blocks import blocks
CUT = {8: [4], 18: [5], 30: [3], 32: [4], 35: [5], 38: [4], 39: [4], 47: [5], 48: [4], 50: [3], 52: [5], 60: [3, 4], 64: [5], 68: [4], 73: [2], 74: [1], 77: [3], 78: [3], 88: [4],
       109: [1], 115: [2], 116: [2, 5], 120: [5], 122: [1], 124: [4, 5], 131: [5], 132: [2], 133: [5], 137: [4], 138: [2]}
LOG = []


def trim(p, n, gone):
    B = blocks(p); src, O = R.objects(p); assert set(gone) <= {int(b[0]) for b in B}, (n, [b[0] for b in B])
    rule = []                                       # the dark line above each heading: a block runs from its line to the next
    for b in B:
        L = [o['box'][1] for o in O if o['kind'] == 'path' and o['op'] == 'f' and o['box'][2] - o['box'][0] > 500 and o['box'][3] - o['box'][1] < 1.2 and 8 < b[2] - o['box'][1] < 30]; assert L, (n, b[:3]); rule.append(max(L))
    for b in B:
        if int(b[0]) in gone: assert 'STORY' not in b[4], (n, b[0], 'holds the story')
    foot = max(o['box'][3] for o in O if o['box'][3] < 785 and o['box'][3] - o['box'][1] < 400 and not (o['kind'] == 'clip')); ends = rule[1:] + [foot + 9]
    keep = [k for k, b in enumerate(B) if int(b[0]) not in gone]; size = sum(ends[k] - rule[k] for k in keep); room = 782 - rule[0] - size; air = max(0.0, min(16.0, room / len(keep) * 0.6))
    move, y = {}, rule[0]
    for k in keep: move[k] = y - rule[k]; y += ends[k] - rule[k] + air
    def at(o, v=None):
        y0, y1 = (o['box'][1], o['box'][3]) if v is None else v; k = max((k for k in range(len(B)) if rule[k] <= y0 + 0.3), default=None); return k
    hold = []; where = {}
    for o in O:                                     # what stands inside a clip goes with the clip, whatever its own box says
        while hold and o['low'] < hold[-1][0]: hold.pop()
        big = o['box'][3] - o['box'][1] > 600
        if o['kind'] == 'clip':
            if big: where[id(o)] = None; continue
            k = at(o) if not hold else hold[-1][1]; hold.append((o['d'], k)); where[id(o)] = k; continue
        if hold: where[id(o)] = hold[-1][1]; continue
        if big or o['box'][3] > 785: where[id(o)] = None; continue
        k = at(o); where[id(o)] = k
        if k is not None: assert o['box'][3] <= ends[k] + 1.5, ('stands in two exercises', n, o['kind'], o['box'], ends[k])
    def f(o):
        k = where[id(o)]
        if k is None: return None
        if k not in move: return 'cut'
        return (1.0, 0, 0, 0, move[k]) if abs(move[k]) > 0.01 else None
    R.place(p, src, O, f); p = p.parent.reload_page(p)
    for new, k in enumerate(keep, 1):
        if str(new) == B[k][0]: continue
        y1 = B[k][2] + move[k]; s = [s for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'].strip() == B[k][0] and abs(s['origin'][1] - y1) < 0.8 and s['origin'][0] < 46]; assert len(s) == 1, (n, B[k][:2], y1, [(s['text'], s['origin']) for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['origin'][0] < 60 and s['size'] > 12]); s = s[0]
        p.add_redact_annot(fitz.Rect(s['bbox'][0] - 0.2, s['origin'][1] - 7, s['bbox'][2] + 0.2, s['origin'][1] + 1)); p.apply_redactions(images=0, graphics=0, text=0); T.write(p, s['origin'][0], s['origin'][1], str(new), 'B', s['size'], T.rgb(s['color']))
    LOG.append({'book': 'wb', 'page': n, 'old': 'exercises ' + ', '.join(f'{g} {B[[b[0] for b in B].index(str(g))][1]}' for g in gone), 'new': f'gone; {len(keep)} exercises left', 'boxes': [[36, 80, 560, 789]]})
    return {B[k][0]: str(i) for i, k in enumerate(keep, 1)}


def grow(p, n, most=1.7):
    """The music in this page's frames as big as the frame lets it, up to `most`; the frame follows, all below moves down."""
    src, O = R.objects(p); fr = [o for o in O if o['kind'] == 'path' and o['op'] == 'S' and o['n'] == 4 and o['box'][2] - o['box'][0] > 150 and 30 < o['box'][3] - o['box'][1] < 120]
    fill = [o for o in O if o['kind'] == 'path' and o['op'] == 'f' and any(abs(o['box'][i] - r['box'][i]) < 1.2 for r in fr for i in (0,)) and any(all(abs(o['box'][i] - r['box'][i]) < 1.2 for i in range(4)) for r in fr)]
    S, hold, inner = {id(o): 'cut' for o in fr + fill}, [], {}
    for o in O:
        while hold and o['low'] < hold[-1][0]: hold.pop()
        if o['kind'] == 'clip' and o['box'][3] - o['box'][1] < 600: hold.append((o['d'], o))
        if hold:
            c = hold[0][1]['box']; k = [i for i, r in enumerate(fr) if r['box'][0] - 1 < c[0] and c[2] < r['box'][2] + 1 and r['box'][1] - 1 < (c[1] + c[3]) / 2 < r['box'][3] + 1]
            if k: inner.setdefault(k[0], []).append(o)
    new, steps = [], []
    for i in sorted(inner, key=lambda i: fr[i]['box'][1]):
        L = [o for o in inner[i] if o['kind'] != 'clip']; b = [f(o['box'][j] for o in L) for j, f in ((0, min), (1, min), (2, max), (3, max))]; b[1] -= 2; b[3] += 2; F = fr[i]['box']; left = 40 if F[2] - F[0] < 300 else 24
        g = min(most, (F[2] - F[0] - left - 10) / (b[2] - b[0])); row = [x for x in steps if abs(x[0] - F[1]) < 2]; d = row[0][2] if row else sum(x[1] for x in steps); h = (b[3] - b[1]) * g + 20; cx = (F[0] + F[2] + (left - 24)) / 2
        for o in inner[i]: S[id(o)] = (g, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2, cx, F[1] + d + h / 2)
        extra = h - (F[3] - F[1])
        if row: row[0][1] = max(row[0][1], extra); row[0][3] = max(row[0][3], F[3])
        else: steps.append([F[1], extra, d, F[3]])
        new.append([F[0], F[1] + d, F[2], F[1] + d + h, i])
    for a in new: a.append(max(b[3] for b in new if abs(b[1] - a[1]) < 2))        # two frames side by side: one height, each music in its middle
    for a in new:
        for o in inner[a[4]]: g, x0, y0, x1, y1 = S[id(o)]; S[id(o)] = (g, x0, y0, x1, y1 + (a[5] - a[3]) / 2)
        a[3] = a[5]
    def f(o):
        if id(o) in S: return S[id(o)]
        if o['box'][3] - o['box'][1] > 600 or o['box'][3] > 785: return None
        lab = [a for a in new if fr[a[4]]['box'][0] < o['box'][0] < fr[a[4]]['box'][0] + 20 and fr[a[4]]['box'][1] < o['box'][1] < fr[a[4]]['box'][3] and o['kind'] == 'text']
        d = sum(x[1] for x in steps if o['box'][1] > x[3] - 1)
        if lab: d = (lab[0][1] + lab[0][3]) / 2 + 4 - o['box'][3]
        return (1.0, 0, 0, 0, d) if abs(d) > 0.01 else None
    R.place(p, src, O, f); p = p.parent.reload_page(p); sh = p.new_shape()
    for a in new: sh.draw_rect(fitz.Rect(a[:4])); sh.finish(color=(0.8863, 0.8667, 0.8157), width=0.75)
    sh.commit(); LOG.append({'book': 'wb', 'page': n, 'old': 'music 2 mm high', 'new': 'up to 1.7 times as big', 'boxes': [[36, 80, 560, 789]]})


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); h, w = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
    A = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[2])), 'answers.json'))); total = lambda: sum(len(blocks(p)) for p in w); n0 = total()
    for n, gone in CUT.items():
        m = trim(w[n - 1], n, gone)
        if str(n) in A: A[str(n)] = [[m.get(q, q), a] for q, a in A[str(n)] if not q.isdigit() or q in m]; A = {k: v for k, v in A.items() if v}
    for n in (38, 39, 47): grow(w[n - 1], n)
    E.title(w, 109, 3, 'Write it')
    for n, a, b in ((37, 'Say “trip-o-let, trip-o-let”', 'Say “trip-o-let” on each tap, then “1 e + a” on each tap. Tick a circle each day you do it.'),       # the only counting of semiquavers was in p. 50's cut exercise
                    (48, 'Count 5/4 as 3 + 2', 'Count 5/4 as 3 + 2, 7/8 as 2 + 2 + 3, from 1 in each group. The first is done. Then clap them.')):
        w[n - 1].wrap_contents(); r = [r for r in W.runs(w[n - 1]) if a in r[3]][0]; E.lines(w, n, [r[0]], [b])
    X.ANS.clear(); X.ANS.update(A); X.answers(w); LOG += W.LOG; n1 = total()
    h.save(out + '/hb.pdf', garbage=3, deflate=True); w.save(out + '/wb.pdf', garbage=3, deflate=True)
    json.dump(A, open(out + '/answers.json', 'w'), ensure_ascii=False, indent=1); json.dump(LOG, open(out + '/fix-1225t.json', 'w'), ensure_ascii=False, indent=1); print(n0, 'exercises ->', n1, '|', len({e['page'] for e in LOG}), 'pages')
