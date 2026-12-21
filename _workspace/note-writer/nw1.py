# The Piano Butler Note Writer, rebuilt (her 21 Dec 2026, claude/plan-note-writer-2026-12-19.md "Her answers 21 Dec"):
# Book 1 "Around middle C". Twelve weeks = ten lesson weeks (five pages each: Meet the notes, Name them, Write them,
# How far?, Read and play) + two review weeks (light review, no new notes). No songs: every reading line is new,
# made here and checked by script (only notes, rhythms and moves met so far; no known tune).
# python3 nw1.py [--names letters|doremi]  ->  nw1-<names>.html, nw1-<names>-answers.json, nw1-<names>-lines.json
import json, os, random, sys
sys.argv += [] if '--book' in sys.argv else ['--book', '1']
import gen, book
from gen import N, C, MUTE, PALE, S, W, HW, L, dnum, name, BOTTOM, ypos, staff_lines, clef, head, ledger_svg, box, svg, room, note_row, keyboard, act, seq
from book import T, B, G, fill, page, sact, rows_for, grand_row, grand_frame, gpos, gledger, staff_of, rest_svg, mini_staff, circle_words, which_key, write_pool, either, speed_row, filler

NAMES = gen.NAMES
_src = open(gen.__file__).read(); _nr = _src[_src.index('def note_row'):_src.index('# ---------- tunes')]
assert _nr.count("if i == 0: o += ledger_svg(p, clef_, x, top) + head(x, y)") == 1 and _nr.count("col=N if i == 0 else PALE") == 1
exec(_nr.replace("if i == 0: o += ledger_svg(p, clef_, x, top) + head(x, y)", "if i == 0: o += ledger_svg(p, clef_, x, top, col=C) + head(x, y, col=C)")
        .replace("box(xc, by, txt=name(p) if i <= 3 else '', h=bh, col=N if i == 0 else PALE)", "(box(xc, by, txt=name(p), h=bh, hand=True) if i == 0 else box(xc, by, txt=name(p) if i <= 3 else '', h=bh, col=PALE))"), gen.__dict__)
note_row = gen.note_row; book.note_row = gen.note_row
BOOKNO = 1
RH = 'The Piano Butler · Note Writer · Book 1'
book.RH = RH; book.BOOK = BOOKNO
FITF = f'nw{BOOKNO}-{NAMES}-fit.json'
FIT = json.load(open(FITF)) if os.path.exists(FITF) else {}
book.FIT = FIT

TRE = ['C4', 'D4', 'E4', 'F4', 'G4']; BAS = ['F3', 'G3', 'A3', 'B3', 'C4']; ALL = ['F3', 'G3', 'A3', 'B3', 'C4', 'D4', 'E4', 'F4', 'G4']
# rhythm values: 1 crotchet, 2 minim, 4 semibreve, 'r' crotchet rest
# interval stage: 'ss' step / skip (Handbook p. 36's words), 'num' 2nd / 3rd (p. 35-36: a step is a 2nd, a skip is a 3rd)
WEEKS = [
    dict(w=1, cl=T, pool=['C4', 'D4', 'E4'], new=['C4', 'D4', 'E4'], title='Treble clef: {C}, {D}, {E}', rh=[1, 2], ts=['4/4'], iv='ss',
         remember='Middle {C} sits on its own little line under the treble staff. {D} hangs under the bottom line. {E} sits on the bottom line.',
         hand='right hand, thumb on middle {C}', fingers={'C4': 1, 'D4': 2, 'E4': 3},
         links='Handbook p. 24, Middle C · p. 25, The staff and the clefs · p. 36, Steps and skips · p. 40, Notes · pp. 48-49, Bar lines and time signatures &nbsp;·&nbsp; Workbook pp. 9-11, 31-32, 43-45'),
    dict(w=2, cl=T, pool=TRE, new=['F4', 'G4'], title='Treble clef: {F} and {G}', rh=[1, 2, 4], ts=['4/4'], iv='ss',
         remember='{F} sits in the bottom space. {G} sits on the second line: the line the treble clef curls round.',
         hand='right hand, thumb on middle {C}', fingers={'C4': 1, 'D4': 2, 'E4': 3, 'F4': 4, 'G4': 5},
         links='Handbook p. 28, Reading the notes &nbsp;·&nbsp; Workbook pp. 14-15'),
    dict(w=3, cl=T, pool=TRE, new=[], title='Treble clef: {C} to {G}', review=True, rh=[1, 2, 4, 'r'], ts=['4/4'], iv='ss',
         remember='A step goes to the very next line or space. A skip goes line to line, or space to space. A crotchet rest is one beat of silence.',
         hand='right hand, thumb on middle {C}', fingers={'C4': 1, 'D4': 2, 'E4': 3, 'F4': 4, 'G4': 5},
         links='Handbook p. 36, Steps and skips · p. 41, Rests &nbsp;·&nbsp; Workbook p. 33'),
    dict(w=4, cl=B, pool=['C4', 'B3', 'A3'], new=['C4', 'B3', 'A3'], title='Bass clef: {C}, {B}, {A}', rh=[1, 2, 4, 'r'], ts=['4/4'], iv='ss',
         remember='On the bass staff, middle {C} sits on its own little line above the staff. {B} hangs above the top line. {A} sits on the top line.',
         hand='left hand, thumb on middle {C}', fingers={'C4': 1, 'B3': 2, 'A3': 3},
         links='Handbook p. 25, The staff and the clefs · p. 26, The grand staff &nbsp;·&nbsp; Workbook pp. 10-11'),
    dict(w=5, cl=B, pool=BAS, new=['G3', 'F3'], title='Bass clef: {G} and {F}', rh=[1, 2, 4, 'r'], ts=['4/4'], iv='ss',
         remember='{G} sits in the top space. {F} sits on the fourth line: the line between the bass clef\'s two dots.',
         hand='left hand, thumb on middle {C}', fingers={'C4': 1, 'B3': 2, 'A3': 3, 'G3': 4, 'F3': 5},
         links='Handbook pp. 28-29, Reading the notes &nbsp;·&nbsp; Workbook pp. 14-15'),
    dict(w=6, cl=B, pool=BAS, new=[], title='Bass clef: {F} to {C}', review=True, rh=[1, 2, 4, 'r'], ts=['4/4'], iv='num', ivnew=True,
         remember='A step is a 2nd: count the first note as 1, the next as 2. A skip is a 3rd: 1, 2, 3.',
         hand='left hand, thumb on middle {C}', fingers={'C4': 1, 'B3': 2, 'A3': 3, 'G3': 4, 'F3': 5},
         links='Handbook pp. 35-36, Intervals &nbsp;·&nbsp; Workbook pp. 21-22'),
    dict(w=7, cl=G, pool=ALL, new=[], title='Both staves round middle {C}', review=True, rh=[1, 2, 4, 'r'], ts=['4/4'], iv='num',
         remember='Middle {C} can sit on either staff, on its own little line. The left hand plays the bass staff, the right hand the treble staff; the other staff waits, empty.',
         hand='both thumbs on middle {C}', fingers=None,
         links='Handbook p. 26, The grand staff · p. 27, The staff and the keyboard &nbsp;·&nbsp; Workbook pp. 12-13'),
    dict(w=8, cl=G, pool=ALL, new=[], title='Both staves: write them', review=True, rh=[1, 2, 4, 'r'], ts=['4/4', '3/4'], iv='num', tsnew=True,
         remember='Below middle {C}: the bass staff. Above it: the treble staff. In 3/4 time a bar has three beats.',
         hand='both thumbs on middle {C}', fingers=None,
         links='Handbook p. 49, Time signatures &nbsp;·&nbsp; Workbook pp. 44-45'),
    dict(w=9, cl=G, pool=ALL, new=[], title='Both staves: 2nds and 3rds', review=True, rh=[1, 2, 4, 'r'], ts=['4/4', '3/4'], iv='num',
         remember='A 2nd or a 3rd can cross middle {C}: {B} up to {D} is a 3rd, from one staff to the other.',
         hand='both thumbs on middle {C}', fingers=None,
         links='Handbook pp. 35-36, Intervals &nbsp;·&nbsp; Workbook pp. 21-22'),
    dict(w=10, cl=G, pool=ALL, new=[], title='Both staves: all nine notes', review=True, rh=[1, 2, 4, 'r'], ts=['4/4', '3/4'], iv='num',
         remember='Find the staff, then the line or space. Count from a note you know: bass {F}, middle {C} or treble {G}.',
         hand='both thumbs on middle {C}', fingers=None,
         links='Handbook pp. 24-29 (Pitch 2-5) · pp. 40-41, Notes and rests &nbsp;·&nbsp; Workbook p. 25'),
    dict(w=11, cl=G, pool=ALL, new=[], title='Review week 1', review=True, holiday=True, rh=[1, 2, 4, 'r'], ts=['4/4', '3/4'], iv='num',
         remember='No new notes this week: a little reading, a little writing, a new line to play.', hand='both thumbs on middle {C}', fingers=None,
         links='Handbook pp. 24-29 and 35-36 &nbsp;·&nbsp; Workbook p. 25. If you missed a week, do it now instead.'),
    dict(w=12, cl=G, pool=ALL, new=[], title='Review week 2', review=True, holiday=True, rh=[1, 2, 4, 'r'], ts=['4/4', '3/4'], iv='num',
         remember='No new notes this week: a little reading, a little writing, a new line to play.', hand='both thumbs on middle {C}', fingers=None,
         links='Handbook pp. 24-29 and 35-36 &nbsp;·&nbsp; Workbook p. 25. If you missed a week, do it now instead.'),
]
for wk in WEEKS: wk.setdefault('game', 'odd')
book.WEEKS = WEEKS
META = dict(sub='Around middle {C}', kb=('C3', 'B4'))
book.META = META

# ---------- what has been met, week by week (for the checks) ----------
def met(w):
    ns, rs, ts = set(), set(), set()
    for wk in WEEKS[:w]: ns |= set(wk['pool']); rs |= set(wk['rh']); ts |= set(wk['ts'])
    return ns, rs, ts

# ---------- known tunes: no reading line may share 6 notes in a row (moves counted in letters) with any of these ----------
KNOWN = {
    'Hot Cross Buns': 'E D C E D C C C C C D D D D E D C',
    'Mary had a little lamb': 'E D C D E E E D D D E G G E D C D E E E E D D E D C',
    'Ode to Joy': 'E E F G G F E D C C D E E D D E E F G G F E D C C D E D C C',
    'Twinkle, Twinkle': 'C C G G A A G F F E E D D C G G F F E E D G G F F E E D',
    'Au clair de la lune': 'C C C D E D C E D D C',
    'Lightly Row': 'G E E F D D C D E F G G G G E E F D D C E G G C',
    'Yankee Doodle': 'C C D E C E D G C C D E C B',
    'Frere Jacques': 'C D E C C D E C E F G E F G',
    'London Bridge': 'G A G F E F G D E F E F G',
    'Jingle Bells': 'E E E E E E E G C D E F F F F F E E E E D D E D G',
    'When the Saints': 'C E F G C E F G C E F G E C E D',
    'Merrily We Roll Along': 'E D C D E E E D D D E G G',
    'Row, Row, Row Your Boat': 'C C C D E E D E F G',
    'Old MacDonald': 'G G G D E E D B B A A G',
    'Happy Birthday': 'G G A G C B G G A G D C',
    'Go Tell Aunt Rhody': 'E E D C C D D F E D C',
    'This Old Man': 'G E G G E G A G F E D E F',
    'Rain, Rain, Go Away': 'G E G G E G E',
    'Skip to My Lou': 'E C C C E G E C C C E G',
    'Long, Long Ago': 'C C D E E F G A G E',
    'Good King Wenceslas': 'G G G A G G D E D E F# G G',
    'Brahms Lullaby': 'E E G E E G E G C B A A G',
    'Pop Goes the Weasel': 'C C D D E G E C',
    'Love Somebody': 'G G A G E C D E C',
    'A Tisket, a Tasket': 'G E A G E G E F E D',
    'Mulberry Bush': 'C C C E G G E C D D D B G',
    'Grand Old Duke of York': 'C C D E F G G E C',
    'Baa Baa Black Sheep': 'C C G G A A A A G',
    'Itsy Bitsy Spider': 'G C C C D E E E D C D E C',
    'Down by the Station': 'C D E F G G G A G F E',
}
def letters_dn(seq_):
    out = []; prev = None
    for t in seq_.split():
        d = 'CDEFGAB'.index(t[0])
        if prev is not None:
            while d - prev > 3: d -= 7
            while prev - d > 3: d += 7
        out.append(d); prev = d
    return out
KNOWN_MOVES = {k: [b - a for a, b in zip(v, v[1:])] for k, v in ((k, letters_dn(s)) for k, s in KNOWN.items())}
WIN = 5   # moves in a row = 6 notes
def known_match(ps):
    mv = [dnum(b) - dnum(a) for a, b in zip(ps, ps[1:])]
    for k, km in KNOWN_MOVES.items():
        for i in range(len(mv) - WIN + 1):
            w_ = mv[i:i + WIN]
            for j in range(len(km) - WIN + 1):
                if km[j:j + WIN] == w_: return k
    return None

# ---------- the new reading lines ----------
def bar_shapes(beats, vals, last=False):
    one = [[1] * beats]
    sh = {4: [[1, 1, 1, 1], [1, 1, 2], [2, 1, 1], [1, 2, 1], [2, 2], [4], [1, 1, 1, 'r'], [1, 'r', 1, 1], [2, 1, 'r'], [1, 1, 'r', 1]],
          3: [[1, 1, 1], [2, 1], [1, 2], [1, 1, 'r'], [2, 'r'], [1, 'r', 1]]}[beats]
    ok = [s for s in sh if all(v in vals for v in s)]
    if last:   # the line ends on a long note
        ok = [s for s in ok if s[-1] in (2, 4) and 'r' not in s]
    return ok
def make_line(wk, rng, nbars, ts, home, prev_lines, staff=None):
    pool = sorted(wk['pool'] if staff is None else [p for p in wk['pool'] if (staff == T and dnum(p) >= 28) or (staff == B and dnum(p) <= 28)], key=dnum)
    beats = int(ts.split('/')[0]); vals = set(wk['rh'])
    for _ in range(20000):
        shapes = [rng.choice(bar_shapes(beats, vals)) for _ in range(nbars - 1)] + [rng.choice(bar_shapes(beats, vals, last=True))]
        if sum(s.count('r') for s in shapes) > 1: continue
        if 'r' in vals and sum(s.count('r') for s in shapes) == 0 and rng.random() < .6: continue
        if 4 in vals and wk['w'] >= 2 and not any(4 in s for s in shapes) and rng.random() < .5: continue
        n = sum(1 for s in shapes for v in s if v != 'r')
        ps = [rng.choice(pool)]
        ok = True
        for i in range(n - 1):
            cur = dnum(ps[-1]); opts = []
            for d, wt in ((1, 4), (-1, 4), (2, 3), (-2, 3), (0, 1.2)):
                q = cur + d; m = [p for p in pool if dnum(p) == q]
                if not m: continue
                if d == 0 and len(ps) >= 2 and ps[-2] == ps[-1]: continue
                opts += [m[0]] * int(wt * 10)
            if not opts: ok = False; break
            ps.append(rng.choice(opts))
        if not ok or ps[-1] not in home: continue
        mv = [dnum(b) - dnum(a) for a, b in zip(ps, ps[1:])]
        if mv.count(2) + mv.count(-2) < 2 or mv.count(1) + mv.count(-1) < 3: continue
        if wk.get('new') and not all(p in ps for p in wk['new']): continue
        if len(set(ps)) < min(len(pool), 4 if len(pool) >= 5 else len(pool)): continue
        if wk['cl'] == G and staff is None and not (any(dnum(p) < 28 for p in ps) and any(dnum(p) > 28 for p in ps)): continue
        if wk['w'] < 9 and any({a_, b_} == {'B3', 'D4'} for a_, b_ in zip(ps, ps[1:])): continue   # a 3rd across middle C comes in week 9
        if known_match(ps): continue
        if any(ps == q['notes'] for q in prev_lines): continue
        it = iter(ps); bars = [[(('r', 1) if v == 'r' else (next(it), v)) for v in s] for s in shapes]
        return bars
    raise SystemExit(f'no line for week {wk["w"]}')
def line_notes(bars): return [p for bar in bars for p, d in bar if p != 'r']

def rline(bars, ts, mode, tsig=True, final=True, bh=10.0, staffs=None, done=False):
    """A reading line: one staff (mode T or B) or the grand staff (G). bars of (pitch, beats); ('r', 1) a crotchet rest.
    Under every note an empty box for its name."""
    rx = 1.18 * S / 2
    allp = [p for bar in bars for p, d in bar if p != 'r']
    if mode == G:
        ds_ = [dnum(p) for p in allp]; ga = max(7.4, (max(ds_) - 38) * S / 2 + S / 2 + 1.5); gb = max(3.0, (18 - min(ds_)) * S / 2 + S / 2 + 1.5)
        top = ga + 2; o, btop = grand_frame(top)
        by = btop + 4 * S + gb + 1.5
    else:
        a, b = room(mode, allp); top = a + 2; btop = None
        o = staff_lines(0, W, top) + clef(mode, 1.5, top)
        # stems: a note on or above the middle line points down, below it up; leave room for them
        mid = BOTTOM[mode] + 4; ys = [ypos(p, mode, top) for p in allp]
        need_b = max([y + 3.0 * S - (top + 4 * S) + 1.5 for p, y in zip(allp, ys) if dnum(p) >= mid] + [b])
        need_a = max([top - (y - 3.0 * S) + 1.5 for p, y in zip(allp, ys) if dnum(p) < mid] + [0])
        if need_a > top: d_ = need_a - top; o = f'<g transform="translate(0,{d_})">' + o + '</g>'; top += d_
        by = top + 4 * S + need_b + 1
    h = by + bh + 1.5
    tx = gen.CLW + (9.5 if mode == G else 5.5 if mode == B else 3.0)
    if tsig:
        t1, t2 = ts.split('/')
        for tt in ([top] + ([btop] if btop else [])):
            for dg, mid_ in ((t1, tt + S), (t2, tt + 3 * S)):   # each digit fills two spaces: baseline on the middle / bottom line (Playfair digits are 0.72 em)
                o += f'<text x="{tx + 2.6}" y="{mid_ + 0.98 * S}" text-anchor="middle" font-family="PF" font-weight="700" font-size="{2.75 * S}" style="font-variant-numeric:lining-nums" fill="{N}">{dg}</text>'
    x0 = tx + (8.5 if tsig else 0); bws = [1 + 0.75 * max(sum(1.0 + 0.62 * min(d_, 4) ** 0.75 + (1.3 if d_ in (1.5, 3) else 0) for _, d_ in b_), 3.2) for b_ in bars]; BW = [(W - x0) * v / sum(bws) for v in bws]   # a bar's width follows what is in it
    ylo = top; yhi = (btop if btop else top) + 4 * S
    cur_st = T
    geo = []
    for bi, bar in enumerate(bars):
        bx = x0 + sum(BW[:bi]); bw = BW[bi]
        wts = [1.0 + 0.62 * min(d, 4) ** 0.75 + (1.3 if d in (1.5, 3) else 0) for _, d in bar]; tw = sum(wts); acc = 0.0   # long notes get room (her 21 Dec 23:40)
        for j, (p, d) in enumerate(bar):
            x = bx + 2.5 + (bw - 5.5) * (acc + wts[j] * (0.3 if d in (1.5, 3) else 0.42)) / tw; acc += wts[j]
            if p == 'r':
                st = cur_st if mode == G else mode; tt = top if (mode != G or st == T) else btop
                o += rest_svg(x, tt, 1)
                geo.append(None); continue
            if mode == G:
                st = (staffs.pop(0) if staffs else (cur_st if p == 'C4' else staff_of(p))); cur_st = st
            else: st = mode
            stop = top if (mode != G or st == T) else btop
            y = ypos(p, st, stop); mid = BOTTOM[st] + 4; up = dnum(p) < mid
            o += ledger_svg(p, st, x, stop, half=rx + 1.4)
            o += head(x, y, 'half' if 2 <= d < 4 else ('whole' if d >= 4 else 'filled'))
            if d < 4:
                sx = x + rx - 0.25 if up else x - rx + 0.25
                e = min(y - 3.0 * S, stop + 2 * S) if up else max(y + 3.0 * S, stop + 2 * S)
                o += f'<line x1="{sx}" x2="{sx}" y1="{y}" y2="{e}" stroke="{N}" stroke-width="0.32"/>'
            slot = (bw - 5.5) * wts[j] / tw; bw_ = bh if gen.NAMES == 'letters' else 12
            o += box(x, by, h=bh, w=min(bw_, slot - 0.8), txt=(name(p) if done and not any(geo) else ''), hand=True)
            geo.append((x, y, st, stop, p))
        last = bi == len(bars) - 1 and final
        xb = bx + bw - (2.0 if last else 0)
        o += f'<line x1="{xb}" x2="{xb}" y1="{ylo}" y2="{yhi}" stroke="{N}" stroke-width="0.32"/>'
        if last: o += f'<line x1="{W - 0.6}" x2="{W - 0.6}" y1="{ylo}" y2="{yhi}" stroke="{N}" stroke-width="1.2"/>'
    if done:   # ring the first skip in red
        gs = [g for g in geo if g]
        for g1, g2 in zip(gs, gs[1:]):
            if abs(dnum(g1[4]) - dnum(g2[4])) == 2:
                import math
                cx, cy = (g1[0] + g2[0]) / 2, (g1[1] + g2[1]) / 2; L_ = math.hypot(g2[0] - g1[0], g2[1] - g1[1]); ang = math.degrees(math.atan2(g2[1] - g1[1], g2[0] - g1[0]))
                o += f'<ellipse cx="{cx}" cy="{cy}" rx="{L_ / 2 + 4.6}" ry="4.2" transform="rotate({ang} {cx} {cy})" fill="none" stroke="{C}" stroke-width="0.6"/>'
                break
    return svg(W, h, o), h

# ---------- How far? ----------
WORDS = {'ss': ('step', 'skip'), 'num': ('2nd', '3rd')}
def pairs_page_act(wk, rng, ans, n, label=1):
    """Pairs of notes in boxes: circle step or skip (later 2nd or 3rd), then up or down. Uses book.step_skip and renames its words."""
    h = book.step_skip(wk, rng, ans, 'x', n=n, label=label)
    if wk['iv'] == 'num':
        h = h.replace('>step</text>', '>2nd</text>').replace('>skip</text>', '>3rd</text>')
        h = h.replace('Step or skip? Up or down?', '2nd or 3rd? Up or down?').replace('Circle step or skip, then up or down.', 'Count from the first note as 1. Circle 2nd or 3rd, then up or down.')
        ans['stepskip'][-1] = [({'step': '2nd', 'skip': '3rd'}[k], d) for k, d in ans['stepskip'][-1]]
    else:
        h = h.replace('Circle step or skip, then up or down.', 'A step goes to the very next line or space. A skip goes line to line, or space to space. Circle step or skip, then up or down.')
    return h
def draw_second(wk, rng, ans, rows=2, label=2):
    """Given the first note and a move (step up, 3rd down ...), draw the second note. One staff; on the grand staff one row per staff."""
    st_rows = ([wk['cl']] * rows) if wk['cl'] != G else [T, B][:rows] if rows <= 2 else [T, B, T]
    figs = ''; res_all = []
    words = WORDS[wk['iv']]
    for r, st in enumerate(st_rows):
        pool = [p for p in wk['pool'] if wk['cl'] != G or (st == T and dnum(p) >= 28) or (st == B and dnum(p) <= 28)]
        items = []
        kinds = [(g, s) for g in (1, 2) for s in (1, -1)] * 2; rng.shuffle(kinds)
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
            o += f'<text x="{xl + step / 2}" y="{top + 4 * S + bb + 6}" text-anchor="middle" font-family="AH" font-weight="700" font-size="4.4" fill="{N}">{words[g - 1]} {"up" if s > 0 else "down"}</text>'
        figs += svg(W, h, o)
    ans['second'] = res_all
    how = ('Read the move under the bar. Draw the note a step or a skip up or down from the first. The first is done.' if wk['iv'] == 'ss'
           else 'Read the interval under the bar. Count the first note as 1 and draw the second note. The first is done.')
    if wk['cl'] == G: how += ' Top row: treble staff. Bottom row: bass staff.'
    return sact(label, 'Draw the second note', how, figs, 2)

# ---------- page pieces ----------
def links_line(wk, diary=True):
    return ''   # her 21 Dec 22:30: no Handbook / Workbook / diary pages named (the Handbook is not public yet); the week's links stay in WEEKS for later
    t = f'<b style="color:{N}">This week goes with</b> &nbsp; {wk["links"]}' if not wk.get('holiday') else f'<b style="color:{N}">Review week</b> &nbsp; {wk["links"]}'
    if diary: t += f' &nbsp;·&nbsp; In your diary, under This week, write: Note Writer, week {wk["w"]}'
    return f'<div style="font-size:9.5pt;color:{MUTE};margin:2mm 0 2mm;line-height:1.35">{t}</div>'
def ticks(rows_):
    return ('<div class="week" style="margin-top:2.5mm"><span></span>' + ''.join(f'<span class="d">{d}</span>' for d in ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']) +
            ''.join(f'<span>{t}</span>' + '<span class="c"></span>' * 7 for t in rows_) + '</div>')
def fingers_text(wk):
    if wk['fingers']: return f"{fill(wk['hand'])}: " + ', '.join(f"{name(p)}&nbsp;=&nbsp;{f}" for p, f in sorted(wk['fingers'].items(), key=lambda kv: kv[1]))
    return f"{fill(wk['hand'])}: left hand {name('F3')}&nbsp;=&nbsp;5 up to {name('C4')}&nbsp;=&nbsp;1, right hand {name('C4')}&nbsp;=&nbsp;1 up to {name('G4')}&nbsp;=&nbsp;5"

LINES = {}
def read_play(wk, rng, ans, key, kick, nlines_default=3, title='A new line to read'):
    w = wk['w']; mode = wk['cl']; nl = rows_for(key, nlines_default, 1)
    prev = [q for v in LINES.values() for q in v]
    out = []; body = ''
    homes = {T: ['C4', 'E4', 'G4'], B: ['C4', 'A3', 'F3'], G: ['C4']}[mode]
    for i in range(nl):
        ts = wk['ts'][i % len(wk['ts'])] if not wk.get('tsnew') else (['3/4', '4/4'][i % 2])
        bars = make_line(wk, rng, 4, ts, homes, prev + out)
        ns = line_notes(bars); mv = [dnum(b) - dnum(a) for a, b in zip(ns, ns[1:])]
        nsk = sum(1 for m in mv if abs(m) == 2)
        out.append(dict(ts=ts, bars=bars, notes=ns, skips=nsk))
        fig = rline(bars, ts, mode, done=(i == 0))[0]
        beats = ts.split('/')[0]; cnt = ' '.join(str(k) for k in range(1, int(beats) + 1))
        what = 'skip' if wk['iv'] == 'ss' else '3rd'
        how = (f'<b>1.</b> Clap the rhythm and count {cnt} in every bar. <b>2.</b> Ring every {what}: there {"is" if nsk == 1 else "are"} {nsk}. '
               f'<b>3.</b> Write the names in the boxes. <b>4.</b> Play it slowly, looking at the page, not at your hand. The first name and the first {what} are done.' if i == 0 else
               f'Clap and count {cnt}, ring every {what} (there {"is" if nsk == 1 else "are"} {nsk}), write the names, play.')
        body += '<div class="grow"></div>' if i else ''   # spare room shared between the lines (no day ticks since 21 Dec)
        body += act(i + 1, f'Line {i + 1}' + (f' · {ts} time' if wk.get('tsnew') or len(wk['ts']) > 1 else ''), how, fig, 2 if i == 0 else 3)
    LINES[w] = LINES.get(w, []) + out; ans['lines'] = [dict(ts=o_['ts'], notes=o_['notes'], skips=o_['skips']) for o_ in out]
    body += '<div class="grow"></div>'
    body += f'<div class="card" style="margin-top:2.5mm;font-size:10.5pt"><b style="color:{C}">Play it:</b> {fingers_text(wk)}.</div>'
    # no day ticks under the lines (her 21 Dec 22:26: not needed; the page ends with How did it feel? and Checked)
    return body

def week_pages(wk, ANS):
    w = wk['w']; cl = wk['cl']; pool = wk['pool']; new = wk['new']; grand = cl == G
    rng = random.Random(7100 + w); book.GP = pool; book.WK = wk; book.set_key(wk)
    rhR = f'Week {w}' if not wk.get('holiday') else f'Week {w} · review'; title = fill(wk['title']); padp = list(pool)
    ans = ANS.setdefault(w, {})
    def name_rows(n_rows, per, first):
        rows = [seq(pool, per, rng, weight=(new if 0 < len(new) < len(pool) else None), first=(first if i == 0 else None)) for i in range(n_rows)]
        st = [[(either(p, rng) if grand else cl) for p in r] for r in rows]
        return rows, st
    def row_svg(r, st, mode, first_done, bh=10):
        if grand: return grand_row(r, mode, first_done, bh=bh, staffs=st, clef_room=first_done)[0]
        return note_row(cl, r, mode, first_done, pad_pitches=padp, bh=bh)[0]
    def write_rows(nr):
        wp = write_pool(pool, grand)
        first = new[0] if new else pool[(w * 5 + 1) % len(pool)]
        rows = [seq(wp, 8, rng, first=(first if (i == 0 and first in wp) else None)) for i in range(nr)]
        st = [[either(p, rng) for p in r] for r in rows] if grand else [[cl] * 8 for _ in rows]
        return rows, st
    write_how = ('Draw a note above each name. A small clef in the box tells you which staff.' if grand else 'Draw a note on the staff above each name.')
    if wk.get('holiday'):
        p_ = 1; kick = lambda t: f'Week {w} · Review · Page {p_} · {t}'
        key = f'w{w}p1'
        rows, st = name_rows(rows_for(key, 2), 10, pool[(w * 3) % len(pool)]); ans['name'] = rows; ans['name_st'] = st
        f1 = ''.join(row_svg(r, s_, 'name', i == 0) for i, (r, s_) in enumerate(zip(rows, st)))
        wr, ws = write_rows(rows_for(key + 'w', 1)); ans['write'] = wr; ans['write_st'] = ws
        f2 = ''.join(row_svg(r, s_, 'draw', i == 0, bh=9) for i, (r, s_) in enumerate(zip(wr, ws)))
        body = sact(1, 'Name the notes', 'Write the name of each note. The first is done.', f1, 1) + sact(2, 'Draw the notes', write_how + ' The first is done.', f2, 2) + links_line(wk)
        page(key, rhR, kick('Name and write'), 'A little reading, a little writing', fill(wk['remember']), body)
        p_ = 2; key = f'w{w}p2'
        body = pairs_page_act(wk, rng, ans, n=rows_for(key, 8, 4), label=1) + draw_second(wk, rng, ans, rows=rows_for(key + 'd', 2, 1), label=2)
        page(key, rhR, kick('How far?'), '2nds and 3rds', None, body)
        p_ = 3; key = f'w{w}p3'
        page(key, rhR, kick('Read and play'), 'A new line to read', None, read_play(wk, rng, ans, key, ''))
        return

    # 1 Meet the notes
    key = f'w{w}p1'
    if not wk.get('review'):
        rows = ''.join(note_row(cl, [p] * 8, 'trace', pad_pitches=[p], bh=(10 if len(new) >= 3 else 11) - 1.5 * min(FIT.get(key, 0), 3), clef_room=(i == 0))[0] + ('<div style="height:2.5mm"></div>' if FIT.get(key, 0) < 3 else '') for i, p in enumerate(new))
        body = sact(1, 'Trace, then draw', 'Trace the dotted notes and the grey names. Then draw the same note four more times, in the same place, and write its name.', rows, 1)
        body += which_key(wk, rng, ans, maxn=5, shrink=FIT.get(key, 0))
        mt = 'Meet the notes'
    else:
        fr_ = FIT.get(key, 0)
        body = which_key(wk, rng, ans, big=True, shrink=max(0, fr_ - 3)).replace('<i>2</i>', '<i>1</i>', 1)
        if fr_ == 0:   # two rows, so the page has no empty middle
            tr = [p for p in pool if dnum(p) >= 28]; bs = [p for p in pool if dnum(p) <= 28]
            st_ = T if len(tr) >= len(bs) else B; pp = tr if st_ == T else bs
            rr = [seq(pp, 10, rng) for _ in range(2)]
            for r_ in rr: ans.setdefault('fill', []).append(r_)
            body += sact(2, 'Name them on one staff', 'Write the name of each note. The first is done.', ''.join(note_row(st_, r_, 'name', i == 0, pad_pitches=pp)[0] for i, r_ in enumerate(rr)), 1)
        else:
            body += (filler(wk, rng, ans, 2) if fr_ == 1 else filler(wk, rng, ans, 2, say=True) if fr_ == 2 else '<div class="grow"></div>')
        mt = 'Meet the notes again' if not grand or w > 7 else 'Meet the grand staff'
    body += links_line(wk)
    page(key, rhR, f'Week {w} · Page 1 · {mt}', title, fill(wk['remember']), body)

    # 2 Name them
    key = f'w{w}p2'; nr = rows_for(key, 3 if grand else 5); per = 10
    first = new[-1] if new else pool[(w * 3) % len(pool)]
    rows, st = name_rows(nr, per, first); ans['name'] = rows; ans['name_st'] = st
    figs = ''.join(row_svg(r, s_, 'name', i == 0) for i, (r, s_) in enumerate(zip(rows, st)))
    timer = '<div class="timer"><b>Say them aloud, fast.</b> Time yourself on three days:<span><em>Day 1</em> ___ s</span><span><em>Day 2</em> ___ s</span><span><em>Day 3</em> ___ s</span></div>'
    page(key, rhR, f'Week {w} · Page 2 · Name them', title, None, sact(1, 'Name the notes', 'Write the name of each note in the box under it. The first is done.', figs, 1) + timer)

    # 3 Write them
    key = f'w{w}p3'; nr = rows_for(key, 3 if grand else 5)
    rows, st = write_rows(nr); ans['write'] = rows; ans['write_st'] = st
    figs = ''.join(row_svg(r, s_, 'draw', i == 0, bh=9) for i, (r, s_) in enumerate(zip(rows, st)))
    body = sact(1, 'Draw the notes', write_how + ' The first is done.', figs, 2) + f'<div class="card" style="margin-top:2mm;font-size:10.5pt"><b style="color:{C}">Check it yourself.</b> Play every note you drew, in order, and say its name. Does the name match the box?</div>'
    page(key, rhR, f'Week {w} · Page 3 · Write them', title, None, body)

    # 4 How far?
    key = f'w{w}p4'
    np_ = rows_for(key, 8 if not grand else 8, 4)
    body = pairs_page_act(wk, rng, ans, n=np_, label=1) + draw_second(wk, rng, ans, rows=rows_for(key + 'd', 2, 1), label=2)
    if wk.get('ivnew'):
        body = f'<div class="card" style="margin:1mm 0 1mm;font-size:10.5pt"><b style="color:{C}">New words this week.</b> A step is a 2nd. A skip is a 3rd. Count the first note as 1: {name("F3")} {name("G3")} is 1 2, a 2nd; {name("F3")} {name("G3")} {name("A3")} is 1 2 3, so {name("F3")} up to {name("A3")} is a 3rd.</div>' + body
    ttl = 'Steps and skips' if wk['iv'] == 'ss' else '2nds and 3rds'
    page(key, rhR, f'Week {w} · Page 4 · How far?', ttl, None, body)

    # 5 Read and play
    key = f'w{w}p5'
    rem = {1: 'A crotchet lasts one beat; a minim lasts two.', 2: 'A semibreve lasts four beats: a whole bar of 4/4.', 3: 'A crotchet rest is one beat of silence: count it, do not play it.',
           8: 'In 3/4 time each bar has three beats: count 1 2 3.'}.get(w, 'You have not heard this line before, so let the notes tell you.')
    page(key, rhR, f'Week {w} · Page 5 · Read and play', 'A new line to read', rem, read_play(wk, rng, ans, key, ''))

# ---------- front, back, answers ----------
def cover():
    lo_, hi_ = META['kb']; marks = ALL
    nk = dnum(hi_) - dnum(lo_) + 1; kb, kh, kw, keys = keyboard(lo_, hi_, marks, w=150, kh=round(3.6 * 150 / nk, 1)); kb = kb.replace('>middle C</text>', f'>middle {name("C4")}</text>')
    book.PAGES.insert(0, ('cover', f'<section class="page" data-key="cover" style="background:{gen.CR};justify-content:center;align-items:center;text-align:center">'
            f'<div style="font-size:9pt;font-weight:700;letter-spacing:.3em;color:{C}">THE PIANO BUTLER</div>'
            f'<div style="font-family:PF,serif;font-size:46pt;font-weight:700;line-height:1;margin:5mm 0 2mm">Note Writer</div>'
            f'<div style="font-family:PF,serif;font-size:22pt;color:{C};margin-bottom:8mm">Book 1 · {fill(META["sub"])}</div>'
            f'<div style="font-size:13pt">12 weeks · 5 pages a week</div>'   # her 21 Dec 22:30: simple, practical
            f'<div style="margin-top:14mm">{svg(150, kh + 2, kb)}</div>'
            '</section>'))   # no Handbook / Workbook / diary line: the Handbook is not public yet (her 21 Dec 22:30)
def howto():
    rows = [('Page 1', 'Meet the notes: trace and draw the new ones, find their keys. In a review week, find the keys and name a row.'),
            ('Page 2', 'Name them: write the name under every note. Then say them aloud, fast, with a timer.'),
            ('Page 3', 'Write them: draw the notes from their names. Check by playing them.'),
            ('Page 4', 'How far? Steps and skips, later called 2nds and 3rds: circle them, then draw the second note.'),
            ('Page 5', 'Read and play: new lines you have never seen, with only the notes and rhythms you know. Clap it, find the skips, name it, play it.')]
    t = ''.join(f'<div style="display:grid;grid-template-columns:20mm 1fr;gap:4mm;padding:2mm 0;border-bottom:.3mm solid {PALE};font-size:11pt"><b style="color:{C}">{a}</b><span>{b}</span></div>' for a, b in rows)
    body = (f'<p style="font-size:11.5pt;line-height:1.45;margin:1mm 0 2mm">One week is the time between two lessons: five pages, about one a day. Bring the book to every lesson. '
            f'Weeks 11 and 12 are <b>review weeks</b>: three light pages each and no new notes. If you missed a week, do that week then instead.</p>{t}'
            f'<p style="font-size:11pt;line-height:1.45;margin-top:3mm"><b>The first one is done</b> in red, so you can see what to do. <b>Stars</b> show how hard a task is. '
            f'Every page ends with <b>How did it feel?</b> Circle one; your teacher signs <b>Checked</b>. The answers are at the back.</p>')
    def row(wk_):
        n_ = 3 if wk_.get('holiday') else 5
        return (f'<div style="display:grid;grid-template-columns:14mm 1fr repeat(5,9mm);align-items:center;border-bottom:.3mm solid {PALE};padding:2mm 0;font-size:11pt"><b style="color:{C}">{wk_["w"]}</b><span>{fill(wk_["title"])}</span>'
                + ''.join(f'<span style="display:flex;justify-content:center"><span style="width:5mm;height:5mm;border:.35mm solid {N};border-radius:.8mm"></span></span>' for _ in range(n_)) + '<span></span>' * (5 - n_) + '</div>')
    plan = ''.join(row(wk_) for wk_ in WEEKS)
    head_ = f'<div style="display:grid;grid-template-columns:14mm 1fr repeat(5,9mm);font-size:7.5pt;font-weight:700;letter-spacing:.12em;color:{MUTE};margin-top:3mm"><span>WEEK</span><span>MY PROGRESS: TICK A BOX FOR EACH PAGE DONE</span>' + ''.join(f'<span style="text-align:center">{d}</span>' for d in range(1, 6)) + '</div>'
    book.PAGES.insert(1, ('howto', gen.page(RH, 'How to use this book', 'Start here', 'How to use this book', None, body + head_ + plan, '{PN}', False).replace('<section class="page">', '<section class="page" data-key="howto">')))
def certificate():
    body = (f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;border:1.2mm double {N};margin:6mm 4mm 10mm;padding:10mm">'
            f'<div style="font-size:9pt;font-weight:700;letter-spacing:.3em;color:{C}">THE PIANO BUTLER · NOTE WRITER</div>'
            f'<div style="font-family:PF,serif;font-size:34pt;font-weight:700;margin:6mm 0 4mm">Book 1 done</div>'
            f'<div style="font-size:13pt;line-height:1.5;max-width:130mm">This is to say that</div>'
            f'<div style="width:110mm;border-bottom:.4mm solid {N};height:14mm;margin:2mm 0 6mm"></div>'
            f'<div style="font-size:13pt;line-height:1.5;max-width:135mm">can read and write every note from {name("F3")} below middle {name("C4")} to {name("G4")} above it, on both staves, '
            f'tell a 2nd from a 3rd, and read a new line in crotchets, minims and semibreves.</div>'
            f'<div style="display:flex;gap:20mm;margin-top:14mm;font-size:10.5pt"><span>Date <span style="display:inline-block;width:40mm;border-bottom:.3mm solid {N}"></span></span><span>Teacher <span style="display:inline-block;width:45mm;border-bottom:.3mm solid {N}"></span></span></div></div>')
    page('cert', 'Certificate', 'The end of Book 1', 'My certificate', None, body, foot=False)
def answers(ANS):
    cards = []
    lab = book.lab
    def ln(lbl, rows, st=None):
        out = f'<p style="margin:.6mm 0;font-size:9pt"><b>{lbl}</b></p>'
        for i, r in enumerate(rows):
            nm = ' '.join(lab(p, GR[0], (st[i][j] if st and i < len(st) and j < len(st[i]) else None)) for j, p in enumerate(r))
            out += f'<p style="margin:0 0 0 3mm;font-size:9.5pt;letter-spacing:.14em;font-weight:700">{i + 1}: {nm}</p>'
        return out
    GR = [False]
    for wk in WEEKS:
        GR[0] = wk['cl'] == G; book.GP = wk['pool']; book.WK = wk
        a = ANS[wk['w']]
        t = f'<div class="card" style="margin:1.4mm 0;padding:1.6mm 3mm;break-inside:avoid"><b style="font-size:11pt">Week {wk["w"]} · {fill(wk["title"])}</b>' if not wk.get('holiday') else f'<div class="card" style="margin:1.4mm 0;padding:1.6mm 3mm;break-inside:avoid"><b style="font-size:11pt">{wk["title"]}</b>'
        if 'keys' in a: t += f'<p style="margin:.6mm 0;font-size:9pt"><b>Which key</b> &nbsp; ' + ' · '.join(f"{i + 1} {lab(p, GR[0])}" for i, p in enumerate(a['keys'])) + '</p>'
        if 'fill' in a: t += ln('Name them on one staff', a['fill'])
        if 'name' in a: t += ln('Name them', a['name'], a.get('name_st')) + ('<p style="margin:.3mm 0;font-size:8pt;color:#6d6f9c">A small clef after a name shows its staff.</p>' if GR[0] else '')
        if 'write' in a: t += ln('Write them (the notes to draw)', a['write'], a.get('write_st'))
        if 'stepskip' in a:
            for ss in a['stepskip']: t += f'<p style="margin:.6mm 0;font-size:9pt"><b>How far?</b> &nbsp; ' + ' · '.join(f"{i + 1} {k} {d}" for i, (k, d) in enumerate(ss)) + '</p>'
        if 'second' in a: t += ln('The second notes', a['second'])
        if 'lines' in a:
            for i, l_ in enumerate(a['lines']):
                t += f'<p style="margin:.6mm 0;font-size:9pt"><b>Line {i + 1}</b> ({"skips" if wk["iv"] == "ss" else "3rds"}: {l_["skips"]}) &nbsp; <span style="letter-spacing:.1em;font-weight:700">' + ' '.join(name(p) for p in l_['notes']) + '</span></p>'
        cards.append(t + '</div>')
    i = 0; j_ = 0
    while i < len(cards):
        n_ = 1 if FIT.get(f'ans{j_}', 0) > 0 else 2
        k = f'ans{j_}'
        book.PAGES.append((k, gen.page(RH, 'Answers', 'For the teacher or a grown-up', 'Answers', None, ''.join(cards[i:i + n_]), '{PN}', False).replace('<section class="page">', f'<section class="page" data-key="{k}">')))
        i += n_; j_ += 1

def build():
    out = f'nw{BOOKNO}-{NAMES}.html'
    book.PAGES.clear(); ANS = {}; LINES.clear()
    for wk in WEEKS: week_pages(wk, ANS)
    certificate(); answers(ANS); cover(); howto()
    html = ''.join(h.replace('{PN}', str(i + 1)) for i, (k, h) in enumerate(book.PAGES))
    html = html.replace('font-size="2.8" fill="#6d6f9c">middle', 'font-size="2.3" fill="#6d6f9c">middle')   # the keyboards' middle C label fits its key
    open(out, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Note Writer Book 1 | Piano Butler</title><style>{book.CSS2}</style></head><body>{html}</body></html>')
    json.dump({str(k): v for k, v in ANS.items()}, open(f'nw{BOOKNO}-{NAMES}-answers.json', 'w'))
    json.dump({str(k): v for k, v in LINES.items()}, open(f'nw{BOOKNO}-{NAMES}-lines.json', 'w'))
    return len(book.PAGES)

if __name__ == '__main__':
    print('pages', build())
