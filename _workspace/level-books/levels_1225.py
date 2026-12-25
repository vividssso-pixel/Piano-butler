#!/usr/bin/env python3
"""The Handbook's own "The levels" pages (pp. 9-10) set from the house's list (25 Dec 2026, Library window 2).

    python3 levels_1225.py <handbook.pdf> <out.pdf> [--prove]

The house's room order changed on 25 Dec (f148d06; her yes 23 Dec 23:11 and 24 Dec 18:31). Rows move between lists and
columns, so p. 9 (Beginner, Prelim, Grade 1) and the left column of p. 10 (Grades 2, 3, 4) are taken out and set again:
order and sentences from house.json, each chapter's name and pages from the page that is there. p. 10's right column
(Grades 5 to 8) is not touched. --prove sets the OLD lists again with the same setter, to compare with the page that is there.
"""
import sys, os, json, re
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pbtext as T
NAVY, GREY, DOT = T.rgb(0x26296b), T.rgb(0x6d6f9c), (.8902, .8824, .9333)
COLS = {(9, 'L'): (43.5, 289.5), (9, 'R'): (306.0, 552.0), (10, 'L'): (43.5, 289.5)}
AREA = {(9, 'L'): (40, 219, 292.5, 740), (9, 'R'): (303, 219, 555, 740), (10, 'L'): (40, 79, 292.5, 778)}
SIZE = {9: (13.72, 10.07, 10.98), 10: (14.06, 10.31, 11.25)}
q = lambda y: round(y / 0.75) * 0.75                                    # the page's own grid


def read(doc):
    """What stands on the pages: [[level, sentence, [[name, pages], ...]], ...]"""
    out = []
    for key in COLS:
        pno, _ = key; x0, y0, x1, y1 = AREA[key]; name, small, big = SIZE[pno]; lines = {}
        for b in doc[pno - 1].get_text('dict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    x, y = s['origin']
                    if x0 <= x <= x1 and y0 <= y <= y1: lines.setdefault(round(y, 2), []).append((x, s['text'], s['size'], s['color']))
        for y in sorted(lines):
            L = sorted(lines[y]); sz = L[0][2]; navy = ''.join(t for x, t, z, c in L if c == 0x26296b).strip(); grey = ''.join(t for x, t, z, c in L if c != 0x26296b).strip()
            if abs(sz - name) < 0.1: out.append([navy, '', []]); last = y
            elif abs(sz - small) < 0.1: out[-1][1] += (' ' if out[-1][1] and not out[-1][1].endswith('-') else '') + grey
            else:
                if out[-1][2] and y - last < 15.0 and not grey: out[-1][2][-1][0] += ' ' + navy        # a name's second line
                else: out[-1][2].append([navy, grey])
                last = y
    return out


def wrap(text, size, w):
    out = ['']
    for word in re.findall(r'\S+?-(?=\w)|\S+', text):
        glue = '' if not out[-1] or out[-1].endswith('-') else ' '
        if out[-1] and T.width(out[-1] + glue + word, 'R', size) > w: out.append(word)
        else: out[-1] += glue + word
    return out


def head(page, pno, col, y, lv):
    x0, x1 = COLS[(pno, col)]; n, s, r = SIZE[pno]
    T.write(page, x0, y, lv[0], 'B', n, NAVY); lines = wrap(lv[1], s, x1 - x0 + 0.01)
    for i, t in enumerate(lines): T.write(page, x0, q(y + 13.5 + i * 13.2), t, 'R', s, GREY)
    b = q(y + 13.5 + (len(lines) - 1) * 13.2) + 6.0
    sh = page.new_shape(); sh.draw_rect(fitz.Rect(x0, b, x1, b + 1.5)); sh.finish(fill=NAVY, color=None, width=0); sh.commit()
    return b + 16.5


def rows(page, pno, col, y, items):
    """-> the last baseline"""
    x0, x1 = COLS[(pno, col)]; r = SIZE[pno][2]; f = float(y); sh = page.new_shape(); last = y
    for name, pages in items:
        w = x1 - x0 - (T.width(pages, 'R', r) + 7.0 if pages else 0); L = wrap(name, r, w)
        for i, t in enumerate(L): T.write(page, x0, q(f + i * 13.5), t, 'R', r, NAVY)
        if pages: T.write(page, x1, q(f), pages, 'R', r, GREY, align='R')
        f += (len(L) - 1) * 13.5; last = q(f)
        for k in range(82 * 2): sh.draw_rect(fitz.Rect(x0 + 1.5 * k, last + 4.5, x0 + 1.5 * k + 0.75, last + 5.25))
        f += 17.0 if pno == 9 else 17.12
    sh.finish(fill=DOT, color=None, width=0); sh.commit()
    return last


def lay(doc, lv, split):
    def clear(pno, cols):
        p = doc[pno - 1]
        for c in cols: p.add_redact_annot(fitz.Rect(AREA[(pno, c)]))
        p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED, text=fitz.PDF_REDACT_TEXT_REMOVE)
    clear(9, 'LR'); clear(10, 'L'); p = doc[8]
    y = rows(p, 9, 'L', head(p, 9, 'L', 233.25, lv[0]), lv[0][2])
    a = rows(p, 9, 'L', head(p, 9, 'L', q(y + 28.5), lv[1]), lv[1][2][:split])
    y = rows(p, 9, 'R', 232.5, lv[1][2][split:])
    b = rows(p, 9, 'R', head(p, 9, 'R', q(y + 28.5), lv[2]), lv[2][2])
    p = doc[9]; y = 90.0
    for l in lv[3:6]: y = rows(p, 10, 'L', head(p, 10, 'L', y, l), l[2]); e = y; y = q(y + 29.25)
    print('columns end at', a, b, 'and', e); assert max(a, b) < 760 and e < 775


if __name__ == '__main__':
    doc = fitz.open(sys.argv[1]); old = read(doc)
    if '--prove' in sys.argv: new, split = old, 6
    else:
        h = json.load(open(os.path.join(HERE, 'house.json'), encoding='utf-8')); title = {r['id']: r for r in h['rooms']}
        book = {}
        for l in old:
            for n, p in l[2]: book.setdefault(n, p)
        new = []
        for f in h['floors'][:6]:
            items = []
            for i in f['ids']:
                r = title[i]; t = r.get('en') or r.get('title') or r.get('t')
                if isinstance(t, (list, tuple)): t = t[0]
                t = 'Ear training' if '-ear-' in i else 'Review' if '-review-' in i else t
                assert t in book, (i, t, [k for k in book if k[:6] == str(t)[:6]]); items.append([t, book[t]])
            new.append([f['en'][0], f['en'][1], items])
        O = sorted((n, p) for l in old for n, p in l[2]); N = sorted((n, p) for l in new for n, p in l[2]); assert O == N, 'rows lost or added'
        for a, b in zip(old, new):
            if a != b: print(a[0], '|', b[1], '|', [x[0] for x in b[2]])
        split = 6
    lay(doc, new, split); doc.save(sys.argv[2], garbage=3, deflate=True)
    assert [[l[0], l[1], l[2]] for l in read(fitz.open(sys.argv[2]))] == new, 'the page read back does not say the list'
    print('read back: the pages say exactly the list')
