#!/usr/bin/env python3
"""What the fresh reader found on the Grade 3 to 8 pages, 26 Dec 2026 (review 23; Library window 2).

    python3 read2_1226.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of read_1226.py)

Four exercises that asked again what the page (or the facing page) had just answered are out; questions with two fair answers now have one; p. 48's
3 + 3 + 2 is written in 8/8 (4/4 is never beamed across its middle, as p. 49 says); small wording and room. The answers pages follow."""
import sys, os, json, shutil
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import reset as R, pbtext as T, hb_1225x as H, fix_1225w as W, fix_1225x as X, early_1225 as E, trim_1225 as TR, spread_1225 as S
NAVY = H.NAVY; LOG = W.LOG; CUT = {78: [2], 96: [3], 103: [1], 123: [3]}


def main(w, A):
    for n in (39, 48, 78, 93, 100, 101, 103, 108, 118, 119, 121, 127, 138, 141, 142): w[n - 1].wrap_contents()
    L = lambda n, ys, new: E.lines(w, n, ys, new)
    # 39: the word at the top of a piece has no bar number
    L(39, [471.6], ['Find each of these in a piece you are learning.']); p = w[38]
    X.take_out(p, [[476.0, 555 - 6, 513, 575]] if False else [d['rect'] for d in p.get_drawings() if 540 < d['rect'].y0 < 560 and 470 < d['rect'].x0 < 480 and 30 < d['rect'].width < 40 and d['rect'].height > 15], pad=1.5); W.log(39, 'a bar box for the word at the top', 'gone', [474, 535, 515, 575])
    # 48: 8/8, the lower 8 of 7/8 set twice
    L(48, [430.6, 447.1], ['Eight can be uneven too. Write the count in every box, from 1 in each group, then tap it, louder on', 'each 1. Tick a circle each time it is steady.'])
    p = w[47]; W.log(48, '3 + 3 + 2 in 4/4', 'in 8/8', [136, 465, 185, 520])
    src, O = R.objects(p); d8 = [d for d in p.get_drawings() if d['type'] == 'f' and len(d['items']) > 20 and abs(d['rect'].x0 - 160.2) < 1 and abs(d['rect'].y0 - 302.6) < 1]; assert len(d8) == 1; d8 = d8[0]
    four = sorted([d for d in p.get_drawings() if d['type'] == 'f' and 440 < d['rect'].y0 < 540 and 100 < d['rect'].x0 < 200 and 10 < d['rect'].width < 24 and 15 < d['rect'].height < 25 and d['rect'].x1 < 200 and len(d['items']) > 4], key=lambda d: (d['rect'].x0, d['rect'].y0))
    xs = min(d['rect'].x0 for d in four); four = [d for d in four if abs(d['rect'].x0 - xs) < 1.5]; assert len(four) == 2, [d['rect'] for d in four]
    B = [d['rect'] for d in four]
    ks = [k for k, o in enumerate(O) if o['kind'] == 'path' and any(all(abs(o['box'][i] - r[i]) < 0.6 for i in range(4)) for r in B)]; assert len(ks) >= 2; R.place(p, src, O, lambda o: 'cut' if O.index(o) in ks else None); p = p.parent.reload_page(p); p.wrap_contents()
    for r in B:
        dx, dy = (r.x0 + r.x1) / 2 - (d8['rect'].x0 + d8['rect'].x1) / 2, r.y0 - d8['rect'].y0; sh = p.new_shape(); q = lambda v: v + (dx, dy)
        for it in d8['items']:
            if it[0] == 'l': sh.draw_line(q(it[1]), q(it[2]))
            else: sh.draw_bezier(*map(q, it[1:5]))
        sh.finish(color=None, fill=NAVY, width=0, even_odd=bool(d8.get('even_odd'))); sh.commit()
    # 78: room for "Bb · 2b"; the bottom key
    assert W.widen(w, 78, [260, 200, 515, 265], 58.0, 'room for a key and its number') == 8
    L(78, [504.2, 520.7], ['Write the twelve major keys round the clock. C, G and F are done. (The bottom key has two names:', 'write one.)'])
    L(93, [171.0, 188.2], ['Move the 3rd down to the letter below for sus2, up to the next letter for sus4. Check the keys', 'between: 1 + 4 for sus2, 4 + 1 for sus4. The first row is done.'])
    L(100, [118.5, 135.8], ['Find the sharp and go up one key. Then write the chord C major has on that note (on D it is Dm).', 'The first row is done.'])
    r = [r for r in W.runs(w[100]) if r[3].strip() == 'C D G C'][0]; W.cut(w[100], r); T.write(w[100], r[1], r[4][0]['origin'][1], 'G C Cm G', 'B', r[4][0]['size'], NAVY); W.log(101, r[3], 'G C Cm G', [42, r[0] - 12, 120, r[0] + 5])
    L(103, [724.0], ['Play each pair and say what you hear: the end, Amen or a surprise. Tick a circle each day.'])
    L(108, [651.3], ['In C major, write G, C or Dm under each job. Play it, then write the numbers.'])
    L(118, [118.5], ['Look at the music. Write repetition or contrast for each bar. The first is done.'])
    L(119, [735.8, 752.2], ['Play Twinkle with the right hand and the chords C, F and G in the left: tune louder, chords softer.', 'Tick a circle each day.'])
    L(121, [684.8, 702.0], ['Play the four bars on Handbook p. 121 as written, then again with F♮. Which one goes to a new home?', 'Tick a circle each day.'])
    L(127, [438.5], ['One word, letter or number in each space.']); L(138, [696.6], ['Sing the opening of each song, then find it on the piano. Tick a circle each day you do it.'])
    L(141, [533.1], ['A sharp written beside a note lasts until the bar line.'])
    X.reline(w, 142, 'Before sight-reading', ['Before sight-reading, look at the key and the', 78, 'signature.']); X.reline(w, 142, 'After a slip', ['After a slip, keep the', 78, 'going.'])
    # 68, 120: the story box clear of what stands above it
    for n, y0, y1, d in ((68, 150.0, 186.0, 7.0), (120, 76.0, 112.0, 5.0)):
        p = w[n - 1]; src, O = R.objects(p); R.place(p, src, O, lambda o: (1.0, 0, 0, 0, d) if o['box'][1] > y0 and o['box'][3] < y1 else None); W.log(n, 'the story box touching what is above it', f'{d} pt lower', [40, y0 - 4, 556, y1 + d + 2])


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); w = fitz.open(sys.argv[2]); A = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[2])), 'answers.json'))); main(w, A)
    for n, gone in CUT.items():
        m = TR.trim(w[n - 1], n, gone); A[str(n)] = [[m.get(q, q), a] for q, a in A[str(n)] if not q.isdigit() or q in m]
    X.ANS.clear(); X.ANS.update(A); X.answers(w); S.BLOCK, S.ROW = 45.0, 6.0
    for n in CUT: w.reload_page(w[n - 1]); print(n, S.spread(w[n - 1], n))
    L = LOG + TR.LOG; L = [{**e, 'boxes': [[30, 60, 565, 792]]} if e['page'] in CUT else e for e in L]
    w.save(out + '/wb.pdf', garbage=3, deflate=True); shutil.copyfile(sys.argv[1], out + '/hb.pdf')
    json.dump(A, open(out + '/answers.json', 'w'), ensure_ascii=False, indent=1); json.dump(L, open(out + '/fix-1226b.json', 'w'), ensure_ascii=False, indent=1); print(len({e['page'] for e in L}), 'pages')
