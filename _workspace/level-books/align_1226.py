#!/usr/bin/env python3
"""Her 26 Dec 2026, 20:35: "코드에서 solid말고 blocked chord로 그리고 라인을 벗어난 그림들 안에 잘 맞춰서 정렬" (Library window 2).

    python3 align_1226.py <hb.pdf> <wb.pdf> <out dir>

A chord played together is BLOCKED everywhere (Handbook pp. 86, 111, 119, 120, 146; Workbook pp. 82, 83, 106, 119, 120, answers p. 112); "solid" is named once, as its other
name (p. 86), because Read & listen still says it. Drawings inside their rows: the notes on p. 41, the circles on p. 42; on pp. 91, 92, 98 the pale lines stop before the words;
on p. 109 the numerals stand clear of the chords."""
import sys, os, json, shutil, math
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import reset as R, pbtext as T, hb_1225x as H, fix_1225w as W, fix_1225x as X, early_1225 as E
NAVY = H.NAVY; LOG = []


def log(b, n, old, new, box): LOG.append({'book': b, 'page': n, 'old': old, 'new': new, 'boxes': [box]})
def col(c): return T.rgb(c)


def say(b, p, words, new, x=None, right=None, size=None, start=False):
    """The run that holds these words, written again in its own letters. new: a text, or [(text, 'B' | 'R'), ...]."""
    c = [r for r in W.runs(p) if (r[3].strip() == words if start else words in r[3])]; assert len(c) == 1, (words, [r[3] for r in c]); r = c[0]; s = r[4][0]; W.cut(p, r); p.wrap_contents()
    size = size or s['size']; x0 = x if x is not None else r[1]; y = s['origin'][1]; parts = [(new, 'B' if 'Bol' in s['font'] else 'R')] if isinstance(new, str) else new
    if right is not None: x0 = right - sum(T.layout(t, k, size, 0)[1] for t, k in parts)
    z = x0
    for t, k in parts: z = X.put(p, z, y, t, k, size, col(s['color']))
    assert z < 552.8, (new, z); log(b, p.number + 1, r[3], ''.join(t for t, k in parts), [min(r[1], x0) - 2, y - size * 1.05, max(r[2], z) + 2, y + size * 0.4]); return z


def handbook(h):
    p = h[85]
    say('hb', p, 'Solid and broken', 'Blocked and broken', start=True)
    say('hb', p, 'Played together, a chord is', [('Played together, a chord is ', 'R'), ('blocked', 'B'), (' (or solid). Played one note at a time, it is ', 'R'), ('broken', 'B'), ('. Spread up', 'R')])
    say('hb', p, 'solid', 'blocked', x=84.0, start=True); say('hb', p, 'The same three notes', 'The same three notes, blocked then broken.')
    p = h[110]
    say('hb', p, 'Same chord, three shapes', 'Same chord, three shapes: blocked, broken, or Alberti (low, high,'); say('hb', p, 'high).', 'middle, high).', start=True)
    say('hb', p, 'Block', 'Blocked', right=180.8, start=True); say('hb', p, 'Block: all three', 'Blocked: all at once. Broken: one at a time, up and down. Alberti: low, high, middle, high,')
    say('hb', h[118], 'block chords', 'blocked chords', start=True); say('hb', h[119], 'Melody and block', 'Melody and blocked chords.')
    say('hb', h[145], 'block chords', [('blocked chord', 'B'), (' 86, 119', 'R')])
    # drawings in their rows
    n = 41; p = R.flatten(h[n - 1]); src, O = R.objects(p); ys = (304.6, 349.1, 393.6, 438.1)
    R.place(p, src, O, lambda o: (1.0, 0, 0, 0, 6.2) if o['kind'] == 'text' and o['box'][0] < 120 and any(abs(o['box'][3] - y) < 0.6 for y in ys) else (1.0, 0, 0, 0, -2.5) if o['kind'] == 'path' and 89 < o['box'][0] < 95 and 245 < o['box'][1] < 248 and o['box'][2] < 110 else None)
    log('hb', n, 'the notes cross the lines between the rows', 'each note inside its row', [80, 236, 125, 452])
    n = 42; p = h[n - 1]; p = R.flatten(p); src, O = R.objects(p); C = [(xa, y) for y, xs in ((537.3, (226.7, 264.0, 320.7)), (569.8, (226.7, 283.4)), (602.4, (226.7, 283.4))) for xa in xs]
    def f(o):
        b = o['box']
        if b[2] - b[0] > 32: return None
        for x, y in C:
            if x - 16.5 < b[0] and b[2] < x + 16.5 and y - 16.5 < b[1] and b[3] < y + 16.5: return 'cut' if o['kind'] == 'clip' else (0.86, x, y, x, y)
    R.place(p, src, O, f); log('hb', n, 'the circles touch the lines between the rows', 'a little smaller, clear of them', [205, 515, 345, 622])
    # the pale lines stop before the words
    for n, box in ((91, (55, 190, 545, 345)), (92, (50, 295, 212, 430)), (98, (65, 268, 220, 460))):
        p = h[n - 1]; words = [r for r in W.runs(p) if r[3].strip() in ('root', '3rd', '5th', '7th', '9th', '11th', '13th') and box[0] < r[1] < box[2] and box[1] < r[0] < box[3]]
        if p.get_xobjects(): p = R.flatten(p)
        src, O = R.objects(p); L = [o for o in O if o['kind'] == 'path' and o['op'] == 'S' and o['n'] == 2 and box[1] < o['box'][1] < box[3] and o['box'][2] - o['box'][0] > 100 and o['box'][0] > box[0] and abs(o['box'][3] - o['box'][1]) < 0.1]; assert len(L) >= 3, (n, len(L))
        D = {round(d['rect'].y0, 1): d for d in p.get_drawings() if d['type'] == 's' and d['rect'].height < 0.1 and d['rect'].width > 100}
        balls = [o['box'] for o in O if o['kind'] == 'path' and o['op'].startswith('f') and o['n'] == 97 and 20 < o['box'][2] - o['box'][0] < 31 and box[0] < o['box'][0] < box[2]]
        I = [id(o) for o in L]; R.place(p, src, O, lambda o: 'cut' if id(o) in I else None); p = h.reload_page(p); p.wrap_contents(); sh = p.new_shape(); d0 = None
        for o in L:
            x0, y, x1, _ = o['box']; x1 = min(x1, {91: 600, 92: 184.0, 98: 194.0}[n]); d = D[min(D, key=lambda v: abs(v - y))]; d0 = d; gaps = []
            for a, b, c, e in balls:
                rr = (c - a) / 2; dy = abs((b + e) / 2 - y)
                if dy < rr: q = math.sqrt(rr * rr - dy * dy); gaps.append(((a + c) / 2 - q + 0.5, (a + c) / 2 + q - 0.5))
            gaps += [(r[1] - 3.5, r[2] + 3.5) for r in words if r[0] - 11 < y < r[0] + 3]; x = x0
            for a, b in sorted(gaps):
                if a > x + 2.0: sh.draw_line((x, y), (a, y))
                x = max(x, b)
            if x1 > x + 2.0: sh.draw_line((x, y), (x1, y))
        sh.finish(color=d0['color'], width=d0['width'], fill=None); sh.commit(); log('hb', n, 'pale lines run through the words beside the notes', 'they stop before the words', [box[0] - 2, box[1], box[2] + 2, box[3]])
    p = h[108]
    for r in [r for r in W.runs(p) if abs(r[0] - 188.3) < 0.6 and r[3].strip() in ('V', 'I', 'IV', 'vi')]:
        W.cut(p, r); T.write(p, r[1] + 3.0, r[4][0]['origin'][1] + 5.5, r[3].strip(), 'B', r[4][0]['size'], col(r[4][0]['color']))
    log('hb', 109, 'the numerals touch the chords', 'clear of them', [75, 172, 505, 200])


def workbook(w, A):
    say('wb', w[81], 'Play C, F and G triads', 'Play C, F and G triads, blocked then broken, each hand alone. Tick a circle each clean day.')
    p = w[82]; say('wb', p, 'Solid or broken?', 'Blocked or broken?'); say('wb', p, 'Circle solid or broken.', 'Circle blocked or broken. The first is done.')
    X.answers  # (the answers page follows below)
    for r in [r for r in W.runs(p) if r[3].replace('\xa0', ' ').split() == ['solid', '·', 'broken']]:
        W.cut(p, r); s = r[4][0]; T.write(p, (r[1] + r[2]) / 2, s['origin'][1], 'blocked \xa0·\xa0 broken', 'R', s['size'], col(s['color']), align='C')
    ring = [d for d in p.get_drawings() if d['type'] == 'f' and len(d['items']) > 20 and 730 < d['rect'].y0 < 742 and 40 < d['rect'].x0 < 80 and 25 < d['rect'].width < 60]; assert len(ring) == 1, [d['rect'] for d in ring]; rr = ring[0]['rect']
    first = [r for r in W.runs(p) if abs(r[0] - 748.5) < 5 and r[1] < 170]; s = next(r for r in first if r[3].strip() == 'solid')[4][0]
    src, O = R.objects(p); R.place(p, src, O, lambda o: 'cut' if o['kind'] == 'path' and all(abs(o['box'][i] - rr[i]) < 1.5 for i in range(4)) else None); p = w.reload_page(p); p.wrap_contents()
    for words in {r[3] for r in first}: W.cut(p, next(q for q in W.runs(p) if q[3] == words and q[1] < 170 and abs(q[0] - 748.5) < 5))
    p.wrap_contents(); x0, x1 = T.write(p, 62.0, s['origin'][1], 'blocked', 'B', s['size'], col(s['color'])); T.write(p, x1 + 13.0, s['origin'][1], '·\xa0 broken', 'R', s['size'], col(0x6d6f9c))
    sh = p.new_shape(); sh.draw_oval(fitz.Rect(x0 - 8, rr.y0, x1 + 8, rr.y1)); sh.finish(color=ring[0]['fill'], width=1.1, fill=None); sh.commit(); log('wb', 83, 'solid · broken', 'blocked · broken', [40, 730, 553, 760])
    p = w[105]; say('wb', p, 'Same chord, three', 'Same chord, three shapes: blocked, broken, or Alberti (low, high, middle, high).')
    say('wb', p, 'Right hand: the tune.', 'Right hand: the tune. Left hand: the chords (blocked, broken, then Alberti). Tick a circle each clean'); say('wb', p, 'Mary, block chords', 'Mary, blocked chords')
    p = w[118]; say('wb', p, 'a tune with block', 'a tune with blocked chords'); say('wb', p, 'Block and Alberti', 'Blocked and Alberti'); say('wb', p, 'Write the notes of each chord', 'Write the notes of each chord: all together (blocked), or low–high–middle–high (Alberti).')
    r = [r for r in W.runs(p) if r[3].strip() == 'BLOCK'][0]; W.cut(p, r); T.write(p, r[1], r[4][0]['origin'][1], 'BLOCKED', 'B', r[4][0]['size'], col(r[4][0]['color']), 0.16 * r[4][0]['size']); log('wb', 119, 'BLOCK', 'BLOCKED', [r[1] - 2, r[0] - 9, r[2] + 16, r[0] + 3])
    say('wb', w[119], 'tune and block', 'tune and blocked chords')
    for k in A:
        for q in A[k]: q[1] = q[1].replace('solid', 'blocked')


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); h, w = fitz.open(sys.argv[1]), fitz.open(sys.argv[2]); A = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[2])), 'answers.json')))
    handbook(h); workbook(w, A); W.LOG.clear(); X.ANS.clear(); X.ANS.update(A); X.answers(w); LOG += [e for e in W.LOG if e['page'] == 112]; print('answers logged', sorted({e['page'] for e in W.LOG}))
    h.save(out + '/hb.pdf', garbage=3, deflate=True); w.save(out + '/wb.pdf', garbage=3, deflate=True); json.dump(A, open(out + '/answers.json', 'w'), ensure_ascii=False, indent=1); json.dump(LOG, open(out + '/fix-1226n.json', 'w'), ensure_ascii=False, indent=1); print(len({(e['book'], e['page']) for e in LOG}), 'pages')
