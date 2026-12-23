#!/usr/bin/env python3
"""Whole-book fixes, 23 Dec 2026 (Library window 2; her 20:57 "박자세기 추천대로" and the 4 Dec room order).

    python3 fix_1223.py <handbook.pdf> <workbook.pdf> <out dir>

1 Counting is written with + (her rule: 1 + 2 +, 1 e + a, triplets 1 + a). Every "&" that stands for the count's "and"
  becomes "+": Handbook pp. 44, 45, 52, 54, 136; Workbook pp. 35, 36, 37, 38 and the answers on p. 42.
  A "&" in a name stays (Read & listen, Rhythm & Bars and time).
2 The Handbook's "The levels" pages follow the house's room order (her 4 Dec call, drills.src.html HB_GRADE_FLOORS):
  p. 9  Beginner: Pulse and tempo, Notes, Rests, Bar lines (was: Bar lines before Notes); its sentence the same way.
  p. 9  Prelim:   Road signs before Repeats.
  p. 10 Grade 2:  Triplets before Upbeats; its sentence the same way.
As hb_fix_1216.py: the old letters are taken out (text only) and the new ones written in the books' own fonts, size, colour, baseline.
Writes <out dir>/hb.pdf, <out dir>/wb.pdf and <out dir>/fix-1223.json (every change and where).
"""
import sys, os, re, json
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pbtext as T
from levelbook import segments, strike, strip, box

NAME_AMP = re.compile(r'Read &|READ &|& listen|& LISTEN|& Bars|& BARS|Q&A|R&B')
LOG = []


def note(book, page, old, new, boxes): LOG.append({'book': book, 'page': page, 'old': old, 'new': new, 'boxes': boxes})


def retail(page, seg, new_text):
    """Write the line again from its first changed letter; every letter keeps its own font, size and colour."""
    old = seg.text; a = next(i for i in range(min(len(old), len(new_text))) if old[i] != new_text[i])
    assert len(old) == len(new_text), 'same length only (one sign for another)'
    for c in seg.chars[a:]: assert c[2] is not None and not c[5], (old, c)
    strike(page, [strip(seg, a)])
    x = seg.chars[a][1]; runs = []
    for c, ch in zip(seg.chars[a:], new_text[a:]):
        att = (c[2], c[3], c[4])
        if runs and runs[-1][0] == att: runs[-1][1] += ch
        else: runs.append([att, ch])
    xs = x
    for (k, size, col), txt in runs: _, x = T.write(page, x, seg.y, txt, k, size, T.rgb(col))
    return [box(seg), box((xs, seg.y, x), seg.size)]


def centred(page, seg, i, new):
    """One sign for another on the same spot: the new one sits where the old one's middle was (count signs under notes)."""
    ch, x, k, size, col, it = seg.chars[i]
    adv = T.width(ch, k, size); cx = x + adv / 2
    strike(page, [strip(seg, i, i + 1)])
    w = T.width(new, k, size)
    T.write(page, cx - w / 2, seg.y, new, k, size, T.rgb(col))
    return [[x - 1.5, seg.y - size - 1.5, x + adv + 1.5, seg.y + size * 0.35 + 1.5]]


def plus(doc, book):
    for pno in range(doc.page_count):
        page = doc[pno]
        todo = [g for g in segments(page) if '&' in g.text and not NAME_AMP.search(g.text)]
        # the Handbook splits "Read &" / "& listen)" over two lines: keep those (a name)
        for g in todo:
            if re.fullmatch(r'[&a]+', g.text):                       # count signs standing alone under the notes
                boxes = []
                for i in [i for i, c in enumerate(g.chars) if c[0] == '&'][::-1]: boxes += centred(page, g, i, '+')
                note(book, pno + 1, g.text, g.text.replace('&', '+'), boxes)
            else:
                new = g.text.replace('&', '+')
                note(book, pno + 1, g.text, new, retail(page, g, new))


def row(page, y, name, num, col_x, right):
    S = segments(page)
    n = [g for g in S if abs(g.y - y) < 0.6 and abs(g.x0 - col_x) < 1.0]; assert len(n) == 1, (y, n)
    m = [g for g in S if abs(g.y - y) < 0.6 and abs(g.x1 - right) < 1.5 and g is not n[0]]; assert len(m) == 1, (y, m)
    return n[0], m[0]


def levels(doc):
    def rows_to(pno, col_x, right, order):
        """order: [(y, old name, new name)]: the rows at these baselines get these names, each with its own page numbers."""
        page = doc[pno - 1]; got = {}
        for y, old, new in order:
            n, m = row(page, y, old, None, col_x, right); assert n.text == old, (n.text, old); got[old] = (n, m)
        strike(page, [strip(g) for pair in got.values() for g in pair])
        for y, old, new in order:
            n, m = got[old]; n2, m2 = got[new]
            T.write(page, n.x0, n.y, n2.text, 'R', n.size, T.rgb(n.color))
            x0, x1 = T.write(page, right_edge(m), m.y, m2.text, 'R', m.size, T.rgb(m.color), align='R')
            note('hb', pno, f'{n.text} {m.text}', f'{n2.text} {m2.text}', [box(n), box(m), box((n.x0, n.y, n.x0 + T.width(n2.text, "R", n.size)), n.size), box((x0, m.y, x1), m.size)])
    def right_edge(m): return m.x1
    def sentence(pno, old, new):
        page = doc[pno - 1]; g = [g for g in segments(page) if g.text == old]; assert len(g) == 1, (pno, old, g)
        g = g[0]; strike(page, [strip(g)])
        x0, x1 = T.write(page, g.x0, g.y, new, g.key, g.size, T.rgb(g.color))
        note('hb', pno, old, new, [box(g), box((x0, g.y, x1), g.size)])
    rows_to(9, 43.5, 289.5, [(397.5, 'Bar lines', 'Notes'), (414.0, 'Notes', 'Rests'), (431.25, 'Rests', 'Bar lines')])
    sentence(9, 'the beat and bar lines, notes and rests, loud and soft,', 'the beat, notes and rests, bar lines, loud and soft,')
    rows_to(9, 306.0, 552.0, [(232.5, 'Repeats', 'Road signs'), (249.75, 'Road signs', 'Repeats')])
    S = segments(doc[9]); up = [g for g in S if g.text == 'Upbeats (anacrusis)'][0]; tr = [g for g in S if g.text == 'Triplets'][0]
    rows_to(10, 43.5, 289.3, [(up.y, 'Upbeats (anacrusis)', 'Triplets'), (tr.y, 'Triplets', 'Upbeats (anacrusis)')])
    s = [g for g in S if 'upbeats and triplets' in g.text]; assert len(s) == 1, s
    sentence(10, s[0].text, s[0].text.replace('upbeats and triplets', 'triplets and upbeats'))


if __name__ == '__main__':
    hbp, wbp, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
    hb = fitz.open(hbp); wb = fitz.open(wbp)
    plus(hb, 'hb'); plus(wb, 'wb'); levels(hb)
    hb.save(os.path.join(out, 'hb.pdf'), garbage=3, deflate=True); wb.save(os.path.join(out, 'wb.pdf'), garbage=3, deflate=True)
    json.dump(LOG, open(os.path.join(out, 'fix-1223.json'), 'w'), ensure_ascii=False, indent=1)
    for e in LOG: print(f"{e['book']} p. {e['page']:3}: {e['old']!r} -> {e['new']!r}")
    print(len(LOG), 'changes on', len({(e['book'], e['page']) for e in LOG}), 'pages')
