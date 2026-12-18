# The Piano Butler Note Writer, Book 1 (Term 1): ten lesson weeks, six practice days a week, one page a day.
# python3 book1.py [--names letters|doremi]  ->  book1.html (+ fit.json written by fit.py on the first passes)
import json, os, random, sys
import gen
from gen import (N, C, CR, MUTE, PALE, S, W, CLW, HW, L, dnum, name, BOTTOM, ypos, staff_lines, clef, head, ledger_svg, box,
                 svg, room, note_row, keyboard, page as _page, act, seq, CSS)

FIT = json.load(open('fit.json')) if os.path.exists('fit.json') else {}   # rows to drop per page key, found by measuring
CSS2 = CSS + """.page>*{flex-shrink:0} .page .grow{flex:1 1 auto}
.act.st{flex:1 1 auto;display:flex;flex-direction:column} .act.st .rows{flex:1 1 auto;display:flex;flex-direction:column;justify-content:space-evenly}
.plist{display:grid;grid-template-columns:1fr 1fr;gap:1mm 6mm;font-size:10.5pt} .plist span{display:flex;gap:2mm;align-items:center} .plist i{display:inline-block;width:5.5mm;height:5.5mm;border:.4mm solid #26296b;border-radius:50%;flex:none}
"""
RH = 'The Piano Butler · Note Writer · Book 1'
PAGES = []          # (key, html)
def page(key, rhR, kick, title, remember, body, foot=True):
    PAGES.append((key, _page(RH, rhR, kick, title, remember, body, '{PN}', foot).replace('<section class="page">', f'<section class="page" data-key="{key}">')))
def sact(n, title, how, rows_html, stars=1):   # a stretching activity: its rows share the page's spare height
    return act(n, title, how, f'<div class="rows">{rows_html}</div>', stars).replace('<div class="act">', '<div class="act st">', 1)
def rows_for(key, default): return max(1, default - FIT.get(key, 0))

# ---------- grand staff ----------
GAP = 3 * S                                       # space between the staves
def staff_of(p, pref='treble'):
    d = dnum(p)
    return 'treble' if d > 28 else 'bass' if d < 28 else pref
def brace(x, y1, y2):
    ym = (y1 + y2) / 2
    return (f'<path d="M{x + 3.4},{y1} C{x + 0.6},{y1 + 3} {x + 3},{ym - 5} {x},{ym} C{x + 3},{ym + 5} {x + 0.6},{y2 - 3} {x + 3.4},{y2} '
            f'C{x + 1.8},{y2 - 3} {x + 4.2},{ym + 5} {x + 0.9},{ym} C{x + 4.2},{ym - 5} {x + 1.8},{y1 + 3} {x + 3.4},{y1} Z" fill="{N}"/>')
def grand_frame(top, x0=0, x1=W):
    btop = top + 4 * S + GAP; x0 = x0 + 4.5
    o = staff_lines(x0, x1, top) + staff_lines(x0, x1, btop) + clef('treble', x0 + 1.5, top) + clef('bass', x0 + 1.5, btop) + brace(x0 - 4.5, top, btop + 4 * S)
    o += f'<line x1="{x0}" x2="{x0}" y1="{top}" y2="{btop + 4 * S}" stroke="{N}" stroke-width="0.6"/><line x1="{x1 - 0.2}" x2="{x1 - 0.2}" y1="{top}" y2="{btop + 4 * S}" stroke="{N}" stroke-width="0.5"/>'
    return o, btop
def gpos(p, st, top, btop): return ypos(p, st, top if st == 'treble' else btop)
def gledger(p, st, x, top, btop, col=N, half=HW + 1.6): return ledger_svg(p, st, x, top if st == 'treble' else btop, half=half, col=col)

def grand_row(notes, mode, first_done=True, bh=10.0, staffs=None):
    """notes on a grand staff; staffs: list of 'treble'/'bass' per note (for middle C)."""
    staffs = staffs or [staff_of(p) for p in notes]
    a = 7.4; top = a
    o, btop = grand_frame(top)
    b = 3.0; by = btop + 4 * S + b
    h = by + bh + 1
    n = len(notes); step = (W - CLW - 4.5) / n
    for i, (p, st) in enumerate(zip(notes, staffs)):
        x = CLW + 4.5 + step * (i + 0.5); y = gpos(p, st, top, btop); done = first_done and i == 0
        if mode == 'name':
            o += gledger(p, st, x, top, btop) + head(x, y)
            o += box(x, by, txt=name(p) if done else '', hand=True, h=bh, w=bh if gen.NAMES == 'letters' else 13)
        else:   # draw
            if done: o += gledger(p, st, x, top, btop, col=C) + head(x, y, col=C)
            two = p[0] in 'FG'
            o += box(x, by, txt='', h=bh, w=(14 if two else bh) if gen.NAMES == 'letters' else 16)
            if two:
                o += f'<text x="{x + 1.6}" y="{by + bh * 0.74}" text-anchor="middle" font-family="AH" font-weight="700" font-size="{bh * 0.62}" fill="{N}">{name(p)}</text>'
                o += f'<text x="{x - 4.4}" y="{by + bh * (0.80 if st == T else 0.62)}" text-anchor="middle" font-family="NM" font-size="{bh * (0.62 if st == T else 0.5)}" fill="{C}">{"\U0001D11E" if st == T else "\U0001D122"}</text>'
            else:
                o += f'<text x="{x}" y="{by + bh * 0.74}" text-anchor="middle" font-family="AH" font-weight="700" font-size="{bh * 0.62}" fill="{N}">{name(p)}</text>'
    return svg(W, h, o), h

# ---------- tunes (one staff or the grand staff) ----------
ZZ = [False]
def tune(bars, ts, clef_mode, tsig=True, final=True, bh=10.0):
    """bars of (pitch, beats); clef_mode 'treble' | 'bass' | 'grand' (middle C on the treble staff)."""
    allp = [p for bar in bars for p, d in bar]
    rx = 1.18 * S / 2
    if clef_mode == 'grand':
        top = 7.4; o, btop = grand_frame(top); by = btop + 4 * S + 3
    else:
        a, b = room(clef_mode, allp); hi = max(allp, key=dnum)
        a = max(a, (dnum(hi) - BOTTOM[clef_mode]) * S / 2 + 3.5 * S - 4 * S + 1.5 if dnum(hi) < BOTTOM[clef_mode] + 4 else a)
        lo = min(allp, key=dnum)
        if dnum(lo) >= BOTTOM[clef_mode] + 4: b = max(b, (BOTTOM[clef_mode] - dnum(lo)) * S / 2 + 3.5 * S + 1.5)
        top = a; btop = None
        o = staff_lines(0, W, top) + clef(clef_mode, 1.5, top) + f'<line x1="{W - 0.2}" x2="{W - 0.2}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="0.5"/>'
        o = o.replace(f'<line x1="{W - 0.2}"', f'<line x1="{W - 0.2}"', 1)
        by = top + 4 * S + b + 2
    zz = None
    h = by + bh + 1
    tx = CLW + (5.5 if clef_mode in (G, B) else 3.0)
    if tsig:
        t1, t2 = ts.split('/')
        for tt in ([top] + ([btop] if btop else [])):
            for dg, mid in ((t1, tt + S), (t2, tt + 3 * S)):
                o += f'<text x="{tx + 2.6}" y="{mid + 0.72 * S * 1.35 / 2}" text-anchor="middle" font-family="PF" font-weight="700" font-size="{2.6 * S}" style="font-variant-numeric:lining-nums" fill="{N}">{dg}</text>'
    x0 = tx + (8.5 if tsig else 0); bws = [3 + len(b_) for b_ in bars]; BW = [(W - x0) * v / sum(bws) for v in bws]
    mins = min((BW[i] - 5.5) * (0.75 + 0.5 * min(d, 2)) / sum(0.75 + 0.5 * min(dd, 2) for _, dd in b_) for i, b_ in enumerate(bars) for _, d in b_)
    ZZ[0] = mins < (bh if gen.NAMES == 'letters' else 12) + 1.5
    if ZZ[0]: h += bh + 1.5
    ylo = top; yhi = (btop if btop else top) + 4 * S
    for bi, bar in enumerate(bars):
        bx = x0 + sum(BW[:bi]); bw = BW[bi]
        wts = [0.75 + 0.5 * min(d, 2) for _, d in bar]; tw = sum(wts); acc = 0.0; heads = []; pos = 0.0
        for j, (p, d) in enumerate(bar):
            x = bx + 2.5 + (bw - 5.5) * (acc + wts[j] * 0.42) / tw; acc += wts[j]
            st = clef_mode if clef_mode != 'grand' else staff_of(p)
            stop = top if (clef_mode != 'grand' or st == 'treble') else btop
            y = ypos(p, st, stop); mid = BOTTOM[st] + 4; up = dnum(p) < mid
            heads.append(dict(x=x, y=y, d=d, up=up, pos=pos, p=p, st=st, stop=stop)); pos += d
        beamed = set()
        for j in range(len(heads) - 1):
            if heads[j]['d'] == 0.5 and heads[j + 1]['d'] == 0.5 and int(heads[j]['pos']) == int(heads[j + 1]['pos']) and heads[j]['st'] == heads[j + 1]['st'] and j not in beamed:
                beamed.update({j, j + 1})
        stems = {}
        for j, hd in enumerate(heads):
            o += ledger_svg(hd['p'], hd['st'], hd['x'], hd['stop'], half=rx + 1.4)
            d = hd['d']
            o += head(hd['x'], hd['y'], 'half' if 2 <= d < 4 else ('whole' if d >= 4 else 'filled'))
            if d % 1 == 0.5 and d > 1:
                dy = hd['y'] if (dnum(hd['p']) - BOTTOM[hd['st']]) % 2 else hd['y'] - S / 2
                o += f'<circle cx="{hd["x"] + rx + 1.6}" cy="{dy}" r="0.6" fill="{N}"/>'
            if d < 4:
                sx = hd['x'] + rx - 0.25 if hd['up'] else hd['x'] - rx + 0.25
                stems[j] = [sx, hd['y'], hd['y'] - 3.5 * S if hd['up'] else hd['y'] + 3.5 * S, hd['up']]
        js = sorted(beamed)
        for k in range(0, len(js), 2):
            j1, j2 = js[k], js[k + 1]
            h1, h2 = heads[j1], heads[j2]; mid = BOTTOM[h1['st']] + 4
            up = (dnum(h1['p']) + dnum(h2['p'])) / 2 < mid
            if up: e = min(h1['y'], h2['y']) - 3.5 * S; s1, s2 = h1['x'] + rx - 0.25, h2['x'] + rx - 0.25
            else: e = max(h1['y'], h2['y']) + 3.5 * S; s1, s2 = h1['x'] - rx + 0.25, h2['x'] - rx + 0.25
            stems[j1] = [s1, h1['y'], e, up]; stems[j2] = [s2, h2['y'], e, up]
            o += f'<line x1="{s1}" x2="{s2}" y1="{e}" y2="{e}" stroke="{N}" stroke-width="{S * 0.5}"/>'
        for j, (sx, y, e, up) in stems.items():
            o += f'<line x1="{sx}" x2="{sx}" y1="{y}" y2="{e}" stroke="{N}" stroke-width="0.32"/>'
            if heads[j]['d'] == 0.5 and j not in beamed:
                if up: o += f'<path d="M{sx},{e} c0.4,2.4 3.6,3.6 2.6,7.6 c0.7,-3.4 -1.6,-4.6 -2.6,-5.2 Z" fill="{N}"/>'
                else: o += f'<path d="M{sx},{e} c0.4,-2.4 3.6,-3.6 2.6,-7.6 c0.7,3.4 -1.6,4.6 -2.6,5.2 Z" fill="{N}"/>'
        for j, hd in enumerate(heads):
            slot = (bw - 5.5) * wts[j] / tw; bw_ = bh if gen.NAMES == 'letters' else 12
            if ZZ[0]: o += box(hd['x'], by + (bh + 1.5) * ((sum(len(b_) for b_ in bars[:bi]) + j) % 2), h=bh, w=bw_)
            else: o += box(hd['x'], by, h=bh, w=min(bw_, slot - 0.8))
        last = bi == len(bars) - 1 and final
        xb = bx + bw - (2.0 if last else 0)
        o += f'<line x1="{xb}" x2="{xb}" y1="{ylo}" y2="{yhi}" stroke="{N}" stroke-width="0.32"/>'
        if last: o += f'<line x1="{W - 0.6}" x2="{W - 0.6}" y1="{ylo}" y2="{yhi}" stroke="{N}" stroke-width="1.2"/>'
    return svg(W, h, o), h

# ---------- small boxed items (odd one out, step or skip, secret words) ----------
def mini_staff(cx0, cw, top, cl): return staff_lines(cx0 + 2, cx0 + cw - 2, top) + clef(cl, cx0 + 6, top)
def circle_words(x, y, words, pick=None, size=4.2):
    o = ''; w_ = sum(len(t) * size * 0.55 + 6 for t in words); xx = x - w_ / 2
    for t in words:
        tw = len(t) * size * 0.55 + 6
        o += f'<text x="{xx + tw / 2}" y="{y}" text-anchor="middle" font-family="AH" font-weight="700" font-size="{size}" fill="{N}">{t}</text>'
        if pick == t: o += f'<ellipse cx="{xx + tw / 2}" cy="{y - size * 0.35}" rx="{tw / 2 - 0.6}" ry="{size * 0.75}" fill="none" stroke="{C}" stroke-width="0.55"/>'
        xx += tw
    return o

# ---------- the term's data ----------
T = 'treble'; B = 'bass'; G = 'grand'
HOT = lambda a, b, c: [[(a, 1), (b, 1), (c, 2)], [(a, 1), (b, 1), (c, 2)], [(c, .5)] * 4 + [(b, .5)] * 4, [(a, 1), (b, 1), (c, 2)]]
WEEKS = [
    dict(w=1, cl=T, pool=['C4', 'D4', 'E4'], new=['C4', 'D4', 'E4'], title='Treble clef: {C}, {D}, {E}',
         remember='Middle {C} sits on its own little line under the treble staff. {D} hangs under the bottom line. {E} sits on the bottom line.',
         tune=('Hot Cross Buns', T, '4/4', HOT('E4', 'D4', 'C4')), hand='right hand, thumb on middle {C}', fingers={'C4': 1, 'D4': 2, 'E4': 3}, game='odd'),
    dict(w=2, cl=T, pool=['C4', 'D4', 'E4', 'F4', 'G4'], new=['F4', 'G4'], title='Treble clef: {F} and {G}',
         remember='{F} sits in the bottom space. {G} sits on the second line: the line the treble clef curls round.',
         tune=('Ode to Joy (Beethoven)', T, '4/4', [[('E4', 1), ('E4', 1), ('F4', 1), ('G4', 1)], [('G4', 1), ('F4', 1), ('E4', 1), ('D4', 1)], [('C4', 1), ('C4', 1), ('D4', 1), ('E4', 1)], [('E4', 1.5), ('D4', .5), ('D4', 2)]]),
         hand='right hand, thumb on middle {C}', fingers={'C4': 1, 'D4': 2, 'E4': 3, 'F4': 4, 'G4': 5}, game='words', words=['EGG', 'FED', 'EDGE', 'FEED']),
    dict(w=3, cl=T, pool=['C4', 'D4', 'E4', 'F4', 'G4'], new=[], title='Treble clef: {C} to {G}', review=True,
         remember='Lines and spaces take turns: {C} line, {D} space, {E} line, {F} space, {G} line. A step goes line to space; a skip goes line to line or space to space.',
         tune=('Lightly Row', T, '4/4', [[('G4', 1), ('E4', 1), ('E4', 2)], [('F4', 1), ('D4', 1), ('D4', 2)], [('C4', 1), ('D4', 1), ('E4', 1), ('F4', 1)], [('G4', 1), ('G4', 1), ('G4', 2)]]),
         hand='right hand, thumb on middle {C}', fingers={'C4': 1, 'D4': 2, 'E4': 3, 'F4': 4, 'G4': 5}, game='odd'),
    dict(w=4, cl=B, pool=['C4', 'B3', 'A3'], new=['C4', 'B3', 'A3'], title='Bass clef: {C}, {B}, {A}',
         remember='On the bass staff, middle {C} sits on its own little line above the staff. {B} hangs above the top line. {A} sits on the top line.',
         tune=('Hot Cross Buns, darker', B, '4/4', HOT('C4', 'B3', 'A3')), hand='left hand, thumb on middle {C}', fingers={'C4': 1, 'B3': 2, 'A3': 3}, game='odd'),
    dict(w=5, cl=B, pool=['C4', 'B3', 'A3', 'G3', 'F3'], new=['G3', 'F3'], title='Bass clef: {G} and {F}',
         remember='{G} sits in the top space. {F} sits on the fourth line: the line between the bass clef\'s two dots.',
         tune=('Au clair de la lune', B, '4/4', [[('F3', 1), ('F3', 1), ('F3', 1), ('G3', 1)], [('A3', 2), ('G3', 2)], [('F3', 1), ('A3', 1), ('G3', 1), ('G3', 1)], [('F3', 4)]]),
         hand='left hand, thumb on middle {C}', fingers={'C4': 1, 'B3': 2, 'A3': 3, 'G3': 4, 'F3': 5}, game='words', words=['BAG', 'CAB', 'BAA']),
    dict(w=6, cl=B, pool=['C4', 'B3', 'A3', 'G3', 'F3'], new=[], title='Bass clef: {F} to {C}', review=True,
         remember='Going up the bass staff from {F}: {F} line, {G} space, {A} line, {B} space, middle {C} on its little line.',
         tune=('Mary had a little lamb', B, '4/4', [[('A3', 1), ('G3', 1), ('F3', 1), ('G3', 1)], [('A3', 1), ('A3', 1), ('A3', 2)], [('G3', 1), ('G3', 1), ('G3', 2)], [('A3', 1), ('C4', 1), ('C4', 2)],
                                                   [('A3', 1), ('G3', 1), ('F3', 1), ('G3', 1)], [('A3', 1), ('A3', 1), ('A3', 1), ('A3', 1)], [('G3', 1), ('G3', 1), ('A3', 1), ('G3', 1)], [('F3', 4)]]),
         hand='left hand, thumb on middle {C}', fingers={'C4': 1, 'B3': 2, 'A3': 3, 'G3': 4, 'F3': 5}, game='odd'),
    dict(w=7, cl=G, pool=['F3', 'G3', 'A3', 'B3', 'C4', 'D4', 'E4', 'F4', 'G4'], new=[], title='Both staves round middle {C}', review=True,
         remember='Middle {C} can sit on either staff, always on its own little line: under the treble staff or over the bass staff. The left hand plays the bass staff, the right hand the treble.',
         tune=('Yankee Doodle', G, '4/4', [[('C4', 1), ('C4', 1), ('D4', 1), ('E4', 1)], [('C4', 1), ('E4', 1), ('D4', 1), ('G3', 1)], [('C4', 1), ('C4', 1), ('D4', 1), ('E4', 1)], [('C4', 2), ('B3', 2)],
                                           [('C4', 1), ('C4', 1), ('D4', 1), ('E4', 1)], [('F4', 1), ('E4', 1), ('D4', 1), ('C4', 1)], [('B3', 1), ('G3', 1), ('A3', 1), ('B3', 1)], [('C4', 2), ('C4', 2)]]),
         hand='both thumbs on middle {C}', fingers=None, game='words', words=['CAGE', 'FACE']),
    dict(w=8, cl=G, pool=['F3', 'G3', 'A3', 'B3', 'C4', 'D4', 'E4', 'F4', 'G4'], new=[], title='Both staves: write them', review=True,
         remember='Below middle {C}: the bass staff. Above it: the treble staff. Middle {C} itself: either one.',
         tune=('Ode to Joy, the middle and the end (Beethoven)', G, '4/4', [[('D4', 1), ('D4', 1), ('E4', 1), ('C4', 1)], [('D4', 1), ('E4', .5), ('F4', .5), ('E4', 1), ('C4', 1)], [('D4', 1), ('E4', .5), ('F4', .5), ('E4', 1), ('D4', 1)], [('C4', 1), ('D4', 1), ('G3', 2)],
                                                                             [('E4', 1), ('E4', 1), ('F4', 1), ('G4', 1)], [('G4', 1), ('F4', 1), ('E4', 1), ('D4', 1)], [('C4', 1), ('C4', 1), ('D4', 1), ('E4', 1)], [('D4', 1.5), ('C4', .5), ('C4', 2)]]),
         hand='both thumbs on middle {C}', fingers=None, game='words', words=['BEAD', 'FADE']),
    dict(w=9, cl=G, pool=['F3', 'G3', 'A3', 'B3', 'C4', 'D4', 'E4', 'F4', 'G4'], new=[], title='Both staves: on the keys', review=True,
         remember='Every note has one key. Find the staff, then count up or down from middle {C}.',
         tune=('Twinkle, Twinkle, Little Star', G, '4/4', [[('G3', 1), ('G3', 1), ('D4', 1), ('D4', 1)], [('E4', 1), ('E4', 1), ('D4', 2)], [('C4', 1), ('C4', 1), ('B3', 1), ('B3', 1)], [('A3', 1), ('A3', 1), ('G3', 2)],
                                                          [('D4', 1), ('D4', 1), ('C4', 1), ('C4', 1)], [('B3', 1), ('B3', 1), ('A3', 2)], [('D4', 1), ('D4', 1), ('C4', 1), ('C4', 1)], [('B3', 1), ('B3', 1), ('A3', 2)]]),
         hand='both thumbs on middle {C}', fingers=None, game='words', words=['CABBAGE', 'BADGE']),
]
def fill(t): return t.format(**{k: name(k + '4') for k in L}) if isinstance(t, str) else t
FINGER_TXT = {'right hand, thumb on middle {C}': None}
def fingers_line(wk):
    if wk['fingers']: return ', '.join(f"{name(p)}&nbsp;=&nbsp;{f}" for p, f in wk['fingers'].items())
    return f"left hand {name('F3')}&nbsp;=&nbsp;5 up to {name('C4')}&nbsp;=&nbsp;1, right hand {name('C4')}&nbsp;=&nbsp;1 up to {name('G4')}&nbsp;=&nbsp;5"
WORD_OCT = {'A': '3', 'B': '3', 'C': '4', 'D': '4', 'E': '4', 'F': None, 'G': None}

# ---------- the six days ----------
def week_pages(wk, ANS):
    w = wk['w']; cl = wk['cl']; pool = wk['pool']; new = wk['new']; rng = random.Random(4000 + w)
    rhR = f"Week {w}"; title = fill(wk['title']); grand = cl == G
    padp = pool + (['C4'] if cl != G else [])
    ans = ANS.setdefault(w, {})
    def weighted(): return new if 0 < len(new) < len(pool) else None
    def name_rows(key, n_rows, per, first):
        rows = [seq(pool, per, rng, weight=weighted(), first=(first if i == 0 else None)) for i in range(n_rows)]
        st = [[(staff_of(p, rng.choice([T, B])) if grand else cl) for p in r] for r in rows]
        return rows, st
    def row_svg(r, st, mode, first_done, bh=10):
        if grand: return grand_row(r, mode, first_done, bh=bh, staffs=st)[0]
        return note_row(cl, r, mode, first_done, pad_pitches=padp, bh=bh)[0]

    # Day 1: meet the new notes (a review week: line or space and step or skip)
    key = f'w{w}d1'
    if not wk.get('review'):
        rows = ''.join(note_row(cl, [p] * 8, 'trace', pad_pitches=padp, bh=10 if len(new) >= 3 else 11, clef_room=(i == 0))[0] for i, p in enumerate(new))
        body = sact(1, 'Trace, then draw', 'Trace the dotted notes and the grey names. Then draw the same note four more times, in the same place, and write its name.', rows, 1)
        body += which_key(wk, rng, ans)
        page(key, rhR, f'Week {w} · Day 1 · Meet the notes', title, fill(wk['remember']), body)
    else:
        ss = step_skip(wk, rng, ans, key, n=4 if grand else 8)
        ss = ss.replace('<div class="act">', '<div class="act st">', 1).replace('<svg class="fig"', '<div class="rows"><svg class="fig"', 1).replace('</svg></div>', '</svg></div></div>', 1)
        body = ss + which_key(wk, rng, ans, big=True)
        page(key, rhR, f'Week {w} · Day 1 · Warm up', title, fill(wk['remember']), body)

    # Day 2: name it
    key = f'w{w}d2'; nr = rows_for(key, 3 if grand else 5); per = 10
    first = new[-1] if new else pool[(w * 3) % len(pool)]
    rows, st = name_rows(key, nr, per, first); ans['name'] = rows
    figs = ''.join(row_svg(r, s_, 'name', i == 0) for i, (r, s_) in enumerate(zip(rows, st)))
    timer = '<div class="timer"><b>Say them aloud, fast.</b> Time yourself on three days:<span><em>Day 1</em> ___ s</span><span><em>Day 2</em> ___ s</span><span><em>Day 3</em> ___ s</span></div>'
    page(key, rhR, f'Week {w} · Day 2 · Name it', f'{nr * per} notes to name', None, sact(1, 'Name the notes', 'Write the name of each note in the box under it. The first is done.', figs, 1) + timer)

    # Day 3: write it
    key = f'w{w}d3'; nr = rows_for(key, 3 if grand else 5); per = 8
    first = new[0] if new else pool[(w * 5 + 1) % len(pool)]
    rows, st = name_rows(key, nr, per, first); ans['write'] = rows; ans['write_st'] = st
    figs = ''.join(row_svg(r, s_, 'draw', i == 0, bh=9) for i, (r, s_) in enumerate(zip(rows, st)))
    tip = f" {name('C4')} needs its own little line" + (': draw it on either staff.' if grand else '.') if 'C4' in pool else ''
    how = (f"Draw a note above each name. A small clef in the box tells you the staff for {name('F4')} and {name('G4')}." if grand else 'Draw a note on the staff above each name.') + tip + ' The first is done.'
    body = sact(1, 'Draw the notes', how, figs, 2) + f'<div class="card" style="margin-top:2mm;font-size:10.5pt"><b style="color:{C}">Check it yourself.</b> Play every note you drew, in order, and say its name. Does the name match the box?</div>'
    page(key, rhR, f'Week {w} · Day 3 · Write it', f'{nr * per} notes to draw', None, body)

    # Day 4: step or skip, then name more
    key = f'w{w}d4'
    nr = rows_for(key, 2)
    rows, st = name_rows(key, nr, 10, pool[(w * 7 + 2) % len(pool)]); ans['name2'] = rows
    figs = ''.join(row_svg(r, s_, 'name', i == 0) for i, (r, s_) in enumerate(zip(rows, st)))
    if grand:   # the grand staff: twelve pairs fill the page
        ans.pop('name2', None)
        body = step_skip(wk, rng, ans, key + 's', n=12, label=1).replace('<div class="act">', '<div class="act st">', 1).replace('<svg class="fig"', '<div class="rows"><svg class="fig"', 1).replace('</svg></div>', '</svg></div></div>', 1)
    else:
        body = step_skip(wk, rng, ans, key + 's', n=8, label=1) + sact(2, 'Name them again', 'Write the name of each note. The first is done.', figs, 1)
    page(key, rhR, f'Week {w} · Day 4 · Read it', 'Steps and skips' if grand else 'Steps, skips and names', None, body)

    # Day 5: play it
    key = f'w{w}d5'
    tname, tcl, ts, bars = wk['tune']
    if len(bars) <= 4: half = 2
    else: half = 4
    lines = [bars[i:i + half] for i in range(0, len(bars), half)]
    tfig = ''.join(tune(ln, ts, tcl, tsig=(i == 0), final=(i == len(lines) - 1))[0] + '<div style="height:2mm"></div>' for i, ln in enumerate(lines))
    ans['tune'] = [p for bar in bars for p, d in bar]
    week = ('<div class="week"><span></span>' + ''.join(f'<span class="d">{d}</span>' for d in ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']) +
            ''.join(f'<span>{t}</span>' + '<span class="c"></span>' * 7 for t in ['I said the names', 'I played it', 'I sang the names']) + '</div>')
    how = f"1. Write the name under every note. 2. Say the names in rhythm. 3. Play it: {fill(wk['hand'])} ({fingers_line(wk)}). 4. Sing it with the names. Tick a circle for each, every day."
    body = (sact if tcl == G else act)(1, 'Name it, play it, sing it', how, tfig + week, 2)
    if tcl != G:
        notes = ans['tune']; k = (len(notes) + 1) // 2 if len(notes) > 10 else len(notes)
        chunks = ([notes[i:i + k] for i in range(0, len(notes), k)][:2] if len(notes) <= 20 else [notes[:10], notes[10:20]])[:rows_for(key, 2)]
        cf = ''.join(note_row(tcl, ch, 'draw', i == 0, pad_pitches=padp, bh=9)[0] for i, ch in enumerate(chunks))
        part = f'the first {sum(len(c) for c in chunks)} notes of the tune' if sum(len(c) for c in chunks) < len(notes) else 'the tune'
        body += sact(2, 'Copy it', f'Draw {part} on the staff, one note above each name, without the rhythm. The first is done.', cf, 2)
    page(key, rhR, f'Week {w} · Day 5 · Play it', tname, None, body)

    # Day 6: a game, then the speed check
    key = f'w{w}d6'
    body = game(wk, rng, ans, key)
    srows = rows_for(key, 2 if grand else (3 if wk['game'] == 'odd' or gen.NAMES != 'letters' else 2))
    sp = [seq(pool, 10, rng) for _ in range(srows)]; ans['speed'] = sp
    spst = [[(staff_of(p, rng.choice([T, B])) if grand else cl) for p in r] for r in sp]
    sfig = ''.join(speed_row(r, s_, grand, padp, cl) for r, s_ in zip(sp, spst))
    body += sact(2, 'Speed check', f'Say these {10 * srows} names aloud as fast as you can, without writing. Time yourself. Do it again tomorrow and beat it.', sfig +
                '<div class="timer" style="margin-top:1.5mm"><span><em>Today</em> ___ s</span><span><em>Tomorrow</em> ___ s</span><span><em>At the lesson</em> ___ s</span></div>', 2)
    page(key, rhR, f'Week {w} · Day 6 · Play a game', 'Game day', None, body)

def speed_row(r, st, grand, padp, cl):
    if not grand:
        a, b = room(cl, padp); top = a; h = a + 4 * S + b
        o = staff_lines(0, W, top) + clef(cl, 1.5, top); step = (W - CLW) / len(r)
        for i, p in enumerate(r):
            x = CLW + step * (i + .5); o += ledger_svg(p, cl, x, top) + head(x, ypos(p, cl, top))
        return svg(W, h + 1, o)
    top = 7.4; o, btop = grand_frame(top); h = btop + 4 * S + 3; step = (W - CLW - 4.5) / len(r)
    for i, (p, s_) in enumerate(zip(r, st)):
        x = CLW + 4.5 + step * (i + .5); o += gledger(p, s_, x, top, btop) + head(x, gpos(p, s_, top, btop))
    return svg(W, h, o)

def which_key(wk, rng, ans, big=False):
    """numbered notes on a staff, beside (one staff) or above (grand staff) a keyboard in true proportion:
    a white key about 3.6 times as long as it is wide, black keys 0.6 as wide and 0.62 as long"""
    cl = wk['cl']; pool = wk['pool']; items = list(pool); rng.shuffle(items)
    grand = cl == G
    if grand: items = items[:8]
    ans['keys'] = items; n = len(items); o = ''
    lo, hi = ('C4', 'B4') if cl == T else ('E3', 'D4') if cl == B else ('E3', 'A4')
    nkeys = dnum(hi) - dnum(lo) + 1
    if not grand:
        padp = pool + ['C4']; a, b = room(cl, padp)
        sw = CLW + 11.5 * n + 2; top = a
        o += staff_lines(0, sw, top) + clef(cl, 1.5, top) + f'<line x1="{sw - 0.2}" x2="{sw - 0.2}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="0.5"/>'
        for i, p in enumerate(items):
            x = CLW + 11.5 * (i + .5) + 1
            o += ledger_svg(p, cl, x, top) + head(x, ypos(p, cl, top))
            o += f'<circle cx="{x}" cy="{top + 4 * S + b + 2}" r="2.8" fill="{C}"/><text x="{x}" y="{top + 4 * S + b + 3.4}" text-anchor="middle" font-family="AH" font-weight="700" font-size="3.8" fill="#fff">{i + 1}</text>'
        cap = 12.5 if len(wk['new']) >= 3 else 15.5
        kw = min(cap, (W - sw - 8) / nkeys); kwid = kw * nkeys; kx = sw + 8 + ((W - sw - 8) - kwid) / 2; kh = round(3.6 * kw, 1)
        kb, kh_, kw, keys = keyboard(lo, hi, [], w=kwid, kh=kh, mc=False)
        ky = 2
        hh = max(top + 4 * S + b + 6, ky + kh + 14)
    else:
        top = 9.5; o, btop = grand_frame(top); step = (W - CLW - 4.5) / n
        for i, p in enumerate(items):
            s_ = staff_of(p, rng.choice([T, B])); x = CLW + 4.5 + step * (i + .5)
            o += gledger(p, s_, x, top, btop) + head(x, gpos(p, s_, top, btop))
            o += f'<circle cx="{x}" cy="3" r="2.8" fill="{C}"/><text x="{x}" y="4.4" text-anchor="middle" font-family="AH" font-weight="700" font-size="3.8" fill="#fff">{i + 1}</text>'
        kx = 0; kwid = W; kw = kwid / nkeys; kh = round(3.6 * kw, 1)
        kb, kh_, kw, keys = keyboard(lo, hi, [], w=kwid, kh=kh, mc=False)
        ky = btop + 4 * S + 6
        hh = ky + kh + 14
    if cl != T:   # mark middle C so the child can find the place
        i = keys.index('C4'); kb += f'<text x="{i * kw + kw / 2}" y="{kh - 2.5}" text-anchor="middle" font-family="AH" font-weight="700" font-size="2.8" fill="{MUTE}">middle {name("C4")}</text>'
    o += f'<g transform="translate({kx},{ky})">{kb}'
    for i, k in enumerate(keys):
        o += box(i * kw + kw / 2, kh + 2.5, w=min(10, kw - 1.6), h=10, txt=('1' if k == items[0] else ''), hand=True)
    o += '</g>'
    return act(2, 'Which key?', "Find the key for each note. Write the note's number in the box under that key. The first is done.", svg(W, hh, o), 2)

def step_skip(wk, rng, ans, key, n=12, label=1):
    """pairs of notes: circle step or skip, up or down (the drills' level 2)"""
    cl = wk['cl']; pool = wk['pool']; grand = cl == G
    pairs = []; kinds = (['step', 'skip'] * n)[:n]; dirs = (['up', 'down'] * n)[:n]; rng.shuffle(kinds); rng.shuffle(dirs)
    for k_, d_ in zip(kinds, dirs):
        gap = 1 if k_ == 'step' else 2
        cands = [p for p in pool if any(dnum(q) - dnum(p) == (gap if d_ == 'up' else -gap) for q in pool)]
        if grand: cands = [p for p in cands if p != 'C4']
        if not cands: continue
        p = rng.choice(cands); q = next(q for q in pool if dnum(q) - dnum(p) == (gap if d_ == 'up' else -gap))
        pairs.append((p, q, k_, d_))
    ans.setdefault('stepskip', []).append([(k, d) for _, _, k, d in pairs])
    cols = 4; nrow = (len(pairs) + cols - 1) // cols; cw = (W - (cols - 1) * 4) / cols
    if grand:
        bh_ = 4 * S + 2 * S + 14; o = ''
    padp = pool + (['C4'] if not grand else [])
    o = ''; geo = []
    for (p, q, k_, d_) in pairs:
        st = (T if dnum(p) >= 28 and dnum(q) >= 28 else B if dnum(p) <= 28 and dnum(q) <= 28 else T) if grand else cl
        pp = [x for x in pool if (not grand) or staff_of(x, st) == st] + (['C4'])
        a, b = room(st, pp); geo.append((st, max(a, 9.0), max(b, 6.0)))
    A_ = max(g_[1] for g_ in geo); B_ = max(g_[2] for g_ in geo); boxh = A_ + 4 * S + B_ + 15
    for i, (p, q, k_, d_) in enumerate(pairs):
        st, a, b = geo[i]; a = A_
        cx0 = (i % cols) * (cw + 4); cy0 = (i // cols) * (boxh + 4)
        o += f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{boxh}" rx="2" fill="#fff" stroke="{PALE}" stroke-width="0.4"/>'
        top = cy0 + a
        o += mini_staff(cx0, cw, top, st)
        x1 = cx0 + 26; x2 = cx0 + cw - 7
        for x, pt in ((x1, p), (x2, q)): o += ledger_svg(pt, st, x, top) + head(x, ypos(pt, st, top))
        o += f'<text x="{cx0 + 2.5}" y="{cy0 + 4.5}" font-family="AH" font-weight="700" font-size="3.6" fill="{C}">{i + 1}</text>'
        o += circle_words(cx0 + cw / 2, cy0 + boxh - 8.5, ['step', 'skip'], k_ if i == 0 else None)
        o += circle_words(cx0 + cw / 2, cy0 + boxh - 2.6, ['up', 'down'], d_ if i == 0 else None)
    hh = nrow * (boxh + 4) - 4
    return act(label, 'Step or skip? Up or down?', 'Look at the two notes in each box. Circle step or skip, then up or down. The first is done.', svg(W, hh + 1, o), 2)

def game(wk, rng, ans, key):
    cl = wk['cl']; pool = wk['pool']; grand = cl == G
    if wk['game'] == 'odd' or gen.NAMES != 'letters':
        gpool = pool if not grand else [p for p in pool if p != 'C4']
        sets = []; posl = [0, 1, 2] * 2; rng.shuffle(posl)
        for i in range(6):
            same = gpool[(i * 2) % len(gpool)]; odd = rng.choice([p for p in gpool if p != same and (not grand or staff_of(p) == staff_of(same))] or [p for p in gpool if p != same])
            trio = [same, same]; trio.insert(posl[i], odd); sets.append(trio)
        ans['odd'] = [posl[i] + 1 for i in range(6)]
        cw = (W - 10) / 3; o = ''
        for i, trio in enumerate(sets):
            st = cl if not grand else staff_of(trio[0])
            a, b = room(st, [x for x in pool if not grand or staff_of(x, st) == st] + ['C4']); a = max(a, 9.0); b = max(b, 6.0); bh_ = a + 4 * S + b + 4
            cx0 = (i % 3) * (cw + 5); cy0 = (i // 3) * (bh_ + 6)
            o += f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{bh_}" rx="2" fill="#fff" stroke="{PALE}" stroke-width="0.4"/>'
            top = cy0 + a; o += mini_staff(cx0, cw, top, st)
            for j, p in enumerate(trio):
                x = cx0 + 28 + j * (cw - 33) / 2.2
                o += ledger_svg(p, st, x, top) + head(x, ypos(p, st, top))
            o += f'<text x="{cx0 + 3}" y="{cy0 + 5}" font-family="AH" font-weight="700" font-size="4" fill="{C}">{i + 1}</text>'
            if i == 0:
                k = posl[0]; x = cx0 + 28 + k * (cw - 33) / 2.2
                o += f'<ellipse cx="{x}" cy="{ypos(trio[k], st, top)}" rx="5.2" ry="4.4" fill="none" stroke="{C}" stroke-width="0.6"/>'
        return act(1, 'Odd one out', 'Two notes in each box have the same name. Circle the one that is different. The first is done.', svg(W, 2 * bh_ + 7, o), 2)
    words = wk['words']; ans['words'] = words; o = ''; y0 = 0
    lay = []
    for wd in words:
        if lay and sum(len(x) + 3 for x in lay[-1]) + len(wd) + 3 <= 18: lay[-1].append(wd)
        else: lay.append([wd])
    for r_, row in enumerate(lay):
        tot = sum(len(x) + 3 for x in row); avail = W - 10 * (len(row) - 1)
        rowh = 0; xc = 0
        for i, wd in enumerate(row):
            k = words.index(wd); cw = avail * (len(wd) + 3) / tot if len(row) > 1 else avail; cx0 = xc; xc += cw + 10
            if not grand:
                a, b = room(cl, pool + ['C4']); top = y0 + a
                o += staff_lines(cx0, cx0 + cw, top) + clef(cl, cx0 + 1, top)
                step = (cw - 17) / len(wd)
                for j, ch in enumerate(wd):
                    p = ch + ('4' if cl == T else ('4' if ch == 'C' else '3')); x = cx0 + 15 + step * (j + .5)
                    o += ledger_svg(p, cl, x, top) + head(x, ypos(p, cl, top))
                    o += box(x, top + 4 * S + b + 2, w=min(10, step - 1.5), h=10, txt=(ch if k == 0 else ''), hand=True)
                rowh = max(rowh, a + 4 * S + b + 2 + 10 + 7)
            else:
                top = y0 + 7.4; fr, btop = grand_frame(top, cx0, cx0 + cw); o += fr
                step = (cw - 21.5) / len(wd); rr = random.Random(sum(map(ord, wd)))
                for j, ch in enumerate(wd):
                    octv = WORD_OCT[ch] or rr.choice(['3', '4']); p = ch + octv
                    s_ = staff_of(p, rr.choice([T, B])); x = cx0 + 19.5 + step * (j + .5)
                    o += gledger(p, s_, x, top, btop) + head(x, gpos(p, s_, top, btop))
                    o += box(x, btop + 4 * S + 3, w=min(10, step - 1.5), h=10, txt=(ch if k == 0 else ''), hand=True)
                rowh = max(rowh, btop + 4 * S + 3 + 10 + 6 - y0)
        y0 += rowh
    return act(1, 'Secret words', 'Each staff spells a word. Write the name under each note. If you get a real word, you got it right. The first is done.', svg(W, y0, o), 2)

# ---------- week 10: the check-up ----------
def checkup(ANS):
    rng = random.Random(9010); pool = WEEKS[-1]['pool']; ans = ANS.setdefault(10, {})
    key = 'w10d1'; nr = rows_for(key, 3)
    rows = [seq(pool, 10, rng, first=('E4' if i == 0 else None)) for i in range(nr)]; st = [[staff_of(p, rng.choice([T, B])) for p in r] for r in rows]
    ans['name'] = rows
    figs = ''.join(grand_row(r, 'name', i == 0, staffs=s_)[0] for i, (r, s_) in enumerate(zip(rows, st)))
    page(key, 'Week 10', 'Week 10 · Check-up 1', 'Name every note', None,
         sact(1, 'Name the notes', 'Write the name of each note, with no help. Then mark it with the answers at the back: a point for each right name. The first is done.', figs, 2) + '<div class="timer"><b>My score</b><span><em>out of ' + str(nr * 10 - 1) + '</em> ______</span></div>')
    key = 'w10d2'; nr = rows_for(key, 3)
    rows = [seq(pool, 8, rng, first=('A3' if i == 0 else None)) for i in range(nr)]; st = [[staff_of(p, T) for p in r] for r in rows]
    ans['write'] = rows; ans['write_st'] = st
    figs = ''.join(grand_row(r, 'draw', i == 0, bh=9, staffs=s_)[0] for i, (r, s_) in enumerate(zip(rows, st)))
    page(key, 'Week 10', 'Week 10 · Check-up 2', 'Draw every note', None,
         sact(1, 'Draw the notes', f"Draw each note on the right staff; the small clef shows the staff for {name('F4')} and {name('G4')}. Middle {name('C4')} may go on either. The first is done.", figs, 2) + '<div class="timer"><b>My score</b><span><em>out of ' + str(nr * 8 - 1) + '</em> ______</span></div>')
    key = 'w10d3'
    wk = dict(WEEKS[-1]); wk['w'] = 10
    body = which_key(wk, rng, ans).replace('<i>2</i>', '<i>1</i>') + step_skip(wk, rng, ans, key, n=4, label=2) + '<div class="grow"></div>'
    page(key, 'Week 10', 'Week 10 · Check-up 3', 'Keys, steps and skips', None, body)
    key = 'w10d4'
    tunes = ''.join(f'<span><i></i>{wk_["tune"][0]}</span>' for wk_ in WEEKS)
    body = act(1, 'All nine tunes', 'Play every tune of this term once a day, saying the names. Tick a circle each time you play one through without stopping.', f'<div class="plist">{tunes}</div>', 1)
    cert = (f'<div style="border:1.2mm double {N};border-radius:3mm;padding:8mm 10mm;text-align:center;margin-top:5mm">'
            f'<div style="font-size:8.5pt;font-weight:700;letter-spacing:.3em;color:{C}">THE PIANO BUTLER</div>'
            f'<div style="font-family:PF,serif;font-size:26pt;margin:2mm 0">Note Writer, Book 1</div>'
            f'<div style="font-size:12pt;line-height:1.6">This is to say that</div><div style="border-bottom:.4mm solid {N};width:110mm;height:12mm;margin:0 auto"></div>'
            f'<div style="font-size:12pt;line-height:1.6;margin-top:3mm">can read and write every note from {name("F3")} below middle {name("C4")} to {name("G4")} above it, on both staves.</div>'
            f'<div style="display:flex;justify-content:space-around;margin-top:10mm;font-size:10pt"><span>Date <span style="display:inline-block;width:35mm;border-bottom:.3mm solid {N}"></span></span><span>Teacher <span style="display:inline-block;width:45mm;border-bottom:.3mm solid {N}"></span></span></div></div>')
    rec = ''.join(f'<div style="display:grid;grid-template-columns:22mm repeat(3,1fr);border-bottom:.3mm solid {PALE};padding:1.9mm 0;font-size:10.5pt;align-items:center"><b style="color:{C}">Week {i}</b><span>______ s</span><span>______ s</span><span>______ s</span></div>' for i in range(1, 10))
    rec = f'<div style="display:grid;grid-template-columns:22mm repeat(3,1fr);font-size:7.5pt;font-weight:700;letter-spacing:.12em;color:{MUTE}"><span></span><span>TODAY</span><span>TOMORROW</span><span>AT THE LESSON</span></div>' + rec
    body += act(2, 'My speed checks', 'Copy your times from each Game day page. Watch them get faster.', rec, 1)
    page(key, 'Week 10', 'Week 10 · The end of the term', 'Well done', None, body + '<div class="grow"></div>' + cert, foot=False)

# ---------- front and back ----------
def cover():
    kb, kh, kw, keys = keyboard('C3', 'B4', ['F3', 'G3', 'A3', 'B3', 'C4', 'D4', 'E4', 'F4', 'G4'], w=150, kh=46)
    PAGES.insert(0, ('cover', f'<section class="page" data-key="cover" style="background:{CR};justify-content:center;align-items:center;text-align:center">'
            f'<div style="font-size:9pt;font-weight:700;letter-spacing:.3em;color:{C}">THE PIANO BUTLER</div>'
            f'<div style="font-family:PF,serif;font-size:46pt;font-weight:700;line-height:1;margin:5mm 0 2mm">Note Writer</div>'
            f'<div style="font-family:PF,serif;font-size:22pt;color:{C};margin-bottom:8mm">Book 1 · Middle {name("C4")}</div>'
            f'<div style="font-size:12pt;max-width:135mm;line-height:1.45">Ten weeks, one page a day between lessons. Write, name, play and sing the notes, '
            f'a few at a time: the right hand first, then the left, then both.</div>'
            f'<div style="margin-top:14mm">{svg(150, kh + 2, kb)}</div>'
            f'<div style="margin-top:16mm;font-size:10pt;color:{MUTE}">Term 1 of 4 · Goes with the Piano Butler Workbook and the drills</div></section>'))
def howto():
    rows = [('Day 1', 'Meet the notes: trace and draw the new ones, find their keys. (Review weeks: warm up.)'),
            ('Day 2', 'Name it: write the name under every note. Then say them aloud, fast, with a timer.'),
            ('Day 3', 'Write it: draw the notes from their names. Check by playing them.'),
            ('Day 4', 'Read it: steps and skips, and more names.'),
            ('Day 5', 'Play it: a real tune with only the notes you know. Name it, play it, sing it.'),
            ('Day 6', 'Game day: a game, then the speed check.')]
    t = ''.join(f'<div style="display:grid;grid-template-columns:20mm 1fr;gap:4mm;padding:2.2mm 0;border-bottom:.3mm solid {PALE};font-size:11pt"><b style="color:{C}">{a}</b><span>{b}</span></div>' for a, b in rows)
    body = (f'<p style="font-size:11.5pt;line-height:1.45;margin:1mm 0 2mm">One week is the time between two lessons: six days, one page a day. Bring the book to every lesson.</p>{t}'
            f'<p style="font-size:11pt;line-height:1.45;margin-top:3mm"><b>The first one is done</b> in red, so you can see what to do. <b>Stars</b> show how hard a task is. '
            f'Every page ends with <b>How did it feel?</b> Circle one; your teacher signs <b>Checked</b>. The answers are at the back.</p>')
    plan = ''.join(f'<div style="display:grid;grid-template-columns:14mm 1fr repeat(6,9mm);align-items:center;border-bottom:.3mm solid {PALE};padding:1.55mm 0;font-size:10.5pt"><b style="color:{C}">{wk_["w"]}</b><span>{fill(wk_["title"])}</span>' + ''.join(f'<span style="text-align:center;font-size:15pt;color:{PALE}">★</span>' for _ in range(6)) + '</div>' for wk_ in WEEKS)
    plan += f'<div style="display:grid;grid-template-columns:14mm 1fr repeat(6,9mm);align-items:center;padding:1.55mm 0;font-size:10.5pt"><b style="color:{C}">10</b><span>Check-up and certificate</span>' + ''.join(f'<span style="text-align:center;font-size:15pt;color:{PALE}">★</span>' for _ in range(4)) + '</div>'
    head_ = f'<div style="display:grid;grid-template-columns:14mm 1fr repeat(6,9mm);font-size:7.5pt;font-weight:700;letter-spacing:.12em;color:{MUTE};margin-top:3mm"><span>WEEK</span><span>MY PROGRESS: COLOUR A STAR FOR EACH DAY DONE</span>' + ''.join(f'<span style="text-align:center">{d}</span>' for d in range(1, 7)) + '</div>'
    PAGES.insert(1, ('howto', _page(RH, 'How to use this book', 'Start here', 'How to use this book', None, body + head_ + plan, '{PN}', False).replace('<section class="page">', '<section class="page" data-key="howto">')))

def lab(p, grand):
    if grand and p[0] in 'FG': return name(p) + ('<span style="font-family:NM;color:#e4572e">\U0001D122</span>' if dnum(p) < 28 else '<span style="font-family:NM;color:#e4572e">\U0001D11E</span>')
    return name(p)
def answers(ANS):
    cards = []
    def ln(lbl, rows, st=None):
        out = f'<p style="margin:.6mm 0;font-size:9pt"><b>{lbl}</b></p>'
        for i, r in enumerate(rows):
            nm = ' '.join(name(p) + ('<sub style="font-size:6pt">b</sub>' if st and p == 'C4' and st[i][j] == B else '') for j, p in enumerate(r)) if False else ' '.join(name(p) for p in r)
            nm = ' '.join(lab(p, GR[0]) for p in r)
            out += f'<p style="margin:0 0 0 3mm;font-size:9.5pt;letter-spacing:.14em;font-weight:700">{i + 1}: {nm}</p>'
        return out
    GR = [False]
    for wk in WEEKS + [dict(w=10, title='Check-up', cl=G)]:
        GR[0] = wk.get('cl') == G
        a = ANS[wk['w']]; t = f'<div class="card" style="margin:1.4mm 0;padding:1.6mm 3mm;break-inside:avoid"><b style="font-size:11pt">Week {wk["w"]} · {fill(wk["title"])}</b>'
        if 'keys' in a: t += f'<p style="margin:.6mm 0;font-size:9pt"><b>Which key</b> &nbsp; ' + ' · '.join(f"{i + 1} {lab(p, GR[0])}" for i, p in enumerate(a['keys'])) + '</p>'
        if 'stepskip' in a:
            for j, ss in enumerate(a['stepskip']): t += f'<p style="margin:.6mm 0;font-size:9pt"><b>Step or skip{" (Day 4)" if j and wk["w"] < 10 else ""}</b> &nbsp; ' + ' · '.join(f"{i + 1} {k} {d}" for i, (k, d) in enumerate(ss)) + '</p>'
        if 'name' in a: t += ln('Name it', a['name']) + ('<p style="margin:.3mm 0;font-size:8pt;color:#6d6f9c">A small clef after F or G shows its staff.</p>' if GR[0] else '')
        if 'write' in a: t += ln('Write it (the notes to draw)', a['write'])
        if 'name2' in a: t += ln('Name them again', a['name2'])
        if 'tune' in a: t += f'<p style="margin:.6mm 0;font-size:9pt"><b>Play it</b> &nbsp; <span style="letter-spacing:.1em;font-weight:700">' + ' '.join(name(p) for p in a['tune']) + '</span></p>'
        if 'odd' in a: t += f'<p style="margin:.6mm 0;font-size:9pt"><b>Odd one out</b> (from the left) &nbsp; ' + ' · '.join(f"{i + 1}: {k}" for i, k in enumerate(a['odd'])) + '</p>'
        if 'words' in a: t += f'<p style="margin:.6mm 0;font-size:9pt"><b>Secret words</b> &nbsp; ' + ', '.join(a['words']) + '</p>'
        if 'speed' in a: t += ln('Speed check', a['speed'])
        cards.append(t + '</div>')
    per = 2
    for i in range(0, len(cards), per):
        k = f'ans{i // per}'
        PAGES.append((k, _page(RH, 'Answers', 'For the teacher or a grown-up', 'Answers', None, '<div style="columns:1">' + ''.join(cards[i:i + per]) + '</div>', '{PN}', False).replace('<section class="page">', f'<section class="page" data-key="{k}">')))

def build(out='book1.html'):
    PAGES.clear(); ANS = {}
    for wk in WEEKS: week_pages(wk, ANS)
    checkup(ANS); answers(ANS); cover(); howto()
    html = ''.join(h.replace('{PN}', str(i + 1)) for i, (k, h) in enumerate(PAGES))
    open(out, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS2}</style></head><body>{html}</body></html>')
    json.dump({str(k): v for k, v in ANS.items()}, open('book1-answers.json', 'w'))
    return len(PAGES)

if __name__ == '__main__':
    print('pages', build())
