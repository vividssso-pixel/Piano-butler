#!/usr/bin/env python3
"""The Piano Butler, all in one: the whole Handbook and the whole Workbook in ONE book (her 29 Dec 2026: the all-in-one must hold everything; the level books and
one book of all of them, both). Beginner to Grade 8, room by room as in the level books (levelbook.py does the pages), then the Workbook's reviews and progress
pages, the glossary, and the answers at the back. One numbering: every 'p. N' in it names a page of this book.

    python3 allbook.py <handbook.pdf> <workbook.pdf> <house_books.json> <out.pdf>

Left out on purpose: the two books' own covers, contents, how-to pages and part openers, the index (its numbers are the Handbook's), the Workbook's answer pages as
pages (their rows are at the back). 'How to practise piano' (out of the Prelim book, her 26 Dec) is in, at the end of Prelim: this book holds everything."""
import sys, os, re, json
import pymupdf as fitz
import levelbook as L
from levelbook import *
hbp, wbp, hj, outfn = sys.argv[1:5]
house = json.load(open(hj)); hb, wb = fitz.open(hbp), fitz.open(wbp)
next(f for f in house['floors'] if f['en'][0] == 'Prelim')['ids'].insert(-2, 'hbr-L2')
NAME = 'All in one'
SAY = 'The whole Handbook and the whole Workbook in one book, from Beginner to Grade 8: read about it, then write it, room by room.'
floors = house['floors']; ids = [i for f in floors for i in f['ids'] if '-ear-' not in i and 'review' not in i]
house['floors'] = floors + [{'ids': ids, 'en': [NAME, SAY], 'ko': [NAME, '']}]
NCONT = 3
GLOSS = [p for p in range(140, hb.page_count + 1) if any(55 < g.y < 80 and g.text.startswith('GLOSSARY') and g.color == CORAL for g in segments(hb[p - 1]))]
INDEXP = [p for p in range(140, hb.page_count + 1) if any(55 < g.y < 80 and g.text.startswith('INDEX') and g.color == CORAL for g in segments(hb[p - 1]))]; GLOSS += INDEXP
IDX = re.compile(r'(?:(?<=[ \u00a0])|(?<=^))(\d+)(?=,|$)')


class All(L.Book):
    def __init__(s):
        super().__init__(hb, wb, house, 'allinone')
        s.of = {i: f['en'][0] for f in floors for i in f['ids']}
        s.back = []                                                   # (review page, progress page, part)
        for p in range(1, wb.page_count + 1):
            lab = [g.text for g in segments(wb[p - 1]) if 55 < g.y < 80 and g.color == CORAL]
            if lab and lab[0].endswith('· REVIEW'): s.back.append((p, p + 1, lab[0][:-9]))
    def number(s):
        s.seq = [('cover', None, None), ('front', None, None)] + [('contents', k, None) for k in range(NCONT)]
        for r in s.plan: s.seq += [('hb', p, r) for p in r['hb']] + [('wb', p, r) for p in r['wb']]
        for a, b, t in s.back: s.seq += [('back', a, t), ('back', b, t)]
        s.seq += [('gloss', p, None) for p in GLOSS]
        s.hbmap = {p: i + 1 for i, (k, p, r) in enumerate(s.seq) if k in ('hb', 'gloss')}
        s.wbmap = {p: i + 1 for i, (k, p, r) in enumerate(s.seq) if k in ('wb', 'back')}
        for r in s.plan: r['read'] = [s.hbmap[p] for p in r['hb']]; r['write'] = [s.wbmap[p] for p in r['wb']]
    def practise(s, old, src, room):
        return super().practise(old, src, room) if room['write'] else 'the drill in the app'
    def sentence_refs(s, g, src, workbook=False):
        eds = []; taken = []; book = 'wb' if workbook else 'hb'
        def put(a, b, new): eds.append((a, b, new)); taken.append((a, b))
        for pat, new in HAND.get((book, src), []) + (HAND[book]):
            for m in re.finditer(pat, g.text):
                put(*m.span(), re.sub(r'\{(\d+)\}', lambda q: str(s.hbmap[int(q[1])]), new))
        free = lambda m: not any(a <= m.start() < b for a, b in taken)
        if src in INDEXP and not workbook:
            for m in IDX.finditer(g.text):
                n = int(m[1])
                if n in s.hbmap: eds.append((*m.span(), str(s.hbmap[n])))
                else: BAD.append(f'index: {g.text!r}')
            return eds
        own = s.wbmap if workbook else s.hbmap
        for rx, mp in ((PAGEW, own), (REF, s.hbmap)):
            for m in rx.finditer(g.text):
                if not free(m): continue
                k = 2 if rx is PAGEW else 3; a, b = int(m[k]), int(m[k + 1] or m[k])
                if a not in mp or b not in mp: BAD.append(f'{book} p. {src}: {g.text!r}'); continue
                eds.append((m.start(k), m.end(k), str(mp[a])))
                if m[k + 1]: eds.append((m.start(k + 1), m.end(k + 1), str(mp[b])))
                if rx is REF and m[1]: eds.append((m.start(1), m.end(1), ''))
        return eds
    def plain(s, page, newp, src, workbook, left, area):               # a review, a progress page, a glossary page: head, foot, page numbers
        L.lean_now(s.wb if workbook else s.hb, src); segs = segments(page); head = [g for g in segs if g.y < 45 and abs(g.size - 7.125) < 0.05]; assert len(head) == 2, (src, head)
        s.spaced(page, newp, head[0], left, LS_HEAD, 'L', 'head'); s.foot(page, newp, segs, page.rect.width)
        for g in segs:
            if g.y < 80 or g.y > 803: continue
            if g.text == 'HANDBOOK': s.spaced(page, newp, g, 'PAGE', .12, 'L', 'column', key=g.key); continue
            eds = s.sentence_refs(g, src, workbook)
            if eds: s.tail(page, newp, g, eds, 'sentence', goes_on(g, segs), right_of(g, segs))


BAD = []
_h = [e for e in json.load(open(os.path.join(HERE, 'byhand.json')))]
HAND = {'hb': [(r'the next chapter\b', 'the next room')], 'wb': [(r'with the answers on page[' + SP + r']?\d+', 'with the answers at the back'), (r'its chapter of the Handbook', 'its room')]}
HAND[('hb', 32)] = []
for k, v in json.load(open(os.path.join(HERE, 'byhand_all.json'))).items(): HAND[(k[:2], int(k[2:]))] = [tuple(x) for x in v]


def front_all(B, out):
    src = L.Book.__init__                                              # the level books' page 2, with this book's lines
    L.front(B, out, 'teacher'); pg = out[-1]
    S = {g.text: g for g in segments(pg)}
    for old, new in ((next(t for t in S if t.startswith('(')), 'Page numbers'), ('A level in brackets is where you learn that idea.', 'Every number is a page of this book.'), ('At the back of this copy.', 'At the back of this book.')):
        g = S[old]; strike(pg, [strip(g)]); T.write(pg, g.x0, g.y, new, g.key, g.size, T.rgb(g.color))


def contents_all(B, out, k, rows, ans):
    pg = blank_body(out, B.hb); newp = len(out); nm, B.name = B.name, 'All in one'; body_head(B, pg, 'CONTENTS', newp); B.name = nm
    x, right = 43.5, 552.0
    spaced_new(pg, x, 72.75, 'THE ROOMS OF THIS BOOK' + (' · CONTINUED' if k else ''), 8.625, CORAL, LS_LABEL)
    y = 72.75
    if not k: T.write(pg, x, 108.75, 'All in one', 'P', 32.0, T.rgb(NAVY)); y = 112.0
    y += 14; per = rows[k]; pitch = min(23.0, (790.0 - y) / len(per))
    for kind, n, name, rd, wr in per:
        yb = y + pitch * 0.68
        if kind == 'level':
            T.write(pg, x, yb, name, 'P', 15.0, T.rgb(NAVY)); rule(pg, x, right, y + pitch, T.rgb(NAVY))
            if n != 'back':
                for q, c in (('READ', 448.0), ('WRITE', 546.0)): spaced_new(pg, c - 0.16 * 7.5, yb, q, 7.5, HEADGREY, 0.16, 'R')
        else:
            T.write(pg, x + 6, yb, n, 'B', 11.0, T.rgb(CORAL)); T.write(pg, x + 36, yb, name, 'R', 11.0, T.rgb(NAVY))
            T.write(pg, 448.0, yb, rd, 'R', 11.0, T.rgb(GREY), align='R'); T.write(pg, 546.0, yb, wr, 'R', 11.0, T.rgb(GREY), align='R'); rule(pg, x, right, y + pitch)
        y += pitch


B = All(); B.number(); out = fitz.open(); n_body = len(B.seq)
rows = []
for f in floors:
    rs = [r for r in B.plan if r['id'] in f['ids']]
    rows.append([('level', '', f['en'][0], '', '')] + [('room', str(r['n']), r['name'].split(':')[0] if len(r['name']) > 60 else r['name'], span_txt(r['read']), span_txt(r['write']) or 'in the app') for r in rs])
back = [('level', 'back', 'At the back', '', '')] + [('room', '', f'Review and my progress: {t[0] + t[1:].lower()}', '', f'{B.wbmap[a]}–{B.wbmap[b]}') for a, b, t in B.back] \
     + [('room', '', 'Glossary', span_txt([B.hbmap[p] for p in GLOSS if p not in INDEXP]), ''), ('room', '', 'Index', span_txt([B.hbmap[p] for p in INDEXP]), ''), ('room', '', 'Answers', str(n_body + 1), '')]
rows.append(back); pages = [[]]; tot = sum(map(len, rows)); cap = tot / NCONT + 4
for r in rows:
    if len(pages[-1]) + len(r) > cap and len(pages) < NCONT: pages.append([])
    pages[-1] += r
assert len(pages) == NCONT, len(pages)
for i, (kind, src, room) in enumerate(B.seq):
    newp = i + 1; B.name = NAME
    if kind == 'cover': cover(B, out, 'student')
    elif kind == 'front': front_all(B, out)
    elif kind == 'contents': contents_all(B, out, src, pages, n_body + 1)
    elif kind in ('hb', 'wb'):
        doc = hb if kind == 'hb' else wb; B.name = B.of[room['id']]; out.insert_pdf(doc, from_page=src - 1, to_page=src - 1, final=False)
        try: (B.lesson if kind == 'hb' else B.practice)(out[-1], newp, src, room)
        except AssertionError as e: BAD.append(f'{kind} p. {src}: {e}')
    else:
        doc = wb if kind == 'back' else hb; out.insert_pdf(doc, from_page=src - 1, to_page=src - 1, final=False)
        try: B.plain(out[-1], newp, src, kind == 'back', 'THE PIANO BUTLER · ' + ('REVIEW' if kind == 'back' else 'ALL IN ONE'), '')
        except AssertionError as e: BAD.append(f'{kind} p. {src}: {e}')
L.LEAN_NOW.clear()
for b in dict.fromkeys(BAD): print('BAD', b[:330])
B.name = NAME; ap = answers(B, out)
toc = [[1, 'How it works', 2], [1, 'The rooms of this book', 3]]; last = None
for r in B.plan:
    if B.of[r['id']] != last: last = B.of[r['id']]; toc.append([1, last, r['read'][0]])
    toc.append([2, f"{r['n']} · {r['name']}", r['read'][0]])
toc += [[1, 'Reviews', B.wbmap[B.back[0][0]]], [1, 'Glossary', B.hbmap[GLOSS[0]]], [1, 'Answers', ap[0]]]; out.set_toc(toc)
size = fitz.Rect(hb[3].rect)
for pg in out:
    if abs(pg.rect.width - size.width) > 0.01 or abs(pg.rect.height - size.height) > 0.01: pg.set_cropbox(fitz.Rect(0, 0, size.width, size.height))
out.set_metadata({'title': 'The Piano Butler: All in one', 'author': 'Piano Butler', 'subject': 'The whole Handbook and Workbook, room by room', 'creator': 'allbook.py', 'producer': 'PyMuPDF'})
out.save(outfn, garbage=3, deflate=True)
usedh = {p for k, p, r in B.seq if k in ('hb', 'gloss')}; usedw = {p for k, p, r in B.seq if k in ('wb', 'back')}
print(len(out), 'pages; warnings', B.warn, '; no answer row:', B.no_answer_row); print('Handbook pages left out', [p for p in range(1, hb.page_count + 1) if p not in usedh]); print('Workbook pages left out', [p for p in range(1, wb.page_count + 1) if p not in usedw])
json.dump({'seq': [[k, p] for k, p, r in B.seq], 'edits': B.edits, 'touched': B.touched}, open(outfn[:-4] + '.json', 'w'), ensure_ascii=False)
