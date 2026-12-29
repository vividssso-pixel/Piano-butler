#!/usr/bin/env python3
"""The Workbook's pages for Non-chord notes (her yes, 29 Dec 2026): Handbook p. 140 sends the child to them and they were missing.

    python3 nonchord_1229.py <workbook.pdf> <out.pdf>

Pp. 145 (Learn) and 146 (Use) are added after the last page, so no page number moves; their answers stand under the others on p. 144; p. 4 lists the part. The page's own
frame (rules, date line) is p. 144's, the words are set with the books' fonts (pbtext), the music with the test paper's engraver (../placement-1228/engrave.py)."""
import sys, os, io
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '..', 'placement-1228')]
import pbtext as T
import levelbook as L
from levelbook import segments, strike, strip, rule, spaced_new, NAVY, CORAL, GREY, HEADGREY, LS_HEAD, LS_LABEL
from engrave import Staff, box, glyph, NAVY as eN, CORAL as eC
from reportlab.pdfgen import canvas
W, H = 595.5, 842.25
BODY, TAN, LINE, OPT = 0x3d4080, (.8863, .8667, .8157), (.73, .73, .83), 0x6d6f9c
wb = fitz.open(sys.argv[1]); assert wb.page_count == 144
R = lambda c: T.rgb(c)


def base(no, right, label, title, remember=None):
    wb.insert_pdf(wb_src, from_page=143, to_page=143); pg = wb[-1]
    pg.add_redact_annot(fitz.Rect(0, 84, W, 788)); pg.apply_redactions(images=1, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED, text=0)
    strike(pg, [strip(g) for g in segments(pg) if g.y < 80 or g.y > 812])
    spaced_new(pg, 43.5, 38.25, 'THE PIANO BUTLER WORKBOOK', 7.125, HEADGREY, LS_HEAD); spaced_new(pg, 552 - LS_HEAD * 7.125, 38.25, right, 7.125, HEADGREY, LS_HEAD, 'R')
    ls = L.LS_FOOT * 9.75; w = T.layout(str(no), 'B', 9.75, ls)[1]; T.write(pg, 297.75 - (w + ls) / 2, 816, str(no), 'B', 9.75, R(NAVY), ls)
    spaced_new(pg, 43.5, 71.25, label, 8.625, CORAL, LS_LABEL); T.write(pg, 43.5, 99, title, 'P', 24, R(NAVY))
    if remember: spaced_new(pg, 43.5, 121.5, 'REMEMBER', 7.875, CORAL, .12); T.write(pg, 104.9, 121.5, remember, 'R', 11.25, R(BODY))
    return pg


def ex(pg, y, n, title, how, stars):   # y: the rule above; returns the baseline of the how-line
    rule(pg, 43.5, 552, y, R(NAVY)); b = y + 18.7
    T.write(pg, 43.5, b, str(n), 'B', 12.75, R(CORAL)); T.write(pg, 58.5, b, title, 'B', 12.75, R(NAVY))
    sh = pg.new_shape()
    import math
    for k in range(3):
        cx, cy = 524.25 + 10.95 * k, b - 4; pts = [fitz.Point(cx + r * math.sin(a), cy - r * math.cos(a)) for i in range(10) for r, a in [((4.9, 1.95)[i % 2], i * math.pi / 5)]]
        sh.draw_polyline(pts + pts[:1]); sh.finish(fill=(.79, .64, .31) if k < stars else (.85, .83, .78), color=None, width=0)
    sh.commit(); T.write(pg, 43.5, b + 17.3, how, 'R', 11.25, R(NAVY)); return b + 17.3


def oval(pg, x0, x1, y): sh = pg.new_shape(); sh.draw_rect(fitz.Rect(x0 - 7, y - 12, x1 + 7, y + 6), radius=.5); sh.finish(color=R(CORAL), width=1); sh.commit()
def options(pg, right, y, ops, done=None):   # words to circle, right-aligned; the done one in red with its ring
    x = right
    for i, o in reversed(list(enumerate(ops))):
        a, b = T.write(pg, x, y, o, 'B', 11.25, R(CORAL if i == done else OPT), .4, 'R')
        if i == done: oval(pg, a, b, y)
        if i: x = a - 24; T.write(pg, a - 10, y, '·', 'B', 11.25, R(OPT), align='C')
def chess(pg):   # the Queen, as on p. 107
    L.cut_box(pg, wb_src, 107, fitz.Rect(536, 76, 553, 102), 536, 76)


class Music:   # one overlay a page, drawn in points from the top left
    def __init__(s): s.b = io.BytesIO(); s.c = canvas.Canvas(s.b, pagesize=(W, H))
    def staff(s, x, y, w, sp, end='bar', clef=True):   # y: the top line
        st = Staff(s.c, x, H - y - 4 * sp, w, sp, end); return st, (st.clef('G') if clef else x + sp)
    def put(s, pg): s.c.save(); pg.show_pdf_page(pg.rect, fitz.open('pdf', s.b.getvalue()), 0, keep_proportion=False)


wb_src = fitz.open(sys.argv[1])
FULL = 'NON-CHORD NOTES'
# ── p. 145, Learn ──
pg = base(145, 'GOING FURTHER · HANDBOOK P. 139', f'GOING FURTHER · {FULL} · LEARN', 'Non-chord notes', 'A note outside the chord moves by step: into the chord, out of it, or both.'); chess(pg); m = Music()
b = ex(pg, 139.5, 1, 'In the chord or not?', 'Circle every tune note that is not in the chord. The first is done.', 1); y = b + 20
for x, t, al in ((49.5, 'CHORD', 'L'), (200, 'ITS NOTES', 'L'), (330, 'TUNE', 'L')): spaced_new(pg, x, y, t, 7.5, HEADGREY, .16)
rule(pg, 43.5, 552, y + 5.25, R(NAVY)); y += 5.25
for i, (ch, nt, tune, out) in enumerate((('C', 'C E G', 'E D C', 'D'), ('F', 'F A C', 'A G F', 'G'), ('G', 'G B D', 'B C D', 'C'), ('Am', 'A C E', 'C B A', 'B'), ('C', 'C E G', 'G F E D C', 'F D'))):
    yb = y + 17.5; T.write(pg, 49.5, yb, ch, 'B', 12, R(NAVY)); T.write(pg, 200, yb, nt, 'R', 11.25, R(NAVY))
    for k, q in enumerate(tune.split()):
        red = i == 0 and q in out; a, z = T.write(pg, 336 + 34 * k, yb, q, 'B', 12.75, R(CORAL if red else NAVY), align='C')
        if red: oval(pg, a - 1, z + 1, yb)
    y += 25.5; rule(pg, 43.5, 552, y, TAN)
b = ex(pg, y + 12, 2, 'Passing or auxiliary?', 'The chord is C, and the red note is outside it. Circle its name. The first is done.', 2); y = b + 12
for i, (qs, ans) in enumerate((((7, 6, 5), 0), ((2, 3, 2), 1), ((7, 8, 7), 1), ((2, 1, 0), 0))):
    st, x = m.staff(60, y + 12, 210, 7.0)
    for k, q in enumerate(qs): st.note(x + 22 + k * 52, q, 1 if k == 2 else 2, col=eC if k == 1 else eN)
    options(pg, 551, y + 30, ['passing note', 'auxiliary note'], 0 if i == 0 else None); y += 57.5
    rule(pg, 43.5, 552, y, TAN)
b = ex(pg, y + 12, 3, 'Secret word', 'True or false? Circle the letter. Read down. Write the word.', 1)
sh = pg.new_shape()
for k in range(4): sh.draw_rect(fitz.Rect(424 + 21.5 * k, b - 30, 442 + 21.5 * k, b - 12))
sh.finish(color=R(NAVY), width=.75); sh.commit()
spaced_new(pg, 497.2, b + 1, 'TRUE', 7, HEADGREY, .08); spaced_new(pg, 526, b + 1, 'FALSE', 7, HEADGREY, .08); y = b + 5
SW = (('A note outside the chord is a mistake.', 'M', 'P'), ('A passing note steps between two chord notes.', 'A', 'O'), ('A suspension is held over from the last chord.', 'S', 'T'), ('An anticipation comes late.', 'L', 'S'))
for t, a, z in SW:
    yb = y + 17.2; T.write(pg, 43.5, yb, t, 'R', 11.25, R(NAVY)); T.write(pg, 506, yb, a, 'B', 11.25, R(NAVY), align='C'); T.write(pg, 538, yb, z, 'B', 11.25, R(NAVY), align='C'); y += 22.6; rule(pg, 43.5, 552, y, TAN)
print('p. 145 ends at', round(y, 1)); m.put(pg)
# ── p. 146, Use ──
pg = base(146, 'GOING FURTHER · HANDBOOK P. 139', f'GOING FURTHER · {FULL} · USE', 'Name them, write them, play them'); chess(pg); m = Music()
b = ex(pg, 117, 1, 'Name the red note', 'Look how it moves in and out. Write one name under each tune. The first is done.', 3)
NAMES = ['passing note', 'auxiliary note', 'appoggiatura', 'suspension', 'anticipation']; x = 43.5; y = b + 19
for i, n in enumerate(NAMES):
    x = T.write(pg, x, y, n, 'B', 11.25, R(OPT), .3)[1] + 9
    if i < 4: T.write(pg, x, y, '·', 'B', 11.25, R(OPT)); x += 12
y += 12
def cell(i, chords, draw, done=None):
    x0 = 43.5 + (i % 2) * 262; yy = y + (i // 2) * 118; sp = 6.6; st, x = m.staff(x0, yy + 30, 246.5, sp); draw(st, x)
    for cx, t in chords: T.write(pg, x + cx, yy + 13, t, 'B', 11.25, R(NAVY), align='C')
    if done: T.write(pg, x0 + 123, yy + 95, done, 'B', 12, R(CORAL), align='C')
    else: rule(pg, x0 + 40, x0 + 206, yy + 96, LINE)
def seq(*ns): return lambda st, x: [st.note(x + a, q, k, col=eC if c else eN) for a, q, k, c in ns]
cell(0, [(20, 'F')], seq((20, 3, 2, 0), (75, 2, 2, 1), (130, 1, 1, 0)), 'passing note')
cell(1, [(20, 'G')], seq((20, 5, 1, 1), (120, 4, 1, 0)))
def susp(st, x):
    st.note(x + 20, 4, 1); st.note(x + 66, 6, 1); st.bar(x + 92); st.note(x + 114, 6, 1, col=eC); st.note(x + 172, 5, 1); st.curve(x + 69, x + 111, st.at(7.3), 6.4, True)
cell(2, [(20, 'G'), (114, 'C')], susp)
cell(3, [(20, 'Am')], seq((20, 7, 2, 0), (75, 8, 2, 1), (130, 7, 1, 0)))
def antic(st, x):
    st.note(x + 14, 3, 1); st.note(x + 56, 3, 2, True); st.note(x + 90, 2, 2, flag=1, up=True, col=eC); st.bar(x + 112); st.note(x + 134, 2, 0)
cell(4, [(14, 'F'), (134, 'C')], antic)
cell(5, [(20, 'G')], seq((20, 4, 2, 0), (75, 5, 2, 1), (130, 6, 1, 0)))
y += 3 * 118
b = ex(pg, y + 2, 2, 'Write the missing note', 'Draw one crotchet in the space, by step from the notes beside it.', 2); y = b + 10
for i, (ch, name, q) in enumerate((('C', 'passing note', (0, -2)), ('G', 'passing note', (6, 4)), ('Am', 'auxiliary note above', (3, 3)))):
    x0 = 43.5 + i * 174.5; st, x = m.staff(x0, y + 32, 159.5, 8.4); T.write(pg, x + 16, y + 13, ch, 'B', 11.25, R(NAVY), align='C'); T.write(pg, x0 + 159.5, y + 13, name, 'R', 10.5, R(OPT), align='R')
    st.note(x + 16, q[0]); st.note(x + 110, q[1], 1)
y += 104
b = ex(pg, y, 3, 'Play it', 'Left hand: hold the C chord, C E G. Right hand: E D C, then C D C, then D C. Lean on the last D.', 1)
T.write(pg, 43.5, b + 17.3, 'Say the name of each D as you play it. Tick a circle each day.', 'R', 11.25, R(NAVY))
sh = pg.new_shape()
for k in range(5): sh.draw_circle(fitz.Point(441 + 25.5 * k, b + 15), 8.6)
sh.finish(color=(.79, .8, .88), width=.75); sh.commit(); print('p. 146 ends at', round(b + 26, 1)); m.put(pg)
# ── p. 144, the answers ──
pg = wb[143]; note = [g for g in segments(pg) if 465 < g.y < 490 and g.key == 'R']; assert len(note) == 2, note
col, size = note[0].color, note[0].size; words = ' '.join(g.text.strip() for g in note); strike(pg, [strip(g) for g in note]); y = 454.5
def row(page, items):
    global y
    T.write(pg, 49.5, y + 14.2, f'p. {page}', 'B', 10.5, R(CORAL)); x = 110.7; yb = y + 14.2
    for n, t in items:
        w = 17.8 + T.width(t, 'R', 10.5)
        if x + w > 548: x = 110.7; yb += 14.3
        sh = pg.new_shape(); sh.draw_circle(fitz.Point(x + 6, yb - 3.7), 6); sh.finish(fill=R(CORAL), color=None, width=0); sh.commit()
        T.write(pg, x + 6, yb - .8, str(n), 'B', 8.5, (1, 1, 1), align='C'); T.write(pg, x + 17.8, yb, t, 'R', 10.5, R(NAVY)); x += w + 17
    y = yb + 7.6; rule(pg, 43.5, 552, y, TAN); y += .75
row(145, ((1, 'G · C · B · F and D'), (2, 'auxiliary · auxiliary · passing'), (3, 'F T T F: PASS')))
row(146, ((1, 'appoggiatura · suspension · auxiliary note · anticipation · passing note'), (2, 'D · C · B')))
L.para(pg, 43.5, y + 14.2, [(words, 'R')], 552, size, 14.0, col)
# ── p. 4, the contents and the line about the answers ──
pg = wb[3]; T.write(pg, 49.5, 600.75, 'Going further', 'B', 11.25, R(0x4a4d7f)); T.write(pg, 219, 600.75, 'Handbook Part X', 'R', 11.25, R(0x4a4d7f)); T.write(pg, 546, 600.75, '145', 'R', 11.25, R(0x4a4d7f), align='R')
rule(pg, 43.5, 552, 606.75, TAN)
g1, g2 = [next(g for g in segments(pg) if abs(g.y - v) < .6) for v in (288.75, 306)]; strike(pg, [strip(g1), strip(g2)])
L.para(pg, 43.5, 288.75, [('Review, My progress and Answers', 'B'), (' close every part. Before you play is marked with Pitch, and Going further with Playing and listening. Do the Review without help, then mark it.', 'R')], 552, 11.25, 17.25, 0x4a4d7f)
for i in (144, 145): wb[i].set_cropbox(wb_src[143].rect) if wb[i].rect != wb_src[143].rect else None
wb.save(sys.argv[2], garbage=3, deflate=True); print(len(wb), 'pages')
