#!/usr/bin/env python3
"""Asked before taught, 25 Dec 2026 night (Library window 2; her 19:32 "다음").

    python3 early_1225.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of say_1225z.py)

A Beginner page that needs something no earlier room has said now says it itself, in one short line: Workbook pp. 10, 11, 29, 30, 31,
33, 43. p. 33's third bar had its gap where the book's own rule (p. 49) allows no minim rest: the notes stand first, the rest last;
quavers side by side are beamed (p. 33), and p. 43 asks for none. Titles that promised the piano and used none: pp. 30, 32, 37, 115. p. 131's right
answer is no longer always the first. Handbook p. 64: the dial's words big enough to read."""
import sys, os, json
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pbtext as T
import fix_1225w as W, hb_1225x as H
from fix_1225w import runs, cut, find, say, log
from fix_1225 import take_out
from fix_1225x import put
NAVY, CORAL, SLATE = H.NAVY, H.CORAL, H.SLATE


def lines(doc, n, ys, new, size=11.25):
    """The instruction on these baselines is written again (one new text a line; None = the line goes)."""
    p = doc[n - 1]
    for y, t in zip(ys, new):
        g = [r for r in runs(p) if abs(r[0] - y) < 0.6 and r[1] < 480]; old = ' '.join(r[3] for r in g)
        for r in g: cut(p, r)
        x = 43.5
        for k, part in enumerate((t or '').split('**')): x = put(p, x, y, part, 'B' if k % 2 else 'R', size, NAVY)
        assert x < 553, (n, t, x); log(n, old, t or '', [42, y - 11.5, max([x] + [r[2] for r in g]) + 1, y + 4.5])


def title(doc, n, no, new):
    p = doc[n - 1]; k = [r for r in runs(p) if r[3].strip() == str(no) and r[1] < 50 and r[4][0]['size'] > 12.5][0]; r = [r for r in runs(p) if r[0] == k[0] and 50 < r[1] < 70][0]
    cut(p, r); x = T.write(p, r[1], r[4][0]['origin'][1], new, 'B', r[4][0]['size'], NAVY)[1]; log(n, r[3], new, [r[1] - 1, r[0] - 12, max(x, r[2]) + 1, r[0] + 4.5])


def draw(p, D, dx=0.0):
    for d in D:
        sh = p.new_shape()
        for it in d['items']:
            if it[0] == 'l': sh.draw_line(it[1] + (dx, 0), it[2] + (dx, 0))
            elif it[0] == 'c': sh.draw_bezier(*(q + (dx, 0) for q in it[1:5]))
            else: raise ValueError(it[0])      # heads, stems, flags: lines and curves only
        sh.finish(color=d.get('color'), fill=d.get('fill'), width=d.get('width') or 0, closePath=bool(d.get('closePath')), even_odd=bool(d.get('even_odd')), lineCap=max(d['lineCap']) if d.get('lineCap') else 0); sh.commit()


def inside(p, b): R = fitz.Rect(b); return [d for d in p.get_drawings() if R.contains(d['rect']) and d['rect'].height > 1]


def beam(p, n, x0, x1, y0, thick):
    F = [d for d in inside(p, [x0 - 1, y0 - 1, x1 + 8, y0 + 18]) if d['type'] == 'f' and len(d['items']) == 15]; assert len(F) == 2, (n, len(F))
    keep = [d for d in inside(p, [x0 - 9, y0 - 1, x1 + 8, y0 + 21]) if d not in F]
    A = F + keep; u = fitz.Rect(min(d['rect'].x0 for d in A) - 0.1, min(d['rect'].y0 for d in A) - 0.1, max(d['rect'].x1 for d in A) + 0.1, max(d['rect'].y1 for d in A) + 0.1); take_out(p, [u], pad=1.0, expect=len(A)); draw(p, keep)
    sh = p.new_shape(); sh.draw_rect(fitz.Rect(x0, y0, x1, y0 + thick)); sh.finish(fill=NAVY, color=None, width=0); sh.commit(); log(n, 'two quavers on one beat with separate flags', 'beamed', [x0 - 9, y0 - 2, x1 + 9, y0 + 21])


def workbook(doc):
    for n in (10, 11, 29, 30, 31, 32, 33, 37, 43, 62, 63, 115, 131): doc[n - 1].wrap_contents()
    r = [r for r in runs(doc[9]) if 'Which staff would each note' in r[3]][0]; lines(doc, 10, [r[0]], ['Above Middle C: treble. Below it: bass. Circle the staff each note is usually on. The first is done.'])
    r = [r for r in runs(doc[10]) if 'Middle C is marked.' in r[3]][0]; lines(doc, 11, [r[0]], ['Above Middle C is usually the treble staff, below it the bass staff. Circle one for each key.'])
    lines(doc, 11, [633.8, 650.2], ['On Handbook p. 25, point to the G line, then play treble G, the first G above Middle C.', 'Point to the F line, then play bass F, the first F below Middle C. Tick a circle each day.'])
    lines(doc, 29, [171.0, 295.5, 520.5, 537.0], ['Each dot is a beat; each line ends a bar (2/4: two beats). Circle the strongest beat in every bar.', 'Write a count in every box. A hollow note (minim) lasts two beats: count both. The first bar is done.', 'Set a metronome to 60, then to 120. Write the number that feels like a slow walk and the number that', 'feels like running.'])
    r = find(doc[29], 'circle each time it is steady.'); lines(doc, 30, [r[0]], ['circle each time it is steady. (The squiggle rests for 1 beat, the little block for 2.)'])
    lines(doc, 30, [312.0, 333.8], ['A metronome at 60 ticks once a second.', '120 is slower than 60.']); title(doc, 30, 3, 'Tap it'); title(doc, 32, 3, 'Clap it'); title(doc, 37, 4, 'Say it'); title(doc, 115, 3, 'Sing it')
    lines(doc, 37, [171.0], ['One beat is one pizza. Colour the triplet’s slices, then write how much of a beat each note gets'])
    lines(doc, 31, [171.0, 188.2], ['Write each note’s name and beats (crotchet = 1 beat). Then copy the rest with the same name from', 'Handbook p. 41. The first row is done.'])
    lines(doc, 31, [570.0], ['Colour each share. Write its beats, and choose: **a half** · **a quarter** · **an eighth** · **a sixteenth** of the bar.'])
    p = doc[30]
    for y, x, t in ((234.0, 120.7, 'semibreve'), (234.0, 324.1, '4')):
        r = [r for r in runs(p) if r[0] == y and abs(r[1] - x) < 1][0]; cut(p, r); T.write(p, x, r[4][0]['origin'][1], t, 'B', 11.25, CORAL)
    r = [r for r in runs(p) if r[3].strip() == '𝄻'][0]; b = r[4][0]['bbox']; p.add_redact_annot(fitz.Rect(r[1] - 0.3, r[0] - 12, r[2] + 0.3, r[0] + 1)); p.apply_redactions(images=0, graphics=0, text=0); assert '𝄻' not in p.get_text()
    sh = p.new_shape(); sh.draw_line((471.5, 230.2), (490.5, 230.2)); sh.finish(color=NAVY, width=0.8); sh.draw_rect(fitz.Rect(476.0, 230.2, 486.0, 234.6)); sh.finish(fill=CORAL, color=None, width=0); sh.commit()
    log(31, 'the done row in navy', 'in coral, like every done answer', [119, 222, 495, 243])
    L = [d for d in p.get_drawings() if 336 < d['rect'].x0 < 340 and 40 < d['rect'].width < 60 and 620 < d['rect'].y0 < 740 and d['rect'].height < 1.2]; assert len(L) == 4, [d['rect'] for d in L]
    for d in L: take_out(p, [d['rect']], pad=2.0)
    sh = p.new_shape()
    for d in L: sh.draw_rect(fitz.Rect(d['rect'].x0, d['rect'].y0, 436.0, d['rect'].y1))
    sh.finish(fill=L[0]['fill'], color=None, width=0); sh.commit(); log(31, 'lines 17 mm long for "a sixteenth"', '35 mm', [336, 630, 438, 729])
    lines(doc, 33, [343.5], ['Here the top number tells you the beats in a bar. Name the rest that ends each bar. The first is done.'])
    p = doc[32]; D = inside(p, [386.5, 360, 395, 380]); assert len(D) == 2; take_out(p, [fitz.Rect(386.5, 360, 395, 380)], pad=2.0); draw(p, D, -41.1)
    for r in [r for r in runs(p) if r[3].strip() == 'rest' and r[0] == 430.5]:
        d = [d for d in p.get_drawings() if 0 < d['rect'].x0 - r[2] < 9 and abs(d['rect'].y0 - r[0]) < 14 and 30 < d['rect'].width < 90 and d['rect'].height < 1.5]; assert len(d) == 1, (r, [q['rect'] for q in d]); q = d[0]['rect']; cut(p, r); take_out(p, [q], pad=2.0)
        sh = p.new_shape(); sh.draw_rect(fitz.Rect(r[1], q.y0, q.x1 + 8, q.y1)); sh.finish(fill=d[0]['fill'] or NAVY, color=None, width=0); sh.commit(); log(33, '"rest" and a line 17 mm long', 'a longer line', [r[1] - 1, r[0] - 11, q.x1 + 9.5, max(q.y1, r[0] + 4) + 1])
    log(33, 'bar 3: crotchet, gap, crotchet (a minim rest may not start on beat 2)', 'crotchet, crotchet, gap', [340, 359, 396, 381]); beam(p, 33, 481.6, 503.2, 359.8, 2.9)
    p = doc[42]; A = inside(p, [453.5, 352.5, 480, 368.5]); assert len(A) == 6, len(A); take_out(p, [fitz.Rect(453.5, 352.5, 480, 368.5)], pad=0.6, expect=6); draw(p, [d for d in A if d['rect'].x0 < 460 and len(d['items']) < 10]); log(43, 'two quavers, a room before Notes', 'one crotchet', [453, 351, 481, 369])
    say(doc, 56, '7, 8, final bar line after 11', '7, 8, final bar line after 10')
    lines(doc, 43, [334.5], ['Draw the bar lines, and a final bar line at the end. Here a hollow note is 2 beats; with a dot, 3.'])
    for y, a in ((362.0, 'two beats'), (420.0, 'three beats')):
        T.write(p, 52.0, y, a, 'B', 9.0, SLATE); T.write(p, 52.0, y + 11, 'in a bar', 'R', 9.0, SLATE); log(43, 'nothing says what 2/4 and 3/4 mean', a + ' in a bar', [50, y - 10, 104, y + 15])
    say(doc, 62, 'is a squirrel', 'is like a squirrel'); say(doc, 63, 'The music slows down in bar', 'It starts to slow down in bar')
    p = doc[130]
    for y, new in ((164.2, 'choose as you go · plan it first'), (207.8, 'stretch · move the whole hand')):
        r = [r for r in runs(p) if r[0] == y and r[1] > 300][0]; s = r[4][0]; cut(p, r); w0 = T.width(new, 'B', s['size']); ls = max(0.0, (r[2] - r[1] - T.width(r[3].strip(), 'B', s['size'])) / (len(r[3].strip()) - 1)); a, b = T.write(p, r[2] - w0 - ls * (len(new) - 1), y, new, 'B', s['size'], T.rgb(s['color']), ls=ls); log(131, r[3], new, [min(a, r[1]) - 1, y - 11, 552.6, y + 4])
    # the answers row that follows
    p = doc[41]; r = [r for r in runs(p) if '= 60' in r[3] or 'slow walk' in r[3]]; g = [q for q in runs(p) if q[0] == r[0][0] and r[0][1] - 1 < q[1] < r[0][1] + 200 and 'Story' not in q[3] and 'alive' not in q[3]]
    y = r[0][0]; a, b = min(q[1] for q in g), max(q[2] for q in g)
    p.add_redact_annot(fitz.Rect(a - 0.4, y - 8, b + 0.4, y + 2)); p.apply_redactions(images=0, graphics=0, text=0); x = put(p, a, y, 'slow walk 60 · running 120', 'R', 10.5, NAVY); assert x < b
    for q in [q for q in runs(p) if q[0] == y and q[1] > b]: cut(p, q)
    x = put(p, x + 17, y, 'Story', 'B', 10.5, CORAL); put(p, x + 5.5, y, 'she is alive', 'R', 10.5, NAVY); log(42, ' '.join(q[3] for q in g), 'slow walk 60 · running 120', [a - 1, y - 11, 420, y + 4])


def handbook(doc):
    p = doc[63]; p.wrap_contents(); cx, cy = 297.8, 329.8; words = {'Largo', 'Adagio', 'Andante', 'Moderato', 'Allegro', 'Presto', 'slow', 'fast'}
    G = [r for r in runs(p) if 240 < r[0] < 348 and r[3].strip() in words and r[4][0]['size'] < 7]; assert len(G) == 8, [(r[0], r[3]) for r in G]
    for r in G: p.add_redact_annot(fitz.Rect(r[1] - 0.2, r[0] - 4, r[2] + 0.2, r[0] + 1))
    p.apply_redactions(images=0, graphics=0, text=0)
    for w, x, y, al, c in (('Largo', 219.0, 312.5, 'R', NAVY), ('Adagio', 240.0, 276.0, 'R', NAVY), ('Andante', 291.0, 251.5, 'R', CORAL), ('Moderato', 305.0, 251.5, 'L', NAVY), ('Allegro', 356.0, 276.0, 'L', NAVY), ('Presto', 376.5, 312.5, 'L', NAVY)): T.write(p, x, y, w, 'P', 11.0, c, align=al)
    T.write(p, 217.0, 328.0, 'slow', 'R', 9.5, SLATE, align='R'); T.write(p, 378.5, 328.0, 'fast', 'R', 9.5, SLATE)
    H.note(64, 'the dial\'s words 1 to 2 mm high, some on the band', '3 to 4 mm, clear of the band', [170, 241, 425, 346])


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); h, w = fitz.open(sys.argv[1]), fitz.open(sys.argv[2]); handbook(h); workbook(w)
    h.save(out + '/hb.pdf', garbage=3, deflate=True); w.save(out + '/wb.pdf', garbage=3, deflate=True); L = H.LOG + W.LOG
    json.dump(L, open(out + '/fix-1225e.json', 'w'), ensure_ascii=False, indent=1); print(len(L), 'changes on', len({(e['book'], e['page']) for e in L}), 'pages')
