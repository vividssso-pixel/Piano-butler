# 16 Dec 2026 (nightly rooms run, Director's note 15:10): Handbook fixes patched into the whole Handbook PDF.
# Text: redact the old spans (text only) and write the new words in the page's own embedded fonts, same size, colour, baseline.
# Drawings: p. 69 pedal line flipped (line under, hooks up, ^ notches); p. 115 Beethoven motif: flags off, one beam per group.
import pymupdf as fitz, sys
SRC, OUT = sys.argv[1], sys.argv[2]
D = fitz.open(SRC)
def fonts(page):
    m = {}
    for x in page.get_fonts():
        nm = x[3]
        if x[1] != 'ttf': continue
        key = 'AHR' if 'Hyperlegible-Regular' in nm else 'AHB' if 'Hyperlegible-Bold' in nm else 'FIG' if 'FigtreeLight-Regular' in nm else None
        if key and key not in m: m[key] = D.extract_font(x[0])[3]
    return m
def span(page, text, y):
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if s['text'] == text and abs(s['origin'][1] - y) < 0.6: return s
    raise SystemExit(f'span not found: p{page.number+1} {text!r} {y}')
def rgb(c): return ((c >> 16) / 255, ((c >> 8) & 255) / 255, (c & 255) / 255)
def text_edit(pno, old, new):
    """old: [(text, y)] spans to remove; new: [(text, fontkey, x or ('R', right), y, size, color)]"""
    pg = D[pno - 1]; F = fonts(pg); olds = [span(pg, t, y) for t, y in old]
    for s in olds:
        r = fitz.Rect(s['bbox']); r.y0 += 2; r.y1 -= 2
        pg.add_redact_annot(r)
    pg.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE, text=fitz.PDF_REDACT_TEXT_REMOVE)
    for k in F: pg.insert_font(fontname='pb' + k, fontbuffer=F[k])
    for t, fk, x, y, size, col in new:
        if isinstance(x, tuple):
            x = x[1] - fitz.Font(fontbuffer=F[fk]).text_length(t, fontsize=size)
        pg.insert_text((x, y), t, fontname='pb' + fk, fontsize=size, color=col)
    for t, y in old:  # no old text left
        pass
def runs(pg, pieces, x, y, size, col):
    """pieces [(text,fontkey)] laid one after another from x; zero goes in Figtree as the book does"""
    F = fonts(pg); out = []
    for t, fk in pieces:
        buf = ''
        for ch in t:
            k = 'FIG' if ch == '0' else fk
            out.append((ch, k))
    # merge runs
    merged = []
    for ch, k in out:
        if merged and merged[-1][1] == k: merged[-1][0] += ch
        else: merged.append([ch, k])
    res = []
    for t, k in merged:
        res.append((t, k, x, y, size, col)); x += fitz.Font(fontbuffer=F[k]).text_length(t, fontsize=size)
    return res, x
NAVY = rgb(0x26296b); GREY = rgb(0x6d6f9c)

# --- p. 6 contents: Part V 4 and 5 named as the pages are (p. 79 is 4 · Finding the key, p. 80 is 5 · Relative minor)
for pno, size, y4, y5 in [(6, 10.875, 105.75, 124.5), (74, 12.0, 338.25, 356.25)]:
    pg = D[pno - 1]
    s4 = span(pg, '4 · Relative minor', y4); s5 = span(pg, '5 · Finding the key', y5)
    text_edit(pno, [('4 · Relative minor', y4), ('5 · Finding the key', y5)],
              [('4 · Finding the key', 'AHR', s4['origin'][0], y4, s4['size'], rgb(s4['color'])),
               ('5 · Relative minor', 'AHR', s5['origin'][0], y5, s5['size'], rgb(s5['color']))])

# --- p. 9 The levels, Grade 1: Relative minor 79 -> 80–81 (right aligned at 552.0)
pg = D[8]; s = span(pg, '79', 561.0)
F = fonts(pg)
w = sum(fitz.Font(fontbuffer=F['FIG' if c == '0' else 'AHR']).text_length(c, fontsize=s['size']) for c in '80–81')
new, _ = runs(pg, [('80–81', 'AHR')], s['bbox'][2] - w, 561.0, s['size'], rgb(s['color']))
text_edit(9, [('79', 561.0)], new)

# --- p. 10 The levels, Grade 2: Finding the key 80–81 -> 79 (right aligned at 289.3)
pg = D[9]; a = span(pg, '8', 221.25); z = span(pg, '0', 221.25); b = span(pg, '–81', 221.25)
F = fonts(pg); w = fitz.Font(fontbuffer=F['AHR']).text_length('79', fontsize=a['size'])
text_edit(10, [('8', 221.25), ('0', 221.25), ('–81', 221.25)], [('79', 'AHR', b['bbox'][2] - w, 221.25, a['size'], rgb(a['color']))])

# --- p. 36 the unison is smaller than a step: 'intervals' -> 'moves' (line 1 laid out again)
pg = D[35]; s1 = span(pg, 'The two smallest intervals have everyday names. A ', 134.175)
sz = s1['size']; col = rgb(s1['color']); F = fonts(pg)
x = 43.5; L = []
for t, k in [('The two smallest moves have everyday names. A ', 'AHR'), ('step', 'AHB'), (' is a 2nd: to the very', 'AHR')]:
    L.append((t, k, x, 134.175, sz, col)); x += fitz.Font(fontbuffer=F[k]).text_length(t, fontsize=sz)
text_edit(36, [('The two smallest intervals have everyday names. A ', 134.175), ('step', 134.175), (' is a 2nd: to the very', 134.175)], L)

# --- p. 69 Changing the pedal: the pedal line under, hooks up, ^ notches (as the table below and real scores)
pg = D[68]
d = [d for d in pg.get_drawings() if d['type'] == 's' and abs(d['rect'].y0 - 182.28) < 0.5 and d['rect'].width > 400]
assert len(d) == 1; d = d[0]
y0, y1 = d['rect'].y0, d['rect'].y1
pts = [d['items'][0][1]] + [it[2] for it in d['items']]
# cover the old line with the page's white (the band holds only this line: label, dotted lines and caption are outside it)
band = fitz.Rect(d['rect'].x0 - 3, y0 - 2.5, d['rect'].x1 + 3, y1 + 6.5)   # + 6.5 below: the old V tips' mitre reaches past the path
assert band.y0 > 177.5 and band.y1 < 209.0
sh = pg.new_shape(); sh.draw_rect(band); sh.finish(fill=(1, 1, 1), color=None, width=0); sh.commit()
sh = pg.new_shape()
flip = [fitz.Point(p.x, y0 + y1 - p.y) for p in pts]
sh.draw_polyline(flip); sh.finish(color=d['color'], width=d['width'], closePath=False, lineJoin=0, lineCap=0); sh.commit()

# --- p. 115 the most famous motif: three quavers beamed (flags off), both groups
pg = D[114]
flags = [q for q in pg.get_drawings() if q['type'] == 'f' and len(q['items']) == 15 and 18 < q['rect'].height < 22 and 380 < q['rect'].y0 < 392]
assert len(flags) == 6, len(flags)
stems = [q for q in pg.get_drawings() if q['type'] == 's' and len(q['items']) == 1 and q['items'][0][0] == 'l' and abs(q['rect'].width) < 0.1 and 20 < q['rect'].height < 26 and 380 < q['rect'].y0 < 392]
assert len(stems) == 6, len(stems)
sw = stems[0]['width'] or 1.0; navy = flags[0]['fill']
staff = [q for q in pg.get_drawings() if q['type'] == 's' and q['rect'].height < 0.1 and q['rect'].width > 50 and 380 < q['rect'].y0 < 420]
sh = pg.new_shape()
for q in flags:   # white over the flag, right of its stem; then the staff lines it crossed drawn again
    stem = min(stems, key=lambda t: abs(t['rect'].x0 - q['rect'].x0))
    r = fitz.Rect(stem['rect'].x0 + sw / 2 + 0.02, q['rect'].y0 - 0.4, q['rect'].x1 + 0.5, q['rect'].y1 + 0.5)
    sh.draw_rect(r); sh.finish(fill=(1, 1, 1), color=None, width=0)
    for L in staff:
        if L['rect'].x0 <= r.x0 and L['rect'].x1 >= r.x1 and r.y0 - 0.3 < L['rect'].y0 < r.y1 + 0.3:
            sh.draw_line((r.x0 - 0.2, L['rect'].y0), (r.x1 + 0.2, L['rect'].y0)); sh.finish(color=L['color'], width=L['width'], lineCap=0)
sh.commit()
st = sorted(stems, key=lambda q: q['rect'].x0)
space = 7.344  # staff space (lines 388.62, 395.96, 403.31 ...)
sh = pg.new_shape()
for g in (st[:3], st[3:]):
    xa = g[0]['rect'].x0 - sw / 2; xb = g[-1]['rect'].x0 + sw / 2; top = min(q['rect'].y0 for q in g)
    assert max(q['rect'].y0 for q in g) - top < 0.2   # same pitch: a level beam
    sh.draw_rect(fitz.Rect(xa, top, xb, top + 0.5 * space))
sh.finish(fill=navy, color=None, width=0); sh.commit()
D.save(OUT, garbage=3, deflate=True)
print('saved', OUT)
