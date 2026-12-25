#!/usr/bin/env python3
"""The posture and fingering pictures drawn again, 24-25 Dec 2026 (Library window 2).

    python3 fix_1225.py <handbook.pdf> <workbook.pdf> <out dir> [hb18 hb19 hb20 hb127 wb5]

Her 24 Dec 23:05, after her first look at a level book: "자세랑 손가락 번호 너무 어색한데 너가 다시 손봐줘". The pictures of
Posture and hand shape (Handbook pp. 18-20, Workbook p. 5) and the two hands of Piano finger numbers and fingering
(Handbook pp. 19, 127) were a jointed mannequin at a blank box and two mitten hands. They are drawn again as plain line
drawings (pbfig.py): a person at an upright piano, hands as a child traces a hand, the playing hand from the side.
Only the drawings and the small labels that belong to them change; no sentence, heading, table or answer is touched
(but for the three lines of warm-up 1, on her 25 Dec 16:36),
and every picture shows what the old one showed, in the same place and the same order.

  Handbook p. 18   the player at the piano (key level); the round hand on a key; the hand resting on a soft ball
  Handbook p. 19   the two hands with finger numbers; six warm-ups; Example 1 (A flat, B knuckle caved in, C round)
  Handbook p. 20   Example 2 (A stool too low, B right, C too high); the ball test
  Handbook p. 127  the two hands with finger numbers
  Workbook p. 5    exercise 2 "Which hand is round?" (A flat, B round, C knuckle caved in): the same three hands in
                   the same order, so the answers row (p. 27: "2 B") stands
Writes <out dir>/hb.pdf, <out dir>/wb.pdf and <out dir>/fix-1225.json (every change and where).
"""
import sys, os, json
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pbtext as T, pbfig as F
from shapely.geometry import box as sbox

NAVY, CORAL, GREYLAB, SOFT = F.NAVY, F.CORAL, (0x5a / 255, 0x5d / 255, 0x8f / 255), (0x6b / 255, 0x6d / 255, 0x9c / 255)
LOG = []


def note(book, page, old, new, boxes): LOG.append({'book': book, 'page': page, 'old': old, 'new': new, 'boxes': [[round(v, 2) for v in b] for b in boxes]})


def writer(page, P, o):
    y = P.y + o['size'] * 0.355 if o['align'] == 'M' else P.y
    T.write(page, P.x, y, o['s'], o['font'] or 'R', o['size'], o['color'], align='C')


def inside(page, rects):
    """The drawings that lie wholly inside one of these boxes."""
    R = [fitz.Rect(r) for r in rects]
    return [d for d in page.get_drawings() if not (d['type'] == 'f' and d['rect'].width < 0.01 and d['rect'].height < 0.01) and any(d['rect'].x0 >= r.x0 - 0.15 and d['rect'].y0 >= r.y0 - 0.15 and d['rect'].x1 <= r.x1 + 0.15 and d['rect'].y1 <= r.y1 + 0.15 for r in R)]


def take_out(page, rects, pad=11.0, expect=None):
    """Take out the drawings that lie wholly inside these measured boxes: drawings only, no text, nothing that only crosses a
    box. MuPDF asks that a path be covered with its stroke and the stroke's widest possible corner (half the line width
    times the miter limit), so each box is widened by `pad` for the cut; the cut is refused if the wider box would take a
    drawing that the measured box does not hold, and afterwards every other drawing must still be there."""
    pads = pad if isinstance(pad, (list, tuple)) else [pad] * len(rects)
    tight = [fitz.Rect(r) for r in rects]; wide = [fitz.Rect(r.x0 - q, r.y0 - q, r.x1 + q, r.y1 + q) for r, q in zip(tight, pads)]
    seen = lambda: [d for d in page.get_drawings() if not (d['type'] == 'f' and d['rect'].width < 0.01 and d['rect'].height < 0.01)]   # a fill without area shows nothing; MuPDF drops such paths at any cut
    before = seen(); target = inside(page, tight); more = inside(page, wide)
    assert len(more) == len(target), ('the wider cut would take more', [tuple(round(v, 1) for v in d['rect']) for d in more if d not in target][:6])
    for r in wide: page.add_redact_annot(r)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED, text=fitz.PDF_REDACT_TEXT_NONE)
    left = inside(page, tight)
    assert not left, ('drawings left inside', [(tuple(round(v, 1) for v in d['rect']), d.get('width')) for d in left][:6])
    assert len(seen()) == len(before) - len(target), ('other drawings went too', len(before), len(target), len(seen()))
    if expect is not None: assert len(target) == expect, (len(target), expect)
    return len(target)


def text_out(page, rects, words):
    """Take out the small labels of a drawing: the text inside these boxes, which must be exactly these words (in any order)."""
    got = ' '.join(' '.join(page.get_text('text', clip=fitz.Rect(r)).split()) for r in rects)
    assert sorted(got.split()) == sorted(words.split()), (got, words)
    n = len(page.get_text('words'))
    for r in rects: page.add_redact_annot(fitz.Rect(r))
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE, text=fitz.PDF_REDACT_TEXT_REMOVE)
    for r in rects: assert not page.get_text('text', clip=fitz.Rect(r)).strip(), ('text left', r)
    assert len(page.get_text('words')) == n - len(words.split()), ('other words went too', n, len(page.get_text('words')), len(words.split()))


def fit(c, box, ax=0.5, ay=1.0, name=''):
    b = c.place(box, ax, ay)
    assert b[0] >= box[0] - 0.7 and b[2] <= box[2] + 0.7 and b[1] >= box[1] - 0.7 and b[3] <= box[3] + 0.7, (name, 'does not fit', [round(v, 1) for v in b], box)
    return b


def union(*boxes, d=3.5):
    return [min(b[0] for b in boxes) - d, min(b[1] for b in boxes) - d, max(b[2] for b in boxes) + d, max(b[3] for b in boxes) + d]


# ---------------------------------------------------------------- the pieces
LOW, RIGHT, HIGH = 41.0, 54.0, 64.0        # the stool's height in cm: the forearm uphill, level, downhill (the keys' top is 73.5)


def scene(page, seat_h, s, right, floor_y, left, label_size, stroke, feet=None, badges=None):
    """The player at the piano: the piano's back at x = right, the floor at floor_y, the key-level line from x = left."""
    R = 50.0 + 58.0 + 1.8
    ox = right - s * R - stroke * 0.5; oy = floor_y - s * 0.9
    c = F.Canvas(scale=s, ox=ox, oy=oy)
    F.posture_scene(c, seat_h=seat_h, stroke=stroke, key_from=(left - ox) / s, floor_x=((left - 2.5 - ox) / s, R + 1.5), feet=feet, badges=badges, badge_r=4.8 / s, badge_size=8.0)
    c.draw(page, writer)
    key_y = oy - s * F.KEY_TOP
    T.write(page, left, key_y - label_size * 0.44, 'key level', 'B', label_size, CORAL)
    b = c.bounds(); return [b[0], min(b[1], key_y - label_size * 1.3), b[2], b[3]]


def hand(page, pose, s, box, ax=0.5, ay=1.0, stroke=1.0, show=13.5, key=True, bed=True, level=True, ball=None, ball_dashed=True, extra=None, name=''):
    """The playing hand from the side, set into a page box. `show` = how much of the forearm is seen, in cm from the wrist:
    it ends in a straight edge, in its sleeve (the cuff is 3 cm above the wrist, as on the player)."""
    c = F.Canvas(scale=s)
    j = F.hand_close(c, pose, stroke=stroke, key=key, bed=bed, level=False, ball=ball, ball_dashed=ball_dashed, thumb_dx=-8.3 if ball is not None else -4.4, cut=show)
    if level and key: c.items.append(('line', [(j['cut'][0], 0.0), (-6.0 - 0.9, 0.0)], dict(stroke=CORAL, width=stroke * 0.95, dashes='[3 2.4] 0', so=1.0, cap=0)))
    if extra: extra(c, j)
    b = fit(c, box, ax, ay, name)
    c.draw(page, writer)
    return c, j, b


BALL = ((-4.7, 2.95), 2.95)                # a ball of 6 cm under the palm, standing on the table


# ---------------------------------------------------------------- Handbook p. 18
def hb18(doc):
    page = doc[17]
    fig, hnd, ball = [50.5, 269.0, 304.8, 419.2], [40.8, 541.2, 277.2, 599.1], [347.3, 523.1, 510.7, 608.2]
    text_out(page, [[52.0, 322.0, 99.5, 335.0]], 'key level')
    text_out(page, [[395.0, 560.0, 462.5, 587.2]], 'a soft ball under your palm')
    take_out(page, [fig, hnd, ball], pad=[16.0, 11.0, 11.0])
    b = scene(page, seat_h=RIGHT, s=1.28, right=309.0, floor_y=418.9, left=53.3, label_size=10.4, stroke=1.2, badges=(1, 2, 3, 4, 5))
    note('hb', 18, 'the player at the piano: a jointed mannequin at a blank box', 'a person at an upright piano: the back straight and leaning a little from the hips, the forearm level over the key-level line, the feet flat; the list\'s five numbers on the picture (her 25 Dec 10:20): 1 above the forearm, 2 on the elbow, 3 under the stool, 4 above the toes, 5 behind the back', [union(fig, b)])
    c, j, b = hand(page, 'round', 5.2, [43.5, 500.0, 300.0, 600.5], ax=0.0, ay=1.0, stroke=1.15, show=17.0, name='round hand')
    note('hb', 18, 'the round hand: one jointed finger over a key', 'the hand from the side: knuckles up, the wrist level, the fingertips on the key', [union(hnd, b)])
    def table(c, j): c.items.insert(0, ('line', [(j['cut'][0] - 0.5, -0.12), (5.6, -0.12)], dict(stroke=NAVY, width=1.0, dashes=None, so=0.38, cap=1)))
    c, j, b = hand(page, 'round', 5.2, [316.0, 500.0, 470.0, 592.5], ax=1.0, ay=1.0, stroke=1.15, show=8.0, key=False, level=False, ball=BALL, extra=table, name='soft ball')
    x = b[2] + 9.0; yb = b[3] - 5.2 * 2.95
    T.write(page, x, yb - 1.0, 'a soft ball', 'B', 10.5, CORAL); T.write(page, x, yb + 11.0, 'under your palm', 'R', 9.1, CORAL)
    note('hb', 18, 'a dashed dome over five dots, labelled "a soft ball under your palm"', 'the same round hand, at the same size, resting on a ball (dashed: imagined), the thumb in front of it; the same label beside it', [union(ball, b, [x, yb - 12, x + T.width('under your palm', 'R', 9.1), yb + 14])])


# ---------------------------------------------------------------- Handbook pp. 19 and 127: the two hands
def two_hands(page, box, s, label_gap, label_size, stroke=1.0, num_r=1.25, gap=12.6, num_pt=None, num_size=None):
    for _ in range(3):                                                  # as large as the box allows, never larger than s
        c = F.Canvas(scale=s)
        F.finger_numbers(c, gap=gap, stroke=stroke, num_r=(num_pt / s if num_pt else num_r), num_size=num_size)       # num_pt: the discs' radius in points, whatever the scale (review 9: no digit under 8 pt)
        b0 = c.bounds(); h = b0[3] - b0[1]
        if h <= box[3] - box[1]: break
        s = s * (box[3] - box[1]) / h * 0.998
    b = fit(c, box, 0.5, 1.0, 'two hands')
    c.draw(page, writer)
    y = b[3] + label_gap
    T.write(page, c.ox - gap * s, y, 'left hand', 'C', label_size, GREYLAB, ls=0.001, align='C')
    T.write(page, c.ox + gap * s, y, 'right hand', 'C', label_size, GREYLAB, ls=0.001, align='C')
    return [b[0], b[1], b[2], y + label_size * 0.35]


def hb19(doc):
    page = doc[18]
    # ---- the two hands
    text_out(page, [[88.0, 134.0, 163.0, 177.0], [186.0, 134.0, 261.0, 177.0], [100.0, 198.5, 127.0, 209.5], [220.0, 198.5, 252.0, 209.5]], '3 4 2 5 1 3 4 2 5 1 left hand right hand')
    old = [[83.1, 132.4, 165.2, 194.2], [184.3, 132.4, 266.5, 194.2]]
    take_out(page, old)
    b = two_hands(page, [62.0, 109.0, 326.0, 218.5], 4.0, 14.5, 12.5, stroke=1.05, num_pt=5.7, num_size=8.0)
    note('hb', 19, 'two mitten hands with the finger numbers; "left hand", "right hand" 7 pt', 'two hands as a child traces a hand, a number at each fingertip (8 pt), the two thumbs apart, the little-finger side running into the wrist and the arm in one line (her 25 Dec 10:20); the two names 12.5 pt', [union(*old, b, [100, 198, 252, 210])])
    # ---- six warm-ups
    text_out(page, [[467.5, 305.2, 493.7, 312.2], [434.0, 334.8, 507.9, 341.4]], 'elbow leads elbow leads sitting back: room for the arm to travel sitting back: room for the arm to travel')
    w1, w2, w3 = [117.2, 292.4, 138.4, 338.7], [288.8, 279.9, 323.2, 338.8], [431.4, 274.0, 510.6, 335.4]
    w4a, w4b, w5, w6 = [77.0, 435.4, 147.6, 449.5], [82.3, 457.7, 169.7, 468.3], [234.9, 434.6, 353.1, 473.5], [423.0, 425.0, 515.5, 468.3]
    take_out(page, [w1, w2, w3, w4a, w4b, w5, w6], pad=[9.0, 9.0, 9.0, 6.0, 6.0, 9.0, 9.0])
    # 1 rag doll and 2 elbow wings: the same person at the same size, on the player's stool (her 25 Dec 10:20), on the
    # page's own two floor lines (y 339.3)
    c = F.Canvas(scale=0.48, ox=121.0, oy=339.0); j = F.armswing_seated(c, stroke=0.85); b = c.bounds(); c.draw(page, writer)
    assert b[0] > 90.0 and b[2] < 160.0 and b[1] > 269.0, b
    note('hb', 19, 'warm-up 1: a small jointed figure leaning forward', 'a person sitting tall on the stool, back and head upright, the arm hanging straight: a coral dot on the shoulder (the axis), the arm dashed forward and back, a two-headed arrow (her 25 Dec 16:36)', [union(w1, b)])
    # its words follow (her 16:37 yes to the draft); the name "Rag doll" stays
    old3 = ['Flop forward, arms hanging heavy.', 'Shake them loose. Float the hands', 'up onto the keys.']; new3 = ['Sit tall, arms hanging heavy.', 'Swing them from the shoulders.', 'Float the hands up onto the keys.']
    R3 = [43.0, 363.6, 200.0, 402.4]; text_out(page, [R3], ' '.join(old3)); ink = (0x5a / 255, 0x5d / 255, 0x8f / 255)
    for y, t in zip((372.75, 386.25, 399.75), new3): T.write(page, 43.5, y, t, 'R', 10.125, ink)
    note('hb', 19, 'warm-up 1: "' + ' '.join(old3) + '"', '"' + ' '.join(new3) + '"', [R3])
    c = F.Canvas(scale=0.48, ox=297.6, oy=339.0); j = F.wings_seated(c, stroke=0.85); F.bird(c, (60.0, j['top'] - 12.0), s=2.4, stroke=1.0); b = c.bounds(); c.draw(page, writer)
    assert b[0] > 262.0 and b[2] < 336.0 and b[1] > 269.0, b
    note('hb', 19, 'warm-up 2: a small jointed figure with its hands on its hips, a bird above', 'a person on the stool, from the front, the elbows floated out clear of the body, each hand resting on its knee, a curved arrow outside each elbow (out, then back), the bird kept', [union(w2, b)])
    # 3 arm glide
    c = F.Canvas(scale=0.9); j = F.arm_glide(c, stroke=0.85)
    c.ox, c.oy = 462.0, 329.0 - 0.9 * 9.2; b = c.bounds(); assert b[1] > 269.0 and b[0] > 389.0, b; c.draw(page, writer)       # the keyboard centred a little left of the column's middle, the label beside the elbow
    E = c.P(j['E']); T.write(page, E.x + 6.0, E.y + 2.8, 'elbow leads', 'B', 8.0, CORAL); assert E.x + 6.0 + T.width('elbow leads', 'B', 8.0) < 552.5
    cx = 470.75; T.write(page, cx, 340.2, 'sitting back: room for the arm to travel', 'B', 8.0, SOFT, align='C')
    wl = T.width('sitting back: room for the arm to travel', 'B', 8.0)
    note('hb', 19, 'warm-up 3: a keyboard, one jointed arm and a small head, seen from above; labels 4 pt', 'the player from above, both arms the same length, the right arm before and after its skate along the keys, a ring on the elbow; the two labels 8 pt', [union(w3, b, [cx - wl / 2, 331.5, cx + wl / 2, 343.0], [E.x, E.y - 6, E.x + 7 + T.width('elbow leads', 'B', 8.0), E.y + 5])])
    # 4 arm drop
    def drop(c, j): c.arrow((j['MCP'][0] - 3.4, j['MCP'][1] + 8.6), (j['MCP'][0] - 3.4, j['MCP'][1] + 2.7), width=1.15, head=2.3)      # over the back of the hand: the whole arm drops
    c, j, b = hand(page, 'above', 2.75, [43.5, 405.0, 200.0, 481.5], ax=0.42, stroke=0.95, show=13.0, extra=drop, name='arm drop')
    note('hb', 19, 'warm-up 4: a jointed arm lifted over a key', 'the hand lifted over the key, an arrow over the hand for the drop', [union(w4a, w4b, b)])
    # 5 knuckle bridge
    def car(c, j): F.toy_car(c, (j['MCP'][0] - 0.4, j['MCP'][1] + F.HAND['r_k'] - 0.05), a=6.0, s=0.92, stroke=0.9)
    c, j, b = hand(page, 'round', 2.75, [216.5, 405.0, 378.0, 481.5], ax=0.42, stroke=0.95, show=13.0, extra=car, name='knuckle bridge')
    note('hb', 19, 'warm-up 5: a jointed arm, a toy car on the hand', 'the round hand on the key, the car on the knuckle bridge', [union(w5, b)])
    # 6 wrist balloon
    def loon(c, j): F.balloon(c, (j['W'][0] + 0.2, j['W'][1] + F.HAND['r_w'] - 0.1), (j['W'][0] + 1.0, j['W'][1] + 10.4), r=2.9, stroke=0.9)
    c, j, b = hand(page, 'round', 2.75, [389.5, 405.0, 552.0, 481.5], ax=0.42, stroke=0.95, show=13.0, extra=loon, name='wrist balloon')
    note('hb', 19, 'warm-up 6: a jointed arm, a balloon on the wrist', 'the round hand on the key, the balloon tied to the wrist', [union(w6, b)])
    # ---- Example 1: A flat, B the knuckle caved in, C round; the same arm, key, wood and line under all three
    ex = [47.1, 606.5, 529.1, 656.7]                                   # measured 614.0; B's patterned sleeve begins at 608.3 (seen in the page's picture: a pattern fill is not in the list of drawings)
    take_out(page, [ex], pad=9.0)
    bs = []
    for pose, cx in (('flat', 140.2), ('caved', 297.8), ('round', 455.3)):
        c, j, b = hand(page, pose, 3.1, [cx - 77.0, 588.0, cx + 77.0, 657.5], ax=0.5, stroke=1.0, show=12.5, name='example 1 ' + pose); bs.append(b)
    note('hb', 19, 'Example 1: three jointed hands (A flat, B knuckle caved in, C round)', 'the same three hands in the same order, drawn as hands on the same level arm: A lies flat, in B the knuckle sags below the wrist and the finger joints, C is round', [union(ex, *bs)])


# ---------------------------------------------------------------- Handbook p. 20
def hb20(doc):
    page = doc[19]
    text_out(page, [[58.0, 173.0, 86.4, 181.4], [223.7, 173.0, 252.2, 181.4], [388.7, 173.0, 417.2, 181.4]], 'key level key level key level')
    A, B, C = [57.3, 152.7, 207.2, 230.6], [223.0, 142.1, 373.0, 230.6], [388.0, 134.2, 538.0, 230.6]      # each with its floor line
    take_out(page, [A, B, C], pad=11.0)
    bs = []
    for seat, cx in ((LOW, 132.2), (RIGHT, 297.8), (HIGH, 463.2)):
        bs.append(scene(page, seat_h=seat, s=0.76, right=cx + 71.0, floor_y=231.0, left=cx - 71.0, label_size=8.0, stroke=0.95, feet='floor'))      # the feet flat in all three: only the forearm differs (her 25 Dec 10:20)
    note('hb', 20, 'Example 2: three jointed figures at a blank box (A stool too low, B right, C too high); "key level" 6 pt', 'the same three, drawn as one person at the piano: A the forearm uphill, B level, C downhill; the feet flat on the floor in all three, so only the forearm differs (her 25 Dec 10:20; the high stool stands a little further back, so the thigh rests on its front corner and does not pass through it); "key level" 8 pt, its line drawn across the player', [union(A, B, C, *bs)])
    old = [79.0, 523.6, 236.6, 562.2]
    take_out(page, [old], pad=9.0)
    def table(c, j): c.items.insert(0, ('line', [(j['cut'][0] - 2.0, -0.12), (7.5, -0.12)], dict(stroke=NAVY, width=1.0, dashes=None, so=0.38, cap=1)))
    c, j, b = hand(page, 'round', 4.6, [60.0, 480.0, 262.0, 554.0], ax=0.5, ay=1.0, stroke=1.1, show=12.0, key=False, level=False, ball=BALL, ball_dashed=False, extra=table, name='ball test')
    note('hb', 20, 'the ball test: a jointed hand over a key', 'the round hand holding a ball (a real one here: a whole line)', [union(old, b)])


# ---------------------------------------------------------------- Handbook p. 127
def hb127(doc):
    page = doc[126]
    text_out(page, [[176.0, 353.5, 273.0, 410.0], [308.0, 353.5, 405.0, 410.0], [190.5, 440.5, 224.0, 455.0], [354.0, 440.5, 393.5, 455.0]], '3 4 2 5 1 3 4 2 5 1 left hand right hand')
    old = [[165.8, 350.2, 277.6, 434.4], [303.6, 350.2, 415.4, 434.4]]
    take_out(page, old)
    b = two_hands(page, [130.0, 320.0, 465.0, 459.0], 5.15, 16.0, 13.0, stroke=1.15)
    note('hb', 127, 'two mitten hands with the finger numbers', 'two hands as a child traces a hand, a number at each fingertip, the two thumbs apart, the little-finger side running into the wrist and the arm in one line (her 25 Dec 10:20)', [union(*old, b, [190, 440, 394, 455])])


# ---------------------------------------------------------------- Workbook p. 5
def wb5(doc):
    page = doc[4]
    A, B, C = [34.5, 378.2, 193.1, 406.4], [218.2, 369.7, 367.9, 406.4], [389.3, 365.8, 542.6, 406.4]
    take_out(page, [A, B, C], pad=9.0)
    bs = []
    for pose, cx in (('flat', 123.3), ('round', 297.7), ('caved', 472.3)):
        c, j, b = hand(page, pose, 3.3, [cx - 80.0, 336.0, cx + 80.0, 409.5], ax=0.5, stroke=1.05, show=12.5, level=False, name='workbook ' + pose); bs.append(b)      # no dashed line here: the Workbook never names it
    note('wb', 5, 'exercise 2: three jointed hands (A flat, B round, C knuckle caved in)', 'the same three hands in the same order, drawn as hands on the same level arm; the answer stays B', [union(A, B, C, *bs)])


if __name__ == '__main__':
    hbp, wbp, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
    if os.environ.get('ERASE_ONLY'):                                    # a check: take the old drawings out and draw nothing, to see that nothing of them is left
        F.Canvas.draw = lambda self, page, writer=None: None; T.write = lambda *a, **k: (0, 0)
    hb = fitz.open(hbp); wb = fitz.open(wbp)
    for fn in (sys.argv[4:] or ['hb18', 'hb19', 'hb20', 'hb127', 'wb5']): globals()[fn](hb if fn.startswith('hb') else wb)
    hb.save(os.path.join(out, 'hb.pdf'), garbage=3, deflate=True); wb.save(os.path.join(out, 'wb.pdf'), garbage=3, deflate=True)
    json.dump(LOG, open(os.path.join(out, 'fix-1225.json'), 'w'), ensure_ascii=False, indent=1)
    for e in LOG: print(f"{e['book']} p. {e['page']:3}: {e['old']} -> {e['new']}")
    print(len(LOG), 'changes on', len({(e['book'], e['page']) for e in LOG}), 'pages')
