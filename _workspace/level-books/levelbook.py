#!/usr/bin/env python3
"""Level books: ONE book per level, cut from the two whole books by this one script.

    python3 levelbook.py <handbook.pdf> <workbook.pdf> <house.json> <out dir> beginner [prelim ...] [--selftest]

Sources (the only originals):   The Piano Butler Handbook (whole).pdf, The Piano Butler Workbook (whole).pdf
Which room is in which level:   house.json = HB_GRADE_FLOORS + HB_ROOMS copied out of drills.src.html by extract_house.py
Nothing is typed again: every body page is the whole book's page. Only these places are written anew on a page:
  the running head, the coral label, the page number, the SEE ALSO and PRACTISE IT lines, and a 'p. N' inside a sentence.
What each change was is written to <out dir>/edits-<level>.json. check_levelbook.py proves the rest of the page is untouched.
"""
import sys, os, re, json, hashlib, datetime
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pbtext as T

FL = fitz.TEXT_PRESERVE_LIGATURES | fitz.TEXT_PRESERVE_WHITESPACE | fitz.TEXT_INHIBIT_SPACES
NAVY, CORAL, HEADGREY, BLOCKGREY, INK2, GREY = 0x26296b, 0xe4572e, 0x8a8cb0, 0x5b5e93, 0x4a4d7f, 0x6d6f9c
LS_HEAD, LS_LABEL, LS_FOOT = 0.16, 0.18, 0.08          # letter-spacing in em, measured on the whole books
LABEL_SIZE = 8.625                                     # the coral label: one size on every page (the Workbook's; the Handbook's pages vary 8.6-11.2)
SP = ' \u00a0\u2009\u200a'                              # the spaces the books put between 'p.' and its number
REF = re.compile(r'(?:(Handbook[ \u00a0])|(?<![A-Za-z]))(pp?)\.[' + SP + r']?(\d+)(?:[–-](\d+))?')
TAGS = ('SEE ALSO', 'PRACTISE IT', 'LISTEN')
CHAPTER_LINE = 'The Remember line in this chapter helps.'      # on practice pages; this book calls a chapter a room
# Lines decided by hand, because the rule's result reads badly: (level, book, source page) -> [(pattern, new words, Handbook page named, its level)]
OVERRIDES = {
    ('beginner', 'hb', 39): [(r'Speed words, p\.[' + SP + r']?64', 'Grade 1', 64, 'Grade 1')],   # "Speed words ... are explained in Speed words (Grade 1)" read as a circle
}
LEVEL_KEYS = {'Beginner': 'beginner', 'Prelim': 'prelim'}


def fkey(span):
    f = span['font'].replace(' ', ''); bold = bool(span['flags'] & 16)       # the books' own font names are cut short ('...-Bol')
    if 'AtkinsonHyperlegible' in f or 'FigtreeLight' in f: return 'B' if bold else 'R'   # Figtree = the books' plain zero
    if 'PlayfairDisplay' in f: return 'P'
    if 'Caveat' in f: return 'C'
    return None                                                              # a font this script never writes


class Seg:
    """One run of text on one baseline (spans that touch), with every character's place."""
    def __init__(self, spans):
        self.spans = spans
        self.chars = []                                              # (ch, x, fontkey, size, color, italic)
        for s in spans:
            k = fkey(s)
            for c in s['chars']:
                self.chars.append((c['c'], c['origin'][0], k, s['size'], s['color'], bool(s['flags'] & 2)))
        self.y = spans[0]['origin'][1]
        self.x0 = self.chars[0][1]
        self.x1 = max(s['bbox'][2] for s in spans)
        self.text = ''.join(c[0] for c in self.chars)
        self.size = spans[0]['size']
        self.color = spans[0]['color']
        self.key = fkey(spans[0])
    def __repr__(self): return f'<Seg y={self.y:.1f} x={self.x0:.1f} {self.text[:50]!r}>'


def segments(page):
    S = []
    for b in page.get_text('rawdict', flags=FL)['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if s['chars'] and abs(l['dir'][1]) < 0.01: S.append(s)
    S.sort(key=lambda s: (round(s['origin'][1], 0), s['origin'][0]))
    # same baseline within 0.8 pt, left to right, touching (gap under 6 pt): one segment
    rows = []
    for s in S:
        for r in rows:
            if abs(r[0]['origin'][1] - s['origin'][1]) < 0.8: r.append(s); break
        else: rows.append([s])
    out = []
    for r in rows:
        r.sort(key=lambda s: s['origin'][0]); cur = [r[0]]
        for s in r[1:]:
            tag = lambda q: ''.join(c['c'] for c in q['chars']) in TAGS and q['flags'] & 16
            if s['origin'][0] - cur[-1]['bbox'][2] < 6 and not tag(cur[-1]) and not tag(s): cur.append(s)
            else: out.append(Seg(cur)); cur = [s]
        out.append(Seg(cur))
    out.sort(key=lambda g: (g.y, g.x0))
    return out


def strike(page, rects):
    """Take the text out of these boxes: text only, no line or picture is touched."""
    for r in rects: page.add_redact_annot(r)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE, text=fitz.PDF_REDACT_TEXT_REMOVE)


def strip(seg, a=0, b=None):
    """A thin box through the middle of the letters a..b of a segment: it meets those letters and no other line."""
    ch = seg.chars[a:b]
    xa = ch[0][1] + 0.25
    xb = (seg.chars[b][1] if b is not None and b < len(seg.chars) else seg.x1) - 0.25
    size = ch[0][3]
    return fitz.Rect(xa, seg.y - 0.42 * size, max(xb, xa + 0.3), seg.y - 0.18 * size)


def box(seg_or_rect, size=None, pad=1.5):
    """The whole place a line of text takes (for the checker's list of touched places)."""
    if isinstance(seg_or_rect, Seg):
        g = seg_or_rect
        return [g.x0 - pad, g.y - g.size * 0.95 - pad, g.x1 + pad, g.y + g.size * 0.35 + pad]
    x0, y, x1 = seg_or_rect
    return [x0 - pad, y - size * 0.95 - pad, x1 + pad, y + size * 0.35 + pad]


class Book:
    def __init__(self, hb, wb, house, level, selftest=False):
        self.hb, self.wb, self.level, self.selftest = hb, wb, level, selftest
        self.floors = house['floors']; self.rooms = {r['id']: r for r in house['rooms']}
        self.floor = next(f for f in self.floors if f['en'][0].lower().replace(' ', '') == level)
        self.name = self.floor['en'][0]
        self.level_of_hb = {}                                        # Handbook page -> (level name, room name)
        for f in self.floors:
            for i in f['ids']:
                for p in rng(self.rooms[i].get('pages')): self.level_of_hb[p] = (f['en'][0], self.rooms[i]['en'])
        self.plan = []                                               # rooms of this level, in the house's order
        for i in self.floor['ids']:
            if 'review' in i: continue                               # a review room is a list of earlier rooms: no pages of its own
            r = self.rooms[i]
            self.plan.append({'n': len(self.plan) + 1, 'id': i, 'name': r['en'], 'area': re.sub(r'^Part [IVX]+ · ', '', (r.get('part') or [''])[0]),
                              'hb': rng(r.get('pages')), 'wb': rng(r['wb'][1] if r.get('wb') else '')})
        self.edits = []                                              # every change, for the reviewer and the checker
        self.touched = {}                                            # new page -> boxes written on
        self.warn = []

    # ---- numbering -------------------------------------------------------------------------------------------
    def number(self):
        # four pages in front, so that Room 1 starts on a right-hand page and, printed on both sides, a one-page lesson
        # faces its practice page (the fresh reviewer's finding, 23 Dec)
        self.seq = [('cover', None, None), ('belongs', None, None), ('how', None, None), ('contents', None, None)]   # (kind, src page, room)
        for r in self.plan:
            for p in r['hb']: self.seq.append(('hb', p, r))
            for p in r['wb']: self.seq.append(('wb', p, r))
        self.hbmap = {p: i + 1 for i, (k, p, r) in enumerate(self.seq) if k == 'hb'}
        self.wbmap = {p: i + 1 for i, (k, p, r) in enumerate(self.seq) if k == 'wb'}
        for r in self.plan:
            r['read'] = [self.hbmap[p] for p in r['hb']]; r['write'] = [self.wbmap[p] for p in r['wb']]

    def note(self, newp, kind, old, new, boxes):
        self.edits.append({'page': newp, 'kind': kind, 'old': old, 'new': new})
        self.touched.setdefault(newp, []).extend(boxes)

    # ---- the pieces every body page has ----------------------------------------------------------------------
    def spaced(self, page, newp, seg, new, ls_em, align, kind, key='B', size=None):
        """Write a letter-spaced line (head, label) again with new words; align L keeps its left edge, R its right edge."""
        old = seg.text
        col = seg.color; ls = ls_em * seg.size
        w_old = T.layout(old, key, seg.size, ls)[1]
        right = seg.x0 + w_old + ls                                  # the browser's right edge counts the last letter's spacing
        strike(page, [strip(seg)])
        if self.selftest: new = old; size = None
        size = size or seg.size; ls = ls_em * size
        if align == 'L': x0, x1 = T.write(page, seg.x0, seg.y, new, key, size, T.rgb(col), ls)
        else:
            w = T.layout(new, key, size, ls)[1]
            x0, x1 = T.write(page, right - ls - w, seg.y, new, key, size, T.rgb(col), ls)
        self.note(newp, kind, old, new, [box(seg), box((x0, seg.y, x1), size)])
        return x0, x1

    def foot(self, page, newp, segs, pw):
        f = [g for g in segs if g.y > 808 and g.key == 'B' and g.text.strip().isdigit() and abs(g.size - 9.75) < 0.1]
        assert len(f) == 1, (newp, f)
        g = f[0]; old = g.text; new = old if self.selftest else str(newp)
        ls = LS_FOOT * g.size
        centre = g.x0 + (T.layout(old, 'B', g.size, ls)[1] + ls) / 2
        assert abs(centre - 297.75) < 0.6, (newp, centre)             # every page of both books centres its number here
        strike(page, [strip(g)])
        w = T.layout(new, 'B', g.size, ls)[1]
        x0, x1 = T.write(page, centre - (w + ls) / 2, g.y, new, 'B', g.size, T.rgb(g.color), ls)
        self.note(newp, 'page number', old, new, [box(g), box((x0, g.y, x1), g.size)])

    def tail(self, page, newp, seg, edits, kind, goes_on=False):
        """Change words inside a line: edits = [(a, b, new words)] on the line's letters. Everything from the first
        change to the end of the line is written again, each letter in its own font, size and colour. goes_on: more of
        the line follows to the right (a note sign, more words), so the new words are spread over the old length."""
        if self.selftest: edits = [(a, b, seg.text[a:b]) for a, b, _ in edits]
        edits = sorted(edits); a0 = edits[0][0]
        new = []; i = a0
        for a, b, rep in edits:
            new += seg.chars[i:a]
            src = seg.chars[a] if a < len(seg.chars) else seg.chars[-1]
            new += [(c,) + src[1:] for c in rep]; i = b
        new += seg.chars[i:]
        for c in seg.chars[a0:]:
            assert c[2] is not None and not c[5], f'p{newp}: a letter this script cannot write again: {seg.text!r}'
        strike(page, [strip(seg, a0)])
        x = seg.chars[a0][1]; runs = []
        for c in new:
            att = (c[2], c[3], c[4])
            if runs and runs[-1][0] == att: runs[-1][1] += c[0]
            else: runs.append([att, c[0]])
        xs = x; ws = 0.0
        if goes_on:
            slack = (seg.x1 - xs) - sum(T.width(txt, k, size) for (k, size, col), txt in runs)
            gaps = sum(txt.count(' ') for _, txt in runs)
            if gaps and 0.05 < abs(slack) and abs(slack / gaps) <= 1.2: ws = slack / gaps
        for (k, size, col), txt in runs:
            _, x = T.write(page, x, seg.y, txt, k, size, T.rgb(col), ws=ws)
        old = seg.text; newtext = seg.text[:a0] + ''.join(c[0] for c in new)
        self.note(newp, kind, old, newtext, [box(seg), box((xs, seg.y, x), seg.size)])
        return newtext, x

    def where(self, n):
        """A Handbook page number as this book sees it."""
        if n in self.hbmap: return ('in', self.hbmap[n])
        if n in self.level_of_hb: return ('level', self.level_of_hb[n][0])
        return ('book', 'Handbook')

    # ---- a lesson page (from the Handbook) -------------------------------------------------------------------
    def lesson(self, page, newp, src, room):
        segs = segments(page); pw = page.rect.width
        head = [g for g in segs if g.y < 45 and abs(g.size - 7.125) < 0.05]
        assert len(head) == 2 and head[0].text == 'THE PIANO BUTLER HANDBOOK', (src, head)
        self.spaced(page, newp, head[0], f'THE PIANO BUTLER · {self.name.upper()}', LS_HEAD, 'L', 'head')
        area = re.sub(r'^PART [IVX]+ · ', '', head[1].text)
        assert area == room['area'].upper(), (src, area, room['area'])
        self.spaced(page, newp, head[1], area, LS_HEAD, 'R', 'head')
        lab = [g for g in segs if 55 < g.y < 80 and g.color == CORAL and g.key == 'B']
        assert len(lab) == 1, (src, lab)
        m = re.fullmatch(r'(?:PART [IVX]+ · )?(.+?)(?: · (\d+))?( · CONTINUED)?', lab[0].text)
        assert m and m.group(1) == area, (src, lab[0].text)
        first = src == room['hb'][0]
        assert bool(m.group(3)) != first, (src, lab[0].text)         # the room's first page, and only it, is not 'continued'
        self.spaced(page, newp, lab[0], f"ROOM {room['n']}" + (m.group(3) or ''), LS_LABEL, 'L', 'label', size=LABEL_SIZE)
        if first:                                                    # the page's title is the room's name
            title = ' '.join(g.text for g in segs if g.key == 'P' and g.y < 175 and g.size > 20)
            assert norm(title) == norm(room['name']), (src, title, room['name'])
        self.foot(page, newp, segs, pw)
        # SEE ALSO and PRACTISE IT: the words after the tag are written again
        tags = [g for g in segs if g.key == 'B' and g.text in TAGS and g.y > 600]
        done = set()
        for t in tags:
            if t.text == 'LISTEN': continue
            col_right = min([o.x0 - 14 for o in tags if abs(o.y - t.y) < 1 and o.x0 > t.x0] + [552.0])
            below = min([o.y for o in tags if o.y > t.y + 2 and abs(o.x0 - t.x0) < 2] + [803.0])
            cont = [g for g in segs if g is not t and g.key == 'R' and t.y - 1 < g.y < below - 1
                    and t.x0 - 1 <= g.x0 < col_right and (g.y > t.y + 2 or g.x0 > t.x0)]
            assert cont, (src, t)
            for g in cont: done.add(id(g))
            lines = [(g.y, g.x0, g.text, g) for g in cont]
            old = ' '.join(x[2].strip() for x in sorted(lines, key=lambda x: x[:2]))
            new = self.see_also(old, src) if t.text == 'SEE ALSO' else self.practise(old, src, room)
            if self.selftest: new = old
            self.block(page, newp, sorted(lines, key=lambda x: x[:2]), new, col_right, t.text.lower())
        # a 'p. N' inside a sentence
        for g in segs:
            if id(g) in done or g.y < 80 or g.y > 803 or any(g is t for t in tags): continue
            eds = self.sentence_refs(g, src)
            if eds: self.tail(page, newp, g, eds, 'sentence', goes_on(g, segs))

    def see_also(self, old, src):
        items = old.split(' · '); out = []
        for it in items:
            m = re.fullmatch(r'(.+?)[' + SP + r']p\.[' + SP + r']?(\d+)', it)
            assert m, (src, it)
            name, n = m.group(1), int(m.group(2))
            if n in self.level_of_hb and norm(self.level_of_hb[n][1]) != norm(name):
                self.warn.append(f'Handbook p. {src}: SEE ALSO says "{name} p. {n}" but p. {n} is "{self.level_of_hb[n][1]}"')
            kind, v = self.where(n)
            out.append(f'{name} p.\u00a0{v}' if kind == 'in' else f'{name} ({v})')
        return ' · '.join(out)

    def practise(self, old, src, room):
        m = re.fullmatch(r'Workbook · (.+?) · (.+?)( · drills in the app)?', old)
        assert m and norm(m.group(2)) == norm(room['name']), (src, old)
        w = room['write']; assert w, (src, 'no practice pages')
        return 'p.\u00a0%d' % w[0] if len(w) == 1 else 'pp.\u00a0%d–%d' % (w[0], w[-1])     # the pages only ('drills in the app' stood on one page of eleven)

    def block(self, page, newp, lines, new, right, kind):
        """lines: [(y, x0, text, seg)] the old words (1 or 2 lines). The new words go on the same lines, from the same
        left edges, broken at a space when they reach the column's right edge."""
        g0 = lines[0][3]; size, col = g0.size, g0.color
        # where the first line's words start: after the tag when the tag is on the same line
        starts = []
        for y, x0, text, g in lines:
            lead = len(text) - len(text.lstrip(' '))
            starts.append((y, g.chars[lead][1], g, lead))
        strike(page, [strip(g, lead) for y, x, g, lead in starts])
        words = new.split(' '); li = 0; cur = ''; placed = []
        for wd in words:
            trial = (cur + ' ' + wd) if cur else wd
            if starts[li][1] + T.width(trial, 'R', size) > right and cur:
                placed.append((li, cur)); li += 1; cur = wd
                assert li < len(starts), f'p{newp}: the new words need more lines than the page has: {new!r}'
            else: cur = trial
        placed.append((li, cur))
        boxes = [box(g) for y, x, g, lead in starts]
        for li, text in placed:
            y, x, g, lead = starts[li]
            x0, x1 = T.write(page, x, y, text, 'R', size, T.rgb(col))
            assert x1 <= right + 0.5, (newp, text, x1, right)
            boxes.append(box((x0, y, x1), size))
        self.note(newp, kind, ' / '.join(t.strip() for _, _, t, _ in lines), ' / '.join(t for _, t in placed), boxes)

    def sentence_refs(self, g, src, workbook=False):
        eds = []; taken = []
        for pat, rep, n, lv in OVERRIDES.get((self.level, 'wb' if workbook else 'hb', src), []):   # a line decided by hand
            for m in re.finditer(pat, g.text):
                assert self.where(n) == ('level', lv), (src, pat, self.where(n))                 # still true in the house
                eds.append((m.start(), m.end(), rep)); taken.append(m.span())
        for m in REF.finditer(g.text):
            if any(a <= m.start() < b for a, b in taken): continue
            if m.group(4): raise AssertionError(f'a page range inside a sentence: {g.text!r}')
            n = int(m.group(3)); kind, v = self.where(n)
            a, b = m.span()
            if kind == 'in':
                eds.append((m.start(3), m.end(3), str(v)))
                if m.group(1): eds.append((m.start(1), m.end(1), ''))   # 'Handbook p. 22' -> 'p. 9': it is this book now
                continue
            assert not workbook, f'Workbook p. {src}: a sentence points outside this level: {g.text!r}'
            before = g.text[:a]
            if before.endswith(', '):                                 # 'Speed words, p. 64.'  '(Major scales, p. 75).'
                inside = before.count('(') > before.count(')')
                eds.append((a - 2, b, f', {v}' if inside else f' ({v})'))
            else: raise AssertionError(f'Handbook p. {src}: do not know how to rewrite {g.text!r}')
        return eds

    # ---- a practice page (from the Workbook) -----------------------------------------------------------------
    def practice(self, page, newp, src, room):
        segs = segments(page); pw = page.rect.width
        head = [g for g in segs if g.y < 45 and abs(g.size - 7.125) < 0.05]
        assert len(head) == 2 and head[0].text == 'THE PIANO BUTLER WORKBOOK', (src, head)
        m = re.fullmatch(r'(.+?) · HANDBOOK P\.[' + SP + r']?(\d+)', head[1].text)
        assert m and m.group(1) == room['area'].upper(), (src, head[1].text, room['area'])
        n = int(m.group(2)); assert n in room['hb'], (src, n, room['hb'])   # it names a page of its own room
        self.spaced(page, newp, head[0], f'THE PIANO BUTLER · {self.name.upper()}', LS_HEAD, 'L', 'head')
        self.spaced(page, newp, head[1], m.group(1), LS_HEAD, 'R', 'head')          # the area, as on the lesson pages
        lab = [g for g in segs if 55 < g.y < 80 and g.color == CORAL and g.key == 'B']
        assert len(lab) == 1, (src, lab)
        m = re.fullmatch(r'(.+?) · (.+) · (LEARN|USE)', lab[0].text)
        assert m and m.group(1) == room['area'].upper() and norm(m.group(2)) == norm(room['name']), (src, lab[0].text)
        # which pages to read first: the room's whole lesson, said in the coral line above the title (where the eye starts)
        rd = room['read']; read = ('READ P.\u00a0%d FIRST' % rd[0]) if len(rd) == 1 else ('READ PP.\u00a0%d–%d FIRST' % (rd[0], rd[-1]))
        title = ' '.join(g.text for g in segs if g.key == 'P' and g.y < 175 and g.size > 17)
        new = f"ROOM {room['n']} · {m.group(2)} · {m.group(3)} · {read}"
        if norm(title) == norm(room['name']) or lab[0].x0 + T.layout(new, 'B', lab[0].size, LS_LABEL * lab[0].size)[1] > 548:
            new = f"ROOM {room['n']} · {m.group(3)} · {read}"                       # the title under it is the room's name: not twice
        self.spaced(page, newp, lab[0], new, LS_LABEL, 'L', 'label')
        self.foot(page, newp, segs, pw)
        for g in segs:
            if g.y < 80 or g.y > 803: continue
            eds = self.sentence_refs(g, src, workbook=True)
            i = g.text.find(CHAPTER_LINE)
            if i >= 0:                                                               # this book says room ("every chapter is a room")
                a = i + CHAPTER_LINE.index('chapter'); eds.append((a, a + 7, 'room'))
            if eds: self.tail(page, newp, g, eds, 'sentence', goes_on(g, segs))


def goes_on(g, segs):
    """Does the printed line go on to the right of this segment (a note sign, more words)?"""
    return any(o is not g and abs(o.y - g.y) < 2.5 and -1 <= o.x0 - g.x1 < 30 for o in segs)


def rng(s):
    s = (s or '').replace('pp. ', '').replace('p. ', '').replace('–', '-')
    if not s: return []
    a, b = (s.split('-') + [s])[:2]; return list(range(int(a), int(b) + 1))


def norm(s): return re.sub(r'[^a-z0-9]+', '', s.lower())


# ============================================================ the new pages and the whole book ===================
def blank_body(out, hb):
    """A body page with the books' own top rules and nothing else: the Handbook's imprint page with its words taken out."""
    out.insert_pdf(hb, from_page=3, to_page=3, final=False)
    pg = out[-1]
    strike(pg, [strip(g) for g in segments(pg)])
    return pg


def para(page, x, y, pieces, right, size, lead, col, measure=False):
    """pieces [(text, 'R'|'B')] set as one paragraph from (x, y), broken at spaces at `right`. Returns the last baseline."""
    words = []                                                       # (word, key, space before?)
    for text, k in pieces:
        parts = text.split(' ')
        for i, w in enumerate(parts):
            if w == '': continue                                     # a piece that starts with a space: one space, not two
            words.append((w, k, i > 0))
    line = []; cx = x
    def flush(yy):
        xx = x
        for w, k, sp in line:
            if sp and xx > x: xx += T.width(' ', k, size)
            if not measure: T.write(page, xx, yy, w, k, size, T.rgb(col))
            xx += T.width(w, k, size)
    for w, k, sp in words:
        ww = T.width(w, k, size) + (T.width(' ', k, size) if (sp and line) else 0)
        if line and cx + ww > right:
            flush(y); y += lead; line = []; cx = x; ww = T.width(w, k, size)
        line.append((w, k, sp)); cx += ww
    if line: flush(y)
    return y


def even(x, pieces, right, size):
    """The narrowest right edge that sets the paragraph in the same number of lines: lines of even length."""
    n = para(None, x, 0.0, pieces, right, size, 1.0, 0, measure=True); lo, hi = x + 60.0, right
    while hi - lo > 1.0:
        mid = (lo + hi) / 2
        if para(None, x, 0.0, pieces, mid, size, 1.0, 0, measure=True) <= n: hi = mid
        else: lo = mid
    return hi


def rule(page, x0, x1, y, col=(0.788, 0.796, 0.878), h=0.75):
    sh = page.new_shape(); sh.draw_rect(fitz.Rect(x0, y, x1, y + h)); sh.finish(fill=col, color=None, width=0); sh.commit()


def cut(pg, doc, pno, y0, y1, x0, ty, scale=1.0, fix=None):
    """Put the band y0..y1 (from x0 to the right edge) of page pno of a whole book on pg at ty, scaled about (x0, ty).
    The words of the rest of that page are taken out first, so nothing comes along hidden. fix(page): a change to make
    on the copy before the band is taken."""
    tmp = fitz.open(); tmp.insert_pdf(doc, from_page=pno - 1, to_page=pno - 1); tp = tmp[0]
    if fix: fix(tp)
    gone = [strip(g) for g in segments(tp) if not (y0 < g.y < y1 and g.x1 > x0)]
    if gone: strike(tp, gone)
    w = tp.rect.width - x0
    pg.show_pdf_page(fitz.Rect(x0, ty, x0 + w * scale, ty + (y1 - y0) * scale), tmp, 0, clip=fitz.Rect(x0, y0, tp.rect.width, y1))
    return ty + (y1 - y0) * scale


def cover(B, out, who):
    out.insert_pdf(B.hb, from_page=0, to_page=0, final=False); pg = out[-1]
    S = segments(pg)
    by = {g.text: g for g in S}
    title = by['Handbook']; sub = [g for g in S if abs(g.size - 12.75) < 0.05]; footl = [g for g in S if abs(g.size - 9.0) < 0.05][0]
    assert len(sub) == 2
    strike(pg, [strip(g) for g in [title] + sub + [footl]])
    c = 297.75
    T.write(pg, c, title.y, B.name, 'P', title.size, T.rgb(title.color), align='C')
    # the level in one sentence: the house's own words for this floor
    words = B.floor['en'][1].split(' '); lines = ['']
    for w in words:
        t = (lines[-1] + ' ' + w).strip()
        if T.width(t, 'R', 12.75) > 384 and lines[-1]: lines.append(w)
        else: lines[-1] = t
    assert len(lines) <= 3
    for i, t in enumerate(lines): T.write(pg, c, sub[0].y + i * (sub[1].y - sub[0].y), t, 'R', 12.75, T.rgb(sub[0].color), align='C')
    def caps(txt, y, size, col, key='R'):
        ls = 0.2 * size; w = T.layout(txt, key, size, ls)[1]
        T.write(pg, c - (w + ls) / 2, y, txt, key, size, T.rgb(col), ls)
    if who == 'teacher': caps('TEACHER’S COPY · WITH ANSWERS', 612.0, 10.5, 0xffffff, 'B')    # never mistaken for the child's book
    caps('FROM THE HANDBOOK AND THE WORKBOOK, ROOM BY ROOM', footl.y, 9.0, footl.color)
    return pg


def belongs(B, out):
    """Page 2: the Handbook's own 'This book belongs to' block, its own cast cards for the people a beginner meets
    (the Butler, Clara, the Queen, the King: cut from Handbook p. 11, nothing typed again), and the imprint."""
    tmp = fitz.open(); tmp.insert_pdf(B.hb, from_page=1, to_page=1); tp = tmp[0]
    tp.add_redact_annot(fitz.Rect(0, 212.0, tp.rect.width, tp.rect.height))
    tp.apply_redactions(images=fitz.PDF_REDACT_IMAGE_REMOVE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED, text=fitz.PDF_REDACT_TEXT_REMOVE)
    out.insert_pdf(tmp, final=True); pg = out[-1]
    assert [g.text for g in segments(pg)] == ['This book belongs to', 'My teacher', 'I started on']
    x, right = 43.5, 552.0
    cast = B.hb[10]; S = segments(cast)
    assert any(g.text == 'Meet the cast' for g in S) and [g.text for g in S if g.key == 'B' and abs(g.size - 15.84) < 0.1][:4] == ['The Butler', 'Clara', 'The Queen', 'The King']
    boxes = sorted([d['rect'] for d in cast.get_drawings() if d['type'] == 's' and 200 < d['rect'].width < 300 and d['rect'].height > 60], key=lambda r: (r.y0, r.x0))
    top, bottom = boxes[0].y0 - 1.5, boxes[3].y1 + 1.5                  # the first two rows of cards
    T.write(pg, x, 300.0, 'Meet the cast', 'P', 22.5, T.rgb(NAVY))
    def room_word(tp):                                               # this book says room: "Explains every chapter" -> "every room"
        g = [g for g in segments(tp) if g.text == 'Explains every chapter, calmly, one']; assert len(g) == 1, g
        g = g[0]; a = g.text.index('chapter'); strike(tp, [strip(g, a)])
        T.write(tp, g.chars[a][1], g.y, 'room' + g.text[a + 7:], g.key, g.size, T.rgb(g.color))
    y = cut(pg, B.hb, 11, top, bottom, 0, 318.0, fix=room_word)
    para(pg, x, y + 24.0, [('At the top of some practice pages the King or the Queen has a word: look for the chess piece.', 'R')], right, 11.25, 17.25, GREY)
    y = 700.0                                                          # the imprint, at the foot
    T.write(pg, x, y, f'The Piano Butler: {B.name}', 'B', 11.25, T.rgb(NAVY)); y += 17.25
    y = para(pg, x, y, [('First edition, 2026. Its pages come from The Piano Butler Handbook and The Piano Butler Workbook.', 'R')], right, 11.25, 17.25, NAVY) + 17.25
    T.write(pg, x, y, 'Written by Clara Sohyun Park.', 'R', 11.25, T.rgb(NAVY)); y += 17.25
    T.write(pg, x, y, '© 2026 Piano Butler. All rights reserved.', 'R', 11.25, T.rgb(NAVY)); y += 23.25
    para(pg, x, y, [('Piano Butler is independent and not affiliated with any examination board; the levels are a guide to the order in which ideas are usually met.', 'R')], right, 10.875, 15.75, GREY)
    return pg


def how(B, out, who):
    """Page 3: how to use the book. The first three entries are the Workbook's own (its p. 4), fitted to this book."""
    pg = blank_body(out, B.hb); newp = len(out)
    body_head(B, pg, 'HOW TO USE THIS BOOK', newp)
    x, right = 43.5, 552.0
    spaced_new(pg, x, 72.75, 'BEFORE YOU START', 8.625, CORAL, LS_LABEL)
    T.write(pg, x, 108.75, 'How to use this book', 'P', 32.0, T.rgb(NAVY))
    levels = [f['en'][0] for f in B.floors]; i = levels.index(B.name)
    example = levels[i + 1] if i + 1 < len(levels) else levels[i - 1]
    online = [r for r in B.plan if not r['hb']]
    items = [[('Read first, then write.', 'B'), (' Every room starts with the pages that explain it. The pages to write on come next; the red line at the top of each one names the pages to read first.', 'R')],
             [('Learn, then Use.', 'B'), (' The Learn page checks the idea; the Use page puts it to work, often with something to play. Small rooms have only a Learn page.', 'R')],
             [('The first one is done.', 'B'), (' In many exercises the first answer is filled in red, so you can see what to do.', 'R')],
             [('Stars', 'B'), (' show how hard an exercise is: the more gold stars, the harder.', 'R')],
             [('Remember the story?', 'B'), (' A question about the handwritten line that Clara or another of the cast says on the pages you read.', 'R')],
             [('A name in brackets,', 'B'), (f' such as ({example}), is the level where that idea is taught. The levels in order: Beginner, Prelim, then Grade 1 to Grade 8. (Handbook) means The\u00a0Piano\u00a0Butler\u00a0Handbook, the big book for every level.', 'R')],
             [('Online.', 'B'), (' A LISTEN line names worked examples to hear online.' + (f" Room {online[0]['n']}, {online[0]['name']}, is online too." if online else '')
                               + (' Ask your teacher for the link.' if who == 'student' else ''), 'R')],
             [('You will need', 'B'), (' a pencil, a metronome and, for a few tasks, a piece you are learning.', 'R')]]
    if who == 'teacher': items.append([('Answers', 'B'), (' are at the back of this copy, in the order of the pages.', 'R')])
    y = 150.0; size, lead, gap = 13.5, 20.25, 31.5
    for it in items: y = para(pg, x, y, it, right, size, lead, NAVY) + gap
    assert y < 790, y
    return pg


def spaced_new(pg, x, y, text, size, col, ls_em, align='L', key='B'):
    ls = ls_em * size; w = T.layout(text, key, size, ls)[1]
    return T.write(pg, x if align == 'L' else x - w, y, text, key, size, T.rgb(col), ls)


def body_head(B, pg, right_words, newp):
    spaced_new(pg, 43.5, 38.25, f'THE PIANO BUTLER · {B.name.upper()}', 7.125, HEADGREY, LS_HEAD)
    spaced_new(pg, 552.0 - LS_HEAD * 7.125, 38.25, right_words, 7.125, HEADGREY, LS_HEAD, 'R')
    ls = LS_FOOT * 9.75; t = str(newp); w = T.layout(t, 'B', 9.75, ls)[1]
    T.write(pg, 297.75 - (w + ls) / 2, 816.0, t, 'B', 9.75, T.rgb(NAVY), ls)


def pp(v, nb='\u00a0'):
    if not v: return ''
    return ('p.%s%d' % (nb, v[0])) if len(v) == 1 else ('pp.%s%d–%d' % (nb, v[0], v[-1]))


def span_txt(v): return '' if not v else str(v[0]) if len(v) == 1 else f'{v[0]}–{v[-1]}'


def contents(B, out, who, answers_at=None):
    pg = blank_body(out, B.hb); newp = len(out)
    body_head(B, pg, 'CONTENTS', newp)
    x, right = 43.5, 552.0
    spaced_new(pg, x, 72.75, 'THE ROOMS OF THIS BOOK', 8.625, CORAL, LS_LABEL)
    T.write(pg, x, 108.75, B.name, 'P', 32.0, T.rgb(NAVY))
    y = para(pg, x, 136.5, [(B.floor['en'][1], 'R')], even(x, [(B.floor['en'][1], 'R')], right, 13.5), 13.5, 20.25, NAVY) + 34
    c_read, c_write = 448.0, 552.0
    spaced_new(pg, x + 6, y, 'ROOM', 7.5, HEADGREY, 0.16); spaced_new(pg, c_read - 0.16 * 7.5, y, 'READ', 7.5, HEADGREY, 0.16, 'R'); spaced_new(pg, c_write - 6 - 0.16 * 7.5, y, 'WRITE', 7.5, HEADGREY, 0.16, 'R')
    rule(pg, x, right, y + 5.25, T.rgb(NAVY)); y += 5.25
    rows = [(str(r['n']), r['name'], span_txt(r['read']), span_txt(r['write']) if r['hb'] else None) for r in B.plan]
    pitch = min(37.5, (742.0 - y) / (len(rows) + (1 if answers_at else 0)))
    for n, name, rd, wr in rows:
        yb = y + pitch * 0.64
        T.write(pg, x + 6, yb, n, 'B', 12.0, T.rgb(CORAL))
        T.write(pg, x + 44, yb, name, 'R', 12.0, T.rgb(NAVY))
        if wr is None: T.write(pg, c_write - 6, yb, 'online', 'R', 11.0, T.rgb(GREY), align='R')      # the same word as the how-to page
        else:
            T.write(pg, c_read, yb, rd, 'R', 12.0, T.rgb(GREY), align='R'); T.write(pg, c_write - 6, yb, wr, 'R', 12.0, T.rgb(GREY), align='R')
        y += pitch; rule(pg, x, right, y)
    if answers_at:
        yb = y + pitch * 0.64
        T.write(pg, x + 44, yb, 'Answers', 'B', 12.0, T.rgb(NAVY)); T.write(pg, c_write - 6, yb, span_txt(answers_at), 'R', 12.0, T.rgb(GREY), align='R')
        y += pitch; rule(pg, x, right, y)
    B.contents_rows = rows
    return pg


def answers(B, out):
    """The teacher's answers: this level's rows of the Workbook's answer pages, in the order of this book's pages.
    Each answer is a cut of the reviewed page (nothing typed again), brought to one type size; only the page label
    in front of it is written anew, with this book's page number."""
    rows = {}; head = None; X_ANS = 104.25                # workbook page -> (answer page, top, bottom, label size, label baseline)
    for ap in range(1, B.wb.page_count + 1):
        pg = B.wb[ap - 1]; S = segments(pg)
        if not any(g.text == 'Answers' and g.key == 'P' for g in S): continue
        labs = [g for g in S if g.key == 'B' and g.color == CORAL and re.fullmatch(r'p\. ?\d+', g.text) and g.x0 < 60]
        lines = sorted({round(d['rect'].y1, 2) for d in pg.get_drawings() if d['type'] == 'f' and d['rect'].height < 1.2 and d['rect'].width > 50 and 120 < d['rect'].y0 < 780})
        if not labs: continue
        for g in labs:
            n = int(g.text.split('.')[1]); y1 = min(v for v in lines if v > g.y); y0 = max(v for v in lines if v < g.y)
            rows[n] = (ap, y0, y1, g.size, g.y)
        if head is None: head = (ap, 108.0, lines[0])                 # the PAGE / ANSWERS line and the rule under it
    order = sorted(B.wbmap, key=lambda p: B.wbmap[p])
    want = [p for p in order if p in rows]; B.no_answer_row = [p for p in order if p not in rows]
    size = min(rows[p][3] for p in want)                              # one type size for every row: the smallest among them
    pages = []; pg = None; y = 0; lines_due = []
    def flush():                                                      # the hairlines go on last, so no cut can cover one
        for yy in lines_due: rule(pg, 43.5, 552.0, yy, (0.8863, 0.8667, 0.8157))
        lines_due.clear()
    def new_page():
        nonlocal pg, y
        if pg is not None: flush()
        pg = blank_body(out, B.hb); newp = len(out); pages.append(newp)
        body_head(B, pg, 'ANSWERS', newp)
        spaced_new(pg, 43.5, 71.25, f'{B.name.upper()} · ANSWERS' + (' · CONTINUED' if len(pages) > 1 else ''), 8.625, CORAL, LS_LABEL)
        T.write(pg, 43.5, 100.5, 'Answers', 'P', 26.25, T.rgb(NAVY))
        y = cut(pg, B.wb, head[0], head[1], head[2] + 0.05, 0, 108.0, 1.0)
    new_page(); B.answer_rows = []
    for p in want:
        ap, y0, y1, lsize, ly = rows[p]; sc = size / lsize
        a, b = y0 + 0.3, y1 - 0.85                                    # between the hairlines: the row's words only
        if y + (b - a) * sc + 1.0 > 772: new_page()
        T.write(pg, 49.5, y + (ly - a) * sc, f'p. {B.wbmap[p]}', 'B', size, T.rgb(CORAL))
        y = cut(pg, B.wb, ap, a, b, X_ANS, y, sc)
        lines_due.append(y); y += 0.75                                 # the answer pages' own hairline, drawn by flush()
        B.answer_rows.append((p, B.wbmap[p], ap))
    # the Workbook's note under its answers speaks to the child ("with your teacher"); this copy is the teacher's
    if y + 34 > 782: new_page()
    para(pg, 43.5, y + 15.0, [('Playing tasks, tick charts and “Spot it in your music” have no single answer: check them with the child, at the piano or in the music.', 'R')], 552.0, 10.125, 15.0, GREY)
    flush()
    return pages


def build(hb, wb, house, level, outdir, who='student', selftest=False):
    B = Book(hb, wb, house, level, selftest); B.number()
    out = fitz.open()
    n_body = len(B.seq)
    for i, (kind, src, room) in enumerate(B.seq):
        newp = i + 1
        if kind == 'cover': cover(B, out, who)
        elif kind == 'belongs': belongs(B, out)
        elif kind == 'how': how(B, out, who)
        elif kind == 'contents': contents(B, out, who, [n_body + 1] if who == 'teacher' else None)
        elif kind == 'hb':
            out.insert_pdf(hb, from_page=src - 1, to_page=src - 1, final=False); B.lesson(out[-1], newp, src, room)
        elif kind == 'wb':
            out.insert_pdf(wb, from_page=src - 1, to_page=src - 1, final=False); B.practice(out[-1], newp, src, room)
        assert len(out) == newp, (len(out), newp)
    apages = answers(B, out) if who == 'teacher' else []
    toc = [[1, 'How to use this book', 3], [1, 'The rooms of this book', 4]]
    for r in B.plan:
        if r['read']: toc.append([1, f"Room {r['n']} · {r['name']}", r['read'][0]])
    if apages: toc.append([1, 'Answers', apages[0]])
    out.set_toc(toc)
    size = fitz.Rect(hb[3].rect)                                       # one page size for the whole book: the Handbook's
    for pg in out:
        if abs(pg.rect.width - size.width) > 0.01 or abs(pg.rect.height - size.height) > 0.01:
            assert 0 <= pg.rect.width - size.width < 1.5 and 0 <= pg.rect.height - size.height < 1.5, pg.rect   # under a point: nothing is printed there
            pg.set_cropbox(fitz.Rect(0, 0, size.width, size.height))
    out.set_metadata({'title': f'The Piano Butler: {B.name}' + (' (teacher’s copy, with answers)' if who == 'teacher' else ''), 'author': 'Piano Butler',
                      'subject': 'Pages from The Piano Butler Handbook and Workbook, room by room', 'creator': 'levelbook.py', 'producer': 'PyMuPDF'})
    os.makedirs(outdir, exist_ok=True)
    tag = '-selftest' if selftest else ''
    fn = os.path.join(outdir, f'The Piano Butler - {B.name} - {who}{tag}.pdf')     # the shelf's way: 'January bundle - Beginner - student.pdf'
    out.save(fn, garbage=3, deflate=True)
    rep = {'level': level, 'name': B.name, 'who': who, 'pages': len(out), 'file': os.path.basename(fn),
           'sources': {'handbook_md5': md5(hb.name), 'workbook_md5': md5(wb.name), 'house_src_md5': house.get('src_md5')},
           'seq': [[k, s, (r or {}).get('n')] for k, s, r in B.seq] + [['answers', None, None] for _ in apages],
           'plan': [{k: r[k] for k in ('n', 'id', 'name', 'area', 'hb', 'wb', 'read', 'write')} for r in B.plan],
           'answer_rows': getattr(B, 'answer_rows', []), 'no_answer_row': getattr(B, 'no_answer_row', []),
           'edits': B.edits, 'touched': B.touched, 'warnings': B.warn}
    json.dump(rep, open(os.path.join(outdir, f'edits-{level}-{who}{tag}.json'), 'w'), ensure_ascii=False, indent=1)
    return fn, rep


def md5(path): return hashlib.md5(open(path, 'rb').read()).hexdigest()


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; self_ = '--selftest' in sys.argv
    hbp, wbp, hj, outdir = a[:4]
    house = json.load(open(hj))
    for level in a[4:]:
        for who in ('student', 'teacher'):
            hb, wb = fitz.open(hbp), fitz.open(wbp)
            fn, rep = build(hb, wb, house, level, outdir, who, self_)
            print(fn, rep['pages'], 'pages,', len(rep['edits']), 'edits,', len(rep['warnings']), 'warnings')
            for w in rep['warnings']: print('  WARNING', w)
