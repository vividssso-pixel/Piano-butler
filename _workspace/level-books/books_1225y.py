#!/usr/bin/env python3
"""Both whole books, 25 Dec 2026 night, second pass of "one clear answer, easy words" (Library window 2; her 18:55 "다음").

    python3 books_1225y.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of hb_1225x.py and fix_1225x.py)

Handbook: p. 11, 49, 145 the top number counts COUNTS (true for 6/8 too); p. 30 "no ledger line" over notes that sit outside the
staff; p. 31 "short lines", not "rungs", and one trap said once; pp. 42, 44 how + is said; p. 52 the count on one line; p. 60
diminuendo and decrescendo each with its own short form; p. 61 a slur joins two DIFFERENT notes. Workbook: pp. 31, 34, 44, 59 follow."""
import sys, os, json
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pbtext as T
import fix_1225w as W, hb_1225x as H
from fix_1225w import runs, cut, find
from fix_1225 import take_out
from hb_1225x import NAVY, CORAL, SLATE, note, line
LAV, INK = T.rgb(0xa3a6cf), T.rgb(0x4a4d7f)


def pair(p, book, n, ys, log):
    """Two notes under one curve: the second note a step higher, the first a little lower, the curve and the dots with them."""
    P = 1.6
    for y in ys:                                                           # y: top of the note heads
        A = [d for d in p.get_drawings() if 55 < d['rect'].x0 and d['rect'].x1 < 77 and y - 9.6 < d['rect'].y0 and d['rect'].y1 < y + 13.2 and d['rect'].height > 1]; k = len(A); assert k in (5, 7), (n, y, k, [d['rect'] for d in A])
        u = fitz.Rect(min(d['rect'].x0 for d in A) - 0.5, min(d['rect'].y0 for d in A) - 0.1, max(d['rect'].x1 for d in A) + 0.5, max(d['rect'].y1 for d in A) + 0.1); take_out(p, [u], pad=6.0, expect=k)
        for d in A:
            r = d['rect']; sh = p.new_shape(); curve = r.width > 14; up = r.x0 > 66
            for it in d['items']:
                if curve: q = it[1:5]; sh.draw_bezier(q[0] + (0, P), q[1] + (0, P), q[2] + (0, -P), q[3] + (0, -P))
                elif it[0] == 'l':                                         # a stem: its head end moves, its top stays clear of the line above
                    a, b = sorted(it[1:3], key=lambda v: v.y); s = -P if up else P; sh.draw_line(fitz.Point(a.x, a.y + (0.0 if up else P)), fitz.Point(b.x, b.y + s))
                elif it[0] == 'c': s = -P if up else P; sh.draw_bezier(*(v + (0, s) for v in it[1:5]))
            sh.finish(color=d.get('color'), fill=d.get('fill'), width=d.get('width') or 0, lineCap=max(d['lineCap']) if d.get('lineCap') else 0, closePath=bool(d.get('closePath'))); sh.commit()
        log(n, 'two notes of the same height under a curve (a tie, by the book\'s own rule)', 'the second note higher: a slur', [54, y - 11, 78, y + 14])


def handbook(doc):
    for n in (11, 30, 31, 42, 44, 49, 52, 60, 61, 145): doc[n - 1].wrap_contents()
    line(doc[10], 11, 618.0, [('Checks the ticket: how many counts in', 'R', INK)])
    p = doc[29]
    for y, x0, x1 in ((285.7, 327.8, 378.7), (495.4, 154.8, 205.7)):
        r = find(p, 'on the staff', y=y); cut(p, r); a, b = T.write(p, (x0 + x1) / 2, r[4][0]['origin'][1], 'no ledger line', 'B', r[4][0]['size'], LAV, align='C'); note(30, 'on the staff', 'no ledger line', [a - 1, y - 9, b + 1, y + 4])
    p = doc[30]
    line(p, 31, 332.1, [('ladder. When a note climbs out, short lines appear one by one, only as', 'R', SLATE)])
    line(p, 31, 353.5, [('far as the note goes. Those short lines are the ledger lines.', 'R', SLATE)])
    line(p, 31, 439.3, [('Counting from the far end: the first ledger line is the one nearest the staff.', 'R', NAVY)], x=68.2)
    for r in [r for r in runs(p) if abs(r[0] - 627.5) < 1 or abs(r[0] - 649) < 1]:
        p.add_redact_annot(fitz.Rect(r[1] - 0.4, r[0] - 9, r[2] + 0.4, r[0] + 2)); p.apply_redactions(images=0, graphics=0, text=0); note(31, r[3], '(the first trap says it)', [r[1] - 1, r[0] - 14, r[2] + 1, r[0] + 5])
    line(doc[41], 42, 433.1, [('crotchet 1 + ½ = 1½. When you count, + is said “and”: “1 and 2 and”.', 'R', NAVY)])
    p = doc[43]; a, b = T.write(p, 551.5, 504.7, 'When you count, + is said “and”.', 'R', 12.67, SLATE, align='R'); note(44, '', 'how + is said', [a - 1, 492, b + 1, 509])
    p = doc[48]; line(p, 49, 310.6, [('Top number: how many counts. Bottom number:', 'B', NAVY)]); line(p, 49, 333.1, [('which note gets one count.', 'B', NAVY)])
    p = doc[51]; line(p, 52, 487.1, [('Slowly, count all six quavers. At speed, feel two beats, on 1 and 4:', 'R', SLATE)]); line(p, 52, 507.6, [('“1 + a, 2 + a”.', 'R', SLATE)])
    p = doc[59]
    for y, w, s in ((424.5, 'diminuendo', 'dim.'), (440.8, 'decrescendo', 'decresc.')):
        r = [r for r in runs(p) if r[0] == y and abs(r[1] - 196.4) < 1][0]; z = r[4][0]['size']; cut(p, r)
        x = T.write(p, 196.4, r[4][0]['origin'][1], w, 'B', z, NAVY)[1]; x = T.write(p, x, y, ' (', 'R', z, NAVY)[1]; x = T.write(p, x, y, s, 'R', z, NAVY, skew=0.25)[1]; x = T.write(p, x + 0.6, y, ')', 'R', z, NAVY)[1]; note(60, r[3], f'{w} ({s})', [195, y - 11, x + 1, y + 4])
    p = doc[30]; R = [d for d in p.get_drawings() if d['rect'].width > 400 and d['rect'].height < 1.5 and 640 < d['rect'].y0 < 690]; assert len(R) == 1, [d['rect'] for d in R]; d = R[0]; r = d['rect']; take_out(p, [r], pad=2.0)
    sh = p.new_shape(); sh.draw_rect(r - (0, 38, 0, 38)); sh.finish(fill=d['fill'], color=None, width=0); sh.commit(); note(31, 'the rule under the traps', '13 mm higher', [r.x0 - 1, r.y0 - 39, r.x1 + 1, r.y1 + 1])
    p = doc[144]
    for y, old, x0, new in ((239.2, 'top: how many beats; bottom:', 385.9, ' top: how many counts; bottom:'), (256.5, 'which note gets one beat', 308.2, 'which note gets one count')):
        r = [r for r in runs(p) if r[0] == y and r[1] > 300][0]; q = next(q for q in r[4] if old in q['text']); b = q['bbox']; cut(p, [y, b[0] + 0.8, b[2] - 0.8, q['text'], [q]])
        room = (r[4][-1]['origin'][0] - 2.4 if y == 256.5 else 552) - x0; w = T.width(new, 'R', q['size']); ws = min(0.0, (room - w) / new.count(' ')); assert ws > -1.5, ws      # the page number after it stays where it is
        x = T.write(p, x0, q['origin'][1], new, 'R', q['size'], NAVY, ws=ws)[1]
        assert x < 552; note(145, old, new.strip(), [x0 - 0.5, y - 10, max(x, r[2]) + 1, y + 4])
    for n in (61, 143):
        p = doc[n - 1]; p.wrap_contents(); r = [r for r in runs(p) if 'dots under a slur' in r[3]]; assert len(r) == 1, n; r = r[0]; q = next(q for q in r[4] if 'dots under a slur' in q['text']); b = q['bbox']; cut(p, [r[0], b[0] + 0.5, b[2] - 0.5, q['text'], [q]])
        x = T.write(p, q['origin'][0], q['origin'][1], q['text'].rstrip().replace('dots under a slur', 'dots with a slur'), 'R', q['size'], T.rgb(q['color']))[1]; note(n, 'dots under a slur', 'dots with a slur (under the notes, the dots are above it)', [b[0] - 1, b[1] - 1, max(x, b[2]) + 1, b[3] + 1])
    pair(doc[60], 'hb', 61, (421.1, 480.3), note)


def workbook(doc):
    for n in (31, 34, 44, 59): doc[n - 1].wrap_contents()
    W.say(doc, 31, 'Each note lasts half as long as the one above it.', 'On Handbook p. 40, each note lasts half as long as the one above it.')
    W.say(doc, 34, 'is counted +.', 'is counted +, said “and”.')
    W.say(doc, 44, 'Top number: how many beats. Bottom number (in simple time): which note gets one beat.', 'Top number: how many counts. Bottom number: which note gets one count.')
    W.say(doc, 44, 'How many beats?', 'How many counts?'); W.say(doc, 44, 'Write how many beats are in each bar', 'Write how many counts are in each bar')
    p = doc[43]; B = [r for r in runs(p) if r[3].strip() == 'beats' and 420 < r[0] < 620]; assert len(B) == 7, len(B)
    for r in B: W.say(doc, 44, 'beats', 'counts', y=r[0], x=r[1], at=r[2], align='R')
    pair(doc[58], 'wb', 59, (235.8, 346.8), W.log)


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); h, w = fitz.open(sys.argv[1]), fitz.open(sys.argv[2]); handbook(h); workbook(w)
    h.save(out + '/hb.pdf', garbage=3, deflate=True); w.save(out + '/wb.pdf', garbage=3, deflate=True); L = H.LOG + W.LOG
    json.dump(L, open(out + '/fix-1225y.json', 'w'), ensure_ascii=False, indent=1); print(len(L), 'changes on', len({(e['book'], e['page']) for e in L}), 'pages')
