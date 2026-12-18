# The Piano Butler Rhythm Writer: the rhythm companion of the Note Writer. One edition (no note names).
# Book 1: crotchets, minims, semibreves and their rests; 4/4, 3/4 and 2/4. Ten lesson weeks, six days a week, one page a day.
# python3 rhythm.py  ->  rhythm1.html, rhythm1-answers.json
import random, json
import gen
from gen import S, N, C, CR, MUTE, PALE, W, head, box, svg, act, CSS

import sys as _sys
BOOK = int(_sys.argv[1]) if len(_sys.argv) > 1 and _sys.argv[1].isdigit() else 1
RH = f'The Piano Butler · Rhythm Writer · Book {BOOK}'
class _D(dict):   # 'h~' (a minim tied to the next note) has the length and name of 'h'
    def __getitem__(self, k): return dict.__getitem__(self, k.rstrip('~'))
DUR = _D({'eqe': 2, 'eds': 1, 'tri': 1, 'q': 1, 'ee': 1, 'h': 2, 'hd': 3, 'w': 4, 'qr': 1, 'hr': 2, 'wr': 4,
          'qd': 1.5, 's4': 1, 'es': 1, 'se': 1, 'eee': 1.5, 'qde': 2, 'q_e': 1.5, 'e_er': 1, 'er_e': 1})
NAME = _D({'eqe': 'quaver, crotchet, quaver', 'eds': 'dotted quaver and semiquaver', 'tri': 'triplet', 'q': 'crotchet', 'ee': 'pair of quavers', 'h': 'minim', 'hd': 'dotted minim', 'w': 'semibreve', 'qr': 'crotchet rest', 'hr': 'minim rest', 'wr': 'semibreve rest',
           'qd': 'dotted crotchet', 's4': 'four semiquavers', 'es': 'quaver and two semiquavers', 'se': 'two semiquavers and a quaver',
           'eee': 'three quavers', 'qde': 'dotted crotchet and quaver', 'q_e': 'crotchet and quaver', 'e_er': 'quaver and quaver rest', 'er_e': 'quaver rest and quaver'})
# a cell's parts: (kind, offset in heads) and its beams (first, last, level); kinds: b = beamed head, f = flagged quaver, q = crotchet, d = dotted crotchet, r = quaver rest
CELL = {'ee': ([('b', 0), ('b', 1)], [(0, 1, 1)]), 's4': ([('b', i) for i in range(4)], [(0, 3, 1), (0, 3, 2)]),
        'es': ([('b', 0), ('b', 1), ('b', 2)], [(0, 2, 1), (1, 2, 2)]), 'se': ([('b', 0), ('b', 1), ('b', 2)], [(0, 2, 1), (0, 1, 2)]),
        'eee': ([('b', 0), ('b', 1), ('b', 2)], [(0, 2, 1)]), 'qde': ([('d', 0), ('f', 1.25)], []), 'q_e': ([('q', 0), ('f', 1.1)], []),
        'e_er': ([('f', 0), ('r', 1.45)], []), 'er_e': ([('r', 0), ('f', 0.9)], []),
        'eqe': ([('f', 0), ('q', 1.45), ('f', 2.55)], []), 'eds': ([('bd', 0), ('b', 1.3)], [(0, 1, 1), (1, 1, 2)]),
        'tri': ([('b', 0), ('b', 1), ('b', 2)], [(0, 2, 1)])}
COMPOUND_ONLY = {'eee', 'qd', 'q_e'}
def heads(k): return len(CELL[k.rstrip('~')][0]) if k.rstrip('~') in CELL else 1
def extra(k): return 0.0 if k.rstrip('~') not in CELL else {'eqe': 1.6, 'eds': 0.6, 'tri': 1.5, 'ee': 1.0, 's4': 2.1, 'es': 1.5, 'se': 1.5, 'eee': 1.5, 'qde': 0.4, 'q_e': 0.6, 'e_er': 0.6, 'er_e': 0.6}[k.rstrip('~')]
class TS(float):   # a time signature: its length in crotchet beats; top and bottom; compound ones are counted in quavers, 2/2 in minims
    top, bot, compound, cut = 4, 4, False, False
def mk(t):
    if isinstance(t, TS): return t
    if isinstance(t, str):
        top, bot = {'68': (6, 8), '98': (9, 8), '128': (12, 8), '38': (3, 8), '22': (2, 2)}[t]
        v = TS(top * 4 / bot); v.top, v.bot, v.compound, v.cut = top, bot, bot == 8, bot == 2; return v
    v = TS(t); v.top, v.bot = int(t), 4; return v
def comp(ts): return getattr(ts, 'compound', False)
def cut(ts): return getattr(ts, 'cut', False)
def tsname(ts): ts = mk(ts); return f'{ts.top}/{ts.bot}'
def nbars_c(ts): return {3: 6, 6: 4, 9: 3, 12: 2}[ts.top] if comp(ts) else 3
X0 = 16.0        # room for the time signature

# ---------- drawing on one rhythm line ----------
def flag(sx, top, col, dashed=False):   # a quaver's flag: a slim curve from the stem top, down to a point
    d = (f'M{sx},{top} C{sx + 0.2},{top + 2.4} {sx + 3.3},{top + 3.9} {sx + 3.3},{top + 8.2} '
         f'C{sx + 3.3},{top + 9.5} {sx + 2.9},{top + 10.6} {sx + 2.4},{top + 11.3} '
         f'C{sx + 2.8},{top + 9.9} {sx + 2.9},{top + 7.6} {sx + 1.6},{top + 6.3} '
         f'C{sx + 1.0},{top + 5.7} {sx + 0.4},{top + 5.3} {sx},{top + 4.9} Z')
    return f'<path d="{d}" fill="{"#d6d7ea" if dashed else col}" stroke="{MUTE if dashed else "none"}" stroke-width="0.3"/>'
def cell(x, y, k, dashed=False, col=N):
    parts, beams = CELL[k]; sp = 6.2 if k in ('s4', 'es', 'se') else 7.2; o = ''
    for kind, off in parts:
        xx = x + off * sp
        if kind == 'r': o += rest(xx, y, 'er', dashed, col); continue
        o += note(xx, y, 'q', dashed, col)
        if kind == 'bd': o += f'<circle cx="{xx + 4.6}" cy="{y - 1.3}" r="0.75" fill="{"none" if dashed else col}" stroke="{MUTE if dashed else "none"}" stroke-width="0.35"/>'
        if kind == 'd': o += f'<circle cx="{xx + 4.6}" cy="{y - 1.3}" r="0.75" fill="{"none" if dashed else col}" stroke="{MUTE if dashed else "none"}" stroke-width="0.35"/>'
        if kind == 'f': o += flag(xx + 2.65 + (0.1 if dashed else 0), y - 3.5 * S, col, dashed)
    if k == 'tri':   # the triplet's 3 over its beam
        mx = x + parts[1][1] * sp + 2.65
        o += f'<text x="{mx}" y="{y - 3.5 * S - 1.4}" text-anchor="middle" font-family="AH" font-weight="700" font-style="italic" font-size="4.2" fill="{MUTE if dashed else col}">3</text>'
    for a, b, lev in beams:
        bx1, bx2 = x + parts[a][1] * sp + 2.65 + (0.1 if dashed else 0), x + parts[b][1] * sp + 2.65 + (0.1 if dashed else 0)
        if a == b: bx1 = bx2 - 3.2   # a short beam: the semiquaver's half of a dotted pair
        by = y - 3.5 * S + (lev - 1) * 2.0
        if dashed: o += f'<path d="M{bx1},{by} H{bx2} V{by + 1.3} H{bx1} Z" fill="#d6d7ea" stroke="{MUTE}" stroke-width="0.35" stroke-dasharray="0.9 0.6"/>'
        else: o += f'<rect x="{bx1 - 0.18}" y="{by}" width="{bx2 - bx1 + 0.36}" height="1.3" fill="{col}"/>'
    return o
def note(x, y, k, dashed=False, col=N, pair=7.2):
    k = k.rstrip('~')
    if k in CELL and k != 'ee': return cell(x, y, k, dashed, col)
    if k == 'qd': return note(x, y, 'q', dashed, col) + f'<circle cx="{x + 4.6}" cy="{y - 1.3}" r="0.75" fill="{"none" if dashed else col}" stroke="{MUTE if dashed else "none"}" stroke-width="0.35"/>'
    if k == 'ee':
        o = note(x, y, 'q', dashed, col) + note(x + pair, y, 'q', dashed, col)
        bx1, bx2, by = x + 2.65 + (0.1 if dashed else 0), x + pair + 2.65 + (0.1 if dashed else 0), y - 3.5 * S
        if dashed: return o + f'<path d="M{bx1},{by} H{bx2} V{by + 1.3} H{bx1} Z" fill="#d6d7ea" stroke="{MUTE}" stroke-width="0.35" stroke-dasharray="0.9 0.6"/>'
        return o + f'<rect x="{bx1 - 0.18}" y="{by}" width="{bx2 - bx1 + 0.36}" height="1.3" fill="{col}"/>'
    if k.endswith('r'): return rest(x, y, k, dashed, col)
    if dashed and k == 'h':
        o = f'<ellipse cx="{x}" cy="{y}" rx="{1.18 * S / 2}" ry="{0.86 * S / 2}" fill="none" stroke="{MUTE}" stroke-width="0.45" stroke-dasharray="1.1 0.9" transform="rotate(-22 {x} {y})"/>'
    elif dashed and k == 'q':
        o = f'<ellipse cx="{x}" cy="{y}" rx="{1.18 * S / 2}" ry="{0.86 * S / 2}" fill="#d6d7ea" stroke="{MUTE}" stroke-width="0.45" stroke-dasharray="1.1 0.9" transform="rotate(-22 {x} {y})"/>'
    elif dashed and k == 'hd':
        o = f'<ellipse cx="{x}" cy="{y}" rx="{1.18 * S / 2}" ry="{0.86 * S / 2}" fill="none" stroke="{MUTE}" stroke-width="0.45" stroke-dasharray="1.1 0.9" transform="rotate(-22 {x} {y})"/><circle cx="{x + 4.6}" cy="{y - 1.3}" r="0.75" fill="none" stroke="{MUTE}" stroke-width="0.35"/>'
    else: o = head(x, y, {'q': 'filled', 'h': 'half', 'hd': 'half', 'w': 'whole'}[k], col=col, dashed=dashed)
    if k == 'hd' and not dashed: o += f'<circle cx="{x + 4.6}" cy="{y - 1.3}" r="0.75" fill="{col}"/>'
    if k != 'w':
        sx = x + (2.75 if dashed else 2.65)
        o += f'<line x1="{sx}" x2="{sx}" y1="{y - (0.1 if dashed else 0.5)}" y2="{y - 3.5 * S}" stroke="{MUTE if dashed else col}" stroke-width="{0.45 if dashed else 0.35}"' + (' stroke-dasharray="1.1 0.9"' if dashed else '') + '/>'
    return o
def rest(x, y, k, dashed=False, col=N):
    fill_ = PALE if dashed else col; st = f'stroke="{MUTE if dashed else col}" stroke-width="{0.4 if dashed else 0.35}"' + (' stroke-dasharray="0.9 0.6"' if dashed else '')
    if k == 'hr': return f'<rect x="{x - 2.2}" y="{y - S * 0.55}" width="4.4" height="{S * 0.55}" fill="{fill_}" {st}/>'   # sits on the line
    if k == 'wr': return f'<rect x="{x - 2.2}" y="{y}" width="4.4" height="{S * 0.55}" fill="{fill_}" {st}/>'               # hangs from the line
    if k == 'er': return f'<text x="{x}" y="{y + 2 * S}" text-anchor="middle" font-family="NM" font-size="{4 * S}" fill="{'#a9abd0' if dashed else col}">\U0001D13E</text>'
    return f'<text x="{x}" y="{y + 2 * S}" text-anchor="middle" font-family="NM" font-size="{4 * S}" fill="{'#a9abd0' if dashed else col}">\U0001D13D</text>'
def tsig(x, y, top=4):
    t_ = mk(top); t, b = t_.top, t_.bot
    return (f'<text x="{x}" y="{y - 0.9}" text-anchor="middle" font-family="AH" font-weight="700" font-size="7.2" fill="{N}">{t}</text>'
            f'<text x="{x}" y="{y + 6.2}" text-anchor="middle" font-family="AH" font-weight="700" font-size="7.2" fill="{N}">{b}</text>')
def tie_svg(x1, x2, y, col=N, dashed=False):
    a, b = x1 + 1.2, x2 - 1.2; m = (a + b) / 2
    if dashed: return f'<path d="M{a},{y + 2.6} Q{m},{y + 7.4} {b},{y + 2.6}" fill="none" stroke="{MUTE}" stroke-width="0.5" stroke-dasharray="0.9 0.6"/>'
    return f'<path d="M{a},{y + 2.6} Q{m},{y + 6.6} {b},{y + 2.6} Q{m},{y + 5.4} {a},{y + 2.6} Z" fill="{"none" if dashed else col}" stroke="{MUTE if dashed else col}" stroke-width="{0.35 if dashed else 0.25}"' + (' stroke-dasharray="0.9 0.6"' if dashed else '') + '/>'
def tbox(x, y):   # an empty time signature to write in
    return box(x, y - 8, w=11, h=16, dashed=True)
def line(y, x1=W): return f'<line x1="2" x2="{x1}" y1="{y}" y2="{y}" stroke="{N}" stroke-width="{gen.LW}"/>'
def barline(x, y, col=N, w=0.35): return f'<line x1="{x}" x2="{x}" y1="{y - 4.5}" y2="{y + 4.5}" stroke="{col}" stroke-width="{w}"/>'

def dw(k):
    """the drawn width of a note, rest or group, head to flag (mm)"""
    k = k.rstrip('~')
    if k in CELL:
        parts = CELL[k][0]; sp = 6.2 if k in ('s4', 'es', 'se') else 7.2
        last_kind, last_off = parts[-1]
        return last_off * sp + (6.0 if last_kind == 'r' else 6.4) + (3.4 if last_kind == 'f' else 0)
    return {'q': 6.4, 'h': 6.4, 'hd': 9.6, 'qd': 9.6, 'w': 8.4, 'qr': 5.6, 'hr': 5.2, 'wr': 5.2}[k]
GAP = 2.8   # the least white space after anything
def layout(items, ts, bars=True, x0=X0, width=W, even=False):
    """slots in proportion to length (or all alike when even), never narrower than what is drawn in them.
    Returns note xs, slot starts, bar-line xs, a slot-width list (in place of a single beat width)."""
    tot = sum(DUR[k] for k in items); nb = int(round(tot / ts)) if bars else 0
    avail = width - x0 - 4 - nb * 3.0
    wt = (lambda k: 1) if even else (lambda k: DUR[k])
    need = [dw(k) + GAP for k in items]
    lo, hi = 0.0, 60.0
    for _ in range(40):   # the beat width that fills the line
        mid = (lo + hi) / 2
        if sum(max(wt(k) * mid, n) for k, n in zip(items, need)) > avail: hi = mid
        else: lo = mid
    slots = [max(wt(k) * lo, n) for k, n in zip(items, need)]
    if sum(slots) > avail + 0.5:   # does not fit: squeeze evenly (callers shorten such lines)
        f_ = avail / sum(slots); slots = [w_ * f_ for w_ in slots]
    xs, starts, bls, x, beat = [], [], [], x0, 0
    for k, w_ in zip(items, slots):
        starts.append(x); xs.append(x + (w_ / 2 - dw(k) / 2 + 3.0 if even else 3.0)); x += w_; beat += DUR[k]
        if bars and abs(beat / ts - round(beat / ts)) < 1e-6: bls.append(x + 0.2 + (1.2 if k is items[-1] and beat >= tot - 1e-6 else 0)); x += 3.0
    return xs, starts, bls, slots
def fits(items, ts, bars=True, width=W):
    tot = sum(DUR[k] for k in items); nb = int(round(tot / ts)) if bars else 0
    return sum(dw(k) + GAP for k in items) <= width - X0 - 4 - nb * 3.0
def split_lines(bars_list, ts, most=4):
    """bars to lines: as many bars a line as fit, at most `most`"""
    lines, cur = [], []
    for b in bars_list:
        if cur and (len(cur) >= most or not fits(sum(cur + [b], []), ts)): lines.append(sum(cur, [])); cur = []
        cur.append(b)
    if cur: lines.append(sum(cur, []))
    return lines

def rrow(items, ts=4, mode='plain', cells=None, bars=True, show_ts=True, end='final', gaps=(), done_gap=None, show_bars=True, bar_col=N, ts_box=False, even=False):
    """One rhythm line. mode: 'count' (a box for the counts under each), 'beats' (a box for the number of beats), 'plain'."""
    y = 4 * S + 3; o = (line(y).replace('x1="2"', 'x1="13"') + tbox(7, y) if ts_box else line(y) + (tsig(7, y, ts) if show_ts else ''))
    xs, starts, bls, slots = layout(items, ts, bars or not show_bars, even=even)
    for i, (k, x) in enumerate(zip(items, xs)):
        if i in gaps:
            gw = min(slots[i] - 2.4, 14)
            o += box(starts[i] + slots[i] / 2, y - 20, w=gw, h=24, dashed=True)
            if i == done_gap: o += note(starts[i] + slots[i] / 2 - dw(k) / 2 + 3.0, y, k, col=C)   # centred in the box
            continue
        o += note(x, y, k)
    if show_bars:
        for b in (bls[:-1] if end else bls): o += barline(b, y, col=bar_col)
    if end == 'final': o += barline(bls[-1] - 1.5 if bls else W - 3.5, y) + barline(bls[-1] if bls else W - 2, y, w=1.0)
    elif end == 'bar' and bls: o += barline(bls[-1], y)
    for i, k in enumerate(items):   # ties: a curve under the two heads
        if k.endswith('~') and i + 1 < len(items) and i not in gaps and i + 1 not in gaps: o += tie_svg(xs[i], xs[i + 1], y)
    h = y + (9.5 if any(k in ('qr', 'er_e', 'e_er') or k.endswith('~') for k in items) else 7)
    labels = counts(items, ts) if mode == 'count' else None
    if mode in ('count', 'beats'):
        for i, (k, x) in enumerate(zip(items, xs)):
            if i in gaps: continue
            lab_ = labels[i] if labels else ''
            bw = 6.5 if mode == 'beats' or len(lab_) <= 1 else max(9.0, 2.1 * len(lab_) + 1.5)
            bw = min(bw, slots[i] - 2.4)
            txt = cells.get(i, '') if cells else ''
            cx = (x + 0.3) if bw <= 7 else (starts[i] + bw / 2 + 0.6)
            o += box(cx, h, w=bw, h=8, txt=txt, hand=bool(txt))
        h += 10
    return svg(W, h, o), xs, starts, bls, slots

# ---------- material ----------
def bar_of(rng, ts, pool, want=None):
    """one bar of `ts` beats from the pool, written as theory books write it: a minim rest only on beat 1
    (or beat 3 of 4/4), never two rests side by side, never a bar of rests only; `want` in it about two bars in three
    (one in three when it fills the bar)"""
    for _ in range(400):
        bar, t = [], 0
        while t < ts:
            opts = [p for p in pool if DUR[p] <= ts - t + 1e-9 and not (p == 'hr' and (ts == 3 or not (t == 0 or (ts == 4 and t == 2)))) and not (p in ('qde', 'eqe') and ts == 4 and t not in (0, 2))]
            k = rng.choice(opts)
            if k.endswith('r') and bar and bar[-1].endswith('r'): continue
            bar.append(k); t += DUR[k]
        if all(p.endswith('r') for p in bar): continue
        if sum(heads(k) - 1 for k in bar) > (3 if ts >= 4 else 2): continue   # not too many beamed notes: they crowd the line
        if 'hr' in bar and ts == 2: continue
        p_want = 0.33 if want == 'w' else 0.67
        if want and want not in bar and rng.random() < p_want: continue
        if want == 'w' and 'w' in bar and rng.random() < 0.4: continue
        return bar
    return ['q'] * ts
def bars_of(rng, n, ts, pool, want=None):
    bars = [bar_of(rng, ts, pool, None if want == 'tie' else want) for _ in range(n)]
    while len(bars) > 1 and not fits(sum(bars, []), ts): bars.pop()   # a crowded row loses a bar
    if want == 'tie':   # tie the last note of a bar to the first of the next, about two bar lines in three
        for i in range(len(bars) - 1):
            a, b = bars[i][-1], bars[i + 1][0]
            if a in ('q', 'h', 'hd') and b in ('q', 'h') and rng.random() < 0.67: bars[i][-1] = a + '~'
    return sum(bars, [])
def label(k, b, ts):
    k = k.rstrip('~')
    if comp(ts):
        q0 = int(round(b * 2)) % ts.top; n = int(round(DUR[k] * 2))
        return ' '.join(str((q0 + j) % ts.top + 1) for j in range(n))
    if cut(ts):   # 2/2: a minim is the beat, a crotchet half of it
        bb = b % 4; mn = int(bb // 2) + 1; on = abs(bb % 2) < 1e-6   # back to 1 in every bar
        if k in ('w',): return '1 2'
        if k in ('h', 'hr'): return str(mn) if on else '+'
        return (str(mn) if on else '+')
    n = int(b) % int(ts) + 1; nx = (int(b) + 1) % int(ts) + 1
    special = {'ee': f'{n} +', 's4': f'{n} e + a', 'es': f'{n} + a', 'se': f'{n} e +', 'e_er': f'{n} +', 'er_e': f'{n} +', 'qde': f'{n} {nx} +',
               'eqe': f'{n} + ({nx}) +', 'eds': f'{n} (e +) a', 'tri': f'{n} + a'}
    if k in special: return special[k]
    return ' '.join(str((int(b) + j) % int(ts) + 1) for j in range(int(DUR[k])))
def counts(items, ts):
    out, beat = [], 0
    for k in items: out.append(label(k, beat, ts)); beat += DUR[k]
    return out
def loose(rng, pool, beats):
    """an unbarred row for 'how many beats': no two rests side by side, about `beats` beats"""
    items, t = [], 0
    while t < beats and sum(heads(k) for k in items) < 14:   # never more than about 14 heads on a line: they would crowd
        k = rng.choice([p for p in pool if p != 'wr' and DUR[p] <= beats - t] or ['q'])
        if k.endswith('r') and items and items[-1].endswith('r'): continue
        if sum(heads(x) for x in items) + heads(k) > 15: continue
        items.append(k); t += DUR[k]
    return items
def gap_row(rng, ts, pool, n):
    """bars with one note missing from each: never the whole bar, so there is always something to count"""
    gn = ('qd', 'hd') if comp(ts) else ('q', 'h') if cut(ts) else ('q', 'h', 'hd', 'w')
    bars, gaps_ = [], []
    for b in range(n):
        for _ in range(60):
            bar = bar_of(rng, ts, [p for p in pool if p != 'wr'])
            cand = [i for i, k in enumerate(bar) if k.rstrip('~') in gn and len(bar) > 1 and not (i > 0 and bar[i - 1].endswith('~'))]
            if cand: break
        else: bar = ['qd', 'qd'] if comp(ts) else ['q'] * int(ts); cand = list(range(len(bar)))
        bars.append([k.rstrip('~') for k in bar]); gaps_.append(rng.choice(cand))
    while len(bars) > 1 and not fits(sum(bars, []), ts): bars.pop(); gaps_.pop()
    items, gaps = [], []
    for bar, g in zip(bars, gaps_): gaps.append(len(items) + g); items += bar
    assert all(abs(sum(DUR[k] for k in b_) - ts) < 1e-6 for b_ in bars)
    return items, gaps
def notes_of(pool): return [p for p in pool if p in ('q', 'h', 'hd', 'w')]   # the single notes a gap or a box can ask for
def simple_of(pool): return [p for p in pool if p not in COMPOUND_ONLY]

# ---------- the weeks ----------
TWINKLE = ['q', 'q', 'q', 'q', 'q', 'q', 'h'] * 6
HOTCROSS = ['q', 'q', 'h', 'q', 'q', 'h', 'ee', 'ee', 'ee', 'ee', 'q', 'q', 'h']
AUCLAIR = (['q', 'q', 'q', 'q', 'h', 'h', 'q', 'q', 'q', 'q', 'w']) * 2
MARY = ['q', 'q', 'q', 'q', 'q', 'q', 'h', 'q', 'q', 'h', 'q', 'q', 'h', 'q', 'q', 'q', 'q', 'q', 'q', 'q', 'q', 'q', 'q', 'q', 'q', 'w']
ODE = ['q'] * 12
WEEKS1 = [
    dict(w=1, new='qh', pool=['q', 'h'], ts=4, title='Crotchets and minims', kick='Meet the crotchet and the minim',
         remember='<b>crotchet</b> One beat: a filled head and a stem. Say walk on each one. <b>minim</b> Two beats: a hollow head and a stem. Play it on the first beat and hold it through the second: count it 1 2.',
         tune=('Twinkle, Twinkle, Little Star', TWINKLE)),
    dict(w=2, new=None, pool=['q', 'h'], ts=3, title='Three beats in a bar: 3/4', kick='Meet 3/4',
         remember='<b>3/4</b> A time signature: three crotchet beats in every bar. Count 1 2 3, 1 2 3.', tune=None),
    dict(w=3, new='ee', pool=['q', 'h', 'ee'], ts=[4, 3], title='Quavers: two in a beat', kick='Meet the quavers',
         remember='<b>quaver</b> Half a beat. Two quavers joined by a beam make one beat. Say run-ning; count 1 +.',
         tune=('Hot Cross Buns', HOTCROSS)),
    dict(w=4, new='hd', pool=['q', 'ee', 'h', 'hd'], ts=[3, 4], title='The dotted minim: three beats', kick='Meet the dotted minim',
         remember='<b>dotted minim</b> Three beats: a minim with a dot after it. The dot adds half the note: 2 + 1 = 3. Count it 1 2 3.', tune=None),
    dict(w=5, new='qr', pool=['q', 'ee', 'h', 'hd', 'qr'], ts=[4, 3], title='The crotchet rest', kick='Meet the crotchet rest',
         remember='<b>crotchet rest</b> One beat of silence. Count it, but do not play.', tune=None),
    dict(w=6, new='hr', pool=['q', 'ee', 'h', 'hd', 'qr', 'hr'], ts=[4, 3], title='The minim rest', kick='Meet the minim rest',
         remember='<b>minim rest</b> Two beats of silence. It sits on top of the line.', tune=None),
    dict(w=7, new='w', pool=['q', 'ee', 'qr', 'h', 'hr', 'hd', 'w'], ts=4, title='The semibreve: four beats', kick='Meet the semibreve',
         remember='<b>semibreve</b> A note four beats long: a hollow head with no stem. Count it 1 2 3 4.',
         tune=('Au clair de la lune', AUCLAIR)),
    dict(w=8, new=None, pool=['q', 'ee', 'qr', 'h', 'hr'], ts=2, title='Two beats in a bar: 2/4', kick='Meet 2/4',
         remember='<b>2/4</b> A time signature: two crotchet beats in every bar. Count 1 2, 1 2.', tune=None),
    dict(w=9, new=None, pool=['q', 'ee', 'qr', 'h', 'hr', 'hd', 'w'], ts=None, title='Two, three or four?', kick='Review', review=True,
         remember='Read the time signature first: the top number is the beats in each bar. Then count every bar, the rests too.', tune=('Mary had a little lamb', MARY)),
]
JINGLE = ['q', 'q', 'h', 'q', 'q', 'h', 'q', 'q', 'qde', 'w']
ROWROW = ['qd', 'qd', 'q_e', 'qd', 'q_e', 'q_e', 'hd', 'eee', 'eee', 'eee', 'eee', 'q_e', 'q_e', 'hd']
WEEKS2 = [
    dict(w=1, new='tie', pool=['q', 'ee', 'h', 'hd', 'qr'], ts=[4, 3], title='Ties', kick='Meet the tie',
         remember='<b>tie</b> A curve that joins two notes into one sound. Play the first note and hold it through the second: their beats add up.', tune=None),
    dict(w=2, new='qde', pool=['q', 'ee', 'h', 'hd', 'qr', 'qde'], ts=[4, 3], title='The dotted crotchet', kick='Meet the dotted crotchet',
         remember='<b>dotted crotchet</b> One and a half beats: a crotchet with a dot. A quaver often follows it, and together they make two beats: count 1 2 +.',
         tune=('Jingle Bells, the chorus', JINGLE, 4)),
    dict(w=3, new='e_er', pool=['q', 'ee', 'h', 'qr', 'qde', 'e_er', 'er_e'], ts=[4, 3], title='One quaver, and the quaver rest', kick='Meet the quaver rest',
         remember='<b>quaver</b> On its own a quaver has a flag. <b>quaver rest</b> Half a beat of silence. A quaver and a quaver rest make one beat: count 1 +.', tune=None),
    dict(w=4, new='s4', pool=['q', 'ee', 'h', 'hd', 'qr', 's4'], ts=[4, 2], title='Semiquavers: four in a beat', kick='Meet the semiquavers',
         remember='<b>semiquaver</b> A quarter of a beat. Four semiquavers joined by two beams make one beat: count 1 e + a.', tune=None),
    dict(w=5, new='es', pool=['q', 'ee', 'h', 'qr', 's4', 'es', 'se'], ts=[4, 3], title='Quavers and semiquavers together', kick='Mix them',
         remember='<b>a quaver and two semiquavers</b> One beat: count 1 + a. <b>two semiquavers and a quaver</b> One beat: count 1 e +.', tune=None),
    dict(w=6, new=None, pool=['q', 'ee', 'h', 'hd', 'qr', 'hr', 'qde', 'e_er', 'er_e', 's4', 'es', 'se'], ts=[4, 3, 2], title='Everything so far', kick='Review', review=True,
         remember='Count every beat aloud. Split a beat into 1 + for quavers and 1 e + a for semiquavers.', tune=None),
    dict(w=7, new='68', pool=['eee', 'qd', 'q_e', 'hd'], ts='68', title='Six quavers in a bar: 6/8', kick='Meet 6/8',
         remember='<b>6/8</b> Six quavers in every bar, in two groups of three. Count 1 2 3 4 5 6; each group of three is one big beat.',
         tune=('Row, Row, Row Your Boat', ROWROW, '68')),
    dict(w=8, new=None, pool=['q', 'ee', 'h', 'hd', 'qr', 'qde', 'eee', 'qd', 'q_e'], ts=[3, '68'], title='Three crotchets or six quavers?', kick='Review', review=True,
         remember='<b>3/4</b> Three crotchet beats: count 1 2 3. <b>6/8</b> Two groups of three quavers: count 1 2 3 4 5 6.', tune=None),
    dict(w=9, new=None, pool=['q', 'ee', 'h', 'hd', 'qr', 'hr', 'qde', 'e_er', 'er_e', 's4', 'es', 'se', 'eee', 'qd', 'q_e'], ts=[4, '68', 3, 2], title='Every rhythm', kick='Review', review=True,
         remember='Read the time signature first. Then count every bar aloud, the rests too.', tune=None),
]
SIMPLE3 = ['q', 'ee', 'h', 'hd', 'qr', 'hr', 'qde', 'e_er', 'er_e', 's4', 'es', 'se', 'eqe', 'eds', 'tri']
WEEKS3 = [
    dict(w=1, new='eqe', pool=['q', 'ee', 'h', 'hd', 'qr', 'eqe'], ts=[4, 3], title='Syncopation', kick='Meet syncopation',
         remember='<b>syncopation</b> A note that starts between the beats and is held over the next beat. Quaver, crotchet, quaver: count 1 + (2) +.', tune=None),
    dict(w=2, new='eds', pool=['q', 'ee', 'h', 's4', 'qr', 'eds'], ts=[4, 2], title='The dotted quaver', kick='Meet the dotted quaver',
         remember='<b>dotted quaver and semiquaver</b> One beat, long and short: the dotted quaver takes three quarters of it, the semiquaver the last quarter. Count 1 (e +) a.', tune=None),
    dict(w=3, new='tri', pool=['q', 'ee', 'h', 'qr', 'tri'], ts=[4, 3], title='Triplets: three in a beat', kick='Meet the triplet',
         remember='<b>triplet</b> Three quavers in the time of two, marked with a 3. Together they make one beat: count 1 + a.', tune=None),
    dict(w=4, new=None, pool=SIMPLE3, ts=[4, 3, 2], title='Everything in simple time', kick='Review', review=True,
         remember='Split the beat the way the notes ask: 1 + for quavers, 1 e + a for semiquavers, 1 + a for a triplet.', tune=None),
    dict(w=5, new='98', pool=['eee', 'qd', 'q_e', 'hd'], ts='98', title='Nine quavers in a bar: 9/8', kick='Meet 9/8',
         remember='<b>9/8</b> Nine quavers in every bar, in three groups of three. Count 1 to 9; each group of three is one big beat.', tune=None),
    dict(w=6, new='128', pool=['eee', 'qd', 'q_e', 'hd'], ts=['128', '68'], title='Twelve quavers in a bar: 12/8', kick='Meet 12/8', alt=False,
         remember='<b>12/8</b> Twelve quavers in every bar, in four groups of three. Count 1 to 12; each group of three is one big beat.', tune=None),
    dict(w=7, new='22', pool=['q', 'h', 'w', 'qr', 'hr'], ts='22', title='Two minim beats: 2/2', kick='Meet 2/2',
         remember='<b>2/2</b> Two minim beats in every bar. Count 1 2; a crotchet between the beats is +.', tune=None),
    dict(w=8, new=None, pool=['eee', 'qd', 'q_e', 'hd'], ts=['68', '98', '128'], title='Six, nine or twelve?', kick='Review', review=True, alt=False,
         remember='In 6/8, 9/8 and 12/8 the quavers come in groups of three. Count the quavers, then the groups.', tune=None),
    dict(w=9, new=None, pool=SIMPLE3 + ['eee', 'qd', 'q_e', 'w'], ts=[4, '98', '22', '68', 3, '128'], title='Every time signature', kick='Review', review=True,
         remember='Read the time signature first: crotchet beats, quavers in threes, or minim beats. Then count every bar aloud.', tune=None),
]
WEEKS = {1: WEEKS1, 2: WEEKS2, 3: WEEKS3}[BOOK]
def an(p): n = NAME[p]; return n if n.split()[0] in ('two', 'three', 'four') else ('an ' if n[0] in 'aeiou' else 'a ') + n
def alt(wk): return wk.get('alt', wk['w'] % 2 == 0)   # even weeks: note sums, balance the scales, full bar hunt
def WANT(wk): return 'tie' if (BOOK == 2 and wk.get('review')) else {'qh': 'h'}.get(wk['new'], wk['new'])
def ts_of(wk, r):
    t = wk['ts'] or [4, 3, 2]
    return mk(t[r % len(t)] if isinstance(t, list) else t)
def one_ts(wk): return mk(wk['ts']) if isinstance(wk['ts'], (int, str)) and wk['ts'] else None
def comp_week(wk): return all(comp(ts_of(wk, r)) or cut(ts_of(wk, r)) for r in range(4))
def pool_for(wk, ts):
    ts = mk(ts)
    if comp(ts): return [p for p in wk['pool'] if (p in COMPOUND_ONLY or p == 'hd') and DUR[p] <= ts + 1e-9]
    if cut(ts): return [p for p in wk['pool'] if p in ('q', 'h', 'w', 'qr', 'hr')]
    return [p for p in wk['pool'] if p not in COMPOUND_ONLY and DUR[p] <= ts]

PAGES, ANS, KEYS = [], {}, []
FIT = {}
def nf(key, base, low=1): return max(low, base - FIT.get(key, 0))   # rows on a page, fewer when it did not fit
def page(w, d, kick, title, remember, body, foot=True):
    pn = len(PAGES) + 2; KEYS.append(f'w{w}d{d}')
    PAGES.append(gen.page(RH, f'Week {w}', f'Week {w} · Day {d} · {kick}', title, remember, body, pn, foot))
SP = lambda mm: f'<div style="height:{mm}mm"></div>'

def day1(wk, rng):
    w, new, ts = wk['w'], wk['new'], ts_of(wk, 0); a = {}
    y = 4 * S + 3
    TRACE2 = {'eqe': ['eqe', 'q', 'q', 'eqe', 'h'], 'eds': ['eds', 'eds', 'q', 'q', 'eds', 'q', 'h'], 'tri': ['tri', 'q', 'tri', 'q', 'tri', 'tri', 'h'],'tie': ['q', 'q', 'h~', 'h', 'q', 'q'], 'qde': ['qde', 'q', 'q', 'qde', 'h'], 'e_er': ['e_er', 'q', 'er_e', 'q', 'e_er', 'e_er', 'h'],
              's4': ['s4', 'q', 's4', 'q', 's4', 's4', 'h'], 'es': ['es', 'q', 'se', 'q', 'es', 'se', 'h']}
    if new and new not in ('68', '98', '128', '22'):
        k = new
        tt = 3 if k == 'hd' else 4
        items = TRACE2[k] if k in TRACE2 else ['q', 'q', 'h'] * 4 if k == 'qh' else ['ee', 'ee', 'q', 'q'] * 2 if k == 'ee' else ['hd'] * 6 if k == 'hd' else [k] * ({1: 8, 2: 4, 4: 2}[DUR[k]] * (1 if k == 'qr' else 2))
        def tline(mode):
            xs, starts, bls, _sl = layout(items, tt)
            o = line(y) + tsig(7, y, tt)
            for i, x in enumerate(xs):
                kk = items[i].rstrip('~')
                if mode == 'trace':
                    o += note(x, y, items[i], dashed=(i > 0))
                    if items[i].endswith('~'): o += tie_svg(x, xs[i + 1], y, dashed=True)
                else:
                    sp = 6.2 if kk in ('s4', 'es', 'se') else 7.2
                    offs = [off * sp for kind, off in CELL[kk][0]] if kk in CELL else [0]
                    o += ''.join(f'<circle cx="{x + d}" cy="{y}" r="0.7" fill="{MUTE}"/>' for d in offs)
            for b in bls[:-1]: o += barline(b, y)
            return svg(W, y + 8, o + barline(bls[-1] - 1.0, y) + barline(bls[-1], y, w=1.0))
        how = {'eqe': 'Trace the dotted notes: a quaver with a flag, a crotchet, a quaver with a flag. On the next line, draw the same notes on the small dots. Count 1 + (2) +, and hold the crotchet over the beat.',
               'eds': 'Trace the dotted notes: a quaver with a dot, then a semiquaver with its short second beam. On the next line, draw the same notes on the small dots. Count 1 (e +) a.',
               'tri': 'Trace the dotted triplets: three heads, one beam, and the 3 above. On the next line, draw the same notes on the small dots. Count 1 + a.',
               'tie': 'Trace the dotted notes and the dotted curve, the tie, under them. On the next line, draw the same notes and the tie on the small dots. Count 1 2 3 4, 1 2 3 4, and hold the tied notes as one sound.',
               'qde': 'Trace the dotted notes: a crotchet with a dot, then a quaver with a flag. On the next line, draw the same notes on the small dots. Count 1 2 + as you go.',
               'e_er': 'Trace the dotted quavers with their flags and the pale quaver rests. On the next line, draw the same on the small dots. Count 1 + for every beat.',
               's4': 'Trace the dotted semiquavers: four heads, four stems, two beams. On the next line, draw the same notes on the small dots. Count 1 e + a.',
               'es': 'Trace the dotted notes: watch where the second beam goes. On the next line, draw the same notes on the small dots. Count 1 + a, then 1 e +.',
               'qh': 'Trace the dotted notes: a crotchet is a filled head and a stem, a minim a hollow head and a stem. On the next line, draw the same notes on the small dots: crotchet, crotchet, minim. Count 1 2 3 4 as you go.',
               'ee': 'Trace the dotted notes: two filled heads, two stems, then the beam that joins them. On the next line, draw the same notes on the small dots: a pair of quavers on each pair of dots, a crotchet on each single dot. Say run-ning, run-ning, walk, walk.',
               'hd': 'Trace the dotted outlines: a hollow head, the stem up on the right, then the dot just after the head. On the next line, draw a dotted minim on every small dot. Count 1 2 3 for each.',
               'q': 'Trace the dotted crotchets: the filled head, then the stem up on the right. On the next line, draw a crotchet on every small dot. Say walk on each one.',
               'qr': 'Trace the pale crotchet rests: start at the top, zig, zag, then the curl. On the next line, draw a crotchet rest on every small dot. Count each beat in a whisper.',
               'h': 'Trace the dotted minims: the hollow head, then the stem up on the right. On the next line, draw a minim on every small dot. Say 1 2, 3 4 as you go.',
               'hr': 'Trace the dotted minim rests: a small block sitting on top of the line. On the next line, draw one on every small dot. Count 1 2, 3 4 in a whisper.',
               'w': 'Trace the dotted semibreves: a hollow head, no stem. On the next line, draw one on every small dot. Count 1 2 3 4 for each.'}[k]
        a1 = act(1, 'Trace, then draw', how, tline('trace') + SP(4) + tline('draw'), 1)
    else:   # a new time signature or a review: count the beats
        tss = [ts_of(wk, i) for i in range(2)]
        rows = [bars_of(rng, nbars_c(t_) if comp(t_) else 2 if t_ == 4 else 3, t_, pool_for(wk, t_)) for t_ in tss]
        f = ''.join(rrow(r, tss[i], 'count', {0: counts(r, tss[i])[0]} if i == 0 else None)[0] + SP(5 - 2 * min(FIT.get(f"w{w}d1", 0), 2)) for i, r in enumerate(rows))
        a['d1c'] = [counts(r, tss[i]) for i, r in enumerate(rows)]
        cq = (' In 6/8, 9/8 or 12/8 count the quavers.' if any(comp(t_) for t_ in tss) else '') + (' In 2/2 count the minim beats: 1 2, with + between them.' if any(cut(t_) for t_ in tss) else '')
        nr = 'note or rest' if any(p.endswith('r') for p in wk['pool']) else 'note'
        a1 = act(1, 'Count the beats', f'Under each {nr}, write the beat it starts on; under a long note, all of its beats.{cq} Then clap the line, counting aloud. The first is done.', f, 1)
    known = [p for p in simple_of(wk['pool']) if p != 'wr']
    if comp_week(wk):   # 6/8 only: more counting in quavers
        tc = ts_of(wk, 0); rows = [bars_of(rng, 4, tc, pool_for(wk, tc)) for _ in range(2)]
        f = ''.join(rrow(it, tc, 'count', {0: counts(it, tc)[0]} if (cut(tc) and i_ == 0) else None)[0] + SP(5) for i_, it in enumerate(rows))
        a['d1'] = [counts(it, tc) for it in rows]
        if cut(tc): a2 = act(2, 'Count the beats', 'Write the count under each note or rest: 1 or 2 on a minim beat, + between the beats. The first is done.', f, 1)
        else: a2 = act(2, 'Count the quavers', f'Write the quaver counts under each note: 1 to {tc.top} in every bar. A dotted crotchet takes three counts, a dotted minim six.', f, 1)
    elif all(DUR[p] == 1 for p in known) and BOOK == 1:   # every value is one beat: count the beats in the bar instead
        rows = [bars_of(rng, 3, 4, known) for _ in range(3)]
        f = ''.join(rrow(it, 4, 'count', {0: '1'} if i == 0 else None)[0] + SP(2) for i, it in enumerate(rows))
        a['d1'] = [counts(it, 4) for it in rows]
        a2 = act(2, 'Count the beats', 'Write the count under each ' + (' and '.join(NAME[p] for p in known)) + ': 1 2 3 4 in every bar. Then say it aloud. The first is done.', f, 1)
    elif alt(wk):
        f, a['d1'] = note_sums(wk, rng, 4 if new else 3)
        a2 = act(2, 'Note sums', 'Add up the beats of the ' + ('notes and rests' if any(p.endswith('r') for p in wk['pool']) else 'notes') + '. Write the total in the box. The first is done.', f, 1)
    else:
        rows = [loose(rng, known, 12) for _ in range(3 if new else 2)]
        f = ''.join(rrow(it, 4, 'beats', {0: str(DUR[it[0]])} if i == 0 else None, bars=False, show_ts=False, end=None, even=True)[0] + SP((2 if new else 5) - min(FIT.get(f"w{w}d1", 0), 2)) for i, it in enumerate(rows))
        a['d1'] = [[DUR[k] for k in it] for it in rows]
        a2 = act(2, 'How many beats?', 'Write the number of beats under each ' + ('note or rest' if any(p.endswith('r') for p in known) else 'note') + ': ' + ', '.join(f'{an(p)} {DUR[p]}' for p in known[:6]) + (', and so on' if len(known) > 6 else '') + '. The first is done.', f, 1)
    page(w, 1, wk['kick'], wk['title'], wk['remember'], a1 + a2); ANS[w] = a

def day2(wk, rng):
    rows = []
    for r in range(nf(f"w{wk['w']}d2", 5)):
        ts = ts_of(wk, r); rows.append((ts, bars_of(rng, nbars_c(ts) if comp(ts) else {4: 3, 3: 3, 2: 5}[ts], ts, pool_for(wk, ts), WANT(wk))))
    f = ''.join(rrow(it, ts, 'count', {0: counts(it, ts)[0]} if i == 0 else None)[0] + SP(1.5) for i, (ts, it) in enumerate(rows))
    ANS[wk['w']]['d2'] = [counts(it, ts) for ts, it in rows]
    longs = [p for p in wk['pool'] if DUR[p] > 1] if BOOK == 1 else []
    lt = (' A ' + ' or a '.join(NAME[p] for p in longs) + ' gets all of its beats in one box' + (': in 3/4 a minim can be 1 2 or 2 3.' if 3 in (wk['ts'] if isinstance(wk['ts'], list) else [wk['ts']]) else ', for example 3 4.')) if longs else ''
    rt = ' Count the rests too.' if any(p.endswith('r') or p in ('e_er', 'er_e') for p in wk['pool']) else ''
    if 'ee' in wk['pool']: rt = ' A pair of quavers shares one box: 1 +.' + rt
    if BOOK > 1: rt = ' A long note or a beamed group gets all of its counts in one box.' + rt
    if any(p in ('s4', 'es', 'se') for p in wk['pool']): rt += ' Semiquavers: 1 e + a.'
    if any(comp(ts_of(wk, r)) for r in range(4)): rt += ' In 6/8, 9/8 or 12/8 count the quavers.'
    if any(cut(ts_of(wk, r)) for r in range(4)): rt += ' In 2/2 count the minim beats: 1 2, a crotchet off the beat is +.'
    if comp_week(wk): lt = ''
    a1 = act(1, 'Count it', f'Write a count in every box: the beat you play, then the beats you hold.{lt}{rt} Then clap the line, counting aloud. The first is done.', f, 2)
    page(wk['w'], 2, 'Count it', 'Count every beat', '', a1)

def day3(wk, rng):
    rows, ans = [], []
    for r in range(nf(f"w{wk['w']}d3", 7)):
        ts = ts_of(wk, r); nb = nbars_c(ts) if comp(ts) else {4: 3, 3: 3, 2: 5}[ts]
        if wk['w'] == 1: nb = [3, 2, 4, 3, 4, 2, 3][r % 7]
        it = bars_of(rng, nb, ts, pool_for(wk, ts), WANT(wk)); rows.append((ts, it))
        pos, beat = [], 0; tot = sum(DUR[k] for k in it)
        for i, k in enumerate(it):
            beat += DUR[k]
            if beat % ts == 0 and beat < tot: pos.append(sum(heads(x) for x in it[:i + 1]))
        ans.append(pos)
    f = ''.join((rrow(it, ts, bar_col=C)[0] if i == 0 else rrow(it, ts, show_bars=False, bars=False)[0]) + SP(2) for i, (ts, it) in enumerate(rows))
    ANS[wk['w']]['d3'] = ans
    anyc = any(comp(ts_of(wk, r)) for r in range(6))
    t = ('Each line has its time signature: the top number is the beats in every bar' + ('; in 6/8, 9/8 and 12/8 it is the quavers.' if anyc else '.')) if not one_ts(wk) else \
        (f'Each line is in {tsname(one_ts(wk))}: {one_ts(wk).top} quavers in every bar.' if comp(one_ts(wk)) else f'Each line is in 2/2: two minim beats in every bar.' if cut(one_ts(wk)) else f'Each line is in {tsname(one_ts(wk))}: {["", "", "two", "three", "four"][int(one_ts(wk))]} beats in every bar.')
    a1 = act(1, 'Add the bar lines', f'{t} Count the beats and draw a bar line after every full bar. The final bar line is already there. The first line is done.', f, 2)
    page(wk['w'], 3, 'Bar lines', 'Full bars', '', a1)

def day4(wk, rng):
    if alt(wk):
        f, ans = balance(wk, rng, nf(f"w{wk['w']}d4", 7))
        ANS[wk['w']]['d4'] = ans
        nts = notes_of(wk['pool'])
        a1 = act(1, 'Balance the scales', 'Both sides of each = must last the same number of beats. Count both sides, then draw one note in the dotted box: ' + ', '.join(f'{an(p)} ({DUR[p]})' for p in nts) + '. The first is done.', f, 2)
        page(wk['w'], 4, 'Balance it', 'Make both sides the same', '', a1); return
    rows, ans = [], []
    nts = notes_of(wk['pool'])
    for r in range(nf(f"w{wk['w']}d4", 7)):
        ts = ts_of(wk, r); items, gaps = [], []
        items, gaps = gap_row(rng, ts, pool_for(wk, ts), nbars_c(ts) if comp(ts) else {4: 3, 3: 3, 2: 4}[ts])
        rows.append((ts, items, gaps)); ans.append([NAME[items[g]] for g in gaps])
    f = ''.join(rrow(it, ts, gaps=g, done_gap=(g[0] if i == 0 else None), even=True)[0] + SP(2) for i, (ts, it, g) in enumerate(rows))
    ANS[wk['w']]['d4'] = ans
    c68 = 'a dotted crotchet if 3 quavers are missing, a dotted minim if 6 are missing'
    if all(cut(r[0]) for r in rows): c68 = 'a crotchet if half a beat is missing, a minim if one minim beat is missing'
    opts = c68 if comp_week(wk) else ', '.join(f'a {NAME[p]} if {DUR[p]} {"beat is" if DUR[p] == 1 else "beats are"} missing' for p in nts) + ('; in 6/8, 9/8 or 12/8, ' + c68 if any(comp(r[0]) for r in rows) else '')
    a1 = act(1, 'Complete the bar', f'Each bar has a gap. Count the beats the bar already has, then draw one note in the gap: {opts}. The first is done.', f, 2)
    page(wk['w'], 4, 'Complete it', 'Make every bar full', '', a1)

def day5(wk, rng):
    if wk['tune']:
        name, rh = wk['tune'][:2]; ts = mk(wk['tune'][2] if len(wk['tune']) > 2 else 4)
        barsl, cur, t = [], [], 0
        for k in rh:
            cur.append(k); t += DUR[k]
            if abs(t - ts) < 1e-6: barsl.append(cur); cur, t = [], 0
        lines = split_lines(barsl, ts); tss = [ts] * len(lines)
        intro = f'This is the rhythm of {name}.'
        if len(lines) < 2:
            more = split_lines([bar_of(rng, ts, pool_for(wk, ts), WANT(wk)) for _ in range(8)], ts)[:2]
            lines += more; tss += [ts] * len(more)
            intro = f'Line 1 is the rhythm of {name}; the other lines use notes you know.'
    else:
        tss = [ts_of(wk, i) for i in range(3)]; ts = tss[0]
        lines = [split_lines([bar_of(rng, t_, pool_for(wk, t_), None) for _ in range(nbars_c(t_) if comp(t_) else {4: 4, 3: 5, 2: 5}[t_])], t_, most=5)[0] for t_ in tss]
        name = 'the rhythm'; intro = 'A rhythm with the ' + ('notes and rests' if any(p.endswith('r') for p in wk['pool']) else 'notes') + ' you know.'
    f = ''.join(rrow(ln, tss[i], end=('final' if i == len(lines) - 1 else 'bar'), show_ts=(i == 0 or tss[i] != tss[i - 1]))[0] + SP(4) for i, ln in enumerate(lines))
    grid = ('<div class="week"><span></span>' + ''.join(f'<span class="d">{d}</span>' for d in ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']) +
            ''.join(f'<span>{t_}</span>' + '<span class="c"></span>' * 7 for t_ in ['I counted it aloud', 'I clapped it', 'I played it on middle C']) + '</div>')
    allk = {k for ln in lines for k in ln}
    hold = '; keep your hands together through each long note' if {k.rstrip('~') for k in allk} & {'h', 'w', 'hd', 'qd'} else ''
    opn = ('; open them on each rest' if allk & {'qr', 'hr', 'e_er', 'er_e'} else '')
    a1 = act(1, 'Clap and count', f'{intro} 1. Count it aloud. 2. Clap it while you count{hold}{opn}. 3. Play it on middle C. Tick a circle for each, every day.', f + grid, 2)
    cl = lines[:max(1, 2 - FIT.get(f"w{wk['w']}d5", 0))]
    f2 = ''.join(rrow(ln, tss[i], 'count', {0: counts(ln, tss[i])[0]} if i == 0 else None, show_ts=(i == 0 or tss[i] != tss[i - 1]), end=('final' if ln is lines[-1] else 'bar'))[0] + SP(1.5) for i, ln in enumerate(cl))
    ANS[wk['w']]['d5'] = sum((counts(ln, tss[i]) for i, ln in enumerate(cl)), [])
    what = 'the first line' if len(cl) == 1 else 'both lines'
    a2 = act(2, 'Count it on paper', f'Write the counts under {what}: the beat each ' + ('note or rest' if any(p.endswith('r') for p in wk['pool']) else 'note') + f' starts on, and all the beats of a long note. The first is done.', f2, 1)
    page(wk['w'], 5, 'Play it', (wk['tune'][0] + ': the rhythm') if wk['tune'] else 'Clap the rhythm', '', a1 + a2)

def wrong_row(rng, ts, pool, show_ring, wrong=None):
    bars = [bar_of(rng, ts, [p for p in pool if p != 'wr']) for _ in range(nbars_c(ts) if comp(ts) else {4: 3, 3: 3, 2: 4}[ts])]
    wrong = rng.randrange(len(bars)) if wrong is None else wrong % len(bars); b = bars[wrong]
    if comp(ts):   # 6/8: one group of three quavers too many or too few
        if len(b) > 1 and rng.random() < 0.5: b.pop(rng.randrange(len(b)))
        elif b == ['hd']: b[0] = 'qd'
        else: b.append('eee')
    else:
        orig = list(b)
        if rng.random() < 0.5 and 'h' in b: b[b.index('h')] = 'q'        # one beat short
        elif rng.random() < 0.5 and len(b) > 1 and 'q' in b: b.remove('q')
        else: b.append('q')                                               # one beat long
        t_, ok = 0, True
        for k in b:
            if k == 'hr' and not (t_ == 0 or (ts == 4 and t_ == 2)): ok = False
            t_ += DUR[k]
        if not ok or all(k.endswith('r') or k in ('er_e',) for k in b) or any(a_.endswith('r') and c_.endswith('r') for a_, c_ in zip(b, b[1:])):
            b[:] = orig + ['q']
    while len(bars) > 2 and max(sum(dw(k) + GAP for k in b_) for b_ in bars) * len(bars) > W - X0 - 4 - len(bars) * 3.0:   # too crowded: one bar fewer
        drop = len(bars) - 1 if wrong != len(bars) - 1 else 0
        bars.pop(drop)
        if drop < wrong: wrong -= 1
    sums_ = [sum(DUR[k] for k in b_) for b_ in bars]
    assert [i for i, v in enumerate(sums_) if abs(v - ts) > 1e-6] == [wrong], (sums_, wrong)   # exactly one wrong bar, the answered one
    y = 4 * S + 3; o = line(y) + tsig(7, y, ts)
    bw = (W - X0 - 4 - len(bars) * 3.0) / len(bars)   # every bar the same width; inside, the notes share it evenly
    x = X0; spans = []
    for bi, bar in enumerate(bars):
        xa = x; need = sum(dw(k) + GAP for k in bar); spare = max(0.0, bw - need) / len(bar)
        for k in bar: o += note(x + 3.0, y, k); x += dw(k) + GAP + spare
        x = xa + max(bw, need); spans.append((xa, xa + need + spare * len(bar) - spare / 2)); bl = x + 0.8
        o += barline(bl, y) if bi < len(bars) - 1 else barline(bl - 1, y) + barline(bl, y, w=1.0)
        x += 3.0
    if show_ring:
        xa, xb = spans[wrong]
        o += f'<rect x="{xa - 1.4}" y="{y - 21}" width="{xb - xa + 1.8}" height="28" rx="5" fill="none" stroke="{C}" stroke-width="0.6"/>'
    return svg(W, y + 9, o), wrong + 1

def day6(wk, rng):
    if alt(wk):
        simple_ts = [ts_of(wk, r) for r in range(4) if not comp(ts_of(wk, r))]
        ts = int(simple_ts[0]) if simple_ts else 4
        f, ans = full_bar_hunt(wk, rng, ts)
        ANS[wk['w']]['d6'] = ans
        a1 = act(1, 'Full bar hunt', f'Count the beats in each box. Colour every box that holds exactly {ts} beats: one full bar of {ts}/4. The first is done.', f, 2)
        speed_ = speed(wk, rng, 2)
        page(wk['w'], 6, 'Game', 'Full bar hunt', '', a1 + speed_); return
    f, ans = '', []
    order = [0, 1, 2, 3, 4]; rng.shuffle(order)
    for r in range(nf(f"w{wk['w']}d6", 5)):
        ts = ts_of(wk, r); s_, a_ = wrong_row(rng, ts, pool_for(wk, ts), r == 0, order[r]); f += s_ + SP(2); ans.append(a_)
    ANS[wk['w']]['d6'] = ans
    t = 'Every bar must have as many beats as the top number of the time signature.'
    if any(comp(ts_of(wk, r)) for r in range(5)): t += ' In 6/8, 9/8 and 12/8, count the quavers.'
    a1 = act(1, 'Rhythm detective', f'{t} Each line has one bar with the wrong number of beats: too many or too few. Count each bar and circle the wrong one. The first is done.', f, 2)
    a2 = speed(wk, rng)
    page(wk['w'], 6, 'Game', 'Which bar is wrong?', '', a1 + a2)

def speed(wk, rng, nrow=1):
    known = [p for p in simple_of(wk['pool']) if p != 'wr']
    if comp_week(wk):
        tc = ts_of(wk, 0); items = bars_of(rng, 4, tc, pool_for(wk, tc)); s2 = rrow(items, tc, 'count')[0]; ANS[wk['w']]['d6s'] = counts(items, tc)
        return act(2, 'Speed check', ('Write the count under every note and rest' if cut(tc) else 'Write the quaver counts under every note') + ', as fast as you can. Time yourself: ______ seconds.', s2, 1)
    if all(DUR[p] == 1 for p in known) and BOOK == 1:
        items = bars_of(rng, 4, 4, known); s2 = rrow(items, 4, 'count')[0]; ANS[wk['w']]['d6s'] = counts(items, 4)
        a2 = act(2, 'Speed check', 'Write the count under every note and rest, as fast as you can. Time yourself: ______ seconds.', s2, 1)
    else:
        its = [loose(rng, known, 15)[:13] for _ in range(nrow)]
        s2 = ''.join(rrow(items, 4, 'beats', bars=False, show_ts=False, end=None, even=True)[0] + SP(2) for items in its); ANS[wk['w']]['d6s'] = [DUR[k] for items in its for k in items]
        a2 = act(2, 'Speed check', 'Write how many beats each ' + ('note or rest' if any(p.endswith('r') for p in known) else 'note') + ' has, as fast as you can. Time yourself: ______ seconds.', s2, 1)
    return a2

def day7(wk, rng):
    """the week in one page: one line of each kind, no first-is-done"""
    w = wk['w']; a = {}
    t1 = ts_of(wk, 1); it = bars_of(rng, nbars_c(t1) if comp(t1) else {4: 3, 3: 3, 2: 5}[t1], t1, pool_for(wk, t1), WANT(wk))
    a1 = act(1, 'Count it', 'Write a count in every box.', rrow(it, t1, 'count')[0], 1); a['c'] = counts(it, t1)
    t2 = ts_of(wk, 2); it2 = bars_of(rng, nbars_c(t2) if comp(t2) else {4: 3, 3: 3, 2: 5}[t2], t2, pool_for(wk, t2), WANT(wk))
    pos, beat = [], 0; tot = sum(DUR[k] for k in it2)
    for i, k in enumerate(it2):
        beat += DUR[k]
        if abs(beat / t2 - round(beat / t2)) < 1e-6 and beat < tot - 1e-6: pos.append(sum(heads(x) for x in it2[:i + 1]))
    a2 = act(2, 'Add the bar lines', 'Draw a bar line after every full bar.', rrow(it2, t2, show_bars=False, bars=False)[0], 1); a['b'] = pos
    t3 = ts_of(wk, 0); items, gaps = gap_row(rng, t3, pool_for(wk, t3), nbars_c(t3) if comp(t3) else {4: 3, 3: 3, 2: 4}[t3])
    a3 = act(3, 'Complete the bar', 'Draw one note in each gap so that every bar is full.', rrow(items, t3, gaps=gaps, even=True)[0], 2); a['g'] = [NAME[items[g]] for g in gaps]
    t4 = ts_of(wk, 3); s4_, w4 = wrong_row(rng, t4, pool_for(wk, t4), False)
    a4 = act(4, 'Rhythm detective', 'One bar has the wrong number of beats. Circle it.', s4_, 2); a['d'] = w4
    sc = '<div class="how" style="margin-top:3mm;font-size:12pt">My score: ______ out of 4 tasks right first time. Clap the line in task 1 one more time, counting aloud.</div>'
    ANS[w]['d7'] = a
    G_ = '<div class="grow"></div>'
    page(w, 7, 'Review', 'The week on one page', '', a1 + G_ + a2 + G_ + a3 + G_ + a4 + G_ + sc)

# ---------- small games, swapped in on alternate weeks so no page type repeats every week ----------
def group(o, x, y, items, gap=11, line_=False):
    """notes from x; a short line under them only for a bar, or where a minim rest needs something to sit on"""
    for k in items:
        off = 3.6 if k in ('w', 'hr') else 2
        if k == "hr" and not line_: o += f'<line x1="{x + off - 4.4}" x2="{x + off + 4.4}" y1="{y}" y2="{y}" stroke="{N}" stroke-width="{gen.LW}"/>'
        o += note(x + off, y - (3.2 if (k == 'qr' and not line_) else 0), k); x += step_(k, gap)   # no line: lift the crotchet rest level with the notes
    return o + (f'<line x1="{x - gwidth(items, gap) - 1}" x2="{x - 2.5}" y1="{y}" y2="{y}" stroke="{N}" stroke-width="{gen.LW}"/>' if line_ else ''), x
def step_(k, gap): return max(gap * (1 if DUR[k] <= 1 else 1.25), dw(k) + 4.0) + (1.6 if k in ('w', 'hr') else 0)
def gwidth(items, gap=11): return sum(step_(k, gap) for k in items)
def sign(x, y, t): return f'<text x="{x}" y="{y + 2.2}" text-anchor="middle" font-family="AH" font-weight="700" font-size="7" fill="{C}">{t}</text>'

def note_sums(wk, rng, nrow):
    """crotchet + minim = 3: add up the beats"""
    known = [p for p in simple_of(wk['pool']) if p != 'wr'] or ['q', 'h']
    f, ans, seen = '', [], set()
    for r in range(nrow):
        y = 4 * S + 2; o = ''
        for e in range(2):
            x = 6 + e * W / 2
            while True:   # at most one rest, never a sum of rests only
                items = [rng.choice(known) for _ in range(rng.choice([2, 2, 3]))]
                ok = sum(k.endswith('r') for k in items) <= 1 and (not items[0].endswith('r') or (r, e) != (0, 0)) and tuple(sorted(items)) not in seen and items.count('w') <= 1
                ok = ok and gwidth(items) + 6 * (len(items) - 1) + 30 <= W / 2 - 4   # the sum stays in its half of the line
                if ok: seen.add(tuple(sorted(items))); break
            for j, k in enumerate(items):
                o, x = group(o, x, y, [k])
                if j < len(items) - 1: o += sign(x + 0.5, y, '+'); x += 6
            o += sign(x + 0.5, y, '='); x += 5
            txt = str(sum(DUR[k] for k in items)) if (r == 0 and e == 0) else ''
            o += box(x + 4, y - 5, w=9, h=10, txt=txt, hand=bool(txt)); x += 20
            ans.append(sum(DUR[k] for k in items))
        f += svg(W, y + 8, o) + SP(3)
    return f, ans

def balance(wk, rng, nrow):
    """both sides last the same: draw one note in the dotted box"""
    nts = [p for p in notes_of(wk['pool']) if DUR[p] <= 4]
    f, ans, seen_b = '', [], set()
    for r in range(nrow):
        y = 4 * S + 3; o = ''
        for e in range(2):
            x = 6 + e * W / 2
            for tries in range(400):
                miss = rng.choice(nts)
                right = rng.choice([[], ['q'], ['h'], ['q', 'q'], ['q', 'h']]) if DUR[miss] < 4 else []   # notes only: a rest on one side of = only confuses
                if any(k not in nts for k in right) or DUR[miss] + sum(DUR[k] for k in right) > 4: continue
                tot = DUR[miss] + sum(DUR[k] for k in right)
                left = []
                while sum(DUR[k] for k in left) < tot:
                    left.append(rng.choice([p for p in nts if DUR[p] <= tot - sum(DUR[k] for k in left)]))
                key_ = (tuple(left), tuple(right), miss)
                fits = gwidth(left) + gwidth(right) + 7 + 18 <= W / 2 - 4
                if fits and len(left) + len(right) >= 2 and left != [miss] and (key_ not in seen_b or tries > 300): seen_b.add(key_); break
            o, x = group(o, x, y, left)
            o += sign(x + 1.5, y, '='); x += 7
            o, x = group(o, x, y, right) if right else (o, x)
            bw_ = 12 if 'w' in nts else 10
            o += box(x + 5, y - 20, w=bw_, h=24, dashed=True)
            if r == 0 and e == 0: o += note(x + 5 - 1.2 + (1.2 if miss == 'w' else 1.35), y, miss, col=C)
            x += 22; ans.append(NAME[miss])
        f += svg(W, y + 8, o) + SP(3)
    return f, [ans[i:i + 2] for i in range(0, len(ans), 2)]

def full_bar_hunt(wk, rng, ts=4):
    """colour every box that holds exactly one full bar"""
    pool = [p for p in simple_of(wk['pool']) if p != 'wr' and DUR[p] <= ts]
    cells, ans = [], []
    cw = (W - 2 * 4) / 3
    marks = [True] * 6 + [False] * 6; rng.shuffle(marks); marks[0] = True
    seen = set()
    for full in marks:
        target = ts if full else ts + rng.choice([-1, 1])
        for _ in range(300):
            it, t = [], 0
            while t < target:
                k = rng.choice([p for p in pool if DUR[p] <= target - t and not (p == 'hr' and (ts == 2 or not (t == 0 or (ts == 4 and t == 2))))])
                if k.endswith('r') and it and it[-1].endswith('r'): continue
                it.append(k); t += DUR[k]
            if not all(k.endswith('r') for k in it) and len(it) <= 4 and sum(heads(k) for k in it) <= 6 and gwidth(it, 9) <= cw - 9 and tuple(it) not in seen: break
        seen.add(tuple(it)); cells.append(it); ans.append(full)
    cw, ch = (W - 2 * 4) / 3, 27
    o = ''
    for i, it in enumerate(cells):
        cx, cy = (i % 3) * (cw + 4), (i // 3) * (ch + 4)
        fill = '#fde7df' if i == 0 else '#fff'
        o += f'<rect x="{cx + 0.3}" y="{cy + 0.3}" width="{cw - 0.6}" height="{ch}" rx="3" fill="{fill}" stroke="{PALE}" stroke-width="0.45"/>'
        gap = 11.5 if gwidth(it, 11.5) < cw - 6 else (cw - 8) / max(1, gwidth(it, 1)); wid = gwidth(it, gap) - gap * 0.5
        o, _ = group(o, max(cx + 3.5, cx + (cw - wid) / 2 + 1), cy + 20, it, gap=gap, line_=True)
        o += f'<text x="{cx + 3}" y="{cy + 5}" font-family="AH" font-weight="700" font-size="3.6" fill="{MUTE}">{i + 1}</text>'
    return svg(W, 4 * (ch + 4), o), [i + 1 for i, a in enumerate(ans) if a]

# ---------- week 10: the check-up ----------
ALL = {1: ['q', 'ee', 'qr', 'h', 'hr', 'hd', 'w'], 2: ['q', 'ee', 'h', 'hd', 'qr', 'hr', 'qde', 'e_er', 'er_e', 's4', 'es', 'se', 'eee', 'qd', 'q_e'],
       3: SIMPLE3 + ['eee', 'qd', 'q_e', 'w']}[BOOK]
CU = {1: dict(count=[4, 3, 2], bars=[4, 3, 2], wrong=[4, 3, 2], tsq=[3, 2, 4]), 2: dict(count=[4, '68', 3], bars=[4, '68', 2], wrong=[4, '68', 3], tsq=[3, '68', 4]),
      3: dict(count=[4, '98', '22'], bars=[3, '128', 4], wrong=[4, '98', '68'], tsq=['98', 3, '128'])}[BOOK]
CERT = 'can count, read and write syncopation, dotted quavers, triplets, and bars in 4/4, 3/4, 2/4, 2/2, 6/8, 9/8 and 12/8.' if BOOK == 3 else ('can count, read and write crotchets, quavers, minims, dotted minims and semibreves, their rests, and bars in 4/4, 3/4 and 2/4.' if BOOK == 1 else
        'can count, read and write ties, dotted crotchets, single quavers and quaver rests, semiquavers, and bars in 4/4, 3/4, 2/4 and 6/8.')
def nbars(ts): return nbars_c(ts) if comp(ts) else {4: 3, 3: 3, 2: 5}[ts]
def checkup(rng):
    a = {}; PA = dict(pool=ALL)
    rows = [(mk(t), bars_of(rng, nbars(mk(t)), mk(t), pool_for(PA, mk(t)), 'tie' if BOOK == 2 else None)) for t in CU['count']]
    for _ in range(80):   # Book 2: at least one tie to count
        if BOOK != 2 or any(k.endswith('~') for _t, it in rows for k in it): break
        rows[0] = (rows[0][0], bars_of(rng, nbars(rows[0][0]), rows[0][0], pool_for(PA, rows[0][0]), 'tie'))
    f = ''.join(rrow(it, ts, 'count')[0] + SP(2) for ts, it in rows); a['c1'] = [counts(it, ts) for ts, it in rows]
    a1 = act(1, 'Count it', 'Write a count in every box: the beat you play, then the beats you hold. Count the rests too.', f, 2)
    its = [loose(rng, [p for p in simple_of(ALL) if DUR[p] in (1, 2, 3, 4)], 15) for _ in range(nf('c1', 2))]
    its = [it[:13] for it in its]
    f2 = ''.join(rrow(items, 4, 'beats', bars=False, show_ts=False, end=None, even=True)[0] + SP(2) for items in its); a['c1b'] = [DUR[k] for items in its for k in items]
    a2 = act(2, 'How many beats?', 'Write the number of beats under each note or rest.', f2, 1)
    KEYS.append('c1'); PAGES.append(gen.page(RH, 'Week 10', 'Week 10 · Check-up 1', 'Count it', '', a1 + a2, len(PAGES) + 2))
    rows, pos = [], []
    for t in CU['bars']:
        ts = mk(t); it = bars_of(rng, nbars(ts), ts, pool_for(PA, ts)); rows.append((ts, it))
        p_, beat = [], 0; tot = sum(DUR[k] for k in it)
        for i, k in enumerate(it):
            beat += DUR[k]
            if beat % ts == 0 and beat < tot: p_.append(sum(heads(x) for x in it[:i + 1]))
        pos.append(p_)
    f = ''.join(rrow(it, ts, show_bars=False, bars=False)[0] + SP(2) for ts, it in rows); a['c2'] = pos
    a1 = act(1, 'Add the bar lines', 'Look at the time signature, count, and draw a bar line after every full bar.', f, 2)
    rows, gans = [], []
    for ts in (4, 3, 2):
        ts = mk(ts); items, gaps = gap_row(rng, ts, pool_for(PA, ts), {4: 3, 3: 3, 2: 4}[ts])
        rows.append((ts, items, gaps)); gans.append([NAME[items[g]] for g in gaps])
    f2 = ''.join(rrow(it, ts, gaps=g, even=True)[0] + SP(2) for ts, it, g in rows); a['c2b'] = gans
    a2 = act(2, 'Complete the bar', 'Draw one note in each gap so that every bar is full: a crotchet, a minim, a dotted minim or a semibreve.', f2, 2)
    KEYS.append('c2'); PAGES.append(gen.page(RH, 'Week 10', 'Week 10 · Check-up 2', 'Bars', '', a1 + a2, len(PAGES) + 2))
    f, wr = '', []
    for i, t in enumerate(CU['wrong']):
        ts = mk(t); s_, a_ = wrong_row(rng, ts, pool_for(PA, ts), False, [2, 0, 3][i]); f += s_ + SP(2); wr.append(a_)
    a['c3'] = wr
    a1 = act(1, 'Rhythm detective', 'Each line has one bar with the wrong number of beats. Circle it.', f, 2)
    f2, tsa = '', []
    for t in CU['tsq']:
        ts = mk(t); it = bars_of(rng, nbars(ts), ts, pool_for(PA, ts), 'eee' if comp(ts) else None); tsa.append(tsname(ts))
        f2 += rrow(it, ts, ts_box=True)[0] + SP(2)
    a['c3b'] = tsa
    a2 = act(2, 'Which time signature?', 'Count the beats in each bar, then write the time signature in the dotted box at the start: top number over bottom number.' + ((' Look at how the quavers are grouped: groups of three mean 6/8.' if BOOK == 2 else ' Look at how the quavers are grouped: in groups of three, the top number counts the quavers.' if BOOK == 3 else '')), f2, 2)
    KEYS.append('c3'); PAGES.append(gen.page(RH, 'Week 10', 'Week 10 · Check-up 3', 'Time signatures', '', a1 + a2, len(PAGES) + 2))
    learned = (['syncopation: quaver, crotchet, quaver', 'the dotted quaver and semiquaver: 1 (e +) a', 'triplets: 1 + a',
                '9/8 and 12/8: quavers in groups of three', '2/2: two minim beats', 'every time signature, counted aloud'] if BOOK == 3 else
               ['the crotchet and the crotchet rest: one beat', 'quavers: two in a beat', 'the minim and the minim rest: two beats', 'the dotted minim: three beats', 'the semibreve: four beats',
               'counting every beat aloud', 'bars and bar lines in 4/4, 3/4 and 2/4', 'the rhythms of real tunes'] if BOOK == 1 else
               ['ties: two notes, one sound', 'the dotted crotchet and quaver: 1 2 +', 'one quaver and the quaver rest', 'semiquavers: 1 e + a',
                'quavers and semiquavers together', '6/8: six quavers in two groups', 'the rhythms of real tunes'])
    lst = ''.join(f'<div style="padding:3.6mm 0;border-bottom:.3mm solid {PALE};font-size:13pt">\u2713&nbsp; {t}</div>' for t in learned)
    cert = (f'<div style="border:.6mm solid {N};border-radius:3mm;padding:14mm 9mm;text-align:center;margin-top:6mm">'
            f'<div style="font-size:9pt;font-weight:700;letter-spacing:.3em;color:{C}">THE PIANO BUTLER</div>'
            f'<div style="font-family:PF,serif;font-size:30pt;font-weight:700;margin:3mm 0">Rhythm Writer · Book {BOOK}</div>'
            f'<div style="font-size:12pt">This is to say that</div><div style="border-bottom:.35mm solid {N};width:110mm;margin:9mm auto 3mm"></div>'
            f'<div style="font-size:12pt;line-height:1.5">{CERT}</div>'
            f'<div style="display:flex;justify-content:space-between;margin-top:14mm;font-size:10pt"><span>Teacher ____________________</span><span>Date ____________</span></div></div>')
    PAGES.append(gen.page(RH, 'Week 10', 'Week 10 · The end of the term', 'Well done', '', f'<p style="font-size:12pt;margin:0 0 2mm">This term you learned:</p>{lst}<div class="grow"></div>{cert}', len(PAGES) + 2, foot=False))
    ANS[10] = a

def answers():
    def row(lbl, v): return f'<p style="margin:.5mm 0;font-size:8.6pt;line-height:1.35"><b>{lbl}</b> {v}</p>'
    def fmt(v): return f'({v})' if isinstance(v, str) and ' ' in v else str(v)
    def J(rows, sep=' · '): return ' / '.join(sep.join(fmt(x) for x in r) for r in rows)
    def BL(rows): return ' / '.join(' and '.join(f'note {n}' for n in r) for r in rows)
    blocks = []
    for wk in WEEKS:
        a = ANS[wk['w']]; t = f'<div class="ansb"><h3>Week {wk["w"]} · {wk["title"]}</h3>'
        if 'd1c' in a: t += row('Day 1 · Counts' + (', part 1' if comp_week(wk) else ''), J(a['d1c']))
        if alt(wk) and not isinstance(a['d1'][0], list): t += row('Day 1 · Note sums', ', '.join(map(str, a['d1'])))
        else: t += row('Day 1 · ' + (('Counts, part 2' if comp_week(wk) else 'Counts') if a['d1'] and isinstance(a['d1'][0][0], str) else 'How many beats'), J(a['d1'], ' · ' if a['d1'] and isinstance(a['d1'][0][0], str) else ' '))
        t += row('Day 2 · Counts', J(a['d2']))
        t += row('Day 3 · Bar lines after', BL(a['d3']))
        t += row('Day 4 · In the boxes', J(a['d4'], ', ') + (' (each row left, then right)' if alt(wk) else ''))
        t += row('Day 5 · Counts', ' · '.join(fmt(x) for x in a['d5']))
        t += row('Day 6 · Full bars: boxes', ', '.join(map(str, a['d6']))) if alt(wk) else row('Day 6 · The wrong bar', ', '.join(f'line {i + 1}: bar {b}' for i, b in enumerate(a['d6'])))
        t += row('Day 6 · Speed check', ' · '.join(fmt(x) for x in a['d6s']))
        r7 = a['d7']; t += row('Day 7 · Review', 'counts ' + ' · '.join(fmt(x) for x in r7['c']) + '; bar lines after ' + ' and '.join(f'note {n}' for n in r7['b']) + '; gaps ' + ', '.join(r7['g']) + f'; wrong bar {r7["d"]}') + '</div>'
        blocks.append(t)
    a = ANS[10]
    blocks.append('<div class="ansb"><h3>Week 10 · Check-up</h3>' + row('1 · Counts', J(a['c1'])) + row('1 · How many beats', ' '.join(map(str, a['c1b'])))
                  + row('2 · Bar lines after', BL(a['c2'])) + row('2 · In the gaps', J(a['c2b'], ', '))
                  + row('3 · The wrong bar', ', '.join(f'line {i + 1}: bar {b}' for i, b in enumerate(a['c3']))) + row('3 · Time signatures', ', '.join(a['c3b'])) + '</div>')
    per = 3
    for i in range(0, len(blocks), per):
        PAGES.append(gen.page(RH, 'Answers', 'For the teacher or a grown-up', 'Answers', '', ('<p style="margin:0 0 1.5mm;font-size:8.6pt;color:#6d6f9c">Bar lines after note N: count every note and rest one by one from the start of the line; a beamed group counts each of its notes.</p>' if i == 0 else '') + ''.join(blocks[i:i + per]), len(PAGES) + 2, foot=False))

COVER = ('Syncopation, triplets and compound time', 'Syncopation, the dotted quaver, triplets, 9/8 and 12/8, and two minim beats in&nbsp;2/2.') if BOOK == 3 else (('Half a beat to four beats', 'Crotchets, quavers, minims, dotted minims and semibreves, their rests, and bars of four, three and two beats.') if BOOK == 1 else
         ('Ties, dots and semiquavers', 'Ties, the dotted crotchet, one quaver and the quaver rest, semiquavers, and 6/8: six&nbsp;quavers in a bar.'))
DEMO = ['eqe', 'tri', 'q', 'eds', 'q', 'h'] if BOOK == 3 else ['q', 'q', 'h', 'qr', 'q', 'hr', 'w'] if BOOK == 1 else ['qde', 's4', 'q', 'e_er', 'q', 'h~', 'h', 'q', 'q']
def cover():
    demo = rrow(['q', 'q', 'h', 'qr', 'q', 'h', 'w'], 4, end='final', width=150)[0] if False else ''
    y = 4 * S + 3; o = line(y, 140) + tsig(7, y)
    x = 18
    o = rrow(DEMO, 4)[0]
    return (f'<section class="page" style="background:{CR};justify-content:center;align-items:center;text-align:center">'
            f'<div style="font-size:9pt;font-weight:700;letter-spacing:.3em;color:{C}">THE PIANO BUTLER</div>'
            f'<div style="font-family:PF,serif;font-size:46pt;font-weight:700;line-height:1;margin:5mm 0 2mm">Rhythm Writer</div>'
            f'<div style="font-family:PF,serif;font-size:22pt;color:{C};margin-bottom:8mm">Book {BOOK} · {COVER[0]}</div>'
            f'<div style="font-size:12pt;max-width:135mm;line-height:1.45">Ten weeks, one page a day between lessons. {COVER[1]}</div>'
            f'<div style="margin-top:14mm;width:150mm">{o.replace('style="width:182.0mm', 'style="width:150mm').replace('style="width:182mm', 'style="width:150mm')}</div>'
            f'<div style="margin-top:16mm;font-size:10pt;color:{MUTE}">Term {BOOK} · Goes with the Note Writer and the Piano Butler Workbook</div></section>')

def howto():
    rows = [('Day 1', 'Meet it: trace and draw the new rhythm, then count beats or add up note sums. (New time signatures and reviews: count first.)'),
            ('Day 2', 'Count it: write a count in every box, then clap the line.'),
            ('Day 3', 'Add the bar lines: count the beats and draw a bar line after every full bar.'),
            ('Day 4', 'Complete the bar, or balance the scales: draw the missing note.'),
            ('Day 5', 'Play it: count, clap and play a real rhythm on middle C.'),
            ('Day 6', 'Game day: rhythm detective or full bar hunt, then the speed check.'),
            ('Day 7', 'Review: the week on one page, one line of each kind.')]
    t = ''.join(f'<div style="display:grid;grid-template-columns:20mm 1fr;gap:4mm;padding:2.2mm 0;border-bottom:.3mm solid {PALE};font-size:11pt"><b style="color:{C}">{a}</b><span>{b}</span></div>' for a, b in rows)
    plan = ''.join(f'<div style="display:grid;grid-template-columns:14mm 1fr repeat(7,9mm);align-items:center;border-bottom:.3mm solid {PALE};padding:3.2mm 0;font-size:11pt"><b style="color:{C}">{wk["w"]}</b><span>{wk["title"]}</span>'
                   + ''.join(f'<span style="width:5mm;height:5mm;border:.35mm solid {PALE};border-radius:50%;display:inline-block"></span>' for _ in range(7)) + '</div>' for wk in WEEKS)
    plan += f'<div style="display:grid;grid-template-columns:14mm 1fr;border-bottom:.3mm solid {PALE};padding:3.2mm 0;font-size:11pt"><b style="color:{C}">10</b><span>Check-up</span></div>'
    body = (f'<p style="font-size:11.5pt;line-height:1.45;margin:1mm 0 2mm">One week is the time between two lessons: one page a day, and a review page on the seventh day. Count aloud every time: rhythm lives in counting.</p>{t}'
            f'<p style="font-size:11pt;line-height:1.45;margin-top:3mm"><b>The first one is done</b> in red, so you can see what to do. <b>Stars</b> show how hard a task is. '
            f'Every page ends with <b>How did it feel?</b> Circle one; your teacher signs <b>Checked</b>. The answers are at the back.</p>'
            f'<div style="font-family:PF,serif;font-size:15pt;font-weight:700;margin:4mm 0 1mm">My term</div>{plan}')
    return gen.page(RH, 'How to use', 'Start here', 'How to use this book', '', body, 1, foot=False)

def build():
    global PAGES, ANS, KEYS
    PAGES, ANS, KEYS = [], {}, []
    rng = random.Random(11)
    for wk in WEEKS:
        for d in (day1, day2, day3, day4, day5, day6, day7): d(wk, rng)
    checkup(rng); answers()
    body = cover() + howto() + ''.join(PAGES)
    extra = ".ansb{margin-bottom:3mm}.ansb h3{font-family:'Playfair Display';font-size:12pt;margin:0 0 1mm}"
    open(f'rhythm{BOOK}.html', 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body>{body}</body></html>')
    json.dump({str(k): v for k, v in ANS.items()}, open(f'rhythm{BOOK}-answers.json', 'w'))
    return len(PAGES) + 2

if __name__ == '__main__':
    import asyncio, os, sys
    src = open('fit.py').read(); ns = {}; exec(src[:src.index('fit = {}')], ns)
    if os.path.exists(f'rfit{BOOK}.json'): FIT.update(json.load(open(f'rfit{BOOK}.json')))
    for it in range(8):
        n = build(); r = asyncio.run(ns['measure'](os.path.abspath(f'rhythm{BOOK}.html')))[2:]   # skip the cover and how-to
        over = [(KEYS[i] if i < len(KEYS) else f'p{i}', p['over']) for i, p in enumerate(r) if p['over'] > 0.3]
        out = [(KEYS[i] if i < len(KEYS) else f'p{i}', p['out']) for i, p in enumerate(r) if p['out']]
        if not over: break
        for k, _ in over: FIT[k] = FIT.get(k, 0) + 1
    json.dump(FIT, open(f'rfit{BOOK}.json', 'w'))
    print('pages', n, 'still over', over, 'sticking out', out)
