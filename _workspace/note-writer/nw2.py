# The Piano Butler Note Writer, rebuilt: Book 2 "The whole staff" (21 Dec 2026; plan: claude/plan-note-writer-2026-12-19.md,
# DECIDED 21:14 and her 21:56 "letters only"). Built on nw1.py (Book 1, unchanged): nw1's page code is reused, and the parts
# that grow in Book 2 are replaced here: reading lines in five-finger positions, moves up to a 5th, dotted minims, quaver
# pairs and minim rests, "How far?" with the interval written in.
# python3 nw2.py  ->  nw2-letters.html, nw2-letters-answers.json, nw2-letters-lines.json
import sys, json, os, math, random, inspect
sys.argv = [sys.argv[0], '--names', 'letters', '--book', '2']
import nw1 as M
import gen, book
from gen import N, C, MUTE, PALE, S, W, HW, dnum, name, BOTTOM, ypos, staff_lines, clef, head, ledger_svg, box, svg, room, act
from book import T, B, G, sact, rows_for, grand_frame, staff_of, rest_svg, mini_staff

BOOKNO = 2
L7 = 'CDEFGAB'
def nat(lo, hi):
    a, b = dnum(lo), dnum(hi); return [L7[d % 7] + str(d // 7) for d in range(a, b + 1)]
def win(lo): return nat(lo, L7[(dnum(lo) + 4) % 7] + str((dnum(lo) + 4) // 7))   # five white keys from lo: one hand position
TRE2 = nat('C4', 'G5'); BAS2 = nat('F2', 'C4'); ALL2 = nat('F2', 'G5')
# rhythm values: 1, 2, 4, 'r' (crotchet rest) from Book 1; new: 3 dotted minim, 'qq' two quavers in one beat, 'r2' minim rest
RH1 = [1, 2, 4, 'r']
WEEKS = [
    dict(w=1, cl=T, pool=nat('C4', 'C5'), new=['A4', 'B4', 'C5'], title='Treble clef: {A}, {B}, {C}', rh=RH1 + [3], rnew=[3], ts=['3/4', '4/4'], iv='num', ivmax=3, ring=3,
         pos=[('R', 'F4'), ('R', 'E4'), ('R', 'D4')],
         remember='{A} sits in the second space. {B} sits on the middle line. {C} sits in the third space: treble {C}.',
         read='A dotted minim lasts three beats: a minim and its dot. It fills a bar of 3/4.',
         links='Handbook p. 24, Treble C · pp. 28-29, Reading the notes · p. 42, Dotted notes &nbsp;·&nbsp; Workbook pp. 14-15, 34-35'),
    dict(w=2, cl=T, pool=nat('C4', 'E5'), new=['D5', 'E5'], title='Treble clef: {D} and {E}', rh=RH1 + [3], ts=['4/4', '3/4'], iv='num', ivmax=4, ring=4,
         pos=[('R', 'A4'), ('R', 'G4')],
         ivcard='A new interval: the 4th. Count four notes, both ends: {G} {A} {B} {C}, so {G} up to {C} is a 4th.',
         remember='{D} sits on the fourth line. {E} sits in the top space.',
         read='A 4th: count four notes, both ends included.',
         links='Handbook pp. 35-36, Intervals &nbsp;·&nbsp; Workbook pp. 21-22'),
    dict(w=3, cl=T, pool=TRE2, new=['F5', 'G5'], title='Treble clef: {F} and {G}, every line and space', rh=RH1 + [3], ts=['3/4', '4/4'], iv='num', ivmax=4, ring=4,
         pos=[('R', 'C5'), ('R', 'B4'), ('R', 'C5')],
         remember='{F} sits on the top line; {G} sits just above it. Lines from the bottom: {E} {G} {B} {D} {F}, Every Good Boy Deserves Fun. Spaces: {F} {A} {C} {E}, they spell FACE.',
         read='Every line and space of the treble staff is in your hand now: read from a note you know.',
         links='Handbook pp. 28-29, Reading the notes &nbsp;·&nbsp; Workbook pp. 14-15'),
    dict(w=4, cl=B, pool=nat('C3', 'C4'), new=['E3', 'D3', 'C3'], title='Bass clef: {E}, {D}, {C}', rh=RH1 + [3, 'qq'], rnew=['qq'], ts=['4/4', '3/4'], iv='num', ivmax=4, ring=4,
         pos=[('L', 'C3'), ('L', 'D3'), ('L', 'C3')],
         remember='{E} sits in the third space. {D} sits on the middle line. {C} sits in the second space: bass {C}.',
         read='Two quavers share one beat: count them 1 + (say "and" for the +).',
         links='Handbook p. 24, Bass C · p. 40, Notes (quavers) &nbsp;·&nbsp; Workbook pp. 31-32'),
    dict(w=5, cl=B, pool=nat('G2', 'C4'), new=['B2', 'A2', 'G2'], title='Bass clef: {B}, {A}, {G}', rh=RH1 + [3, 'qq'], ts=['3/4', '4/4'], iv='num', ivmax=5, ring=5,
         pos=[('L', 'G2'), ('L', 'A2'), ('L', 'G2')],
         ivcard='A new interval: the 5th. Count five notes, both ends: {G} {A} {B} {C} {D}, so {G} up to {D} is a 5th.',
         remember='{B} sits on the second line. {A} sits in the bottom space. {G} sits on the bottom line.',
         read='A 5th: count five notes, both ends included. In a five-finger position it is thumb to little finger.',
         links='Handbook pp. 35-36, Intervals &nbsp;·&nbsp; Workbook pp. 21-22'),
    dict(w=6, cl=B, pool=BAS2, new=['F2'], title='Bass clef: {F}, every line and space', rh=RH1 + [3, 'qq', 'r2'], rnew=['r2'], ts=['4/4', '3/4'], iv='num', ivmax=5, ring=5,
         pos=[('L', 'F2'), ('L', 'C3'), ('L', 'G2')],
         remember='Low {F} sits in the space under the bass staff. Lines from the bottom: {G} {B} {D} {F} {A}, Great Big Dragons Fly Away. Spaces: {A} {C} {E} {G}, All Cows Eat Grass.',
         read='A minim rest is two beats of silence. It sits on the middle line.',
         links='Handbook pp. 28-29, Reading the notes · p. 41, Rests &nbsp;·&nbsp; Workbook pp. 14-15, 33'),
    dict(w=7, cl=G, pool=ALL2, new=[], review=True, title='Both staves: notes you always know', rh=RH1 + [3, 'qq', 'r2'], ts=['4/4', '3/4'], iv='num', ivmax=5, ring=5,
         pos=[('LR', 'C3', 'C4'), ('LR', 'F3', 'C4')],
         remember='Start from a note you know: bass {F}, middle {C} or treble {G}, then treble {C} and bass {C}.',
         read='Both hands share the line: the bass staff is the left hand, the treble staff the right.',
         links='Handbook p. 24, The eight Cs · p. 28, Reading the notes &nbsp;·&nbsp; Workbook pp. 9, 14-15'),
    dict(w=8, cl=G, pool=ALL2, new=[], review=True, title='Both staves: write them', rh=RH1 + [3, 'qq', 'r2'], ts=['3/4', '4/4'], iv='num', ivmax=5, ring=5,
         pos=[('LR', 'F3', 'G4'), ('LR', 'C3', 'C4')],
         remember='Count the lines and spaces from the clef note: the treble clef curls round {G}, the bass clef\'s dots hug {F}.',
         read='Look at the clef before you play: it tells you which hand.',
         links='Handbook pp. 25-27, The staff, the clefs and the keyboard &nbsp;·&nbsp; Workbook pp. 10-13'),
    dict(w=9, cl=G, pool=ALL2, new=[], review=True, title='Both staves: 2nds to 5ths', rh=RH1 + [3, 'qq', 'r2'], ts=['4/4', '3/4'], iv='num', ivmax=5, ring=5,
         pos=[('LR', 'C3', 'C4'), ('LR', 'F3', 'G4')],
         remember='Line to line or space to space: a 3rd or a 5th. Line to space or space to line: a 2nd or a 4th.',
         read='Ring the 5ths first, then play slowly.',
         links='Handbook pp. 35-36, Intervals &nbsp;·&nbsp; Workbook pp. 21-22'),
    dict(w=10, cl=G, pool=ALL2, new=[], review=True, title='Both staves: every line and space', rh=RH1 + [3, 'qq', 'r2'], ts=['3/4', '4/4'], iv='num', ivmax=5, ring=5,
         pos=[('LR', 'F3', 'G4'), ('LR', 'C3', 'C4'), ('LR', 'F3', 'C4')],
         remember='Every line and every space of both staves, from low {F} to high {G}: name it, write it, play it.',
         read='Count the rests as carefully as the notes.',
         links='Handbook pp. 24-29 (Pitch 2-5) · pp. 40-42, Notes, rests, dotted notes &nbsp;·&nbsp; Workbook p. 25'),
    dict(w=11, cl=G, pool=ALL2, new=[], review=True, holiday=True, title='Review week 1', rh=RH1 + [3, 'qq', 'r2'], ts=['4/4', '3/4'], iv='num', ivmax=5, ring=5,
         pos=[('LR', 'C3', 'C4'), ('LR', 'F3', 'G4')],
         remember='No new notes this week: a little reading, a little writing, a new line to play.', read='',
         links='Handbook pp. 24-29 and 35-36 &nbsp;·&nbsp; Workbook p. 25. If you missed a week, do it now instead.'),
    dict(w=12, cl=G, pool=ALL2, new=[], review=True, holiday=True, title='Review week 2', rh=RH1 + [3, 'qq', 'r2'], ts=['3/4', '4/4'], iv='num', ivmax=5, ring=5,
         pos=[('LR', 'F3', 'C4'), ('LR', 'C3', 'C4')],
         remember='No new notes this week: a little reading, a little writing, a new line to play.', read='',
         links='Handbook pp. 24-29 and 35-36 &nbsp;·&nbsp; Workbook p. 25. If you missed a week, do it now instead.'),
]
for wk in WEEKS: wk.setdefault('game', 'odd'); wk.setdefault('review', not wk['new']); wk.setdefault('fingers', None); wk.setdefault('hand', '')
META = dict(sub='The whole staff', kb=('F2', 'G5'))
M.WEEKS = WEEKS; book.WEEKS = WEEKS; M.META = META; book.META = META; M.ALL = ALL2
M.BOOKNO = BOOKNO; book.BOOK = BOOKNO
M.RH = RH = 'The Piano Butler · Note Writer · Book 2'; book.RH = RH
FITF = 'nw2-letters-fit.json'
M.FIT = FIT = json.load(open(FITF)) if os.path.exists(FITF) else {}
book.FIT = FIT
NUM = {1: '2nd', 2: '3rd', 3: '4th', 4: '5th'}
RING = {3: '3rd', 4: '4th', 5: '5th'}

# ---------- reading lines ----------
def bar_shapes(beats, vals, last=False):
    sh = {4: [[1, 1, 1, 1], [1, 1, 2], [2, 1, 1], [1, 2, 1], [2, 2], [4], [1, 1, 1, 'r'], [1, 'r', 1, 1], [2, 1, 'r'], [1, 1, 'r', 1],
              [3, 1], [1, 3], [1, 'qq', 1, 1], ['qq', 1, 2], [1, 1, 'qq', 1], ['qq', 'qq', 2], [2, 'qq', 1], [2, 'r2'], ['qq', 1, 1, 1], [1, 1, 'r2'], ['r2', 2]],
          3: [[1, 1, 1], [2, 1], [1, 2], [1, 1, 'r'], [2, 'r'], [1, 'r', 1], [3], ['qq', 1, 1], [1, 'qq', 1], [2, 'qq'], ['qq', 2], [1, 'r2']]}[beats]
    ok = [s for s in sh if all(v in vals for v in s)]
    if last: ok = [s for s in ok if s[-1] in (2, 3, 4) and 'r' not in s and 'r2' not in s]
    return ok
def line_pool(wk, i):
    p = wk['pos'][i % len(wk['pos'])]
    if p[0] == 'LR': ps = sorted(set(win(p[1]) + win(p[2])), key=dnum)
    else: ps = win(p[1])
    assert all(q in wk['pool'] for q in ps), (wk['w'], p)
    return p, ps
CNAME = {'C3': 'bass C', 'C4': 'middle C', 'C5': 'treble C'}
def pos_text(p):
    def nm(q): return CNAME.get(q, name(q))
    def one(hand, lo):
        w_ = win(lo); ns = ' '.join(name(q) for q in w_)
        if hand == 'R': return f'right hand, thumb on {nm(lo)} ({ns} = 1 2 3 4 5)'
        return f'left hand, little finger on {nm(lo)} ({ns} = 5 4 3 2 1)'
    if p[0] == 'LR': return one('L', p[1]) + '; ' + one('R', p[2])
    return one(p[0], p[1])
def make_line(wk, rng, nbars, ts, prev_lines, i):
    p, pool = line_pool(wk, i)
    lo = pool[0]; homes = [lo] if p[0] != 'LR' else [p[1], p[2]]
    if p[0] in ('R', 'L'): homes = [win(p[1])[0], win(p[1])[2], win(p[1])[4]]
    beats = int(ts.split('/')[0]); vals = set(wk['rh']); mx = wk['ivmax'] - 1; ring = wk['ring'] - 1
    for _ in range(40000):
        shapes = [rng.choice(bar_shapes(beats, vals)) for _ in range(nbars - 1)] + [rng.choice(bar_shapes(beats, vals, last=True))]
        if sum(s.count('r') + s.count('r2') for s in shapes) > 1: continue
        if 'qq' in vals and sum(s.count('qq') for s in shapes) == 0 and rng.random() < .7: continue
        if 3 in vals and not any(3 in s for s in shapes) and rng.random() < .5: continue
        if any(not any(v in s for s in shapes) for v in wk.get('rnew', [])): continue
        if shapes[0][0] in ('r', 'r2'): continue
        vs = [v for s in shapes for v in s]
        n = sum(2 if v == 'qq' else 0 if v in ('r', 'r2') else 1 for v in vs)
        ps = [rng.choice(pool)]; ok = True
        for _k in range(n - 1):
            cur = dnum(ps[-1]); opts = []
            for d, wt in ((1, 4), (-1, 4), (2, 3), (-2, 3), (3, 2.2), (-3, 2.2), (4, 1.6), (-4, 1.6), (0, 1.2)):
                if abs(d) > mx: continue
                m_ = [q for q in pool if dnum(q) == cur + d]
                if not m_: continue
                if d == 0 and len(ps) >= 2 and ps[-2] == ps[-1]: continue
                opts += [m_[0]] * int(wt * 10)
            if not opts: ok = False; break
            ps.append(rng.choice(opts))
        if not ok or ps[-1] not in homes: continue
        mv = [dnum(b) - dnum(a) for a, b in zip(ps, ps[1:])]
        if sum(1 for m in mv if abs(m) == ring) < 2 or sum(1 for m in mv if abs(m) == 1) < 3: continue
        if wk['cl'] == G and not (any(dnum(q) < 28 for q in ps) and any(dnum(q) > 28 for q in ps)): continue
        nw_ = [q for q in wk['new'] if q in pool]
        if nw_ and not any(q in ps for q in nw_): continue   # a line in a window with a new note uses it
        if M.known_match(ps): continue
        if any(ps == q['notes'] for q in prev_lines): continue
        it = iter(ps); bars = []; bad = False
        for s in shapes:
            bar = []
            for v in s:
                if v == 'r': bar.append(('r', 1))
                elif v == 'r2': bar.append(('r', 2))
                elif v == 'qq':
                    a_, b_ = next(it), next(it)
                    if abs(dnum(a_) - dnum(b_)) > 2: bad = True   # a quaver pair moves a 3rd at most
                    if wk['cl'] == G and ((dnum(a_) >= 28) != (dnum(b_) >= 28) or 'C4' in (a_, b_)): bad = True   # a beamed pair stays on one staff
                    bar += [(a_, .5), (b_, .5)]
                else: bar.append((next(it), v))
            bars.append(bar)
        if bad: continue
        return bars, p
    raise SystemExit(f'no line for week {wk["w"]} line {i + 1}')

def rline(bars, ts, mode, tsig=True, final=True, bh=10.0, done=False, ring=3, hpos=None):
    """A reading line as in nw1.rline, plus dotted minims, beamed quaver pairs and minim rests; the first ring-interval is ringed when done."""
    rx = 1.18 * S / 2
    allp = [p for bar in bars for p, d in bar if p != 'r']
    if mode == G:
        ds_ = [dnum(p) for p in allp]; ga = max(7.4, (max(ds_) - 38) * S / 2 + S / 2 + 1.5); gb = max(3.0, (18 - min(ds_)) * S / 2 + S / 2 + 3.5)
        lowbass = [ypos(p, B, 0) for p in allp if dnum(p) < 28 and dnum(p) >= BOTTOM[B] + 4]
        top = ga + 2; o, btop = grand_frame(top)
        by = max(btop + 4 * S + gb, (btop + max(lowbass) + 3.5 * S + 2) if lowbass else 0) + 1.5
    else:
        a, b = room(mode, allp); top = a + 2; btop = None
        o = staff_lines(0, W, top) + clef(mode, 1.5, top)
        mid = BOTTOM[mode] + 4; ys = [ypos(p, mode, top) for p in allp]
        need_b = max([y + 3.5 * S - (top + 4 * S) + 1.5 for p, y in zip(allp, ys) if dnum(p) >= mid] + [b])
        need_a = max([top - (y - 3.5 * S) + 1.5 for p, y in zip(allp, ys) if dnum(p) < mid] + [0])
        if need_a > top: d_ = need_a - top; o = f'<g transform="translate(0,{d_})">' + o + '</g>'; top += d_
        by = top + 4 * S + need_b + 1
    h = by + bh + 1.5
    tx = gen.CLW + (9.5 if mode == G else 5.5 if mode == B else 3.0)
    if tsig:
        t1, t2 = ts.split('/')
        for tt in ([top] + ([btop] if btop else [])):
            for dg, mid_ in ((t1, tt + S), (t2, tt + 3 * S)):   # each digit fills two spaces: baseline on the middle / bottom line (Playfair digits are 0.72 em)
                o += f'<text x="{tx + 2.6}" y="{mid_ + 0.98 * S}" text-anchor="middle" font-family="PF" font-weight="700" font-size="{2.75 * S}" style="font-variant-numeric:lining-nums" fill="{N}">{dg}</text>'
    x0 = tx + (8.5 if tsig else 0); bws = [1 + 1.4 * len(b_) for b_ in bars]; BW = [(W - x0) * v / sum(bws) for v in bws]
    ylo = top; yhi = (btop if btop else top) + 4 * S
    cur_st = T; geo = []; boxes = []; ylow = [0]
    for bi, bar in enumerate(bars):
        bx = x0 + sum(BW[:bi]); bw = BW[bi]
        wts = [0.75 + 0.5 * min(d, 2) for _, d in bar]; tw = sum(wts); acc = 0.0; pos = 0.0; hd = []
        for j, (p, d) in enumerate(bar):
            x = bx + 2.5 + (bw - 5.5) * (acc + wts[j] * 0.42) / tw; acc += wts[j]
            if p == 'r':
                st = cur_st if mode == G else mode; tt = top if (mode != G or st == T) else btop
                o += rest_svg(x, tt, d); geo.append(None); pos += d; continue
            if mode == G and p == 'C4' and hpos and hpos[0] == 'LR':
                inL, inR = p in win(hpos[1]), p in win(hpos[2])
                st = B if inL and not inR else T if inR and not inL else cur_st
            else: st = (cur_st if p == 'C4' else staff_of(p)) if mode == G else mode
            if mode == G: cur_st = st
            stop = top if (mode != G or st == T) else btop
            y = ypos(p, st, stop); up = dnum(p) < BOTTOM[st] + 4
            o += ledger_svg(p, st, x, stop, half=rx + 1.4)
            o += head(x, y, 'half' if 2 <= d < 4 else ('whole' if d >= 4 else 'filled'))
            if d == 3:
                dy = y if (dnum(p) - BOTTOM[st]) % 2 else y - S / 2
                o += f'<circle cx="{x + rx + 1.6}" cy="{dy}" r="0.6" fill="{N}"/>'
            hd.append(dict(x=x, y=y, d=d, up=up, pos=pos, p=p, st=st, stop=stop))
            slot = (bw - 5.5) * wts[j] / tw
            boxes.append((x, min(bh, slot - 1.6), name(p) if done and not any(geo) else ''))
            geo.append((x, y, st, stop, p)); pos += d
        # stems; a quaver pair inside one beat is beamed, its stems one way
        k = 0
        while k < len(hd):
            h1 = hd[k]
            if h1['d'] == .5 and k + 1 < len(hd) and hd[k + 1]['d'] == .5 and int(h1['pos']) == int(hd[k + 1]['pos']) and hd[k + 1]['st'] == h1['st']:
                h2 = hd[k + 1]; up = (dnum(h1['p']) + dnum(h2['p'])) / 2 < BOTTOM[h1['st']] + 4; ym = h1['stop'] + 2 * S
                if up: e = min(min(h1['y'], h2['y']) - 3.5 * S, ym); s1, s2 = h1['x'] + rx - .25, h2['x'] + rx - .25
                else: e = max(max(h1['y'], h2['y']) + 3.5 * S, ym); s1, s2 = h1['x'] - rx + .25, h2['x'] - rx + .25
                ylow.append(e + S * 0.5)
                o += f'<line x1="{s1}" x2="{s1}" y1="{h1["y"]}" y2="{e}" stroke="{N}" stroke-width="0.32"/><line x1="{s2}" x2="{s2}" y1="{h2["y"]}" y2="{e}" stroke="{N}" stroke-width="0.32"/>'
                o += f'<line x1="{s1}" x2="{s2}" y1="{e}" y2="{e}" stroke="{N}" stroke-width="{S * 0.5}"/>'
                k += 2; continue
            if h1['d'] < 4:
                sx = h1['x'] + rx - .25 if h1['up'] else h1['x'] - rx + .25; ym = h1['stop'] + 2 * S
                e = min(h1['y'] - 3.5 * S, ym) if h1['up'] else max(h1['y'] + 3.5 * S, ym)
                ylow.append(e)
                o += f'<line x1="{sx}" x2="{sx}" y1="{h1["y"]}" y2="{e}" stroke="{N}" stroke-width="0.32"/>'
            k += 1
        last = bi == len(bars) - 1 and final
        xb = bx + bw - (2.0 if last else 0)
        o += f'<line x1="{xb}" x2="{xb}" y1="{ylo}" y2="{yhi}" stroke="{N}" stroke-width="0.32"/>'
        if last: o += f'<line x1="{W - 0.6}" x2="{W - 0.6}" y1="{ylo}" y2="{yhi}" stroke="{N}" stroke-width="1.2"/>'
    by = max(by, max(ylow) + 2.0); h = by + bh + 1.5
    for x, bw_, t in boxes: o += box(x, by, h=bh, w=bw_, txt=t, hand=True)
    if done:
        gs = [g for g in geo if g]
        for g1, g2 in zip(gs, gs[1:]):
            if abs(dnum(g1[4]) - dnum(g2[4])) == ring - 1:
                cx, cy = (g1[0] + g2[0]) / 2, (g1[1] + g2[1]) / 2; L_ = math.hypot(g2[0] - g1[0], g2[1] - g1[1]); ang = math.degrees(math.atan2(g2[1] - g1[1], g2[0] - g1[0]))
                o += f'<ellipse cx="{cx}" cy="{cy}" rx="{L_ / 2 + 4.6}" ry="4.2" transform="rotate({ang} {cx} {cy})" fill="none" stroke="{C}" stroke-width="0.6"/>'
                break
    return svg(W, h, o), h

def read_play(wk, rng, ans, key, kick, nlines_default=3, title=''):
    w = wk['w']; mode = wk['cl']; nl = rows_for(key, 2 if mode == G else nlines_default, 1)
    prev = [q for v in M.LINES.values() for q in v]
    out = []; body = ''; what = RING[wk['ring']]; plays = []
    for i in range(nl):
        ts = wk['ts'][i % len(wk['ts'])]
        bars, p = make_line(wk, rng, 4, ts, prev + out, i)
        ns = [q for bar in bars for q, d in bar if q != 'r']; mv = [dnum(b) - dnum(a) for a, b in zip(ns, ns[1:])]
        nr_ = sum(1 for m in mv if abs(m) == wk['ring'] - 1)
        out.append(dict(ts=ts, bars=bars, notes=ns, skips=nr_, pos=list(p)))
        fig = rline(bars, ts, mode, done=(i == 0), ring=wk['ring'], bh=(8.5 if mode == G else 10.0), hpos=p)[0]
        beats = ts.split('/')[0]; qq_ = any(d == .5 for bar in bars for _, d in bar)
        cnt = (' + '.join(str(k) for k in range(1, int(beats) + 1)) + ' +') if qq_ else ' '.join(str(k) for k in range(1, int(beats) + 1))
        hp = f' <b>Hands:</b> {pos_text(p)}.'
        how = (f'<b>1.</b> Clap the rhythm and count {cnt} in every bar. <b>2.</b> Ring every {what}: there {"is" if nr_ == 1 else "are"} {nr_}. '
               f'<b>3.</b> Write the names in the boxes. <b>4.</b> Play it slowly, eyes on the page. The first name and {what} are done.' if i == 0 else
               f'Clap and count {cnt}, ring every {what} (there {"is" if nr_ == 1 else "are"} {nr_}), write the names, play.') + hp
        body += '<div class="grow"></div>' if i else ''   # spare room shared between the lines (no day ticks since 21 Dec)
        body += act(i + 1, f'Line {i + 1} · {ts} time', how, fig, 2 if i == 0 else 3)
        plays.append(f'<b>Line {i + 1}:</b> {pos_text(p)}')
    M.LINES[w] = M.LINES.get(w, []) + out; ans['lines'] = [dict(ts=o_['ts'], notes=o_['notes'], skips=o_['skips']) for o_ in out]
    # no day ticks under the lines (her 21 Dec 22:26)
    return body

# ---------- How far? ----------
def pair_pool(wk, st):
    return [p for p in wk['pool'] if wk['cl'] != G or (st == T and dnum(p) >= 28) or (st == B and dnum(p) <= 28)]
def pairs_page_act(wk, rng, ans, n, label=1):
    """Two notes in each box: write the interval (2nd to the week's largest). The first is done."""
    mx = wk['ivmax'] - 1; cols = 3; n = 6; pairs = []
    gaps = ([g for g in range(1, mx + 1)] * 4)[:n]; rng.shuffle(gaps); dirs = ([1, -1] * n)[:n]; rng.shuffle(dirs)
    for i, (g, s) in enumerate(zip(gaps, dirs)):
        st = wk['cl'] if wk['cl'] != G else (T if i % 2 == 0 else B)
        pp = pair_pool(wk, st); c = [p for p in pp if any(dnum(q) - dnum(p) == g * s for q in pp)]
        p = rng.choice(c); q = next(q for q in pp if dnum(q) - dnum(p) == g * s); pairs.append((st, p, q, g))
    ans.setdefault('ivs', []).append([NUM[g] for _, _, _, g in pairs])
    cw = (W - 4 * (cols - 1)) / cols
    geo = []
    for st, p, q, g in pairs:
        a, b = room(st, pair_pool(wk, st)); geo.append((max(a, 9.0), max(b, 6.0)))
    A_ = max(a for a, b in geo); B_ = max(b for a, b in geo); bh = A_ + 4 * S + B_ + 13; o = ''
    for i, (st, p, q, g) in enumerate(pairs):
        x0 = (i % cols) * (cw + 4); y0 = (i // cols) * (bh + 4); top = y0 + A_
        o += f'<rect x="{x0}" y="{y0}" width="{cw}" height="{bh}" rx="2" fill="#fff" stroke="{PALE}" stroke-width="0.4"/>'
        o += f'<text x="{x0 + 2.5}" y="{y0 + 4.5}" font-family="AH" font-weight="700" font-size="3.6" fill="{C}">{i + 1}</text>'
        o += mini_staff(x0, cw, top, st)
        for x, nn in ((x0 + cw * 0.56, p), (x0 + cw - 10, q)): o += ledger_svg(nn, st, x, top) + head(x, ypos(nn, st, top))
        o += box(x0 + cw / 2, y0 + bh - 11.5, w=20, h=9.5, txt=(NUM[g] if i == 0 else ''), hand=True)
    rows = (len(pairs) + cols - 1) // cols
    return act(label, 'Which interval?', 'Count the first note as 1, then every line and space up or down to the second note. Write ' + ', '.join(NUM[g] for g in range(1, mx)) + f' or {NUM[mx]}. The first is done.', svg(W, rows * (bh + 4) - 3, o), 2)
def draw_second(wk, rng, ans, rows=2, label=2):
    mx = wk['ivmax'] - 1
    st_rows = ([wk['cl']] * rows) if wk['cl'] != G else [T, B][:rows]
    figs = ''; res_all = []
    for r, st in enumerate(st_rows):
        pool = pair_pool(wk, st); items = []
        kinds = [(g, s) for g in range(1, mx + 1) for s in (1, -1)] * 2; rng.shuffle(kinds)
        kinds.sort(key=lambda k: -k[0] if k[0] >= mx - 1 and r == 0 else 0)   # the week's largest intervals come first
        rng.shuffle(kinds)
        for g, s in kinds:
            cands = [p for p in pool if any(dnum(q) - dnum(p) == g * s for q in pool) and not (items and items[-1][0] == p)]
            if not cands: continue
            p = rng.choice(cands); items.append((p, g, s))
            if len(items) == 6: break
        res = [next(q for q in pool if dnum(q) - dnum(p) == g * s) for p, g, s in items]; res_all.append(res)
        aa, bb = room(st, pool + res); top = aa; step = (W - gen.CLW) / 6; h = aa + 4 * S + bb + 8.5
        o = staff_lines(0, W, top) + clef(st, 1.5, top)
        for i, (p, g, s) in enumerate(items):
            xl = gen.CLW + step * i; xa = xl + step * .3; xb = xl + step * .72
            o += f'<line x1="{xl + step - .2}" x2="{xl + step - .2}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="0.3"/>'
            o += ledger_svg(p, st, xa, top) + head(xa, ypos(p, st, top))
            if r == i == 0: o += ledger_svg(res[0], st, xb, top, col=C) + head(xb, ypos(res[0], st, top), col=C)
            o += f'<text x="{xl + step / 2}" y="{top + 4 * S + bb + 6}" text-anchor="middle" font-family="AH" font-weight="700" font-size="4.4" fill="{N}">{NUM[g]} {"up" if s > 0 else "down"}</text>'
        figs += svg(W, h, o)
    ans['second'] = res_all
    how = 'Read the interval under the bar. Count the first note as 1 and draw the second note. The first is done.'
    if wk['cl'] == G: how += ' Top row: treble staff. Bottom row: bass staff.'
    return sact(label, 'Draw the second note', how, figs, 2)

_filler = book.filler
def filler(wk, rng, ans, label, say=False):   # "Say them aloud" has no boxes, so nothing goes into the answers
    h = _filler(wk, rng, ans, label, say)
    if say: ans['fill'].pop()
    if say and not ans['fill']: del ans['fill']
    return h
book.filler = filler; M.filler = filler
M.read_play = read_play; M.pairs_page_act = pairs_page_act; M.draw_second = draw_second; M.rline = rline

# ---------- nw1's week, cover, how-to, certificate and answers with Book 2's words ----------
def patch(fn, reps):
    src = inspect.getsource(fn)
    for a, b in reps:
        assert src.count(a) >= 1, (fn.__name__, a[:50]); src = src.replace(a, b)
    exec(src, M.__dict__)
patch(M.week_pages, [
    ("for i, p in enumerate(new))", "for i, p in enumerate(new * (2 if len(new) == 1 else 1)))"),
    ("    if wk.get('ivnew'):\n        body = f'<div class=\"card\" style=\"margin:1mm 0 1mm;font-size:10.5pt\"><b style=\"color:{C}\">New words this week.</b> A step is a 2nd. A skip is a 3rd. Count the first note as 1: {name(\"F3\")} {name(\"G3\")} is 1 2, a 2nd; {name(\"F3\")} {name(\"G3\")} {name(\"A3\")} is 1 2 3, so {name(\"F3\")} up to {name(\"A3\")} is a 3rd.</div>' + body\n",
     "    if wk.get('ivcard'):\n        body = f'<div class=\"card\" style=\"margin:1mm 0 1mm;font-size:10.5pt\"><b style=\"color:{C}\">New this week.</b> {fill(wk[\"ivcard\"])}</div>' + body\n"),
    ("    ttl = 'Steps and skips' if wk['iv'] == 'ss' else '2nds and 3rds'", "    ttl = {3: '2nds and 3rds', 4: '2nds, 3rds and 4ths', 5: '2nds to 5ths'}[wk['ivmax']]"),
    ("        page(key, rhR, kick('How far?'), '2nds and 3rds', None, body)", "        page(key, rhR, kick('How far?'), {3: '2nds and 3rds', 4: '2nds, 3rds and 4ths', 5: '2nds to 5ths'}[wk['ivmax']], None, body)"),
    ("    rem = {1: 'A crotchet lasts one beat; a minim lasts two.', 2: 'A semibreve lasts four beats: a whole bar of 4/4.', 3: 'A crotchet rest is one beat of silence: count it, do not play it.',\n           8: 'In 3/4 time each bar has three beats: count 1 2 3.'}.get(w, 'You have not heard this line before, so let the notes tell you.')",
     "    rem = wk.get('read') or 'You have not heard this line before, so let the notes tell you.'"),
    ("mt = 'Meet the notes again' if not grand or w > 7 else 'Meet the grand staff'", "mt = 'Meet the notes again'"),
])
patch(M.cover, [
    ("Book 1 · {fill(META[\"sub\"])}", "Book 2 · {fill(META[\"sub\"])}"),
    ("f'Nine notes, from {name(\"F3\")} below middle {name(\"C4\")} to {name(\"G4\")} above it, on both staves; steps and skips, 2nds and 3rds; a new line to read every week.</div>'",
     "f'Every line and space of both staves, from low {name(\"F2\")} to high {name(\"G5\")}; 2nds to 5ths; dotted minims, quavers and minim rests; new lines to read every week.</div>'"),
])
patch(M.howto, [
    ("('Page 4', 'How far? Steps and skips, later called 2nds and 3rds: circle them, then draw the second note.')", "('Page 4', 'How far? Write the interval, 2nd to 5th, then draw the second note.')"),
    ("Clap it, find the skips, name it, play it.", "Clap it, find the intervals, name it, play it in the hand position shown."),
])
patch(M.certificate, [
    ("Book 1 done", "Book 2 done"),
    ("can read and write every note from {name(\"F3\")} below middle {name(\"C4\")} to {name(\"G4\")} above it, on both staves, '\n            f'tell a 2nd from a 3rd, and read a new line in crotchets, minims and semibreves.",
     "can read and write every line and space of both staves, from low {name(\"F2\")} to high {name(\"G5\")}, '\n            f'name every interval from a 2nd to a 5th, and read a new line with dotted minims, quavers and rests."),
    ("'The end of Book 1'", "'The end of Book 2'"),
])
patch(M.answers, [
    ("        if 'stepskip' in a:\n", "        if 'ivs' in a:\n            for ss in a['ivs']: t += f'<p style=\"margin:.6mm 0;font-size:9pt\"><b>Which interval?</b> &nbsp; ' + ' · '.join(f\"{i + 1} {k}\" for i, k in enumerate(ss)) + '</p>'\n        if 'stepskip' in a:\n"),
    ("({\"skips\" if wk[\"iv\"] == \"ss\" else \"3rds\"}: {l_[\"skips\"]})", "({ {3: \"3rds\", 4: \"4ths\", 5: \"5ths\"}[wk[\"ring\"]]}: {l_[\"skips\"]})"),
])
patch(M.build, [("Note Writer Book 1 |", "Note Writer Book 2 |")])

def lines_json():   # the lines as they will be checked: bars of [pitch, beats]
    return M.LINES
if __name__ == '__main__':
    print('pages', M.build())
