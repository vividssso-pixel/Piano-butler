#!/usr/bin/env python3
"""Is this level book in order?  An independent check: it reads the finished PDF, the two whole books and house.json,
and takes nothing from the build's own notes.

    python3 check_levelbook.py <level book.pdf> <handbook.pdf> <workbook.pdf> <house.json> <level> [student|teacher]

It fails (exit 1) unless ALL of these hold:
  1 the pages are the level's rooms in the house's order: each room's Handbook pages, then its Workbook pages, each once
  2 every body page is the whole book's page, pixel for pixel, outside the few lines that carry a head, a label,
    a page number or a page reference
  3 the number printed at the foot of page N is N
  4 every 'p. N' printed in the book leads to the right page of THIS book (SEE ALSO to that room's title,
    PRACTISE IT to that room's practice pages, READ PP. N-M FIRST to that room's lesson pages, the contents, the answers)
  5 nothing of the old numbering is left (Handbook / Workbook heads, 'PART I ·', 'HANDBOOK P.', 'Workbook ·')
  6 a level named in brackets is that room's level in the house
  7 every font is inside the file; no missing-letter box; every page one size; the teacher's cover says so
  8 teacher's copy: one answer row for each practice page that has one in the Workbook, word for word, under this book's number
It also REPORTS (does not fail on) where the Handbook's own 'The levels' pages disagree with the house.
"""
import sys, os, re, json
import numpy as np
import pymupdf as fitz

FL = fitz.TEXT_PRESERVE_LIGATURES | fitz.TEXT_PRESERVE_WHITESPACE | fitz.TEXT_INHIBIT_SPACES
SP = ' \u00a0\u2009\u200a'
PREF = re.compile(r'(?<![A-Za-z])pp?\.[' + SP + r']?(\d+)(?:[–-](\d+))?', re.I)
CORAL = 0xe4572e
CHAPTER_LINE = 'The Remember line in this chapter helps.'
fails = []; notes = []


def fail(msg): fails.append(msg)
def norm(s): return re.sub(r'[^a-z0-9]+', '', s.lower())
def rng(s):
    s = (s or '').replace('pp. ', '').replace('p. ', '').replace('–', '-')
    if not s: return []
    a, b = (s.split('-') + [s])[:2]; return list(range(int(a), int(b) + 1))


def lines(page):
    """[(y, x0, x1, text, size, bold, color, fontname)] one entry per span, sorted top to bottom."""
    out = []
    for b in page.get_text('dict', flags=FL)['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if s['text'].strip():
                    out.append((s['origin'][1], s['bbox'][0], s['bbox'][2], s['text'], s['size'], bool(s['flags'] & 16), s['color'], s['font']))
    return sorted(out)


def rows(page, tol=0.8, gap=6.0):
    """Spans on one baseline that touch, joined: [(y, x0, x1, text, size, bold, color)]."""
    L = lines(page); used = [False] * len(L); out = []
    for i, a in enumerate(L):
        if used[i]: continue
        grp = [a]; used[i] = True
        for j in range(i + 1, len(L)):
            if not used[j] and abs(L[j][0] - a[0]) < tol: grp.append(L[j]); used[j] = True
        grp.sort(key=lambda t: t[1]); cur = [grp[0]]
        for t in grp[1:]:
            if t[1] - cur[-1][2] < gap: cur.append(t)
            else: out.append(cur); cur = [t]
        out.append(cur)
    res = []
    for g in out:
        res.append((g[0][0], g[0][1], g[-1][2], ''.join(t[3] for t in g), g[0][4], g[0][5], g[0][6]))
    return sorted(res)


def title_of(page):
    t = [l for l in lines(page) if 'Playfair' in l[7] and l[0] < 175 and l[4] > 17]
    return ' '.join(x[3] for x in sorted(t))


def arr(pg, dpi=100):
    pm = pg.get_pixmap(dpi=dpi, colorspace=fitz.csRGB, alpha=False)
    return np.frombuffer(pm.samples, dtype=np.uint8).reshape(pm.height, pm.width, 3).astype(np.int16)


def nz(t): return re.sub(r'\s+', ' ', t.replace('\u2009', '').replace('\u200a', '').replace('\u00a0', ' ')).strip()   # a thin space is too narrow to be read back as a space


PAGEW = re.compile(r'\b([Pp]ages?)[' + SP + r'](\d+)(?:[–-](\d+))?')      # 'on page 19': a page of the same book
PREFH = re.compile(r'(?:(Handbook[ \u00a0])|(?<![A-Za-z]))(pp?)\.[' + SP + r']?(\d+)(?:[–-](\d+))?')


def expect(text, k, p, newno, level_of_hbpage, BY, by_pat):
    """What the level book must print for one line of a whole book: (new line, page references in it, why not).
    In the level: the number becomes this book's number ('Handbook p. 22' loses its 'Handbook'). Outside it: the level's
    name takes the number's place, '(Name, p. 75)' -> '(Name, Prelim)', 'Name, p. 64.' -> 'Name (Grade 1).', '(p. 60)' -> '(Beginner)'.
    A line in byhand.json is put as it says there."""
    spans = []; n = 0
    for e in BY:
        if e['book'] == k and e['page'] == p:
            for m in re.finditer(by_pat(e), text):
                put = e['put']
                if '{p}' in put:
                    if ('hb', e['hb_page']) not in newno: return None, 0, 'byhand names a page that is not in this book'
                    put = put.replace('{p}', str(newno[('hb', e['hb_page'])]))
                spans.append((m.start(), m.end(), put)); n += 1
    for m in PAGEW.finditer(text):                                      # the Workbook's own page on a practice page, the Handbook's on a lesson page
        if any(a <= m.start() < b for a, b, _ in spans): continue
        for g in (2, 3):
            if m.group(g) is None: continue
            if (k, int(m.group(g))) not in newno: return None, 0, f'{m.group(0)!r} names a page of the same book that is not in this level'
            spans.append((m.start(g), m.end(g), str(newno[(k, int(m.group(g)))]))); n += 1
    for m in PREFH.finditer(text):
        if any(a <= m.start(2) < b for a, b, _ in spans): continue
        if m.group(4): return None, 0, 'a page range inside a sentence'
        N = int(m.group(3)); n += 1
        if ('hb', N) in newno:
            spans.append((m.start(3), m.end(3), str(newno[('hb', N)])))
            if m.group(1): spans.append((m.start(1), m.end(1), ''))
            continue
        lv = level_of_hbpage.get(N, ('Handbook',))[0]; before = text[:m.start()]; nxt = text[m.end():m.end() + 1]
        if before.endswith(', '):
            inside = before.count('(') > before.count(')') or nxt == ')'
            spans.append((m.start() - 2, m.end(), f', {lv}' if inside else f' ({lv})'))
        elif before.endswith('(') and nxt == ')': spans.append((m.start(), m.end(), 'see ' + lv))
        else: return None, 0, f'a page outside the level, Handbook p. {N}, in a form the rule does not know'
    out = text
    for a, b, rep in sorted(spans, reverse=True): out = out[:a] + rep + out[b:]
    if k == 'wb': out = out.replace(CHAPTER_LINE, CHAPTER_LINE.replace('chapter', 'room'))
    return out, n, ''


def main():
    outp, hbp, wbp, hj, level = sys.argv[1:6]; who = sys.argv[6] if len(sys.argv) > 6 else 'student'
    O = fitz.open(outp); HB = fitz.open(hbp); WB = fitz.open(wbp); house = json.load(open(hj))
    R = {r['id']: r for r in house['rooms']}
    floor = next(f for f in house['floors'] if f['en'][0].lower().replace(' ', '') == level); NAME = floor['en'][0]
    level_of_room = {norm(R[i]['en']): f['en'][0] for f in house['floors'] for i in f['ids'] if 'review' not in i and 'ear' not in i}
    for f in house['floors']:                                           # a room with its other name in a bracket may be cited without it ('Upbeats')
        for i in f['ids']:
            short = norm(re.sub(r'\s*\([^)]*\)$', '', R[i]['en']))
            if 'review' not in i and 'ear' not in i and short not in level_of_room: level_of_room[short] = f['en'][0]
    level_of_hbpage = {q: (f['en'][0], R[i]['en']) for f in house['floors'] for i in f['ids'] for q in rng(R[i].get('pages'))}
    plan = []
    for i in floor['ids']:
        if 'review' in i: continue
        plan.append((len(plan) + 1, R[i]['en'], rng(R[i].get('pages')), rng(R[i]['wb'][1] if R[i].get('wb') else '')))
    # byhand.json: an entry counts for this book only while its page stands in this level (a page may be in one level
    # today and in another after a change of the house's order; entries for both may wait in the file)
    here = {('hb', p) for n, name, h, w in plan for p in h} | {('wb', p) for n, name, h, w in plan for p in w}
    ALLBY = [e for e in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'byhand.json'), encoding='utf8'))
             if level in ([e['level']] if isinstance(e['level'], str) else e['level'])]
    def asleep(e):                                                      # "else": "rule": it waits until the page it names stands in the level it names
        return e.get('else') == 'rule' and level_of_hbpage.get(e['hb_page'], ('Handbook', None))[0] != e['its_level']
    BY = [e for e in ALLBY if (e['book'], e['page']) in here and not asleep(e)]
    waiting = [e for e in ALLBY if (e['book'], e['page']) not in here or asleep(e)]
    if waiting: print('  NOTE byhand.json entries asleep (written for another order of the house\'s rooms):', sorted({(e['book'], e['page']) for e in waiting}))
    def by_pat(e): return e['find'].replace('{sp}', '[' + SP + ']?')
    for e in BY:                                                        # each one must still be true in the house
        if e.get('next_room'): continue                                 # (checked below, against this book's order of rooms)
        lv, rm = level_of_hbpage.get(e['hb_page'], ('Handbook', None))
        if lv != e['its_level'] or (e.get('room') and rm != e['room']): fail(f"byhand.json: Handbook p. {e['hb_page']} is {rm!r} in {lv}, not {e.get('room')!r} in {e['its_level']}")
        if '{p}' in e['put'] and e['its_level'] != NAME: fail(f"byhand.json: {e['book']} p. {e['page']} puts this book's own page number for Handbook p. {e['hb_page']}, which is in {e['its_level']}")

    for e in BY:                                                        # "the next room" must be the next room
        if e.get('next_room'):
            i = next((i for i, (n, name, h, w) in enumerate(plan) if e['page'] in (h if e['book'] == 'hb' else w)), None)
            if i is None or i + 1 >= len(plan) or norm(plan[i + 1][1]) != norm(e['next_room']): fail(f"byhand.json: after the room of {e['book']} p. {e['page']} the next room is not {e['next_room']!r}")

    # ---- 1 the order ------------------------------------------------------------------------------------------
    seq = [('front', None, None)] * 3                                   # cover, belongs-to + how it works + imprint, contents
    for n, name, h, w in plan:
        seq += [('hb', p, n) for p in h] + [('wb', p, n) for p in w]
    nbody = len(seq)
    if who == 'student' and len(O) != nbody: fail(f'1 page count {len(O)}, expected {nbody}')
    if who == 'teacher' and len(O) <= nbody: fail(f'1 the teacher copy has no answer page ({len(O)} pages, body {nbody})')
    src_pages = [(k, p) for k, p, n in seq if k != 'front']
    if len(set(src_pages)) != len(src_pages): fail('1 a source page is used twice')
    newno = {('hb', p): i + 1 for i, (k, p, n) in enumerate(seq) if k == 'hb'}; newno.update({('wb', p): i + 1 for i, (k, p, n) in enumerate(seq) if k == 'wb'})
    room_of_page = {i + 1: n for i, (k, p, n) in enumerate(seq) if k != 'front'}
    kind_of_page = {i + 1: k for i, (k, p, n) in enumerate(seq)}
    roomname = {n: name for n, name, h, w in plan}

    # ---- 2 every body page is the reviewed page -----------------------------------------------------------------
    k_ = 100 / 72; total_px = 0; body = 0
    for i, (k, p, n) in enumerate(seq):
        if k == 'front': continue
        if i >= len(O): fail(f'1 page {i+1} is missing'); continue
        body += 1
        S = (HB if k == 'hb' else WB)[p - 1]; N = O[i]
        if not (-0.01 <= S.rect.width - N.rect.width < 1.5 and -0.01 <= S.rect.height - N.rect.height < 1.5): fail(f'2 page {i+1}: size changed'); continue
        a, b = arr(N), arr(S); hh, ww = min(a.shape[0], b.shape[0]), min(a.shape[1], b.shape[1])   # a page brought to the book's one size loses under a point at the right and foot
        d = np.abs(a[:hh, :ww] - b[:hh, :ww]).max(axis=2); m = np.ones_like(d, dtype=bool)
        def allow(x0, y0, x1, y1): m[max(0, int(y0 * k_) - 1):int(y1 * k_) + 2, max(0, int(x0 * k_) - 1):int(x1 * k_) + 2] = False
        SR = rows(S); bands = []                                           # (y0, y1, x0, x1) on the SOURCE page: lines that may change
        allow(0, 0, S.rect.width, 78)                                      # running head and coral label
        allow(270, 805, 326, 822)                                          # page number
        tags = [r for r in SR if r[3] in ('SEE ALSO', 'PRACTISE IT') and r[0] > 500]
        for t in tags:                                                     # the words after SEE ALSO / PRACTISE IT, down to the foot
            right = min([o[1] - 10 for o in tags if abs(o[0] - t[0]) < 1 and o[1] > t[1]] + [S.rect.width])
            below = min([o[0] - 9 for o in tags if o[0] > t[0] + 2 and abs(o[1] - t[1]) < 2] + [803])
            allow(t[1], t[0] - 11, right, below); bands.append((t[0] - 1, below, t[1] - 1, right))
        for r in SR:                                                       # a line that names a page
            if 80 < r[0] < 803 and (PREF.search(r[3]) or PAGEW.search(r[3]) or (k == 'wb' and CHAPTER_LINE in r[3])       # ... or says 'in this chapter' on a practice page
                                    or any(e['book'] == k and e['page'] == p and re.search(by_pat(e), r[3]) for e in BY)):   # ... or is decided by hand
                allow(r[1] - 2, r[0] - r[4] - 2, S.rect.width, r[0] + r[4] * 0.45); bands.append((r[0] - 1, r[0] + 1, r[1] - 2, S.rect.width))
        if k == 'wb':
            was = sum(r[3].count(CHAPTER_LINE) for r in SR); now = sum(r[3].count(CHAPTER_LINE.replace('chapter', 'room')) for r in rows(N))
            if was != now or any(CHAPTER_LINE in r[3] for r in rows(N)): fail(f'5 page {i+1}: "in this chapter" should read "in this room" ({was} line(s), {now} changed)')
        bad = int(((d > 0) & m).sum()); total_px += bad
        if bad:
            ys, xs = np.nonzero((d > 0) & m)
            fail(f'2 page {i+1} ({k} p. {p}): {bad} pixels differ from the whole book outside the lines that may change (y {ys.min()/k_:.0f}-{ys.max()/k_:.0f}, x {xs.min()/k_:.0f}-{xs.max()/k_:.0f})')
        # and, outside those lines, the words are the source's words in the source's places
        def bodytext(pg):
            return [(round(r[0], 1), round(r[1], 1), r[3]) for r in rows(pg) if 80 < r[0] < 803 and r[3] not in ('SEE ALSO', 'PRACTISE IT')
                    and not any(y0 <= r[0] <= y1 and x0 <= r[1] <= x1 for y0, y1, x0, x1 in bands)]
        bs, bn = bodytext(S), bodytext(N)
        if bs != bn:
            diff = [x for x in bs if x not in bn][:3] + ['|'] + [x for x in bn if x not in bs][:3]
            fail(f'2 page {i+1} ({k} p. {p}): words changed outside the reference lines: {diff}')

    # ---- 3 page numbers -----------------------------------------------------------------------------------------
    for i in range(2, len(O)):
        f = [r for r in rows(O[i]) if r[0] > 808 and r[5] and r[3].strip().isdigit()]
        if len(f) != 1 or int(f[0][3]) != i + 1: fail(f'3 page {i+1}: the foot says {[r[3] for r in f]}')
        elif abs((f[0][1] + f[0][2]) / 2 - 297.75) > 1.2: fail(f'3 page {i+1}: the number is not in the middle ({(f[0][1]+f[0][2])/2:.1f})')

    # ---- 4 every page reference ---------------------------------------------------------------------------------
    titles = {i + 1: title_of(O[i]) for i in range(len(O))}
    refs = 0
    for i, (k, p, n) in enumerate(seq):
        if k == 'front' or i >= len(O): continue
        newp = i + 1; RR = rows(O[i])
        head = [r for r in RR if r[0] < 45]
        heads = ' | '.join(r[3] for r in head)
        if not any(r[3] == f'THE PIANO BUTLER · {NAME.upper()}' for r in head): fail(f'4 page {newp}: head {heads!r}')
        lab = [r for r in RR if 55 < r[0] < 80 and r[6] == CORAL]
        if len(lab) != 1 or not re.match(rf'ROOM {n}( ·|$)', lab[0][3]): fail(f'4 page {newp}: label {[r[3] for r in lab]} is not ROOM {n}')
        if k == 'hb':
            first = p == next(h for nn, nm, h, w in plan if nn == n)[0]
            if first and not (norm(titles[newp]) and norm(roomname[n]).startswith(norm(titles[newp]))): fail(f'4 page {newp}: title {titles[newp]!r} is not the room {roomname[n]!r}')
            if first == ('CONTINUED' in lab[0][3]): fail(f'4 page {newp}: CONTINUED is wrong: {lab[0][3]!r}')
        if k == 'wb':
            m = re.search(r' · READ PP?\.[' + SP + r']?(\d+)(?:–(\d+))? FIRST$', lab[0][3]) if lab else None
            if not m: fail(f'4 page {newp}: no READ P. N FIRST in the label {[r[3] for r in lab]}')
            else:
                refs += 1; t = list(range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1))
                want = [q for q in room_of_page if room_of_page[q] == n and kind_of_page[q] == 'hb']
                if t != want: fail(f'4 page {newp}: READ {t} FIRST, but room {n} is read on {want}')
                old = re.search(r'HANDBOOK P\.[' + SP + r']?(\d+)', ' '.join(r[3] for r in rows(WB[p - 1]) if r[0] < 45))
                if not old or newno.get(('hb', int(old.group(1)))) not in t: fail(f'4 page {newp}: the Workbook page named Handbook p. {old.group(1) if old else "?"}, which is not among {t}')
            if 'READ' in heads or len(head) != 2: fail(f'4 page {newp}: head {heads!r}')
            if norm(roomname[n]) not in norm(lab[0][3]) and norm(titles[newp]) != norm(roomname[n]): notes.append(f'page {newp}: only the room number, not its name: neither the label {lab[0][3]!r} nor the title names the room')
        tags = [r for r in RR if r[3] in ('SEE ALSO', 'PRACTISE IT') and r[0] > 500]
        for t in tags:
            right = min([o[1] - 10 for o in tags if abs(o[0] - t[0]) < 1 and o[1] > t[1]] + [600])
            below = min([o[0] - 1 for o in tags if o[0] > t[0] + 2 and abs(o[1] - t[1]) < 2] + [803])
            words = ' '.join(r[3].strip() for r in RR if r is not t and t[0] - 1 < r[0] < below and t[1] - 1 <= r[1] < right and not r[5])
            if t[3] == 'PRACTISE IT':
                m = re.fullmatch(r'pp?\.[' + SP + r']?(\d+)(?:–(\d+))?( · drills in the app)?', words)
                if not m and words.strip() == 'the drill in the app' and not next(w for nn, nm, h, w in plan if nn == n): continue
                if not m: fail(f'4 page {newp}: PRACTISE IT says {words!r}'); continue
                refs += 1; a = int(m.group(1)); b = int(m.group(2) or a)
                want = [q for q in room_of_page if room_of_page[q] == n and kind_of_page[q] == 'wb']
                if list(range(a, b + 1)) != want: fail(f'4 page {newp}: PRACTISE IT {words!r}, but room {n} is practised on {want}')
            else:
                for it in words.split(' · '):
                    it = it.replace('Grade\u00a0', 'Grade ')
                    m = re.fullmatch(r'(.+?)[' + SP + r']p\.[' + SP + r']?(\d+)', it); m2 = re.fullmatch(r'(.+)[ \u00a0]\((Beginner|Prelim|Grade \d|Handbook)\)', it)
                    if m:
                        refs += 1; q = int(m.group(2))
                        if kind_of_page.get(q) != 'hb' or norm(titles.get(q, '')) != norm(m.group(1)): fail(f'4 page {newp}: SEE ALSO {it!r}, but page {q} is {titles.get(q)!r}')
                    elif m2:
                        refs += 1; lv = level_of_room.get(norm(m2.group(1)), 'Handbook')   # not a room of any level: it is in the big book only
                        if lv != m2.group(2): fail(f'6 page {newp}: SEE ALSO {it!r}, but the house has that room in {lv}')
                        if lv == NAME: fail(f'6 page {newp}: {it!r} is in this book: it needs a page number')
                    else: fail(f'4 page {newp}: SEE ALSO item {it!r}')
        # a page named inside a sentence: the line must be the whole book's line, changed by the rule (written here a second time)
        SRC = rows((HB if k == 'hb' else WB)[p - 1]); stags = [r for r in SRC if r[3] in ('SEE ALSO', 'PRACTISE IT') and r[0] > 500]
        for r in SRC:
            if not (80 < r[0] < 803) or r[5] and r[3] in ('SEE ALSO', 'PRACTISE IT'): continue
            if any(abs(r[0] - t[0]) < 40 and r[0] >= t[0] - 1 for t in stags): continue
            want, nref, why = expect(r[3], k, p, newno, level_of_hbpage, BY, by_pat)
            if want is None: fail(f'4 page {newp}: no rule for {r[3]!r} ({why})'); continue
            if want == r[3]: continue
            got = [q for q in RR if abs(q[0] - r[0]) < 0.6 and abs(q[1] - r[1]) < 0.6]
            if len(got) != 1: fail(f'4 page {newp}: the line {r[3]!r} is not where it was'); continue
            refs += nref
            if nz(got[0][3]) != nz(want): fail(f'4 page {newp}: the line reads {got[0][3]!r}; by the rule it should read {want!r}')
            if got[0][2] > max(552.5, r[2]) + 0.6: fail(f'4 page {newp}: {got[0][3]!r} runs to x {got[0][2]:.1f}, past the text edge')
        for r in RR:                                                       # and no page number in a sentence that the whole book did not have there
            if not (80 < r[0] < 803) or r[5] and r[3] in ('SEE ALSO', 'PRACTISE IT'): continue
            if any(abs(r[0] - t[0]) < 40 and r[0] >= t[0] - 1 for t in tags): continue
            if (PREF.search(r[3]) or PAGEW.search(r[3])) and not any(abs(q[0] - r[0]) < 0.6 and abs(q[1] - r[1]) < 0.6 and (PREF.search(q[3]) or PAGEW.search(q[3]) or any(e['book'] == k and e['page'] == p and re.search(by_pat(e), q[3]) for e in BY)) for q in SRC):
                fail(f'4 page {newp}: {r[3]!r} names a page, and the whole book has no such line there')
    # the contents page
    C = rows(O[2]); cr = {}
    for r in C:
        if r[6] == CORAL and r[5] and r[3].strip().isdigit() and r[0] > 140:
            same = [q for q in C if abs(q[0] - r[0]) < 1.5 and q is not r]
            cr[int(r[3])] = [q[3].strip() for q in sorted(same, key=lambda q: q[1])]
    for n, name, h, w in plan:
        got = cr.get(n)
        def sp(v): return '' if not v else str(v[0]) if len(v) == 1 else f'{v[0]}–{v[-1]}'
        if got and name.startswith(got[0] + ':'): name = got[0]       # a long name stands in the contents up to its colon
        want = [name] + ([sp([newno[('hb', p)] for p in h]), sp([newno[('wb', p)] for p in w]) or 'in the app'] if h else ['online'])
        if got != want: fail(f'4 contents, room {n}: printed {got}, the pages are {want}')
        else: refs += 2 if h else 0

    # ---- 5 nothing of the old numbering ---------------------------------------------------------------------------
    for i in range(len(O)):
        t = re.sub(r'\s+', ' ', ' '.join(r[3] for r in rows(O[i])))
        for bad in ('THE PIANO BUTLER HANDBOOK', 'THE PIANO BUTLER WORKBOOK', 'HANDBOOK P.', 'Workbook ·'):
            if bad in t: fail(f'5 page {i+1}: still says {bad!r}')
        if re.search(r'PART [IVX]+ ·', t): fail(f'5 page {i+1}: still has a PART label')
        if i >= 4 and i < nbody:
            for m in PREF.finditer(t):
                if int(m.group(1)) > nbody: fail(f'5 page {i+1}: names page {m.group(1)}, past the last page {nbody}')
        if '\ufffd' in t: fail(f'7 page {i+1}: a missing letter')

    # ---- 7 fonts and sizes ----------------------------------------------------------------------------------------
    sizes = {(round(pg.rect.width, 1), round(pg.rect.height, 1)) for pg in O}
    if sizes != {(595.0, 841.9)}: fail(f'7 page sizes {sizes}: every page should be the Handbook\'s size')
    cov = ' '.join(r[3] for r in rows(O[0]))
    if ('TEACHER' in cov) != (who == 'teacher'): fail(f'7 the cover does not say whose copy it is: {cov!r}')
    seen = set()
    for pg in O:
        for x in pg.get_fonts(full=True):
            if x[0] in seen: continue
            seen.add(x[0])
            if x[2] == 'Type3': continue
            if x[1] == 'n/a' or not O.extract_font(x[0])[3]: fail(f'7 font {x[3]} is not inside the file')

    # ---- 8 the answers ----------------------------------------------------------------------------------------------
    ans = 0
    if who == 'teacher':
        src = {}                                                           # workbook page -> its answer text in the Workbook
        for ap in range(WB.page_count):
            RR = rows(WB[ap])
            if not any(55 < r[0] < 80 and r[6] == CORAL and 'ANSWERS' in r[3] for r in RR): continue   # also a part's second answers page, which has no title
            labs = sorted([r for r in RR if r[6] == CORAL and r[5] and re.fullmatch(r'p\. ?\d+', r[3]) and r[1] < 60])
            for j, l in enumerate(labs):
                y1 = labs[j + 1][0] - 1 if j + 1 < len(labs) else min([r[0] for r in RR if r[0] > l[0] and r[1] < 60 and r[6] != CORAL and not r[5]] + [700]) - 1
                src[int(l[3].split('.')[1])] = norm(' '.join(r[3] for r in RR if l[0] - 1 < r[0] < y1 and r[1] > 100))
        got = {}
        for i in range(nbody, len(O)):
            RR = rows(O[i]); labs = sorted([r for r in RR if r[6] == CORAL and r[5] and re.fullmatch(r'p\. ?\d+', r[3]) and r[1] < 60])
            for j, l in enumerate(labs):
                y1 = labs[j + 1][0] - 1 if j + 1 < len(labs) else min([r[0] for r in RR if r[0] > l[0] and r[1] < 60 and r[6] != CORAL and not r[5]] + [803]) - 1
                q = int(l[3].split('.')[1])
                if q in got: fail(f'8 two answer rows for page {q}')
                got[q] = norm(' '.join(r[3] for r in RR if l[0] - 1 < r[0] < y1 and r[1] > 100))
        want = {newno[('wb', p)]: src[p] for n, name, h, w in plan for p in w if p in src}
        if list(got) != sorted(got): fail(f'8 the answer rows are not in page order: {list(got)}')
        for q in want:
            if q not in got: fail(f'8 no answer row for page {q}')
            elif got[q] != want[q]: fail(f'8 the answers for page {q} are not the Workbook\'s words')
            else: ans += 1
        for q in got:
            if q not in want: fail(f'8 an answer row for page {q}, which has none in the Workbook')
        none = [newno[('wb', p)] for n, name, h, w in plan for p in w if p not in src]
        if none: notes.append(f'practice pages with no answer row in the Workbook (nothing to mark): {none}')

    # ---- the Handbook's own 'The levels' pages against the house (reported, not failed) ------------------------------
    lv = []
    for p in range(8, 12):
        RR = rows(HB[p]); txt = [r for r in RR if 60 < r[0] < 800]
        if not any('levels' in r[3].lower() for r in RR if r[0] < 115): continue
        cols = {}
        for r in txt: cols.setdefault(0 if r[1] < 300 else 1, []).append(r)
        for c in sorted(cols):
            for r in sorted(cols[c]): lv.append(r)
    names = [f['en'][0] for f in house['floors']]; cur = None; printed = {}
    for r in lv:
        t = r[3].strip()
        if t in names and r[5]: cur = t; printed[cur] = []; continue
        if cur and r[4] > 10.5 and not r[5] and not re.fullmatch(r'[\d–]+', t) and r[6] == 0x26296b: printed[cur].append(t)
    for f in house['floors']:
        mine = [R[i]['en'] for i in f['ids'] if 'review' not in i]
        got = [t for t in printed.get(f['en'][0], []) if t != 'Review']
        j = [norm(x) for x in got]; joined = []
        for x in mine:                                                      # a long name is printed on two lines
            joined.append(x)
        if [norm(x) for x in mine] != j and norm(''.join(mine)) != norm(''.join(got)):
            notes.append(f"Handbook 'The levels', {f['en'][0]}: printed order {got} | the house's order {mine}")
        elif [norm(x) for x in mine] != j and norm(''.join(mine)) == norm(''.join(got)): pass

    print(f'{outp}')
    print(f'  {len(O)} pages; {body} body pages compared with the whole books; {total_px} pixels differ outside the lines that may change')
    print(f'  {refs} page references followed' + (f'; {ans} answer rows word for word' if who == 'teacher' else ''))
    for n in notes: print('  NOTE', n)
    for f in fails: print('  FAIL', f)
    print('  RESULT:', 'ALL OK' if not fails else f'{len(fails)} problem(s)')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
