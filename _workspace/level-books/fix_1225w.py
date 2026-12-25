#!/usr/bin/env python3
"""Whole Workbook, 25 Dec 2026 evening: what a child cannot do alone, first batch (Library window 2; her 17:11 "다음").

    python3 fix_1225w.py <workbook.pdf> <out dir>

From the readers' lists of 23 and 24 Dec (feedback inbox), Beginner to Grade 2; only what needs no call of hers.
1 "Not sure? The Remember line in this chapter helps." (30 pages) was mostly untrue, and the Use pages print no such line.
  Now: "Not sure? Read Handbook p. N again." with the room's own page(s), from house.json.
2 Boxes and lines too small for their word: pp. 17, 46, 62, 66 (and p. 85: the short forms are allowed).
3 Words a child cannot follow, or that asked for something no page had taught: pp. 6, 12, 13, 32, 34, 45, 50, 53, 73, 74,
  75, 77, 132; two tasks named "piano" / "Play it" that are not played: pp. 47, 62.
4 p. 134 ex. 2: the checks were printed in the order asked for; now mixed.
5 pp. 23, 24: 27 key-counts and no keyboard on the page: a two-octave keyboard at the foot.
Answers rows that follow: pp. 27 (p. 13), 56 (p. 45), 144 (p. 134).
"""
import sys, os, json, re
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pbtext as T
from fix_1225 import take_out
NAVY, CORAL, GREY = T.rgb(0x26296b), T.rgb(0xe4572e), T.rgb(0x6d6f9c)
LOG = []; TH = ' '
house = json.load(open(os.path.join(HERE, 'house.json'), encoding='utf-8'))


def runs(page):
    """[(baseline, x0, x1, text, spans)]: spans of one baseline that touch."""
    S = sorted(((round(s['origin'][1], 1), s['origin'][0], s['bbox'][2], s) for b in page.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'].strip()), key=lambda t: t[:2]); out = []
    for y, a, b, s in S:
        if out and out[-1][0] == y and a - out[-1][2] < 4.5: out[-1][2] = b; out[-1][3] += s['text']; out[-1][4].append(s)
        else: out.append([y, a, b, s['text'], [s]])
    return out


def cut(page, r):
    n = len(page.get_text('words')); k = len(r[3].split())
    page.add_redact_annot(fitz.Rect(r[1] - 0.4, r[0] - 5.0, r[2] + 0.4, r[0] + 0.5))
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE, text=fitz.PDF_REDACT_TEXT_REMOVE)
    m = len(page.get_text('words')); assert n - m in (k, k - 1, k + 1), ('words', r[3], n, m, k)


def find(page, old, y=None, x=None):
    g = [r for r in runs(page) if old in r[3] and (y is None or abs(r[0] - y) < 1) and (x is None or abs(r[1] - x) < 3)]
    assert len(g) == 1, (old, [(q[0], q[1], q[3]) for q in g]); return g[0]


def say(doc, n, old, new, y=None, x=None, at=None, align='L', right=552.6):
    """In the run that holds `old`, `new` stands instead; the whole run is written again on its own baseline."""
    p = doc[n - 1]; r = find(p, old, y, x); s = r[4][0]; f = s['font']; key = 'B' if s['flags'] & 16 else 'R'
    assert all(bool(q['flags'] & 16) == (key == 'B') and q['color'] == s['color'] for q in r[4]), ('mixed run', r[3])
    text = r[3].replace(old, new).strip(); cut(p, r); x0 = r[1] if at is None else at
    a, b = T.write(p, x0, s['origin'][1], text, key, s['size'], T.rgb(s['color']), align=align); assert b < right, (n, text, b)
    LOG.append({'book': 'wb', 'page': n, 'old': r[3].strip(), 'new': text, 'boxes': [[round(min(a, r[1]) - 1, 1), round(r[0] - 11.5, 1), round(max(b, r[2]) + 1, 1), round(r[0] + 5, 1)]]})


def shapes(page, rect):
    R = fitz.Rect(rect); return [d for d in page.get_drawings() if R.contains(d['rect']) and (d['rect'].width > 0.01 or d['rect'].height > 0.01)]


def log(n, old, new, *boxes): LOG.append({'book': 'wb', 'page': n, 'old': old, 'new': new, 'boxes': [[round(v, 1) for v in b] for b in boxes]})


def widen(doc, n, area, width, what):
    """The answer boxes inside this area grow to the right."""
    p = doc[n - 1]; B = [d for d in shapes(p, area) if 25 < d['rect'].width < 40 and 15 < d['rect'].height < 28 and d['type'] == 's']; assert B, n
    for d in B: take_out(p, [d['rect'] + (-0.6, -0.6, 0.6, 0.6)], pad=2.0)
    for d in B:
        r = d['rect']; w = d['width']; sh = p.new_shape(); q = fitz.Rect(r.x0, r.y0, r.x0 + width, r.y1); sh.draw_rect(q); sh.finish(color=d['color'], fill=(1, 1, 1), width=w); sh.commit()
        log(n, 'an answer box 12 mm wide', f'{what}: {width / 72 * 25.4:.0f} mm wide', [r.x0 - 1.5, r.y0 - 1.5, r.x0 + width + 1.5, r.y1 + 1.5])
    return len(B)


def keyboard(p, x0, y0, kw=20.0, h=58.0, n=15):
    sh = p.new_shape()
    for i in range(n): sh.draw_rect(fitz.Rect(x0 + i * kw, y0, x0 + (i + 1) * kw, y0 + h))
    sh.finish(color=NAVY, fill=(1, 1, 1), width=0.9)
    for i in range(n - 1):
        if i % 7 in (0, 1, 3, 4, 5): sh.draw_rect(fitz.Rect(x0 + (i + 1) * kw - 5.8, y0, x0 + (i + 1) * kw + 5.8, y0 + h * 0.62))
    sh.finish(color=NAVY, fill=NAVY, width=0.5); sh.commit()
    for i in range(0, n, 7): T.write(p, x0 + (i + 0.5) * kw, y0 + h - 6.0, 'C', 'B', 10.5, NAVY, align='C')


def main(doc):
    # 1 --- where to look when not sure
    byp = {}
    for r in house['rooms']:
        m = re.match(r'(\d+)(?:[–-](\d+))?$', r.get('pages') or '')
        if m: byp[int(m.group(1))] = (int(m.group(1)), int(m.group(2) or m.group(1)))
    done = 0
    for i, p in enumerate(doc):
        if 'The Remember line in this chapter helps.' not in p.get_text(): continue
        hd = re.sub(r'\s', '', ''.join(r[3] for r in runs(p) if r[0] < 45)); k = int(re.search(r'HANDBOOKPP?\.(\d+)', hd).group(1)); a, b = {49: (40, 54), 76: (79, 80)}.get(i + 1) or byp.get(k) or next(v for v in byp.values() if v[0] <= k <= v[1])       # two rooms whose own page leaves one statement unanswered (review 14)
        say(doc, i + 1, 'The Remember line in this chapter helps.', f'Read Handbook p.{TH}{a} again.' if a == b else f'Read Handbook p.{TH}{a} and p.{TH}{b} again.'); done += 1
    assert done == 30, done
    # 2 --- room to write
    assert widen(doc, 17, [350, 160, 395, 250], 84.0, 'room for "Middle C"') == 3
    assert widen(doc, 66, [350, 280, 395, 400], 84.0, 'room for "change"') == 4
    p = doc[61]; B = [d for d in shapes(p, [160, 245, 552, 262])]; assert len(B) == 5, [(d['rect'], d['type']) for d in B]
    col, w = B[0]['color'] or B[0]['fill'], B[0]['width'] or B[0]['rect'].height; y = B[0]['rect'].y0 + B[0]['rect'].height / 2
    for d in B: take_out(p, [d['rect']], pad=3.0)
    say(doc, 62, 'Largo', 'Largo', y=251.2, at=50.0)
    sh = p.new_shape()
    for k in range(5): sh.draw_line((92.0 + 92.0 * k, y), (92.0 + 92.0 * k + 84.0, y))
    sh.finish(color=col, width=w); sh.commit(); log(62, 'five blanks 17 mm long for the speed words', 'five blanks 30 mm long', [90, 243, 554, 262])
    say(doc, 85, 'Write the kind of each white-key triad.', 'Write the kind of each white-key triad: maj, min or dim.'); say(doc, 85, 'major', 'maj', y=585.8, at=155.5, align='C')
    p = doc[45]; area = [140, 226, 450, 282]; D = shapes(p, area); one = find(p, '1', y=274.1); cut(p, one)
    boxes = sorted((d for d in D if 7 < d['rect'].width < 14 and 7 < d['rect'].height < 15 and 's' in d['type'] and d['rect'].y0 > 255), key=lambda d: d['rect'].x0); assert len(boxes) == 7, [(d['rect'], d['type']) for d in D]
    music = [d for d in D if d not in boxes]; take_out(p, [area], pad=0.0)
    X0 = min(d['rect'].x0 for d in music); X1 = max(d['rect'].x1 for d in music); Y0 = min(d['rect'].y0 for d in music); s = 1.5; ox = 298.0 - (X1 - X0) * s / 2; oy = 231.0
    P = lambda q: fitz.Point(ox + (q.x - X0) * s, oy + (q.y - Y0) * s)
    for d in music:
        sh = p.new_shape()
        for it in d['items']:
            if it[0] == 'l': sh.draw_line(P(it[1]), P(it[2]))
            elif it[0] == 'c': sh.draw_bezier(*(P(q) for q in it[1:5]))
            elif it[0] == 're': sh.draw_rect(fitz.Rect(P(it[1].tl), P(it[1].br)))
            elif it[0] == 'qu': sh.draw_quad(fitz.Quad(*(P(q) for q in it[1])))
        sh.finish(color=d.get('color'), fill=d.get('fill'), width=(d.get('width') or 0) * (s if d.get('color') else 0), even_odd=bool(d.get('even_odd')), closePath=bool(d.get('closePath')), lineCap=max(d['lineCap']) if d.get('lineCap') else 0); sh.commit()
    top = oy + (max(d['rect'].y1 for d in music) - Y0) * s
    xs = [(one[1] + one[2]) / 2] + [(d['rect'].x0 + d['rect'].x1) / 2 for d in boxes]; sh = p.new_shape()
    for k, x in enumerate(xs):
        x = ox + (x - X0) * s
        if k: sh.draw_rect(fitz.Rect(x - 12, 272.0, x + 12, 291.0))
        else: T.write(p, x, 286.0, '1', 'B', 13.0, CORAL, align='C')
    sh.finish(color=boxes[0]['color'], width=boxes[0]['width']); sh.commit(); print('p. 46: music foot', round(top, 1))
    log(46, 'the 6/8 line with boxes 4 mm wide', 'the same line 1.6 times larger, boxes 8 x 7 mm', [44, 224, 553, 296])
    # 3 --- words
    say(doc, 6, 'and circle one thing to work on', 'and tick one thing to work on')
    say(doc, 12, 'from Middle C.', 'from Middle C (count Middle C as 1).')
    for old, new, c in (('A in a space', 'C in a space', 104.5), ('B on a line', 'F on a line', 233.5), ('G on a line', 'A on a line', 362.0)): say(doc, 13, old, new, y=558.0, at=c, align='C')
    say(doc, 32, 'Turn every head into a crotchet: add a stem. The first is done.', 'Add a stem to each head. Below the middle line: up, on the right. On it or above it: down, on the left.')
    say(doc, 34, 'Write a count in every box, then sing it as you clap. The first is', 'Write a count in every box, then sing and clap it. The first is')
    say(doc, 34, 'done.', 'done. The quaver after the dotted crotchet is counted +.', y=600.8)
    say(doc, 45, 'Draw one note or rest in the dashed', 'Draw one note in the dashed')
    say(doc, 50, 'Write a count in every other box.', 'Write the count in each box.')
    say(doc, 50, 'Triplets are on Handbook p. 44. Triplets and semiquavers: tap a steady beat with your foot and clap', f'Tap a steady beat with your foot and clap while counting aloud: 1 + a for a triplet, 1 e + a for four')
    say(doc, 50, 'while counting aloud. Tick a circle each day it is steady.', f'semiquavers (Handbook p.{TH}44). Tick a circle each day it is steady.')
    say(doc, 50, 'Find each of these in a piece you are learning.', 'Find each of these in any piece in your books. Write “none” if you cannot find one.')
    say(doc, 53, 'Find each of these in a piece you are learning.', 'Find each of these in any piece in your books. Write “none” if you cannot find one.')
    say(doc, 53, 'Fine or Coda', 'Fine'); say(doc, 53, 'A B Fine C D D.C. al Fine', 'A B (Fine) C D (D.C. al Fine)')
    for n, y in ((50, 660.8), (53, 441.8)):                                # the column's heading follows: 'FIND'
        p = doc[n - 1]; r = find(p, 'LEARNING', y=y); p.add_redact_annot(fitz.Rect(73.0, y - 5, r[2] + 1, y + 0.5)); p.apply_redactions(images=0, graphics=0, text=0); left = [q[3].strip() for q in runs(p) if q[0] == y][0]; assert left == 'FIND', left
        log(n, 'FIND IN A PIECE YOU ARE LEARNING', 'FIND', [48, y - 8, 222, y + 3])
    p = doc[33]; D = shapes(p, [140, 640, 470, 675]); B = sorted((d for d in D if 7 < d['rect'].width < 14 and 9 < d['rect'].height < 16), key=lambda d: d['rect'].x0); assert len(B) == 8, [(d['rect'], d['type']) for d in D]
    J = [d for d in D if d['rect'].width > 14 and d['rect'].height < 1.5 and d['rect'].y0 > B[0]['rect'].y0]; assert len(J) == 2, [d['rect'] for d in J]
    X = [(d['rect'].x0 + d['rect'].x1) / 2 for d in B]; y0 = B[0]['rect'].y0 - 1.0; one = find(p, '1', y=662.5); take_out(p, [d['rect'] + (-0.5, -0.5, 0.5, 0.5) for d in B], pad=4.0); sh = p.new_shape()
    for x in X: sh.draw_rect(fitz.Rect(x - 9.2, y0, x + 9.2, y0 + 19.0))
    sh.finish(color=B[0]['color'], fill=(1, 1, 1), width=B[0]['width']); sh.commit(); log(34, 'ex. 3: count boxes 4 mm wide', '6.5 mm wide', [140, 640, 470, 675])
    doc[52].wrap_contents(); T.write(doc[52], 43.5, 331.5, 'D.C. al Fine: go back to the beginning, then stop at Fine.', 'R', 11.25, NAVY); log(53, 'ex. 2 asks for "D.C. al Fine", which no page explains', 'one line that says it', [42, 320, 400, 336])
    say(doc, 73, 'degrees', 'notes', y=369.0); say(doc, 73, 'semitones between', 'semitones between', y=355.5); say(doc, 73, 'between each pair of degrees', 'between each pair of notes')
    say(doc, 73, 'every letter appears once', 'every letter is used')
    say(doc, 74, 'three degrees move', 'three notes move')
    say(doc, 77, 'share every note', 'share a key signature')
    say(doc, 132, 'faster to fix a slip', 'playing faster to fix a slip')
    say(doc, 47, 'Try it at the piano', 'Move it'); say(doc, 62, 'Play it', 'Move it')
    p = doc[74]; g = find(p, 'G', y=261.0); cut(p, g); L = [d for d in shapes(p, [75, 262, 552, 268]) + shapes(p, [75, 358, 552, 366])]; assert len(L) == 6, [(d['rect']) for d in L]
    for d in L: take_out(p, [d['rect']], pad=2.0)
    M = [r for r in runs(p) if r[3].strip() == 'major' and r[0] > 200]; assert len(M) == 6
    for r in M: cut(p, r)
    for r in M:
        d = next(d for d in L if abs(d['rect'].y0 - r[0]) < 12 and -5 < d['rect'].x0 - r[2] < 12); x1 = d['rect'].x1; yy = d['rect'].y0 + d['rect'].height / 2
        a, b = T.write(p, x1, r[0], 'major', 'R', 10.875, GREY, align='R'); sh = p.new_shape(); sh.draw_line((r[1], yy), (a - 5.0, yy)); sh.finish(color=d['color'] or d['fill'], width=d['width'] or d['rect'].height); sh.commit()
        if r is M[0]: T.write(p, (r[1] + a - 5.0) / 2, 261.0, 'G', 'B', 10.875, CORAL, align='C')
        log(75, '"major ____"', '"____ major", as it is said', [r[1] - 1.5, r[0] - 12, x1 + 1.5, yy + 2])
    # 4 --- the scan, mixed
    p = doc[133]; Y = [543.0, 570.8, 598.5, 626.2, 654.0]; O = ['time', 'first notes', 'rhythm', 'patterns', 'marks']; N = ['patterns', 'time', 'marks', 'first notes', 'rhythm']
    for y, o, m in zip(Y, O, N): say(doc, 134, o, m, y=y, x=50)
    # 5 --- a keyboard to count on
    for n, y0 in ((23, 722.0), (24, 690.0)):
        doc[n - 1].wrap_contents(); T.write(doc[n - 1], 43.5, y0 + 32, 'Count on these keys.', 'R', 11.25, NAVY); keyboard(doc[n - 1], 250.0, y0); log(n, 'no keyboard on the page', 'a two-octave keyboard, its Cs marked', [42, y0 - 2, 553, y0 + 60])
    # answers
    say(doc, 27, 'bass A space 1, B line 2, G line 1, E space 3', 'bass C space 2, F line 4, A line 5, E space 3')
    say(doc, 56, 'minim, carriage 3 a minim (in 3/4, beats 2 and 3 are not one minim rest); 4/4 carriage 1 a minim (or', 'minim, carriage 3 a minim; 4/4 carriage 1 a minim, carriage 2 a minim.')
    r = find(doc[55], 'a minim rest), carriage 2 a minim', y=246.8); cut(doc[55], r); log(56, r[3], '(taken into the line above)', [r[1] - 1, r[0] - 11, r[2] + 1, r[0] + 4])
    r = find(doc[143], 'key 1, time 2, first notes 3'); print(r[3], [(s['text'], s['flags'] & 16) for s in r[4]][:3])
    say(doc, 144, 'key 1, time 2, first notes 3, rhythm 4, patterns 5, marks 6', 'key 1, patterns 5, time 2, marks 6, first notes 3, rhythm 4')


if __name__ == '__main__':
    doc = fitz.open(sys.argv[1]); os.makedirs(sys.argv[2], exist_ok=True); main(doc)
    doc.save(os.path.join(sys.argv[2], 'wb.pdf'), garbage=3, deflate=True); json.dump(LOG, open(os.path.join(sys.argv[2], 'fix-1225w.json'), 'w'), ensure_ascii=False, indent=1)
    print(len(LOG), 'changes on', len({e['page'] for e in LOG}), 'pages')
