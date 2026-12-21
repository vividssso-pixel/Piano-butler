# The Piano Butler Note Writer, Book 1 (Term 1): ten lesson weeks, six practice days a week, one page a day.
# python3 book1.py [--names letters|doremi]  ->  book1.html (+ fit.json written by fit.py on the first passes)
import json, os, random, sys
import gen
from gen import (N, C, CR, MUTE, PALE, S, W, HW, ledgers, L, dnum, name, BOTTOM, ypos, staff_lines, clef, head, ledger_svg, box,
                 svg, room, note_row, keyboard, page as _page, act, seq, CSS)

FIT = {}   # rows to drop per page key, found by measuring
CSS2 = CSS + """.page>*{flex-shrink:0} .page .grow{flex:1 1 auto}
.act.st{flex:1 1 auto;display:flex;flex-direction:column} .act.st .rows{flex:1 1 auto;display:flex;flex-direction:column;justify-content:space-evenly}
.plist{display:grid;grid-template-columns:1fr 1fr;gap:1mm 6mm;font-size:10.5pt} .plist span{display:flex;gap:2mm;align-items:center} .plist i{display:inline-block;width:5.5mm;height:5.5mm;border:.4mm solid #26296b;border-radius:50%;flex:none}
"""
RH = 'The Piano Butler · Note Writer · Book 1'
GP = []          # the pool of the week being built (grand-staff room above and below)
def groom():
    ds = [dnum(p) for p in GP] or [28]
    sg = 2.5 if any(gen.shown_acc(p) for p in GP) else 0   # a sign hangs lower than its note
    return max(7.4, (max(ds) - 38) * S / 2 + S / 2 + 1.5), max(3.0, (18 - min(ds)) * S / 2 + S / 2 + 1.5) + sg
def dup_letters():   # letters that sit on both staves in this pool: their Write-it boxes carry a small clef
    t = {name(p) for p in GP if dnum(p) > 28}; b_ = {name(p) for p in GP if dnum(p) < 28}
    return (t & b_) | ({'A', 'B', 'C', 'D', 'E'} if WK.get('either') else set())
WK = {}
PAGES = []          # (key, html)
def page(key, rhR, kick, title, remember, body, foot=True):
    PAGES.append((key, _page(RH, rhR, kick, title, remember, body, '{PN}', foot).replace('<section class="page">', f'<section class="page" data-key="{key}">')))
def sact(n, title, how, rows_html, stars=1):   # a stretching activity: its rows share the page's spare height
    return act(n, title, how, f'<div class="rows">{rows_html}</div>', stars).replace('<div class="act">', '<div class="act st">', 1)
def rows_for(key, default, low=1): return max(low, default - FIT.get(key, 0))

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

def grand_row(notes, mode, first_done=True, bh=10.0, staffs=None, clef_room=True):
    """notes on a grand staff; staffs: list of 'treble'/'bass' per note (for middle C)."""
    staffs = staffs or [staff_of(p) for p in notes]
    a, b = groom()
    if not clef_room: a = max(2.5, a - 4.9)   # a row under another: the clef may rise into the empty margin above
    top = a
    o, btop = grand_frame(top)
    by = btop + 4 * S + b
    h = by + bh + 4 + (1.5 if (gen.CUE and mode != "name") else 0)
    n = len(notes); step = (W - gen.CLW - 4.5) / n
    if gen.SEP: o += ''.join(f'<line x1="{gen.CLW + 4.5 + step * i}" x2="{gen.CLW + 4.5 + step * i}" y1="{tt}" y2="{tt + 4 * S}" stroke="{N}" stroke-width="0.25" stroke-opacity=".45"/>' for i in range(1, n) for tt in (top, btop))
    for i, (p, st) in enumerate(zip(notes, staffs)):
        x = gen.CLW + 4.5 + step * (i + 0.5); y = gpos(p, st, top, btop); done = first_done and i == 0
        xb = x; x += max(0.0, min(3.0, W - 0.6 - (x + HW + 1.6))) if gen.shown_acc(p) else 0
        if mode == 'name':
            o += gledger(p, st, x, top, btop) + head(x, y)
            o += box(xb, by, txt=name(p) if done else '', hand=True, h=bh, w=min(bh if gen.NAMES == 'letters' else 13, step - 1.2))
        else:   # draw
            if done: o += gledger(p, st, x, top, btop, col=C) + head(x, y, col=C)
            two = True   # every Write-it box on the grand staff carries its clef
            bw_ = min((14 if two else bh) if gen.NAMES == 'letters' else 16, step - 1.2)
            o += box(xb, by, txt='', h=bh, w=bw_) + gen.cue_svg(p, st, xb, by + bh + 0.6)
            if two:
                o += f'<text x="{xb + 1.6}" y="{by + bh * 0.74}" text-anchor="middle" font-family="AH" font-weight="700" font-size="{bh * 0.62}" fill="{N}">{name(p)}</text>'
                o += f'<text x="{xb - 4.4}" y="{by + bh * (0.80 if st == T else 0.62)}" text-anchor="middle" font-family="NM" font-size="{bh * (0.62 if st == T else 0.5)}" fill="{C}">{"\U0001D11E" if st == T else "\U0001D122"}</text>'
            else:
                o += f'<text x="{xb}" y="{by + bh * 0.74}" text-anchor="middle" font-family="AH" font-weight="700" font-size="{bh * 0.62}" fill="{N}">{name(p)}</text>'
    return svg(W, h, o), h

# ---------- tunes (one staff or the grand staff) ----------
ZZ = [False]
def tune(bars, ts, clef_mode, tsig=True, final=True, bh=10.0):
    """bars of (pitch, beats); clef_mode 'treble' | 'bass' | 'grand' (middle C on the treble staff)."""
    allp = [p for bar in bars for p, d in bar]
    rx = 1.18 * S / 2
    if clef_mode == 'grand':
        ds_ = [dnum(p) for p in allp]; ga = max(7.4, (max(ds_) - 38) * S / 2 + S / 2 + 1.5); gb = max(3.0, (18 - min(ds_)) * S / 2 + S / 2 + 1.5)
        top = ga; o, btop = grand_frame(top)
        lowstem = max([ypos(p, B, btop) + 3.0 * S for p in allp if dnum(p) < 28 and dnum(p) >= BOTTOM[B] + 4] + [0])
        by = max(btop + 4 * S + gb, lowstem + 4)
    else:
        a, b = room(clef_mode, allp); hi = max(allp, key=dnum)
        a = max(a, (dnum(hi) - BOTTOM[clef_mode]) * S / 2 + 3.0 * S - 4 * S + 1.5 if dnum(hi) < BOTTOM[clef_mode] + 4 else a)
        lo = min(allp, key=dnum)
        if dnum(lo) >= BOTTOM[clef_mode] + 4: b = max(b, (BOTTOM[clef_mode] - dnum(lo)) * S / 2 + 3.0 * S + 1.5)
        top = a; btop = None
        o = staff_lines(0, W, top) + clef(clef_mode, 1.5, top) + f'<line x1="{W - 0.2}" x2="{W - 0.2}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="0.5"/>'
        o = o.replace(f'<line x1="{W - 0.2}"', f'<line x1="{W - 0.2}"', 1)
        by = top + 4 * S + b + 2
    zz = None
    # room for stems and for the signs of the key signature, above and below the staff
    if clef_mode != G:
        mid_ = BOTTOM[clef_mode] + 4; ys = [ypos(p, clef_mode, top) for p in allp]
        tops = [y - 3.0 * S for p, y in zip(allp, ys) if dnum(p) < mid_]; bots = [y + 3.0 * S for p, y in zip(allp, ys) if dnum(p) >= mid_]
        need_a = max([top - t + 1.5 for t in tops] + [0, 10.5 if gen.KEYSIG else 0]); need_b = max([b_ - (top + 4 * S) + 1.5 for b_ in bots] + [0])
        if need_a > top: d_ = need_a - top; top += d_; by += d_; o = f'<g transform="translate(0,{d_})">' + o + '</g>'
        if need_b > (by - 2 - (top + 4 * S)): by = top + 4 * S + need_b + 2
    h = by + bh + 1
    tx = gen.CLW + (9.5 if clef_mode == G else 5.5 if clef_mode == B else 3.0)
    if tsig:
        t1, t2 = ts.split('/')
        for tt in ([top] + ([btop] if btop else [])):
            for dg, mid in ((t1, tt + S), (t2, tt + 3 * S)):
                o += f'<text x="{tx + 2.6}" y="{mid + 0.72 * S * 1.35 / 2}" text-anchor="middle" font-family="PF" font-weight="700" font-size="{2.6 * S}" style="font-variant-numeric:lining-nums" fill="{N}">{dg}</text>'
    x0 = tx + (8.5 if tsig else 0); bws = [1 + 1.4 * len(b_) for b_ in bars]; BW = [(W - x0) * v / sum(bws) for v in bws]
    mins = min((BW[i] - 5.5) * (0.75 + 0.5 * min(d, 2)) / sum(0.75 + 0.5 * min(dd, 2) for _, dd in b_) for i, b_ in enumerate(bars) for _, d in b_)
    ZZ[0] = mins < (bh if gen.NAMES == 'letters' else 12) + 3   # boxes closer than 3 mm: two staggered rows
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
        force = {}
        for j, hd in enumerate(heads):
            pk = hd['p'][0] + hd['p'][-1]; s_ = gen.sign(hd['p']); show = s_ != force.get(pk, gen.KEYSIG.get(hd['p'][0], '')); force[pk] = s_
            nb = [abs(heads[k]['x'] - hd['x']) for k in (j - 1, j + 1) if 0 <= k < len(heads)]   # neighbours' ledger lines keep a gap
            o += ledger_svg(hd['p'], hd['st'], hd['x'], hd['stop'], half=max(rx + 0.5, min([rx + 1.4] + [d_ / 2 - 0.7 for d_ in nb])), acc=show)
            d = hd['d']
            o += head(hd['x'], hd['y'], 'half' if 2 <= d < 4 else ('whole' if d >= 4 else 'filled'))
            if d % 1 == 0.5 and d > 1:
                dy = hd['y'] if (dnum(hd['p']) - BOTTOM[hd['st']]) % 2 else hd['y'] - S / 2
                o += f'<circle cx="{hd["x"] + rx + 1.6}" cy="{dy}" r="0.6" fill="{N}"/>'
            if d < 4:
                sx = hd['x'] + rx - 0.25 if hd['up'] else hd['x'] - rx + 0.25
                ymid = hd['stop'] + 2 * S   # a note far off the staff: its stem reaches the middle line
                stems[j] = [sx, hd['y'], min(hd['y'] - 3.0 * S, ymid) if hd['up'] else max(hd['y'] + 3.0 * S, ymid), hd['up']]
        js = sorted(beamed)
        for k in range(0, len(js), 2):
            j1, j2 = js[k], js[k + 1]
            h1, h2 = heads[j1], heads[j2]; mid = BOTTOM[h1['st']] + 4
            up = (dnum(h1['p']) + dnum(h2['p'])) / 2 < mid
            ymid = h1['stop'] + 2 * S
            if up: e = min(min(h1['y'], h2['y']) - 3.0 * S, ymid); s1, s2 = h1['x'] + rx - 0.25, h2['x'] + rx - 0.25
            else: e = max(max(h1['y'], h2['y']) + 3.0 * S, ymid); s1, s2 = h1['x'] - rx + 0.25, h2['x'] - rx + 0.25
            stems[j1] = [s1, h1['y'], e, up]; stems[j2] = [s2, h2['y'], e, up]
            o += f'<line x1="{s1}" x2="{s2}" y1="{e}" y2="{e}" stroke="{N}" stroke-width="{S * 0.5}"/>'
        for j, (sx, y, e, up) in stems.items():
            o += f'<line x1="{sx}" x2="{sx}" y1="{y}" y2="{e}" stroke="{N}" stroke-width="0.32"/>'
            if heads[j]['d'] == 0.5 and j not in beamed:
                if up: o += f'<path transform="translate({sx - .15},{e})" d="M0,0 L0.35,0 C0.4,2.0 2.4,3.2 3.6,4.8 C5.2,6.9 5.3,9.6 4.2,12.0 C3.8,12.9 3.2,13.6 2.6,14.1 C2.5,14.2 2.3,14.1 2.4,13.9 C3.3,12.9 3.9,11.7 3.9,10.4 C3.9,8.9 3.2,7.7 2.3,6.9 C1.5,6.2 0.6,5.6 0,4.5 Z" fill="{N}"/>'
                else: o += f'<path transform="translate({sx - .15},{e}) scale(1,-1)" d="M0,0 L0.35,0 C0.4,2.0 2.4,3.2 3.6,4.8 C5.2,6.9 5.3,9.6 4.2,12.0 C3.8,12.9 3.2,13.6 2.6,14.1 C2.5,14.2 2.3,14.1 2.4,13.9 C3.3,12.9 3.9,11.7 3.9,10.4 C3.9,8.9 3.2,7.7 2.3,6.9 C1.5,6.2 0.6,5.6 0,4.5 Z" fill="{N}"/>'
        for j, hd in enumerate(heads):
            slot = (bw - 5.5) * wts[j] / tw; bw_ = bh if gen.NAMES == 'letters' else 12
            if ZZ[0]: o += box(hd['x'], by + (bh + 1.5) * ((sum(len(b_) for b_ in bars[:bi]) + j) % 2), h=bh, w=bw_)
            else: o += box(hd['x'], by, h=bh, w=min(bw_, slot - 0.8))
        if clef_mode == G:   # a staff with some notes in this bar: a rest under each note of the other staff
            for st_, tt in ((T, top), (B, btop)):
                if any(hd['st'] == st_ for hd in heads):
                    for hd in heads:
                        if hd['st'] != st_: o += rest_svg(hd['x'], tt, hd['d'])
        if clef_mode == G:   # a whole-bar rest on a staff with no notes in this bar
            for st_, tt in ((T, top), (B, btop)):
                if not any(hd['st'] == st_ for hd in heads):
                    xm = bx + bw / 2 - 1; o += f'<rect x="{xm - 2.2}" y="{tt + S}" width="4.4" height="{S * 0.55}" fill="{N}"/>'
        last = bi == len(bars) - 1 and final
        xb = bx + bw - (2.0 if last else 0)
        o += f'<line x1="{xb}" x2="{xb}" y1="{ylo}" y2="{yhi}" stroke="{N}" stroke-width="0.32"/>'
        if last: o += f'<line x1="{W - 0.6}" x2="{W - 0.6}" y1="{ylo}" y2="{yhi}" stroke="{N}" stroke-width="1.2"/>'
    return svg(W, h, o), h

def rest_svg(x, tt, d):   # a rest of d beats on the staff whose top line is tt
    if d >= 2: return f'<rect x="{x - 2.2}" y="{tt + 2 * S - S * 0.55}" width="4.4" height="{S * 0.55}" fill="{N}"/>'   # minim rest sits on the middle line
    if d >= 1: return f'<text x="{x}" y="{tt + 4 * S}" text-anchor="middle" font-family="NM" font-size="{4 * S}" fill="{N}">\U0001D13D</text>'
    return f'<text x="{x}" y="{tt + 4 * S}" text-anchor="middle" font-family="NM" font-size="{4 * S}" fill="{N}">\U0001D13E</text>'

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
import re as _re
def fill(t):
    if not isinstance(t, str): return t
    t = t.format(**{k: name(k + '4') for k in L})
    if gen.NAMES != 'letters':   # key names too: Sol major, in Ti♭, with Fa♯
        sub = lambda m: name(m.group(1) + '4') + m.group(2)
        t = _re.sub(r'(?<![\w{])([A-G])([♯♭]?)(?= (major|minor)\b)', sub, t)
        t = _re.sub(r'(?<![\w{])([A-G])([♯♭]?)(?= and \w+[♯♭]? (major|minor)\b)', sub, t)
        t = _re.sub(r'\b(in|with) ([A-G])([♯♭]?)(?![\w])', lambda m: m.group(1) + ' ' + name(m.group(2) + '4') + m.group(3), t)
    return t
FINGER_TXT = {'right hand, thumb on middle {C}': None}
def fingers_line(wk):
    if wk.get('ftext'): return fill(wk['ftext']).replace(' = ', '&nbsp;=&nbsp;')
    if wk['fingers']: return ', '.join(f"{name(p)}&nbsp;=&nbsp;{f}" for p, f in wk['fingers'].items())
    return f"left hand {name('F3')}&nbsp;=&nbsp;5 up to {name('C4')}&nbsp;=&nbsp;1, right hand {name('C4')}&nbsp;=&nbsp;1 up to {name('G4')}&nbsp;=&nbsp;5"
WORD_OCT = {'A': '3', 'B': '3', 'C': '4', 'D': '4', 'E': '4', 'F': None, 'G': None}

# ---------- the six days ----------
def set_key(wk):   # the week's key signature; room for it after the clef; thin bar lines between drill notes in the sharps-and-flats book
    gen.KEYSIG = dict(wk.get('key', {})); gen.SEP = bool(wk.get('sep')); gen.CLW = 16 + KX()
KX = lambda: max(0.0, gen.ks_end() + 4.5 - 16) if gen.KEYSIG else 0.0   # extra room the key signature needs beyond the clef
def filler(wk, rng, ans, label, say=False):   # when the step boxes do not fit on a grand-staff page: one row of names on the fuller staff
    pool = wk['pool']; tr = [p for p in pool if dnum(p) >= 28]; bs = [p for p in pool if dnum(p) <= 28]
    st = T if len(tr) >= len(bs) else B; pp = tr if st == T else bs
    if META.get('cue'): pp = sorted(pp, key=dnum); pp = (pp[:max(5, len(pp) * 2 // 3)] if st == T else pp[-max(5, len(pp) * 2 // 3):])   # the far ledger notes make the row too tall here
    r = seq(pp, 10, rng); ans.setdefault('fill', []).append(r)
    if say:   # no boxes: say the names aloud
        return sact(label, 'Say them aloud', 'Say the name of each note aloud, from left to right. Then play them.', speed_row(r, [st] * 10, False, pp, st), 1)
    return sact(label, 'Name them on one staff', 'Write the name of each note. The first is done.', note_row(st, r, 'name', True, pad_pitches=pp)[0], 1)
def either(p, rng):   # which staff: by pitch; middle C (and in an 'either' week the notes round it) on either
    if WK.get('either') and 26 <= dnum(p) <= 30: return rng.choice([T, B])
    return staff_of(p, rng.choice([T, B]))
def write_pool(pool, grand=True):
    """Write it: each name once (once per staff on the grand staff), so a box names exactly one note.
    Preference: the week's new notes, then (from Book 3, the ledger-line book) the note further out, else the one nearer middle C."""
    if WK.get('either'): return pool
    new = set(WK.get('new', [])); far = BOOK >= 3
    def better(p, q):
        if (p in new) != (q in new): return p in new
        if grand: return (abs(dnum(p) - 28) > abs(dnum(q) - 28)) if far else (abs(dnum(p) - 28) < abs(dnum(q) - 28))
        mid = BOTTOM[WK['cl']] + 4
        return abs(dnum(p) - mid) > abs(dnum(q) - mid) if far else abs(dnum(p) - mid) < abs(dnum(q) - mid)
    out = {}
    for p in pool:
        k = (name(p), staff_of(p) if grand else '')
        if k not in out or better(p, out[k]): out[k] = p
    return sorted(set(out.values()), key=dnum)
def week_pages(wk, ANS):
    global GP, WK
    w = wk['w']; cl = wk['cl']; pool = wk['pool']; new = wk['new']; rng = random.Random(4000 + 100 * BOOK + w); GP = pool; WK = wk; set_key(wk)
    rhR = f"Week {w}"; title = fill(wk['title']); grand = cl == G
    padp = list(pool)
    ans = ANS.setdefault(w, {})
    def weighted(): return new if 0 < len(new) < len(pool) else None
    def name_rows(key, n_rows, per, first):
        rows = [seq(pool, per, rng, weight=weighted(), first=(first if i == 0 else None)) for i in range(n_rows)]
        st = [[(either(p, rng) if grand else cl) for p in r] for r in rows]
        return rows, st
    def row_svg(r, st, mode, first_done, bh=10):
        if grand: return grand_row(r, mode, first_done, bh=bh, staffs=st, clef_room=first_done)[0]
        return note_row(cl, r, mode, first_done, pad_pitches=padp, bh=bh)[0]

    # Day 1: meet the new notes (a review week: line or space and step or skip)
    key = f'w{w}d1'
    if not wk.get('review'):
        rows = ''.join(note_row(cl, [p] * 8, 'trace', pad_pitches=[p], bh=(10 if len(new) >= 3 else 11) - 1.5 * min(FIT.get(key, 0), 3), clef_room=(i == 0))[0] + ('<div style="height:2.5mm"></div>' if FIT.get(key, 0) < 3 else '') for i, p in enumerate(new))
        body = sact(1, 'Trace, then draw', 'Trace the dotted notes and the grey names. Then draw the same note four more times, in the same place, and write its name.', rows, 1)
        body += which_key(wk, rng, ans, maxn=5, shrink=FIT.get(key, 0))
        page(key, rhR, f'Week {w} · Day 1 · Meet the notes', title, fill(wk['remember']), body)
    else:
        acc_ = any(gen.sign(q) for q in pool) or bool(gen.KEYSIG)
        npairs = ((3 if acc_ else 4) if grand else 6 if acc_ else 8) if FIT.get(key, 0) == 0 else (0 if (grand or FIT.get(key, 0) >= 3) else 2 if KX() > 12 else 3 if acc_ else 4)
        if npairs:
            ss = step_skip(wk, rng, ans, key, n=npairs)
            ss = ss.replace('<div class="act">', '<div class="act st">', 1).replace('<svg class="fig"', '<div class="rows"><svg class="fig"', 1).replace('</svg></div>', '</svg></div></div>', 1)
            body = ss + which_key(wk, rng, ans, big=True, shrink=max(0, FIT.get(key, 0) - 1))
        else:
            fr_ = FIT.get(key, 0) - (2 if (not grand and FIT.get(key, 0) >= 3) else 0)
            f_ = fr_ if fr_ <= 2 else (2 if fr_ < 6 else 3)   # past 2: keep the row, shrink the keyboard a little each time
            body = which_key(wk, rng, ans, big=True, shrink=max(0, fr_ - 2)).replace('<i>2</i>', '<i>1</i>', 1) + (filler(wk, rng, ans, 2) if f_ == 1 else filler(wk, rng, ans, 2, say=True) if f_ == 2 else '<div class="grow"></div>')
        page(key, rhR, f'Week {w} · Day 1 · Warm up', title, fill(wk['remember']), body)

    # Day 2: name it
    key = f'w{w}d2'; nr = rows_for(key, 3 if grand else 5); per = 10
    first = new[-1] if new else pool[(w * 3) % len(pool)]
    rows, st = name_rows(key, nr, per, first); ans['name'] = rows; ans['name_st'] = st
    figs = ''.join(row_svg(r, s_, 'name', i == 0) for i, (r, s_) in enumerate(zip(rows, st)))
    if gen.KEYSIG: keyhint = ' Remember the key signature: ' + ', '.join(name(k_ + ('#' if v_ == '#' else 'b') + '4') for k_, v_ in gen.KEYSIG.items()) + '.'
    else: keyhint = ''
    timer = '<div class="timer"><b>Say them aloud, fast.</b> Time yourself on three days:<span><em>Day 1</em> ___ s</span><span><em>Day 2</em> ___ s</span><span><em>Day 3</em> ___ s</span></div>'
    page(key, rhR, f'Week {w} · Day 2 · Name it', f'{nr * per} notes to name', None, sact(1, 'Name the notes', 'Write the name of each note in the box under it.' + keyhint + ' The first is done.', figs, 1) + timer)

    # Day 3: write it
    key = f'w{w}d3'; nr = rows_for(key, 3 if grand else 5); per = 8
    first = new[0] if new else pool[(w * 5 + 1) % len(pool)]
    if grand:
        wp = write_pool(pool); rows = [seq(wp, per, rng, first=(first if (i == 0 and first in wp) else None)) for i in range(nr)]
        st = [[either(p, rng) for p in r] for r in rows]
    else:
        wp = write_pool(pool, False); rows = [seq(wp, per, rng, first=(first if (i == 0 and first in wp) else None)) for i in range(nr)]; st = [[cl] * per for _ in rows]
    ans['write'] = rows; ans['write_st'] = st
    figs = ''.join(row_svg(r, s_, 'draw', i == 0, bh=9) for i, (r, s_) in enumerate(zip(rows, st)))
    wpn = sorted({p for r in rows for p in r}, key=dnum)
    needs = [p for p in wpn if ledgers(p, staff_of(p) if grand else cl)]
    tip = (' Notes above or below the staff need their ledger lines: draw them too.' if needs else '') 
    how = ("Draw a note above each name. A small clef in the box tells you which staff." if grand else 'Draw a note on the staff above each name.') + tip
    if gen.KEYSIG: how += ' The key signature makes its sharps or flats for you.' + (' If a name has a sign the key signature does not give (\u266F or \u266E), draw that sign.' if any(gen.shown_acc(q) for q in pool) else ' Draw just the note.')
    elif any(gen.sign(p) for p in pool): how += ' When a name has \u266F or \u266D, draw the sign in front of the note.'
    if gen.CUE and needs: how += ' Under a name, a red \u2191 and a number: the note goes above the staff, with that many ledger lines; \u2193: below it. No mark: on the staff, or in the space just above or below it.'
    how3 = how
    how += ' The first is done.'
    body = sact(1, 'Draw the notes', how, figs, 2) + f'<div class="card" style="margin-top:2mm;font-size:10.5pt"><b style="color:{C}">Check it yourself.</b> Play every note you drew, in order, and say its name. Does the name match the box?</div>'
    page(key, rhR, f'Week {w} · Day 3 · Write it', f'{nr * per} notes to draw', None, body)

    # Day 4: step or skip, then name more
    key = f'w{w}d4'
    nr = rows_for(key, 2)
    rows, st = name_rows(key, nr, 10, pool[(w * 7 + 2) % len(pool)]); ans['name2'] = rows; ans['name2_st'] = st
    figs = ''.join(row_svg(r, s_, 'name', i == 0) for i, (r, s_) in enumerate(zip(rows, st)))
    if grand:   # the grand staff: twelve pairs fill the page
        ans.pop('name2', None)
        body = step_skip(wk, rng, ans, key + 's', n=max(6, (9 if (gen.KEYSIG or any(gen.sign(q) for q in pool)) else 12) - 3 * max(0, FIT.get(key, 0) - 2)), label=1).replace('<div class="act">', '<div class="act st">', 1).replace('<svg class="fig"', '<div class="rows"><svg class="fig"', 1).replace('</svg></div>', '</svg></div></div>', 1)
    else:
        three = any(gen.sign(q) for q in pool) or bool(gen.KEYSIG)
        body = step_skip(wk, rng, ans, key + 's', n=((6 if FIT.get(key, 0) < 3 else 3) if three else max(4, 8 - 2 * max(0, FIT.get(key, 0) - 2))), label=1) + sact(2, 'Name them again', 'Write the name of each note. The first is done.', figs, 1)
    page(key, rhR, f'Week {w} · Day 4 · Read it', 'Steps and skips' if grand else 'Steps, skips and names', None, body)

    # Day 5: play it
    key = f'w{w}d5'
    tname, tcl, ts, bars = wk['tune']
    if len(bars) <= 4: half = 2
    else: half = 4
    lines = [bars[i:i + half] for i in range(0, len(bars), half)]
    tfig = ''.join(tune(ln, ts, tcl, tsig=(i == 0), final=(i == len(lines) - 1))[0] + f'<div style="height:{2 if FIT.get(key, 0) < 3 else 0}mm"></div>' for i, ln in enumerate(lines))
    ans['tune'] = [p for bar in bars for p, d in bar]
    week = ('<div class="week"><span></span>' + ''.join(f'<span class="d">{d}</span>' for d in ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']) +
            ''.join(f'<span>{t}</span>' + '<span class="c"></span>' * 7 for t in ['I said the names', 'I played it', 'I sang the names']) + '</div>')
    how = f"1. Write the name under every note. 2. Say the names in rhythm. 3. Play it: {fill(wk['hand'])} ({fingers_line(wk)}). 4. Sing it with the names. Tick a circle for each, every day."
    body = (sact if tcl == G else act)(1, 'Name it, play it, sing it', how, tfig + week, 2)
    if tcl != G and rows_for(key, 2, 0):
        notes = ans['tune']; k = (len(notes) + 1) // 2 if len(notes) > 10 else len(notes)
        chunks = ([notes[i:i + k] for i in range(0, len(notes), k)][:2] if len(notes) <= 20 else [notes[:10], notes[10:20]])[:rows_for(key, 2, 0)]
        cue_, gen.CUE = gen.CUE, False   # the tune above shows where each note goes
        cf = ''.join(note_row(tcl, ch, 'draw', i == 0, pad_pitches=padp, bh=9)[0] for i, ch in enumerate(chunks)); gen.CUE = cue_
        part = f'the first {sum(len(c) for c in chunks)} notes of the tune' if sum(len(c) for c in chunks) < len(notes) else 'the tune'
        body += sact(2, 'Copy it', f'Draw {part} on the staff, one note above each name, without the rhythm. The first is done.', cf, 2)
    page(key, rhR, f'Week {w} · Day 5 · Play it', fill(tname), None, body)

    # Day 6: a game, then the speed check
    key = f'w{w}d6'
    body = game(wk, rng, ans, key)
    srows = rows_for(key, 2 if grand else (3 if wk['game'] == 'odd' or gen.NAMES != 'letters' else 2))
    sp = [seq(pool, 10, rng) for _ in range(srows)]; ans['speed'] = sp
    spst = [[(either(p, rng) if grand else cl) for p in r] for r in sp]; ans['speed_st'] = spst
    sfig = ''.join(speed_row(r, s_, grand, padp, cl) for r, s_ in zip(sp, spst))
    body += sact(2, 'Speed check', f'Say these {10 * srows} names aloud as fast as you can, without writing. Time yourself. Do it again tomorrow and beat it.', sfig +
                '<div class="timer" style="margin-top:1.5mm"><span><em>Today</em> ___ s</span><span><em>Tomorrow</em> ___ s</span><span><em>At the lesson</em> ___ s</span></div>', 2)
    page(key, rhR, f'Week {w} · Day 6 · Play a game', 'Game day', None, body)

    # Day 7: the week on one page: names, notes to draw, the tune once more (no first-is-done)
    key = f'w{w}d7'
    nr = rows_for(key, 2 if grand else 3); rows7 = [seq(pool, 10, rng) for _ in range(nr)]
    st7 = [[(either(p, rng) if grand else cl) for p in r] for r in rows7]; ans['r7n'] = rows7; ans['r7n_st'] = st7
    f1 = ''.join((grand_row(r, 'name', False, bh=10, staffs=s_, clef_room=(i == 0))[0] if grand else note_row(cl, r, 'name', False, pad_pitches=padp, bh=10)[0]) for i, (r, s_) in enumerate(zip(rows7, st7)))
    nw = rows_for(key, 1 if grand else 2)
    rw7 = [seq(wp, 8, rng) for _ in range(nw)]; sw7 = [[either(p, rng) for p in r] for r in rw7] if grand else [[cl] * 8 for _ in rw7]
    ans['r7w'] = rw7; ans['r7w_st'] = sw7
    f2 = ''.join((grand_row(r, 'draw', False, bh=9, staffs=s_, clef_room=(i == 0))[0] if grand else note_row(cl, r, 'draw', False, pad_pitches=padp, bh=9)[0]) for i, (r, s_) in enumerate(zip(rw7, sw7)))
    body = (sact(1, 'Name the notes', 'Write the name of each note in the box under it.' + keyhint, f1, 1) +
            sact(2, 'Draw the notes', how3, f2, 2) +
            f'<div class="card" style="margin-top:2mm;font-size:10.5pt"><b style="color:{C}">Play it again.</b> Play this week\'s tune from Day 5 once more, saying the note names as you play.</div>')
    page(key, rhR, f'Week {w} · Day 7 · Review', 'The week on one page', None, body)

def speed_row(r, st, grand, padp, cl):
    if not grand:
        a, b = room(cl, padp); top = a; h = a + 4 * S + b
        o = staff_lines(0, W, top) + clef(cl, 1.5, top); step = (W - gen.CLW) / len(r)
        if gen.SEP: o += ''.join(f'<line x1="{gen.CLW + step * i}" x2="{gen.CLW + step * i}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="0.25" stroke-opacity=".45"/>' for i in range(1, len(r)))
        for i, p in enumerate(r):
            x = gen.CLW + step * (i + .5); x += max(0.0, min(3.0, W - 0.6 - (x + HW + 1.6))) if gen.shown_acc(p) else 0
            o += ledger_svg(p, cl, x, top) + head(x, ypos(p, cl, top))
        return svg(W, h + 1, o)
    ga, gb = groom(); top = ga; o, btop = grand_frame(top); h = btop + 4 * S + gb; step = (W - gen.CLW - 4.5) / len(r)
    if gen.SEP: o += ''.join(f'<line x1="{gen.CLW + 4.5 + step * i}" x2="{gen.CLW + 4.5 + step * i}" y1="{tt}" y2="{tt + 4 * S}" stroke="{N}" stroke-width="0.25" stroke-opacity=".45"/>' for i in range(1, len(r)) for tt in (top, btop))
    for i, (p, s_) in enumerate(zip(r, st)):
        x = gen.CLW + 4.5 + step * (i + .5); x += max(0.0, min(3.0, W - 0.6 - (x + HW + 1.6))) if gen.shown_acc(p) else 0
        o += gledger(p, s_, x, top, btop) + head(x, gpos(p, s_, top, btop))
    return svg(W, h, o)

def white_of(p):   # the white key a note sounds on (E sharp is F, C flat is B ...); other notes unchanged
    q = p.replace('n', '')
    if q[1:2] == '#' and q[0] in 'EB': return {'E': 'F', 'B': 'C'}[q[0]] + str(int(q[-1]) + (1 if q[0] == 'B' else 0))
    if q[1:2] == 'b' and q[0] in 'CF': return {'C': 'B', 'F': 'E'}[q[0]] + str(int(q[-1]) - (1 if q[0] == 'C' else 0))
    return q
def which_key(wk, rng, ans, big=False, maxn=8, shrink=0):
    """numbered notes on a staff, beside (one staff) or above (grand staff) a keyboard in true proportion:
    a white key about 3.6 times as long as it is wide, black keys 0.6 as wide and 0.62 as long"""
    cl = wk['cl']; pool = sorted(wk['pool'], key=dnum); grand = cl == G
    if grand and len(pool) > maxn:   # the grand staff: half the notes on each staff
        lo_ = [p for p in pool if dnum(p) < 28]; hi_ = [p for p in pool if dnum(p) > 28]
        k_ = min(len(lo_), maxn // 2); st_ = rng.randint(0, len(lo_) - k_); a_ = lo_[-k_ - rng.randint(0, max(0, len(lo_) - k_)) :][:k_] if k_ else []
        a_ = lo_[len(lo_) - k_:] if k_ else []
        b_ = hi_[:maxn - len(a_)]
        items = a_ + b_
    elif len(pool) > maxn:   # a window of neighbours (round the new notes if there are any), so the keyboard stays big enough
        nw = [p for p in wk.get('new', []) if p in pool]
        if nw:   # the new notes, and their nearest neighbours
            g0 = min(dnum(x) for x in nw); g1 = max(dnum(x) for x in nw)
            while L[g0 % 7] not in 'CF': g0 -= 1
            while L[g1 % 7] not in 'EB': g1 += 1
            rest = sorted([p for p in pool if p not in nw], key=lambda q: (not (g0 <= dnum(q) <= g1), min(abs(dnum(q) - dnum(x)) for x in nw)))
            def span(ps):
                a_ = min(dnum(x) for x in ps); b_ = max(dnum(x) for x in ps)
                while L[a_ % 7] not in 'CF': a_ -= 1
                while L[b_ % 7] not in 'EB': b_ += 1
                return b_ - a_ + 1
            items = list(nw)
            for q in rest:   # neighbours, as long as the keyboard stays within about an octave
                if len(items) >= maxn: break
                if span(items + [q]) <= 8 or len(items) < 3: items.append(q)
        else:
            st_ = rng.randint(0, len(pool) - maxn); items = pool[st_:st_ + maxn]
    else: items = list(pool)
    rng.shuffle(items)
    ans['keys'] = items; n = len(items); o = ''
    dl = min(dnum(white_of(p)) for p in items); dh = max(dnum(white_of(p)) for p in items)
    while L[dl % 7] not in 'CF': dl -= 1   # whole groups of black keys: start on C or F
    while L[dh % 7] not in 'EB': dh += 1   # and end on E or B
    lowside = True
    while dh - dl + 1 < 7:                 # at least an octave: add a whole group, above and below in turn
        if lowside: dl -= 1
        else: dh += 1
        while L[dl % 7] not in 'CF': dl -= 1
        while L[dh % 7] not in 'EB': dh += 1
        lowside = not lowside
    lo, hi = L[dl % 7] + str(dl // 7), L[dh % 7] + str(dh // 7)
    nkeys = dnum(hi) - dnum(lo) + 1
    if not grand and (n > 5 or any(gen.shown_acc(p) for p in items) or (W - (gen.CLW + 11.5 * n + 2) - 8) / nkeys < 11.6):
        padp = list(items); a, b = room(cl, padp); top = a; step = (W - gen.CLW) / n
        o += staff_lines(0, W, top) + clef(cl, 1.5, top) + f'<line x1="{W - 0.2}" x2="{W - 0.2}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="0.5"/>'
        for i, p in enumerate(items):
            x = gen.CLW + step * (i + .5)
            o += ledger_svg(p, cl, x, top, half=min(HW + 1.6, step / 2 - 0.85)) + head(x, ypos(p, cl, top))
            o += f'<circle cx="{x}" cy="{top + 4 * S + b + 2}" r="2.8" fill="{C}"/><text x="{x}" y="{top + 4 * S + b + 3.4}" text-anchor="middle" font-family="AH" font-weight="700" font-size="3.8" fill="#fff">{i + 1}</text>'
        kw = min(max(11.6, (15.5 if big else 13) - 1.3 * shrink), W / nkeys); kwid = kw * nkeys; kx = (W - kwid) / 2; kh = round(max(2.8 if shrink >= 6 else 2.9, 3.6 - 0.2 * max(0, shrink - 2)) * kw, 1)
        kb, kh_, kw, keys = keyboard(lo, hi, [], w=kwid, kh=kh, mc=False)
        ky = top + 4 * S + b + 7
        hh = ky + kh + 14
    elif not grand:
        padp = list(items); a, b = room(cl, padp)
        sw = gen.CLW + 11.5 * n + 2; top = a
        o += staff_lines(0, sw, top) + clef(cl, 1.5, top) + f'<line x1="{sw - 0.2}" x2="{sw - 0.2}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="0.5"/>'
        for i, p in enumerate(items):
            x = gen.CLW + 11.5 * (i + .5) + 1
            o += ledger_svg(p, cl, x, top, half=min(HW + 1.6, 11.5 / 2 - 0.85)) + head(x, ypos(p, cl, top))
            o += f'<circle cx="{x}" cy="{top + 4 * S + b + 2}" r="2.8" fill="{C}"/><text x="{x}" y="{top + 4 * S + b + 3.4}" text-anchor="middle" font-family="AH" font-weight="700" font-size="3.8" fill="#fff">{i + 1}</text>'
        cap = max(11.6, (12.5 if len(wk['new']) >= 3 else 15.5) - 1.2 * shrink)
        kw = min(cap, (W - sw - 8) / nkeys); kwid = kw * nkeys; kx = sw + 8 + ((W - sw - 8) - kwid) / 2; kh = round(max(2.8 if shrink >= 6 else 2.9, 3.6 - 0.2 * max(0, shrink - 2)) * kw, 1)
        kb, kh_, kw, keys = keyboard(lo, hi, [], w=kwid, kh=kh, mc=False)
        ky = 2
        hh = max(top + 4 * S + b + 6, ky + kh + 14)
    else:
        ga, gb = groom(); top = ga + 2; o, btop = grand_frame(top); step = (W - gen.CLW - 4.5) / n
        for i, p in enumerate(items):
            s_ = staff_of(p, rng.choice([T, B])); x = gen.CLW + 4.5 + step * (i + .5)
            o += gledger(p, s_, x, top, btop) + head(x, gpos(p, s_, top, btop))
            o += f'<circle cx="{x}" cy="3" r="2.8" fill="{C}"/><text x="{x}" y="4.4" text-anchor="middle" font-family="AH" font-weight="700" font-size="3.8" fill="#fff">{i + 1}</text>'
        kx = 0; kwid = W; kw = kwid / nkeys; kh = round(3.6 * kw, 1)
        kb, kh_, kw, keys = keyboard(lo, hi, [], w=kwid, kh=kh, mc=False)
        ky = btop + 4 * S + gb + 1.5
        hh = ky + kh + 14
    if 'C4' in keys:   # mark middle C so the child can find the place
        i = keys.index('C4'); kb += f'<text x="{i * kw + kw / 2}" y="{kh - 2.5}" text-anchor="middle" font-family="AH" font-weight="700" font-size="2.8" fill="{MUTE}">middle {name("C4")}</text>'
    blacks = any(gen.sign(p) in ('#', 'b') and white_of(p) == p for p in items)
    if blacks: ky += 12.5; hh += 12.5
    o += f'<g transform="translate({kx},{ky})">{kb}'
    for i, k in enumerate(keys):
        o += box(i * kw + kw / 2, kh + 2.5, w=min(10, kw - 1.6), h=10, txt=('1' if k == white_of(items[0]) else ''), hand=True)
    if blacks:   # a box over every black key
        F2S = {'Bb': 'A#', 'Eb': 'D#', 'Db': 'C#', 'Gb': 'F#', 'Ab': 'G#'}
        first = items[0]; fk = (F2S.get(first[:-1], first[:-1]) + first[-1]) if (gen.sign(first) in ('#', 'b') and white_of(first) == first) else None
        for i, k in enumerate(keys[:-1]):
            if k[0] in 'CDFGA':
                bk = k[0] + '#' + k[-1]
                o += box((i + 1) * kw, -12, w=min(10, kw * 0.9), h=10, txt=('1' if bk == fk else ''), hand=True)
    o += '</g>'
    return act(2, 'Which key?', "Find the key for each note. Write the note's number in the box under that key" + (" (over it, for a black key)" if blacks else "") + ". The first is done.", svg(W, hh, o), 2)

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
    cols = 2 if KX() > 12 else 3 if (any(gen.sign(q) for q in pool) or bool(gen.KEYSIG)) else 4; nrow = (len(pairs) + cols - 1) // cols; cw = (W - (cols - 1) * 4) / cols
    if cols == 2 and len(pairs) > 8: pairs = pairs[:6]
    elif cols == 2: pairs = pairs[:4]
    if len(pairs) > cols: pairs = pairs[:len(pairs) - len(pairs) % cols]   # full rows only
    ans['stepskip'][-1] = ans['stepskip'][-1][:len(pairs)]; nrow = (len(pairs) + cols - 1) // cols
    if grand:
        bh_ = 4 * S + 2 * S + 14; o = ''
    padp = pool + (['C4'] if not grand else [])
    o = ''; geo = []
    for (p, q, k_, d_) in pairs:
        st = (T if dnum(p) >= 28 and dnum(q) >= 28 else B if dnum(p) <= 28 and dnum(q) <= 28 else T) if grand else cl
        pp = [x for x in pool if (not grand) or staff_of(x, st) == st] + (['C4'] if grand else [])
        a, b = room(st, pp); geo.append((st, max(a, 9.0), max(b, 6.0)))
    A_ = max(g_[1] for g_ in geo) + (1.5 if gen.KEYSIG else 0) + (3 if any(gen.shown_acc(q) for q in pool) else 0); B_ = max(g_[2] for g_ in geo); boxh = A_ + 4 * S + B_ + 15
    for i, (p, q, k_, d_) in enumerate(pairs):
        st, a, b = geo[i]; a = A_
        cx0 = (i % cols) * (cw + 4); cy0 = (i // cols) * (boxh + 4)
        o += f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{boxh}" rx="2" fill="#fff" stroke="{PALE}" stroke-width="0.4"/>'
        top = cy0 + a
        o += mini_staff(cx0, cw, top, st)
        x1 = cx0 + 26 + KX() + (2.5 if gen.KEYSIG else 0) + (3 if gen.shown_acc(p) else 0); x2 = cx0 + cw - HW - 3.2   # the second note (and its ledger line) stays inside the box
        for x, pt in ((x1, p), (x2, q)): o += ledger_svg(pt, st, x, top) + head(x, ypos(pt, st, top))
        o += f'<text x="{cx0 + 2.5}" y="{cy0 + 4.5}" font-family="AH" font-weight="700" font-size="3.6" fill="{C}">{i + 1}</text>'
        o += circle_words(cx0 + cw / 2, cy0 + boxh - 8.5, ['step', 'skip'], k_ if i == 0 else None)
        o += circle_words(cx0 + cw / 2, cy0 + boxh - 2.6, ['up', 'down'], d_ if i == 0 else None)
    hh = nrow * (boxh + 4) - 4
    return act(label, 'Step or skip? Up or down?', 'Look at the two notes in each box. Circle step or skip, then up or down. The first is done.', svg(W, hh + 1, o), 2)

# ---------- word lists: words spelt only with notes the key signature leaves plain (story thread dropped, Sohyun 28 Nov 2026) ----------
STORY_DRAFT = True   # marks story lines as drafts until she approves the wording
STORY_USED = []
STORY_WORDS = ['BAG', 'EGG', 'FACE', 'CABBAGE', 'ACE', 'BEG', 'FAD', 'CAGE', 'BAGGAGE']
def draft_tag(): return f'<span style="font-size:6.5pt;font-weight:700;letter-spacing:.12em;color:{MUTE};border:.25mm solid {PALE};border-radius:1mm;padding:0 1mm;margin-left:2mm;vertical-align:middle">DRAFT</span>' if STORY_DRAFT else ''
def plain_pool(pool): return [q for q in pool if not gen.sign(q)]   # notes the key signature does not touch
def story_words(wk, pool):
    """The letter's words that this week's untouched notes can spell, sized like the old list so the page keeps its layout."""
    old = wk['words']; have = {q[0] for q in plain_pool(pool)}
    def rows(ws):
        lay = []
        for wd in ws:
            if lay and sum(len(x) + 3 for x in lay[-1]) + len(wd) + 3 <= 18: lay[-1].append(wd)
            else: lay.append([wd])
        return len(lay)
    late = BOOK > 2
    cand = [w_ for w_ in STORY_WORDS if set(w_) <= have and (w_ != 'BAGGAGE' or late)]
    n = len(old); rot = (BOOK * 10 + wk['w']) % max(1, len(cand)); cand = cand[rot:] + cand[:rot]
    import itertools
    best = None
    for combo in itertools.combinations(cand, min(n, len(cand))):
        if rows(list(combo)) > rows(old): continue
        sc = abs(sum(map(len, combo)) - sum(map(len, old))) + 3 * sum(STORY_USED.count(w_) for w_ in combo)
        if best is None or sc < best[0]: best = (sc, list(combo))
    ws = best[1] if best else []
    STORY_USED.extend(ws)
    for w_ in old:   # too few letter words in a small range: keep the old words to fill
        if len(ws) >= n: break
        if w_ not in ws and set(w_) <= have: ws.append(w_)
    return ws

def game(wk, rng, ans, key):
    cl = wk['cl']; pool = wk['pool']; grand = cl == G
    if wk['game'] == 'odd' or gen.NAMES != 'letters':
        gpool = pool if not grand else [p for p in pool if p != 'C4']
        per = 2 if (any(gen.sign(q) for q in pool) or bool(gen.KEYSIG)) else 3
        nsets = 4 if (per == 2 and (grand or any(ledgers(q, cl) for q in pool))) or FIT.get(key, 0) >= 4 else 6
        if FIT.get(key, 0) >= 5: nsets = per
        sets = []; posl = ([0, 1, 2] * 2)[:nsets]; rng.shuffle(posl)
        for i in range(nsets):
            hastwin = [p for p in gpool if any(q[:-1] == p[:-1] and q != p and (not grand or staff_of(q) == staff_of(p)) for q in gpool)]
            src = hastwin or gpool; same = src[(i * 2) % len(src)]   # a note in two octaves, so the pair reads by name, not by shape
            twin = [q for q in gpool if q[:-1] == same[:-1] and q != same and (not grand or staff_of(q) == staff_of(same))]
            near = [p for p in gpool if p[0] == same[0] and gen.sign(p).replace('n', '') != gen.sign(same).replace('n', '') and p[-1] == same[-1]]
            odd = rng.choice(near) if (near and i % 2 == 0) else rng.choice([p for p in gpool if p[:-1] != same[:-1] and (not grand or staff_of(p) == staff_of(same))] or [p for p in gpool if p[:-1] != same[:-1]])
            trio = [same, twin[0] if twin else same]; rng.shuffle(trio); trio.insert(posl[i], odd); sets.append(trio)
        ans['odd'] = [posl[i] + 1 for i in range(nsets)]
        cw = (W - 5 * (per - 1)) / per; o = ''
        for i, trio in enumerate(sets):
            st = cl if not grand else staff_of(trio[0])
            a, b = room(st, [x for x in pool if not grand or staff_of(x, st) == st] + (['C4'] if grand else [])); a = max(a, 9.0) + 2; b = max(b, 6.0) + 1; bh_ = a + 4 * S + b + 4
            cx0 = (i % per) * (cw + 5); cy0 = (i // per) * (bh_ + 6)
            o += f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{bh_}" rx="2" fill="#fff" stroke="{PALE}" stroke-width="0.4"/>'
            top = cy0 + a; o += mini_staff(cx0, cw, top, st)
            for j, p in enumerate(trio):
                x = cx0 + 30 + KX() + j * (cw - 38 - KX()) / 2 + (2.4 if gen.shown_acc(p) else 0)
                o += ledger_svg(p, st, x, top) + head(x, ypos(p, st, top))
            o += f'<text x="{cx0 + 3}" y="{cy0 + 5}" font-family="AH" font-weight="700" font-size="4" fill="{C}">{i + 1}</text>'
            if i == 0:
                k = posl[0]; x = cx0 + 30 + KX() + k * (cw - 38 - KX()) / 2 + (2.4 if gen.shown_acc(trio[k]) else 0)
                o += f'<ellipse cx="{x}" cy="{ypos(trio[k], st, top)}" rx="5.2" ry="4.4" fill="none" stroke="{C}" stroke-width="0.6"/>'
        return act(1, 'Odd one out', 'Two notes in each box have the same name. Circle the one that is different. The first is done.', svg(W, ((len(sets) + per - 1) // per) * (bh_ + 6) + 1, o), 2)
    words = story_words(wk, pool); ans['words'] = words; o = ''; y0 = 0; pool = plain_pool(pool)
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
                a, b = room(cl, pool); top = y0 + a
                o += staff_lines(cx0, cx0 + cw, top) + clef(cl, cx0 + 1, top)
                step = (cw - 17) / len(wd)
                for j, ch in enumerate(wd):
                    p = random.Random(sum(map(ord, wd)) + j).choice([q for q in pool if q[0] == ch]); x = cx0 + 15 + step * (j + .5)
                    o += ledger_svg(p, cl, x, top) + head(x, ypos(p, cl, top))
                    o += box(x, top + 4 * S + b + 2, w=min(10, step - 1.5), h=10, txt=(ch if k == 0 else ''), hand=True)
                rowh = max(rowh, a + 4 * S + b + 2 + 10 + 7)
            else:
                rr = random.Random(sum(map(ord, wd))); wp_ = write_pool(pool)
                picks = [rr.choice([q for q in wp_ if q[0] == ch]) for ch in wd]
                ds_ = [dnum(q) for q in picks]; ga = max(7.4, (max(ds_) - 38) * S / 2 + S / 2 + 1.5); gb = max(3.0, (18 - min(ds_)) * S / 2 + S / 2 + 1.5)
                top = y0 + ga; fr, btop = grand_frame(top, cx0, cx0 + cw); o += fr
                step = (cw - 21.5) / len(wd)
                for j, ch in enumerate(wd):
                    p = picks[j]
                    s_ = staff_of(p, rr.choice([T, B])); x = cx0 + 19.5 + step * (j + .5)
                    o += gledger(p, s_, x, top, btop) + head(x, gpos(p, s_, top, btop))
                    o += box(x, btop + 4 * S + gb, w=min(10, step - 1.5), h=10, txt=(ch if k == 0 else ''), hand=True)
                rowh = max(rowh, btop + 4 * S + gb + 10 + 6 - y0)
        y0 += rowh
    note = ''
    return act(1, 'Secret words', 'Each staff spells a word. Write the name under each note. If you get a real word, you got it right. The first is done.', svg(W, y0, o) + note, 2)

# ---------- week 10: the check-up ----------
def checkup(ANS):
    global GP, WK
    rng = random.Random(9010 + BOOK); pool = WEEKS[-1]['pool']; ans = ANS.setdefault(10, {}); GP = pool; WK = WEEKS[-1]; set_key(WK)
    cl = WK['cl']; one = cl != G
    KW = [w_ for w_ in WEEKS if 'key' in w_ and w_['cl'] != G and BOOK >= 6]   # the book's keys, one a row
    key = 'w10d1'; nr = rows_for(key, 5 if (one or KW) else 3)
    if KW:
        order = [KW[(i * 3) % len(KW)] for i in range(nr)]; rows = []; figs = ''
        for i, w_ in enumerate(order):
            set_key(w_); r = seq(w_['pool'], 10, rng, first=(w_['pool'][2] if i == 0 else None)); rows.append(r)
            figs += note_row(w_['cl'], r, 'name', i == 0, pad_pitches=w_['pool'], clef_room=(i == 0))[0]
        set_key(WK); one = True
    else:
        rows = [seq(pool, 10, rng, first=(pool[len(pool) // 2 + 1] if i == 0 else None)) for i in range(nr)]; st = [[either(p, rng) for p in r] for r in rows]
        if one: figs = ''.join(note_row(cl, r, 'name', i == 0, pad_pitches=pool, clef_room=(i == 0))[0] for i, r in enumerate(rows))
        else: figs = ''.join(grand_row(r, 'name', i == 0, staffs=s_, clef_room=(i == 0))[0] for i, (r, s_) in enumerate(zip(rows, st)))
    ans['name'] = rows; ans['name_st'] = (st if not one and not KW else None)
    page(key, 'Week 10', 'Week 10 · Check-up 1', 'Name every note', None,
         sact(1, 'Name the notes', 'Write the name of each note, with no help. Then mark it with the answers at the back: a point for each right name. The first is done.', figs, 2) + '<div class="timer"><b>My score</b><span><em>out of ' + str(nr * 10 - 1) + '</em> ______</span></div>')
    key = 'w10d2'; nr = rows_for(key, 5 if one else 3)
    if KW:
        order = [KW[(i * 3 + 1) % len(KW)] for i in range(nr)]; rows = []; figs = ''
        for i, w_ in enumerate(order):
            set_key(w_)
            WK = w_; GP = w_['pool']; wp = write_pool(w_['pool'], False); r = seq(wp, 8, rng, first=(wp[1] if i == 0 else None)); rows.append(r)
            figs += note_row(w_['cl'], r, 'draw', i == 0, pad_pitches=w_['pool'], bh=9, clef_room=(i == 0))[0]
        WK = WEEKS[-1]; GP = pool; set_key(WK); st = []
    else:
        wp = write_pool(pool, not one); rows = [seq(wp, 8, rng, first=(wp[1] if i == 0 else None)) for i in range(nr)]; st = [[either(p, rng) for p in r] for r in rows]
        if one: figs = ''.join(note_row(cl, r, 'draw', i == 0, pad_pitches=pool, bh=9, clef_room=(i == 0))[0] for i, r in enumerate(rows))
        else: figs = ''.join(grand_row(r, 'draw', i == 0, bh=9, staffs=s_, clef_room=(i == 0))[0] for i, (r, s_) in enumerate(zip(rows, st)))
    ans['write'] = rows; ans['write_st'] = st
    page(key, 'Week 10', 'Week 10 · Check-up 2', 'Draw every note', None,
         sact(1, 'Draw the notes', (f"Draw each note on the right staff; a small clef in the box shows which. Middle {name('C4')} may go on either. The first is done." if not one else ("Every staff has its own key signature: it makes the sharps or flats for you. Draw just the note. The first is done." if KW else "Draw each note on the staff. The key signature makes the sharps or flats for you. The first is done." if gen.KEYSIG else "Draw each note on the staff, with its ledger lines and signs. The first is done.")) + (' \u2191 and a number under a name: above the staff, with that many ledger lines; \u2193: below it.' if gen.CUE else ''), figs, 2) + '<div class="timer"><b>My score</b><span><em>out of ' + str(nr * 8 - 1) + '</em> ______</span></div>')
    key = 'w10d3'
    wk = dict(WEEKS[-1]); wk['w'] = 10
    body = which_key(wk, rng, ans).replace('<i>2</i>', '<i>1</i>') + (step_skip(wk, rng, ans, key, n=((6 if gen.KEYSIG else 4) if wk['cl'] == G else 6 if (any(gen.sign(q) for q in pool) or bool(gen.KEYSIG)) else 8) if FIT.get(key, 0) == 0 else (3 if (any(gen.sign(q) for q in pool) or bool(gen.KEYSIG)) else 4), label=2) if FIT.get(key, 0) < 2 else filler(wk, rng, ans, 2) if FIT.get(key, 0) == 2 else filler(wk, rng, ans, 2, say=True) if FIT.get(key, 0) == 3 else '<div class="grow"></div>')
    page(key, 'Week 10', 'Week 10 · Check-up 3', 'Keys, steps and skips' if 'Step or skip' in body else 'Find the keys', None, body)
    key = 'w10d4'
    tunes = ''.join(f'<span><i></i>{fill(wk_["tune"][0])}</span>' for wk_ in WEEKS)
    body = act(1, f'All {len(WEEKS)} tunes' if len(WEEKS) != 9 else 'All nine tunes', 'Play every tune of this term once a day, saying the names. Tick its circle when you can play it through without stopping.', f'<div class="plist">{tunes}</div>', 1)
    cert = (f'<div style="border:1.2mm double {N};border-radius:3mm;padding:8mm 10mm;text-align:center;margin-top:5mm">'
            f'<div style="font-size:8.5pt;font-weight:700;letter-spacing:.3em;color:{C}">THE PIANO BUTLER</div>'
            f'<div style="font-family:PF,serif;font-size:26pt;margin:2mm 0">Note Writer, Book {BOOK}</div>'
            f'<div style="font-size:12pt;line-height:1.6">This is to say that</div><div style="border-bottom:.4mm solid {N};width:110mm;height:12mm;margin:0 auto"></div>'
            f'<div style="font-size:12pt;line-height:1.6;margin-top:3mm">can {fill(META["cert"])}.</div>'
            f'<div style="display:flex;justify-content:space-around;margin-top:10mm;font-size:10pt"><span>Date <span style="display:inline-block;width:35mm;border-bottom:.3mm solid {N}"></span></span><span>Teacher <span style="display:inline-block;width:45mm;border-bottom:.3mm solid {N}"></span></span></div></div>')
    rec = ''.join(f'<div style="display:grid;grid-template-columns:22mm repeat(3,1fr);border-bottom:.3mm solid {PALE};padding:1.9mm 0;font-size:10.5pt;align-items:center"><b style="color:{C}">Week {i}</b><span>______ s</span><span>______ s</span><span>______ s</span></div>' for i in range(1, 10))
    rec = f'<div style="display:grid;grid-template-columns:22mm repeat(3,1fr);font-size:7.5pt;font-weight:700;letter-spacing:.12em;color:{MUTE}"><span></span><span>TODAY</span><span>TOMORROW</span><span>AT THE LESSON</span></div>' + rec
    body += act(2, 'My speed checks', 'Copy your times from each Game day page. Watch them get faster.', rec, 1)
    page(key, 'Week 10', 'Week 10 · The end of the term', 'Well done', None, body + '<div class="grow"></div>' + cert, foot=False)

# ---------- front and back ----------
def cover():
    lo_, hi_ = META['kb']; marks = sorted({p for wk_ in WEEKS for p in wk_['pool']}, key=dnum)
    nk = dnum(hi_) - dnum(lo_) + 1; kb, kh, kw, keys = keyboard(lo_, hi_, marks, w=150, kh=round(3.6 * 150 / nk, 1))
    PAGES.insert(0, ('cover', f'<section class="page" data-key="cover" style="background:{CR};justify-content:center;align-items:center;text-align:center">'
            f'<div style="font-size:9pt;font-weight:700;letter-spacing:.3em;color:{C}">THE PIANO BUTLER</div>'
            f'<div style="font-family:PF,serif;font-size:46pt;font-weight:700;line-height:1;margin:5mm 0 2mm">Note Writer</div>'
            f'<div style="font-family:PF,serif;font-size:22pt;color:{C};margin-bottom:8mm">Book {BOOK} · {fill(META["sub"])}</div>'
            f'<div style="font-size:12pt;max-width:135mm;line-height:1.45">Ten weeks, one page a day between lessons. {fill(META["blurb"])}</div>'
            f'<div style="margin-top:14mm">{svg(150, kh + 2, kb)}</div>'
            f'<div style="margin-top:16mm;font-size:10pt;color:{MUTE}">Term {BOOK} · Goes with the Piano Butler Workbook and the drills</div></section>'))
def howto():
    allrev = all(wk_.get('review') for wk_ in WEEKS)
    rows = [('Day 1', 'Warm up: steps and skips, then find the keys.' if allrev else 'Meet the notes: trace and draw the new ones, find their keys. (Review weeks: warm up.)'),
            ('Day 2', 'Name it: write the name under every note. Then say them aloud, fast, with a timer.'),
            ('Day 3', 'Write it: draw the notes from their names. Check by playing them.'),
            ('Day 4', 'Read it: steps and skips, and more names.'),
            ('Day 5', 'Play it: a real tune with only the notes you know. Name it, play it, sing it.'),
            ('Day 6', 'Game day: a game, then the speed check.'),
            ('Day 7', 'Review: the week on one page: names, notes to draw, the tune once more.')]
    t = ''.join(f'<div style="display:grid;grid-template-columns:20mm 1fr;gap:4mm;padding:2.2mm 0;border-bottom:.3mm solid {PALE};font-size:11pt"><b style="color:{C}">{a}</b><span>{b}</span></div>' for a, b in rows)
    body = (f'<p style="font-size:11.5pt;line-height:1.45;margin:1mm 0 2mm">One week is the time between two lessons: one page a day, and a review page on the seventh day. Bring the book to every lesson.</p>{t}'
            f'<p style="font-size:11pt;line-height:1.45;margin-top:3mm"><b>The first one is done</b> in red, so you can see what to do. <b>Stars</b> show how hard a task is. '
            f'Every page ends with <b>How did it feel?</b> Circle one; your teacher signs <b>Checked</b>. The answers are at the back.</p>')
    plan = ''.join(f'<div style="display:grid;grid-template-columns:14mm 1fr repeat(7,9mm);align-items:center;border-bottom:.3mm solid {PALE};padding:2.6mm 0;font-size:11pt"><b style="color:{C}">{wk_["w"]}</b><span>{fill(wk_["title"])}</span>' + ''.join(f'<span style="text-align:center;font-size:15pt;color:{PALE}">★</span>' for _ in range(7)) + '</div>' for wk_ in WEEKS)
    plan += f'<div style="display:grid;grid-template-columns:14mm 1fr repeat(7,9mm);align-items:center;padding:2.6mm 0;font-size:11pt"><b style="color:{C}">10</b><span>Check-up and certificate</span>' + ''.join(f'<span style="text-align:center;font-size:15pt;color:{PALE}">★</span>' for _ in range(4)) + '</div>'
    head_ = f'<div style="display:grid;grid-template-columns:14mm 1fr repeat(7,9mm);font-size:7.5pt;font-weight:700;letter-spacing:.12em;color:{MUTE};margin-top:3mm"><span>WEEK</span><span>MY PROGRESS: COLOUR A STAR FOR EACH DAY DONE</span>' + ''.join(f'<span style="text-align:center">{d}</span>' for d in range(1, 8)) + '</div>'
    PAGES.insert(1, ('howto', _page(RH, 'How to use this book', 'Start here', 'How to use this book', None, body + head_ + plan, '{PN}', False).replace('<section class="page">', '<section class="page" data-key="howto">')))

def lab(p, grand, s=None):
    if grand:
        dflt = B if dnum(p) < 28 else T; s = s or dflt
        if name(p) in dup_letters() or s != dflt:
            return name(p) + ('<span style="font-family:NM;color:#e4572e">\U0001D122</span>' if s == B else '<span style="font-family:NM;color:#e4572e">\U0001D11E</span>')
    return name(p)
def answers(ANS):
    cards = []
    def ln(lbl, rows, st=None, cue=False):
        out = f'<p style="margin:.6mm 0;font-size:9pt"><b>{lbl}</b></p>'
        for i, r in enumerate(rows):
            nm = ' '.join(name(p) + ('<sub style="font-size:6pt">b</sub>' if st and p == 'C4' and st[i][j] == B else '') for j, p in enumerate(r)) if False else ' '.join(name(p) for p in r)
            def cue_t(p, s_):
                s_ = s_ or (staff_of(p) if GR[0] else WK['cl']); n_ = len(ledgers(p, s_))
                return f'<span style="color:#e4572e;font-size:7pt;letter-spacing:0">{"\u2191" if dnum(p) > gen.BOTTOM[s_] + 4 else "\u2193"}{n_}</span>' if (cue and gen.CUE and n_) else ''
            nm = ' '.join(lab(p, GR[0], (st[i][j] if st and i < len(st) and j < len(st[i]) else None)) + cue_t(p, (st[i][j] if st and i < len(st) and j < len(st[i]) else None)) for j, p in enumerate(r))
            out += f'<p style="margin:0 0 0 3mm;font-size:9.5pt;letter-spacing:.14em;font-weight:700">{i + 1}: {nm}</p>'
        return out
    GR = [False]
    for wk in WEEKS + [dict(WEEKS[-1], w=10, title='Check-up')]:
        global GP, WK
        GR[0] = wk.get('cl') == G; GP = wk['pool']; WK = wk
        a = ANS[wk['w']]; t = f'<div class="card" style="margin:1.4mm 0;padding:1.6mm 3mm;break-inside:avoid"><b style="font-size:11pt">Week {wk["w"]} · {fill(wk["title"])}</b>'
        if 'keys' in a: t += f'<p style="margin:.6mm 0;font-size:9pt"><b>Which key</b> &nbsp; ' + ' · '.join(f"{i + 1} {lab(p, GR[0])}" for i, p in enumerate(a['keys'])) + '</p>'
        if 'stepskip' in a:
            for j, ss in enumerate(a['stepskip']): t += f'<p style="margin:.6mm 0;font-size:9pt"><b>Step or skip{" (Day 4)" if j and wk["w"] < 10 else ""}</b> &nbsp; ' + ' · '.join(f"{i + 1} {k} {d}" for i, (k, d) in enumerate(ss)) + '</p>'
        if 'name' in a: t += ln('Name it', a['name'], a.get('name_st')) + ('<p style="margin:.3mm 0;font-size:8pt;color:#6d6f9c">A small clef after a name shows its staff.</p>' if GR[0] else '')
        if 'write' in a: t += ln('Write it (the notes to draw)', a['write'], a.get('write_st'), cue=True)
        if 'name2' in a: t += ln('Name them again', a['name2'], a.get('name2_st'))
        if 'tune' in a: t += f'<p style="margin:.6mm 0;font-size:9pt"><b>Play it</b> &nbsp; <span style="letter-spacing:.1em;font-weight:700">' + ' '.join(name(p) for p in a['tune']) + '</span></p>'
        if 'odd' in a: t += f'<p style="margin:.6mm 0;font-size:9pt"><b>Odd one out</b> (from the left) &nbsp; ' + ' · '.join(f"{i + 1}: {k}" for i, k in enumerate(a['odd'])) + '</p>'
        if 'words' in a: t += f'<p style="margin:.6mm 0;font-size:9pt"><b>Secret words</b> &nbsp; ' + ', '.join(a['words']) + '</p>'
        if 'fill' in a: t += ln('Name them on one staff / say them aloud', a['fill'])
        if 'speed' in a: t += ln('Speed check', a['speed'], a.get('speed_st'))
        if 'r7n' in a: t += ln('Review: names', a['r7n'], a.get('r7n_st')) + ln('Review: notes to draw', a['r7w'], a.get('r7w_st'), cue=True)
        cards.append(t + '</div>')
    spans = []; i = 0
    while i < len(cards):
        n_ = 1 if FIT.get(f'ans{len(spans)}', 0) > 0 else 2; spans.append((i, i + n_)); i += n_
    for j_, (i, e_) in enumerate(spans):
        k = f'ans{j_}'; per = e_ - i
        PAGES.append((k, _page(RH, 'Answers', 'For the teacher or a grown-up', 'Answers', None, '<div style="columns:1">' + ''.join(cards[i:i + per]) + '</div>', '{PN}', False).replace('<section class="page">', f'<section class="page" data-key="{k}">')))

def build(out=None):
    out = out or f'book{BOOK}.html'
    PAGES.clear(); ANS = {}
    for wk in WEEKS: week_pages(wk, ANS)
    checkup(ANS); answers(ANS); cover(); howto()
    html = ''.join(h.replace('{PN}', str(i + 1)) for i, (k, h) in enumerate(PAGES))
    open(out, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS2}</style></head><body>{html}</body></html>')
    json.dump({str(k): v for k, v in ANS.items()}, open(f'book{BOOK}-answers.json', 'w'))
    return len(PAGES)

BOOK = int(sys.argv[sys.argv.index('--book') + 1]) if '--book' in sys.argv else 1
META = {}
if __name__ == '__main__':
    import books, keys, minors, further
    META = books.BOOKS[BOOK]; WEEKS = META['weeks'] if BOOK != 1 else WEEKS
    if BOOK == 1: META = dict(META, weeks=WEEKS)
    RH = f'The Piano Butler · Note Writer · Book {BOOK}'
    FIT = json.load(open(f'fit{BOOK}.json')) if os.path.exists(f'fit{BOOK}.json') else {}
    gen.CUE = bool(META.get('cue'))
    print('pages', build())
