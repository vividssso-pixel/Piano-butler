#!/usr/bin/env python3
"""Whole-book fixes, 24 Dec 2026 (Library window 2; her 18:31 "응" to the order calls put to her that day).

    python3 fix_1224.py <handbook.pdf> <workbook.pdf> <out dir>

1 Handbook p. 44 (Triplets): how each cut of the beat is counted stands under its pizza: "Count 1 +", "Count 1 + a",
  "Count 1 e + a" (her rule: quavers 1 +, triplets 1 + a, semiquavers 1 e + a). Workbook p. 50 ex. 3 asks a child to count
  four semiquavers aloud, and until now no page said how. The box grows by one line of its own grid (16 px = 15.6 pt);
  nothing else on the page moves. The middle caption ("A triplet: one beat cut in 3", one line) is set in two lines as
  its neighbours are, so that each count stands straight under its caption (the fresh reviewer, 24 Dec).
2 Workbook p. 45 (Time signatures, Use), ex. 1 "Add the bar lines": the two dotted notes go. The room is to stand before
  Dotted notes (the house's order, asked of the Dollhouse on 24 Dec), and its own task must not need them.
    3/4 line, bar 3: a dotted minim                         -> a crotchet and a minim
    4/4 line, bar 2: dotted crotchet, quaver, 2 crotchets   -> two crotchets and a minim
  Every note stands on the line's own beat grid (38.17 pt a beat); every new sign is a copy of a sign on the same line.
  The answers row on p. 56 follows: 3/4 "after notes 3, 5 and 7, final bar line after note 10"; 4/4 "after notes 3 and 6,
  final bar line after note 7".
3 Handbook p. 80 (Relative minor, the room's FIRST page): its LISTEN / SEE ALSO / PRACTISE IT lines and the hairline under
  them go. They stand again on p. 81, the room's last page, where every other room has them; on p. 80 they sent the
  child to the practice page before the lesson's second page (the fresh reviewer, 24 Dec).
4 Handbook p. 50 ("Changing time signature"): a notehead drawn outside the picture's edge, of which a sliver 0.03 pt
  wide showed to the right of the last bar line, is taken out (seen by both fresh reviewers, 24 Dec).
Writes <out dir>/hb.pdf, <out dir>/wb.pdf and <out dir>/fix-1224.json (every change and where).
"""
import sys, os, re, json
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pbtext as T
from levelbook import segments, strike, strip, box

NAVY, CORAL = 0x26296b, 0xe4572e
LOG = []


def note(book, page, old, new, boxes): LOG.append({'book': book, 'page': page, 'old': old, 'new': new, 'boxes': boxes})


# ---------------------------------------------------------------- Handbook p. 44
def hb44(doc):
    page = doc[43]; S = segments(page)
    def one(t):
        g = [g for g in S if g.text == t]; assert len(g) == 1, (t, g); return g[0]
    c1, c1b = one('Two quavers: one beat cut'), one('in 2')
    c2 = one('A triplet: one beat cut in 3')
    c3, c3b = one('Four semiquavers: one'), one('beat cut in 4')
    assert abs(c1.y - c2.y) < 0.05 and abs(c1.y - c3.y) < 0.05 and abs(c1b.y - c3b.y) < 0.05
    lead = c1b.y - c1.y; y = c1b.y + lead; size = c1.size                 # the next line of the captions' own grid
    assert abs(lead - 15.6) < 0.05, lead
    # 1 the box, one grid line taller: its path lives in the page's embedded drawing, in that drawing's own units
    xo = page.get_xobjects(); assert len(xo) == 1, xo
    xref = xo[0][0]; s = doc.xref_stream(xref).decode('latin1')
    assert s.count('.5 578 m') == 1
    i = s.index('.5 578 m'); j = s.index(' h S', i); blk = s[i:j]
    old_box = [d for d in page.get_drawings() if d['type'] == 's' and abs(d['rect'].y1 - 633.862) < 0.05 and abs(d['rect'].x0 - 43.987) < 0.05]
    assert len(old_box) == 1, old_box
    unit = (old_box[0]['rect'].x1 - old_box[0]['rect'].x0) / 521.0        # pt per unit: the box is 521 units wide
    grow = round(lead / unit, 6); assert abs(grow - 16) < 1e-3, grow
    out = []; nums = []
    for t in blk.split():
        if t in ('m', 'l', 'c'):
            assert len(nums) % 2 == 0
            for k in range(1, len(nums), 2):
                v = float(nums[k]); assert v <= 474.01 or v >= 577.99, v   # a point belongs to the top or to the bottom
                if v >= 577.99: nums[k] = ('%.6f' % (v + 16)).rstrip('0').rstrip('.')
            out += nums + [t]; nums = []
        else: nums.append(t)
    assert not nums
    doc.update_stream(xref, (s[:i] + ' '.join(out) + s[j:]).encode('latin1'))
    new_box = [d for d in page.get_drawings() if d['type'] == 's' and abs(d['rect'].x0 - 43.987) < 0.05 and d['rect'].y1 > 640]
    assert len(new_box) == 1 and abs(new_box[0]['rect'].y1 - (633.862 + lead)) < 0.05, new_box
    # 1b the three captions, each on two lines broken after the colon ("Two quavers:" / "one beat cut in 2"), so that
    #    the three read alike and the counts stand on one line. Each letter of the name keeps its own font and colour.
    def caption(first, second, tail):
        full = first.text + (' ' + second.text if second else ''); assert full.endswith(': ' + tail), full
        cx = (first.x0 + first.x1) / 2
        if second: assert abs((second.x0 + second.x1) / 2 - cx) < 0.8, (first.text, cx, second.x0, second.x1)
        cut = first.text.index(':') + 1; runs = []
        for ch, xx, k, sz, col, lean in first.chars[:cut]:
            assert k in ('R', 'B') and not lean
            if runs and runs[-1][0] == (k, col): runs[-1][1] += ch
            else: runs.append([(k, col), ch])
        strike(page, [strip(first)] + ([strip(second)] if second else []))
        w1 = sum(T.width(t, k, size) for (k, col), t in runs); xx = cx - w1 / 2; xa = xx
        for (k, col), t in runs: _, xx = T.write(page, xx, c1.y, t, k, size, T.rgb(col))
        xb0, xb1 = T.write(page, cx, c1b.y, tail, 'R', size, T.rgb(NAVY), align='C')
        assert xb1 - xb0 < 150 and w1 < 150, (xb1 - xb0, w1)             # a column is about 169 pt wide
        note('hb', 44, full, full[:cut] + ' / ' + tail, [box(first)] + ([box(second)] if second else []) + [box((xa, c1.y, xx), size), box((xb0, c1b.y, xb1), size)])
    caption(c1, c1b, 'one beat cut in 2'); caption(c2, None, 'one beat cut in 3'); caption(c3, c3b, 'one beat cut in 4')
    # 2 the counts: 'Count ' as the captions are written, the count in the red bold of the count under the staff
    done = []
    for cap, count in ((c1, '1 +'), (c2, '1 + a'), (c3, '1 e + a')):
        cx = (cap.x0 + cap.x1) / 2                                        # (c2 was read before it was set again: the same middle)
        w = T.width('Count ', 'R', size) + T.width(count, 'B', size)
        _, x = T.write(page, cx - w / 2, y, 'Count ', 'R', size, T.rgb(NAVY))
        T.write(page, x, y, count, 'B', size, T.rgb(CORAL))
        done.append('Count ' + count)
    r = old_box[0]['rect']
    note('hb', 44, 'the box under "Triplets" ended under its captions', 'one line taller; under the pizzas: ' + ' | '.join(done),
         [[r.x0 - 1.0, r.y1 - 8.4, r.x1 + 1.0, r.y1 + lead + 1.2]])


# ---------------------------------------------------------------- Handbook pp. 50 and 80
def hb50(doc):
    page = doc[49]; D = page.get_drawings()
    g = [d for d in D if d['type'] == 'f' and abs(d['rect'].x0 - 531.97) < 0.05 and abs(d['rect'].y0 - 537.97) < 0.05 and len(d['items']) == 4]
    assert len(g) == 1, g
    r = g[0]['rect']; bx = [r.x0 - 0.55, r.y0 - 0.55, r.x1 + 0.55, r.y1 + 0.55]
    inside = [d for d in D if bx[0] <= d['rect'].x0 and bx[1] <= d['rect'].y0 and d['rect'].x1 <= bx[2] and d['rect'].y1 <= bx[3]]
    assert len(inside) == 1, inside                                       # the box holds the stray head and nothing else
    n0 = len(D); take_out(page, [bx]); assert len(page.get_drawings()) == n0 - 1
    note('hb', 50, 'a notehead outside the edge of the picture "Changing time signature" (a sliver showed)', 'taken out', [bx])


def hb80(doc):
    """Relative minor's first page carried the room's three foot lines, which stand again on its last page (p. 81).
    They sat inside the TRAP block: the block's own closing rule came under them (y 768.29, the block's full width) and
    their own top rule (y 710.35, 1.5 pt shorter at each end) sat between. The foot lines and their rule are taken out and
    the block's closing rule is drawn again where every other TRAP block has it: as far under the last line as on p. 81,
    in this page's scale (the page is set at 0.795 of p. 81's size; the rules' own heights give the scale)."""
    page = doc[79]; S = segments(page)
    foot = [g for g in S if 720 < g.y < 765]
    assert [g.text for g in foot][0::2] == ['LISTEN', 'SEE ALSO', 'PRACTISE IT'] and len(foot) == 6, [g.text for g in foot]
    last = doc[80]; again = ' '.join(g.text for g in segments(last) if g.y > 700)
    for g in foot: assert g.text in again, ('the room\'s last page does not carry this line', g.text)      # nothing is lost: p. 81 has all three
    def rules(pg, lo, hi): return sorted([d for d in pg.get_drawings() if d['type'] == 'f' and d['rect'].height < 1.2 and d['rect'].width > 400 and lo < d['rect'].y0 < hi], key=lambda d: d['rect'].y0)
    def lines(pg, lo, hi):
        return sorted([(l['bbox'], ''.join(sp['text'] for sp in l['spans']).strip()) for b in pg.get_text('dict')['blocks'] for l in b.get('lines', []) if lo < l['bbox'][1] < hi], key=lambda t: t[0][1])
    top, inner, close = rules(page, 650, 772); assert abs(top['rect'].x0 - close['rect'].x0) < 0.01 and abs(top['rect'].x1 - close['rect'].x1) < 0.01 and inner['rect'].x0 > top['rect'].x0 + 1, (top['rect'], inner['rect'], close['rect'])
    # the model: p. 81's TRAP block (top rule, label, two lines, closing rule, then the foot lines' rule)
    mt, mc, mf = rules(last, 600, 712); ml = [t for t in lines(last, mt['rect'].y1, mc['rect'].y0) if not t[1].replace(' ', '') == 'TRAP']
    k = top['rect'].height / mt['rect'].height; assert 0.78 < k < 0.81, k
    gap = (mc['rect'].y0 - max(t[0][3] for t in ml)) * k                                                     # last line's box to the closing rule, in this page's scale
    mine = [t for t in lines(page, top['rect'].y1, inner['rect'].y0) if not t[1].replace(' ', '') == 'TRAP']; assert len(mine) == 1 and mine[0][1].startswith('\u2717'), mine
    assert abs((min(t[0][1] for t in lines(page, top['rect'].y1, inner['rect'].y0)) - top['rect'].y1) - (min(t[0][1] for t in lines(last, mt['rect'].y1, mc['rect'].y0)) - mt['rect'].y1) * k) < 0.15  # the scale holds above the label too
    y = mine[0][0][3] + gap; assert top['rect'].y1 + 30 < y < inner['rect'].y0, y
    strike(page, [strip(g) for g in foot])
    take_out(page, [[d['rect'].x0 - 0.5, d['rect'].y0 - 0.5, d['rect'].x1 + 0.5, d['rect'].y1 + 0.5] for d in (inner, close)])
    r = close['rect']; sh = page.new_shape(); sh.draw_rect(fitz.Rect(r.x0, y, r.x1, y + r.height)); sh.finish(fill=close['fill'], color=None, width=0); sh.commit(overlay=True)
    assert not [g for g in segments(page) if 720 < g.y < 765]
    now = rules(page, 650, 772); assert len(now) == 2 and abs(now[1]['rect'].y0 - y) < 0.01 and abs(now[1]['rect'].x0 - top['rect'].x0) < 0.01 and abs(now[1]['rect'].x1 - top['rect'].x1) < 0.01 and now[1]['fill'] == top['fill'], [d['rect'] for d in now]
    note('hb', 80, 'LISTEN / SEE ALSO / PRACTISE IT on the first page of Relative minor (they stand again on p. 81), inside the TRAP block', 'taken out with their rule; the block\'s closing rule drawn again under the TRAP line (y %.2f, was %.2f)' % (y, r.y0),
         [[min(g.x0 for g in foot) - 2.0, y - 1.5, max(max(g.x1 for g in foot), r.x1) + 2.0, r.y1 + 1.5]])


# ---------------------------------------------------------------- Workbook p. 45
def take_out(page, rects):
    """Take out the drawings that lie wholly inside these boxes: drawings only, no text, nothing that only crosses a box."""
    for r in rects: page.add_redact_annot(fitz.Rect(r))
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED, text=fitz.PDF_REDACT_TEXT_NONE)


def copy_of(page, d, dx):
    """Draw one of the page's own signs again, dx to the right."""
    sh = page.new_shape(); mv = lambda p: fitz.Point(p.x + dx, p.y)
    for it in d['items']:
        if it[0] == 'l': sh.draw_line(mv(it[1]), mv(it[2]))
        elif it[0] == 'c': sh.draw_bezier(mv(it[1]), mv(it[2]), mv(it[3]), mv(it[4]))
        else: raise SystemExit(f'a path item this script does not copy: {it[0]}')
    if d['type'] == 'f': sh.finish(fill=d['fill'], color=None, even_odd=bool(d.get('even_odd')), closePath=False, fill_opacity=d.get('fill_opacity', 1))
    else: sh.finish(color=d['color'], fill=None, width=d['width'], lineCap=d['lineCap'][0], closePath=False, stroke_opacity=d.get('stroke_opacity', 1))
    sh.commit(overlay=True)


def wb45(doc):
    page = doc[44]; D = page.get_drawings()
    def at(x0, y0, kind, n=None):
        """The one drawing whose box starts at (x0, y0) within 0.06 pt."""
        g = [d for d in D if d['type'] == kind and abs(d['rect'].x0 - x0) < 0.06 and abs(d['rect'].y0 - y0) < 0.06 and (n is None or len(d['items']) == n)]
        assert len(g) == 1, (x0, y0, kind, g); return g[0]
    beat = at(113.57, 151.23, 'f')['rect'].x0 - at(75.4, 151.23, 'f')['rect'].x0; assert abs(beat - 38.17) < 0.02, beat
    # ---- the 3/4 line (heads at y 151.2): beats at 75.40 + 38.17 k
    A = {'crotchet': at(266.23, 151.23, 'f', 4), 'crotchet_stem': at(272.70, 139.77, 's'), 'minim': at(189.90, 151.12, 'f', 9), 'minim_stem': at(196.37, 139.77, 's'),
         'old_head': at(304.40, 151.12, 'f', 9), 'old_dot': at(312.75, 150.21, 'f', 16), 'kept_stem': at(310.87, 139.77, 's')}
    # ---- the 4/4 line (heads at y 220.2)
    B = {'crotchet': at(151.74, 220.23, 'f', 4), 'crotchet_stem': at(158.21, 208.77, 's'), 'minim': at(75.40, 220.12, 'f', 9),
         'old_dot': at(236.42, 219.21, 'f', 16), 'q_head': at(285.32, 220.23, 'f', 4), 'q_stem': at(291.79, 207.88, 's'), 'q_flag': at(291.52, 207.88, 'f', 15),
         'old_head': at(304.40, 220.23, 'f', 4), 'kept_stem': at(310.87, 208.77, 's'), 'last_head': at(342.56, 220.23, 'f', 4), 'last_stem': at(349.04, 208.77, 's')}
    pad = 0.55
    def around(*ds):
        rs = [d['rect'] for d in ds]                                        # by hand: a stem's box has no width, and Rect's own union skips it
        return [min(r.x0 for r in rs) - pad, min(r.y0 for r in rs) - pad, max(r.x1 for r in rs) + pad, max(r.y1 for r in rs) + pad]
    gone = [around(A['old_head']), around(A['old_dot']), around(B['old_dot']), around(B['q_head'], B['q_stem'], B['q_flag']),
            around(B['old_head']), around(B['last_head'], B['last_stem'])]
    # a box must hold only what goes: nothing that stays may lie wholly inside one
    going = [A['old_head'], A['old_dot'], B['old_dot'], B['q_head'], B['q_stem'], B['q_flag'], B['old_head'], B['last_head'], B['last_stem']]
    ids = {id(d) for d in going}
    for d in D:
        r = d['rect']; w = (d.get('width') or 0) / 2
        inside = any(g[0] <= r.x0 - w and g[1] <= r.y0 - w and r.x1 + w <= g[2] and r.y1 + w <= g[3] for g in gone)
        assert inside == (id(d) in ids), ('a box would take out the wrong drawing', d['rect'], inside)
    n0 = len(D); take_out(page, gone)
    assert len(page.get_drawings()) == n0 - len(going), (n0, len(page.get_drawings()))
    # 3/4, bar 3: crotchet on its first beat (the stem stays), minim on its second
    x7 = A['old_head']['rect'].x0
    copy_of(page, A['crotchet'], x7 - A['crotchet']['rect'].x0)
    copy_of(page, A['minim'], x7 + beat - A['minim']['rect'].x0); copy_of(page, A['minim_stem'], x7 + beat - A['minim']['rect'].x0)
    # 4/4, bar 2: crotchets on beats 1 and 2 (beat 1 stays, without its dot), a minim on beat 3 (the stem stays)
    x1 = B['old_dot']['rect'].x0 - (A['old_dot']['rect'].x0 - A['old_head']['rect'].x0)          # the dotted crotchet's head
    assert abs(x1 - 228.07) < 0.03, x1
    copy_of(page, B['crotchet'], x1 + beat - B['crotchet']['rect'].x0); copy_of(page, B['crotchet_stem'], x1 + beat - B['crotchet']['rect'].x0)
    x3 = B['old_head']['rect'].x0; assert abs(x3 - (x1 + 2 * beat)) < 0.03
    copy_of(page, B['minim'], x3 - B['minim']['rect'].x0)
    note('wb', 45, 'ex. 1, 3/4 line, bar 3: a dotted minim', 'a crotchet and a minim', [[x7 - 1.5, 138.5, x7 + beat + 8.5, 158.5]])
    note('wb', 45, 'ex. 1, 4/4 line, bar 2: dotted crotchet, quaver, crotchet, crotchet', 'crotchet, crotchet, minim', [[x1 - 1.5, 206.5, x3 + beat + 8.5, 227.5]])


# ---------------------------------------------------------------- Workbook p. 56 (the answers)
def retail_to(page, seg, new_text, right):
    """Write a line again from its first changed letter to its end (one font, size and colour); it may get longer, up to right."""
    old = seg.text; a = next(i for i in range(min(len(old), len(new_text))) if old[i] != new_text[i])
    att = {(c[2], round(c[3], 3), c[4], c[5]) for c in seg.chars[a:]}; assert len(att) == 1 and seg.chars[a][2] is not None, att
    k, size, col, lean = seg.chars[a][2], seg.chars[a][3], seg.chars[a][4], seg.chars[a][5]; assert not lean
    strike(page, [strip(seg, a)])
    x0, x1 = T.write(page, seg.chars[a][1], seg.y, new_text[a:], k, size, T.rgb(col))
    assert x1 <= right + 0.01, (new_text, x1, right)
    return [box(seg), box((x0, seg.y, x1), size)]


def wb56(doc):
    page = doc[55]; S = segments(page)
    right = max(g.x1 for g in S if 100 < g.y < 700 and g.x0 > 100)
    for old, new in (('Bar lines: 3/4 after notes 3, 5 and 6, final bar line after note 9; 4/4 after notes 3 and 7, final bar line',
                      'Bar lines: 3/4 after notes 3, 5 and 7, final bar line after note 10; 4/4 after notes 3 and 6, final bar line'),
                     ('after note 8. Beams: 3/4 in three pairs; 2/4 in two pairs. Seats: 3/4 carriage 1 a crotchet, carriage 2 a',
                      'after note 7. Beams: 3/4 in three pairs; 2/4 in two pairs. Seats: 3/4 carriage 1 a crotchet, carriage 2 a')):
        g = [g for g in S if g.text == old]; assert len(g) == 1, (old, g)
        note('wb', 56, old, new, retail_to(page, g[0], new, right))


if __name__ == '__main__':
    hbp, wbp, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
    hb = fitz.open(hbp); wb = fitz.open(wbp)
    hb44(hb); hb50(hb); hb80(hb); wb45(wb); wb56(wb)
    hb.save(os.path.join(out, 'hb.pdf'), garbage=3, deflate=True); wb.save(os.path.join(out, 'wb.pdf'), garbage=3, deflate=True)
    json.dump(LOG, open(os.path.join(out, 'fix-1224.json'), 'w'), ensure_ascii=False, indent=1)
    for e in LOG: print(f"{e['book']} p. {e['page']:3}: {e['old']!r} -> {e['new']!r}")
    print(len(LOG), 'changes on', len({(e['book'], e['page']) for e in LOG}), 'pages')
