#!/usr/bin/env python3
"""Grades 3 to 8 read closely, 26 Dec 2026 (Library window 2; her 00:26 yes; her rules: one definite answer, easy words, only what is needed).

    python3 read_1226.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of balance_1225.py)

Workbook only. P. 67: the signs are drawn, not described; the two grace notes (taught in the next room) are out; the Remember line no longer gives
away the story's answer or disagrees with the turn. Five "Complete it" that asked again what the page had just asked are out (CUT). Pp. 99, 117,
118, 122, 137, 139: sentences that were muddled, untrue in one case, or a matter of opinion. The answers pages follow. Then the room is shared out."""
import sys, os, json, shutil
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import reset as R, pbtext as T, hb_1225x as H, fix_1225w as W, fix_1225x as X, early_1225 as E, trim_1225 as TR, spread_1225 as S
NAVY = H.NAVY; CUT = {68: [4], 69: [4], 105: [4], 137: [3], 140: [4]}; LOG = W.LOG


def move(p, cuts, steps):
    """cuts: [(y0, y1)] go; steps: [(from y, dy)] what stands below moves."""
    src, O = R.objects(p)
    def f(o):
        a, b = o['box'][1], o['box'][3]; m = (a + b) / 2
        if b - a > 600 or b > 785: return None
        if any(y0 < m < y1 for y0, y1 in cuts): return 'cut'
        d = sum(v for y, v in steps if m > y); return (1.0, 0, 0, 0, d) if d else None
    R.place(p, src, O, f); return p.parent.reload_page(p)


def sign(h, n, box, p, x, y, hgt):
    """A sign drawn in the Handbook (page n, inside box) stands here: left x, middle y, this high."""
    D = [d for d in h[n - 1].get_drawings() if fitz.Rect(box).contains(d['rect']) and d['rect'].height > 1]; assert D, (n, box)
    a, b, c, e = min(d['rect'].x0 for d in D), min(d['rect'].y0 for d in D), max(d['rect'].x1 for d in D), max(d['rect'].y1 for d in D); g = hgt / (e - b); q = lambda v: fitz.Point(x + (v.x - a) * g, y + (v.y - (b + e) / 2) * g)
    for d in D:
        sh = p.new_shape()
        for it in d['items']:
            if it[0] == 'l': sh.draw_line(q(it[1]), q(it[2]))
            elif it[0] == 'c': sh.draw_bezier(*map(q, it[1:5]))
            else: sh.draw_rect(fitz.Rect(q(it[1].tl), q(it[1].br)))
        sh.finish(color=None if d['type'] == 'f' else NAVY, fill=NAVY if 'f' in d['type'] else None, width=(d.get('width') or 0) * g, even_odd=bool(d.get('even_odd'))); sh.commit()


def remember(w, n, first, second, new):
    p = w[n - 1]
    for words in (first, second):
        r = W.find(p, words); W.cut(p, r)
    x = T.write(p, 104.9, 121.5, new, 'R', 11.25, NAVY)[1]; assert x < 552.5, (n, x); W.log(n, first, new, [100, 108, 553, 143])


def main(h, w, A):
    for n in (67, 99, 117, 118, 122, 137, 139): w[n - 1].wrap_contents()
    remember(w, 67, 'An ornament is a necklace', 'still lands on time.', 'An ornament decorates the main note with the notes next door. It starts on the beat.')
    p = w[66]
    for t in ('a zigzag', 'a zigzag with a line through it', 'a lying-down S (~)', 'a tiny note with a slash', 'a tiny note without a slash', 'tr'):
        r = [r for r in W.runs(p) if r[3].strip() == t and r[1] < 60]; assert len(r) == 1, (t, r); W.cut(p, r[0])
    p.clean_contents()
    for (n, box), y, hgt in zip(SIGNS, (224.5, 248.5, 273.6, 298.8), (10.5, 8.5, 12.0, 9.0)): sign(h, n, box, p, 50.0, y, hgt)
    p.clean_contents(); W.log(67, 'signs described in words; two grace notes', 'the four signs drawn', [42, 190, 553, 790]); p = move(p, [(311.7, 362.0)], [(145, -16.5), (362, -50.3)])
    A['67'][0][1] = 'trill · upper mordent · lower mordent · turn'
    remember(w, 99, 'A sharp guest pushes up', 'moment.', 'A guest chord with a sharp leads to the next chord: the sharp goes up one key.'); E.lines(w, 99, [621.9], ['Circle home if every note is in C major, guest if any note is not. The first is done.'])
    w[98].clean_contents(); move(w[98], [], [(145, -16.5)])
    r = W.find(w[116], 'Again, again higher'); W.cut(w[116], r); T.write(w[116], r[1], 121.5, 'The same again; the same higher or lower; the same in the other hand; or something new.', 'R', 11.25, NAVY); W.log(117, r[3], 'the same again; higher or lower; in the other hand; something new', [100, 108, 553, 127])
    E.lines(w, 118, [446.2], ['Move each shape down one step, then one step more. The first is started.'])
    p = w[121]; y = 755.9
    for q in [r for r in W.runs(p) if abs(r[0] - y) < 0.6]: W.cut(p, q)
    old = [d for d in p.get_drawings() if y - 30 < d['rect'].y0 < y and abs(d['rect'].y1 - y - 3) < 0.6]; assert len(old) == 1; first = [i[1] for i in old[0]['items'] if i[1].y1 < y - 10]; X.take_out(p, [old[0]['rect']], pad=2.0); assert len(first) == 1
    p.wrap_contents(); x = 43.5; sh = p.new_shape(); sh.draw_rect(first[0])
    for k, t in enumerate('If it keeps coming back and a ___ follows, you are in a ___ key.'.split('___')):
        if k: sh.draw_rect(fitz.Rect(x + 2, y + 2.25, x + 80, y + 3.0)); x += 85
        x = X.put(p, x, y, t, 'R', 11.25, NAVY)
    sh.finish(fill=X.BLANK, color=None, width=0); sh.commit(); W.log(122, 'then a ___ follows, you are in a ___ key', 'If it keeps coming back and a ___ follows, you are in a ___ key.', [42, 742, 553, 762])
    E.lines(w, 137, [461.2], ['Music that stops on V is still waiting to go home.'])
    E.lines(w, 139, [600.8, 622.5], ['It helps to practise starting from three places.', 'It is best to play the moment you sit down.'])


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); h, w = fitz.open(sys.argv[1]), fitz.open(sys.argv[2]); A = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[2])), 'answers.json')))
    SIGNS = [(71, (192, 208, 213, 226)), (71, (188, 527, 217, 540)), (72, (202, 137, 228, 156)), (72, (205, 414, 226, 426))]
    main(h, w, A)
    for n, gone in CUT.items():
        m = TR.trim(w[n - 1], n, gone)
        if str(n) in A: A[str(n)] = [[m.get(q, q), a] for q, a in A[str(n)] if not q.isdigit() or q in m]
    A = {k: v for k, v in A.items() if v}
    X.ANS.clear(); X.ANS.update(A); X.answers(w)
    S.BLOCK, S.ROW = 45.0, 5.0
    for n in (67, 68, 69, 99, 105, 137, 140): w.reload_page(w[n - 1]); print(n, S.spread(w[n - 1], n))
    L = LOG + TR.LOG; L = [{**e, 'boxes': [[30, 60, 565, 792]]} if e['page'] in (67, 68, 69, 99, 105, 137, 140) else e for e in L]
    w.save(out + '/wb.pdf', garbage=3, deflate=True); shutil.copyfile(sys.argv[1], out + '/hb.pdf')
    json.dump(A, open(out + '/answers.json', 'w'), ensure_ascii=False, indent=1); json.dump(L, open(out + '/fix-1226a.json', 'w'), ensure_ascii=False, indent=1); print(len({e['page'] for e in L}), 'pages')
