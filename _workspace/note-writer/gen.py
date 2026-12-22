# The Piano Butler Note Writer: a note-naming drill book that grows with the hand position.
# One source of data (UNITS) -> every page. Run: python3 gen.py [--names letters|doremi]
import base64, random, sys, json

NAMES = 'letters'
if '--names' in sys.argv: NAMES = sys.argv[sys.argv.index('--names') + 1]

N, C, CR, G, MUTE, PALE = '#26296b', '#e4572e', '#fffdf7', '#2e8a6e', '#6d6f9c', '#c9cae0'
S = 5.0                     # staff space in mm (book rule 5: about 5 mm between lines)
LW = 0.32                   # staff line width (mm)
F = 'node_modules/@fontsource/'
def b64(p): return base64.b64encode(open(F + p, 'rb').read()).decode()
FONTS = (f"@font-face{{font-family:AH;font-weight:400;src:url(data:font/woff2;base64,{b64('atkinson-hyperlegible/files/atkinson-hyperlegible-latin-400-normal.woff2')})}}"
         f"@font-face{{font-family:AH;font-weight:700;src:url(data:font/woff2;base64,{b64('atkinson-hyperlegible/files/atkinson-hyperlegible-latin-700-normal.woff2')})}}"
         f"@font-face{{font-family:AH;font-weight:400;unicode-range:U+0030;src:url(data:font/woff2;base64,{b64('figtree/files/figtree-latin-400-normal.woff2')})}}"
         f"@font-face{{font-family:AH;font-weight:700;unicode-range:U+0030;src:url(data:font/woff2;base64,{b64('figtree/files/figtree-latin-700-normal.woff2')})}}"
         f"@font-face{{font-family:AH;unicode-range:U+1D12A;size-adjust:150%;ascent-override:70%;descent-override:15%;line-gap-override:0%;src:url(data:font/woff2;base64,{b64('noto-music/files/noto-music-music-400-normal.woff2')})}}"   # Book 8: the double sharp in names
         f"@font-face{{font-family:CV;unicode-range:U+1D12A;size-adjust:150%;ascent-override:70%;descent-override:15%;line-gap-override:0%;src:url(data:font/woff2;base64,{b64('noto-music/files/noto-music-music-400-normal.woff2')})}}"
         f"@font-face{{font-family:NM;src:url(data:font/woff2;base64,{b64('noto-music/files/noto-music-music-400-normal.woff2')})}}"
         f"@font-face{{font-family:PF;font-weight:700;src:url(data:font/woff2;base64,{b64('playfair-display/files/playfair-display-latin-700-normal.woff2')})}}"
         f"@font-face{{font-family:CV;font-weight:700;src:url(data:font/woff2;base64,{b64('caveat/files/caveat-latin-700-normal.woff2')})}}")

# ---------- pitch ----------
L = 'CDEFGAB'
DOREMI = {'C': 'Do', 'D': 'Re', 'E': 'Mi', 'F': 'Fa', 'G': 'Sol', 'A': 'La', 'B': 'Ti'}
def dnum(p): return int(p[-1]) * 7 + L.index(p[0])         # 'C4' -> 28 ('F#4', 'Bb4' sit on F and B)
def sign(p): return 'x' if len(p) == 3 and p[1] == 'x' else '#' if '#' in p else 'b' if len(p) == 3 and p[1] == 'b' else 'n' if len(p) == 3 and p[1] == 'n' else ''   # 'Fn4': F with a natural sign written
def name(p): return (p[0] if NAMES == 'letters' else DOREMI[p[0]]) + {'#': '♯', 'b': '♭', 'n': '♮', 'x': '\U0001D12A', '': ''}[sign(p)]
KEYSIG = {}          # the week's key signature, letter -> '#' or 'b'
ACC_SHIFT = 3.0     # a note with a sign moves this far right in its cell (Book 8: 4.0, so the sign clears the thin line)
SEP = False          # thin bar lines between the notes of a drill row (so an accidental never carries to the next note)
GLY = {'#': '♯', 'b': '♭', 'n': '♮', 'x': '\U0001D12A'}
def shown_acc(p):    # the sign written before the note, given the key signature
    s_, k = sign(p), KEYSIG.get(p[0], '')
    if s_ == 'n': return 'n'
    if s_ == k: return ''
    return s_ if s_ else 'n'
def acc_svg(p, x, y, col, hw):
    a = shown_acc(p)
    return f'<text x="{x - hw - (8.4 if a == 'x' else 7.1)}" y="{y + 2.3}" font-family="NM" font-size="{4 * S}" fill="{col}">{GLY[a]}</text>' if a else ''
KS_POS = {('treble', '#'): ['F5', 'C5', 'G5', 'D5', 'A4', 'E5', 'B4'], ('treble', 'b'): ['B4', 'E5', 'A4', 'D5', 'G4', 'C5', 'F4'],
          ('bass', '#'): ['F3', 'C3', 'G3', 'D3', 'A2', 'E3', 'B2'], ('bass', 'b'): ['B2', 'E3', 'A2', 'D3', 'G2', 'C3', 'F2']}
BOTTOM = {'treble': dnum('E4'), 'bass': dnum('G2')}          # bottom line of each staff
def ypos(p, clef, top):                                     # y of a pitch, staff top line at `top`
    return top + 4 * S - (dnum(p) - BOTTOM[clef]) * S / 2
def ledgers(p, clef):
    d, b = dnum(p), BOTTOM[clef]
    out = []
    k = b - 2
    while d <= k: out.append(k); k -= 2
    k = b + 10
    while d >= k: out.append(k); k += 2
    return out

# ---------- svg pieces (all in mm) ----------
def staff_lines(x0, x1, top):
    return ''.join(f'<line x1="{x0}" x2="{x1}" y1="{top + i * S}" y2="{top + i * S}" stroke="{N}" stroke-width="{LW}"/>' for i in range(5))
KS_X = {'treble': 15.2, 'bass': 17.2}           # where the key signature starts after the clef
def ks_step(): return 5.3 if KEYSIG and next(iter(KEYSIG.values())) == '#' else 4.3
def ks_end(): return (KS_X['bass'] + ks_step() * len(KEYSIG)) if KEYSIG else 0   # the right end of the widest signature, from the clef's x
def keysig(kind, x, top):
    if not KEYSIG: return ''
    sg = next(iter(KEYSIG.values())); order = KS_POS[(kind, sg)][:len(KEYSIG)]
    return ''.join(f'<text x="{x + KS_X[kind] + i * ks_step()}" y="{ypos(p, kind, top) + 2.3}" font-family="NM" font-size="{4 * S}" fill="{N}">{GLY[sg]}</text>' for i, p in enumerate(order))
def clef(kind, x, top):
    if kind == 'treble': return f'<text x="{x}" y="{top + 4 * S}" font-family="NM" font-size="{4 * S}" fill="{N}">\U0001D11E</text>' + keysig(kind, x, top)
    return f'<text x="{x}" y="{top + 3.57 * S}" font-family="NM" font-size="{4 * S}" fill="{N}">\U0001D122</text>' + keysig(kind, x, top)
HW = 1.62 * S / 2           # semibreve half-width
def head(x, y, kind='whole', col=N, dashed=False):
    """kind: whole (semibreve, hollow, for writing drills), half (minim), filled (crotchet/quaver)"""
    if dashed:   # a head to trace over
        return f'<ellipse cx="{x}" cy="{y}" rx="{HW - 0.3}" ry="{S / 2 - 0.3}" fill="none" stroke="{MUTE}" stroke-width="0.45" stroke-dasharray="1.1 0.9"/>'
    if kind == 'whole':
        return (f'<path fill-rule="evenodd" fill="{col}" d="M{x - HW},{y} a{HW},{S / 2} 0 1,0 {2 * HW},0 a{HW},{S / 2} 0 1,0 {-2 * HW},0 Z '
                f'M{x - 1.485},{y - 1.485} a2.1,1.3 45 1,0 2.97,2.97 a2.1,1.3 45 1,0 -2.97,-2.97 Z"/>')   # the hole: one smooth tilted ellipse (arcs from axis end to axis end, no corners)
    rx, ry = 1.18 * S / 2, 0.86 * S / 2
    if kind == 'half':
        return (f'<g transform="rotate(-22 {x} {y})"><path fill-rule="evenodd" fill="{col}" d="M{x - rx},{y} a{rx},{ry} 0 1,0 {2 * rx},0 a{rx},{ry} 0 1,0 {-2 * rx},0 Z '
                f'M{x - rx * 0.78},{y} a{rx * 0.78},{ry * 0.42} 0 1,0 {2 * rx * 0.78},0 a{rx * 0.78},{ry * 0.42} 0 1,0 {-2 * rx * 0.78},0 Z"/></g>')
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}" transform="rotate(-22 {x} {y})"/>'
def ledger_svg(p, clef_, x, top, half=HW + 1.6, col=N, acc=True):
    return (acc_svg(p, x, ypos(p, clef_, top), col, half - 1.6) if acc else '') + ''.join(f'<line x1="{x - half}" x2="{x + half}" y1="{top + 4 * S - (k - BOTTOM[clef_]) * S / 2}" y2="{top + 4 * S - (k - BOTTOM[clef_]) * S / 2}" stroke="{col}" stroke-width="0.45"/>' for k in ledgers(p, clef_))
def box(x, y, w=10, h=10, txt='', col=N, hand=False, dashed=False):
    o = f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="{h}" rx="1.2" fill="#fff" stroke="{PALE if not dashed else MUTE}" stroke-width="0.4"' + (' stroke-dasharray="1 0.8"' if dashed else '') + '/>'
    if txt:
        if hand: o += f'<text x="{x}" y="{y + h * 0.78}" text-anchor="middle" font-family="CV" font-weight="700" font-size="{h * 0.95}" fill="{C}">{txt}</text>'
        else: o += f'<text x="{x}" y="{y + h * 0.74}" text-anchor="middle" font-family="AH" font-weight="700" font-size="{h * 0.62 if len(txt) < 3 else h * 0.5}" fill="{col}">{txt}</text>'
    return o
def svg(w, h, body): return f'<svg class="fig" viewBox="0 0 {w} {h}" style="width:{w}mm;height:{h}mm">{body}</svg>'

W = 182.0                   # content width (mm)
CLW = 16.0                  # room for the clef

def room(clef_, pitches):   # space needed above / below the staff for this row's notes
    ds = [dnum(p) for p in pitches]; b = BOTTOM[clef_]
    above = max(2.0, (max(ds) - (b + 8)) * S / 2 + S / 2 + 1.5)
    below = max(2.0, (b - min(ds)) * S / 2 + S / 2 + 1.5)
    if clef_ == 'treble': above, below = max(above, 10.8 if KEYSIG else 7.4), max(below, 8.4)   # a key signature's top sign sits over the staff   # the treble clef rises 1.35 spaces above the staff and hangs 1.6 below
    return above, below

CUE = False   # Books 16+: a Write-it name shows where its note goes (above or below the staff, how many ledger lines)
def cue_svg(p, clef_, xc, y):   # an arrow and a number, centred at xc, top at y (under the box)
    n = len(ledgers(p, clef_))
    if not CUE or not n: return ''
    up = dnum(p) > BOTTOM[clef_] + 4; x = xc - 2.4; y0, y1 = y + 0.3, y + 3.5
    if up: ar = f'<path d="M{x},{y1} V{y0 + 0.4} M{x - 1.1},{y0 + 1.5} L{x},{y0 + 0.2} L{x + 1.1},{y0 + 1.5}" stroke="{C}" stroke-width="0.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    else: ar = f'<path d="M{x},{y0} V{y1 - 0.4} M{x - 1.1},{y1 - 1.5} L{x},{y1 - 0.2} L{x + 1.1},{y1 - 1.5}" stroke="{C}" stroke-width="0.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return ar + f'<text x="{x + 1.8}" y="{y1}" font-family="AH" font-weight="700" font-size="3.8" fill="{C}">{n}</text>'
def note_row(clef_, notes, mode, first_done=True, bh=10.0, pad_pitches=None, clef_room=True):
    """One staff with notes. mode: 'name' (write the name in the box), 'draw' (name given, draw the note),
    'trace' (first note drawn, then dashed heads to trace, then empty places)."""
    a, b = room(clef_, pad_pitches or notes)
    if not clef_room and clef_ == 'treble':   # a row under another row: the clef may rise into the empty margin above (no box sits there)
        a = max(2.0, (max(dnum(p) for p in (pad_pitches or notes)) - (BOTTOM[clef_] + 8)) * S / 2 + S / 2 + 1.5)
    top = a; h = a + 4 * S + b + 2 + bh + (1 if mode == 'trace' else 4) + (1.5 if (CUE and mode == 'draw') else 0)   # room under the boxes, so they read with their own staff
    n = len(notes); step = (W - CLW) / n
    o = staff_lines(0, W, top) + clef(clef_, 1.5, top)
    o += f'<line x1="{W - 0.2}" x2="{W - 0.2}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="0.5"/>'
    by = top + 4 * S + b + 2
    if SEP: o += ''.join(f'<line x1="{CLW + step * i}" x2="{CLW + step * i}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="0.25" stroke-opacity=".45"/>' for i in range(1, n))
    for i, p in enumerate(notes):
        xc = CLW + step * (i + 0.5); x = xc + (max(0.0, min(ACC_SHIFT, W - 0.6 - (xc + HW + 1.6), (step / 2 - HW - 0.8) if SEP else 99)) if shown_acc(p) else 0); y = ypos(p, clef_, top)   # a signed note moves right, but its head stays inside its cell
        done = first_done and i == 0
        if mode == 'name':
            o += ledger_svg(p, clef_, x, top) + head(x, y)
            o += box(xc, by, txt=name(p) if done else '', hand=True, h=bh, w=max(bh, 13 if NAMES != 'letters' else bh))
        elif mode == 'draw':
            if done: o += ledger_svg(p, clef_, x, top, col=C) + head(x, y, col=C)
            bw_ = max(bh, 13 if NAMES != 'letters' else bh)
            o += box(xc, by, txt=name(p), h=bh, w=bw_) + cue_svg(p, clef_, xc, by + bh + 0.6)
        elif mode == 'trace':
            if i == 0: o += ledger_svg(p, clef_, x, top) + head(x, y)
            elif i <= 3: o += ledger_svg(p, clef_, x, top, col=MUTE) + head(x, y, dashed=True)
            o += box(xc, by, txt=name(p) if i <= 3 else '', h=bh, col=N if i == 0 else PALE) if i <= 3 else box(xc, by, h=bh)
    return svg(W, h, o), h

# ---------- tunes ----------
def tune_row(clef_, ts, bars, bh=10.0, finger=None, tsig=True, final=True):
    """bars: list of bars, each a list of (pitch, dur) with dur in crotchet beats (0.5 quaver, 1, 1.5, 2, 4).
    Consecutive quavers inside one beat are beamed."""
    allp = [p for bar in bars for p, d in bar]
    a, b = room(clef_, allp)
    a = max(a, max(0.0, (dnum(max(allp, key=dnum)) - BOTTOM[clef_]) * S / 2 + 3.5 * S - 4 * S + 1.5) if clef_ == 'treble' else a)
    top = a; h = a + 4 * S + b + 2 + bh + 1
    o = staff_lines(0, W, top) + clef(clef_, 1.5, top)
    tx = CLW + 1.5
    t1, t2 = ts.split('/')
    if tsig: o += f'<text x="{tx + 2.6}" y="{top + 1.98 * S}" text-anchor="middle" font-family="PF" font-weight="700" font-size="{2.75 * S}" fill="{N}">{t1}</text>'
    if tsig: o += f'<text x="{tx + 2.6}" y="{top + 3.98 * S}" text-anchor="middle" font-family="PF" font-weight="700" font-size="{2.75 * S}" fill="{N}">{t2}</text>'
    x0 = tx + (8.5 if tsig else 0); bws = [3 + len(b_) for b_ in bars]; BW = [(W - x0) * v / sum(bws) for v in bws]
    by = top + 4 * S + b + 2
    mid = BOTTOM[clef_] + 4
    rx = 1.18 * S / 2
    for bi, bar in enumerate(bars):
        bx = x0 + sum(BW[:bi]); bw = BW[bi]
        nslots = len(bar); beats = sum(d for _, d in bar)
        pos = 0.0; heads = []
        wts = [0.75 + 0.5 * min(d, 2) for _, d in bar]; tw = sum(wts); acc = 0.0
        for j, (p, d) in enumerate(bar):
            x = bx + 2.5 + (bw - 5.5) * (acc + wts[j] * 0.42) / tw; acc += wts[j]
            y = ypos(p, clef_, top); up = dnum(p) < mid
            heads.append((x, y, d, up, pos, p))
            pos += d
        # beams: pair quavers within the same beat
        beamed = set()
        for j in range(len(heads) - 1):
            if heads[j][2] == 0.5 and heads[j + 1][2] == 0.5 and int(heads[j][4]) == int(heads[j + 1][4]) and j not in beamed:
                beamed.update({j, j + 1})
        stems = {}
        for j, (x, y, d, up, ps, p) in enumerate(heads):
            o += ledger_svg(p, clef_, x, top, half=rx + 1.4)
            o += head(x, y, 'half' if d >= 2 and d < 4 else ('whole' if d >= 4 else 'filled'))
            if d >= 1.5 and d % 1 == 0.5:   # dot
                dy = y if (dnum(p) - BOTTOM[clef_]) % 2 else y - S / 2
                o += f'<circle cx="{x + rx + 1.6}" cy="{dy}" r="0.6" fill="{N}"/>'
            if d < 4:
                sx = x + rx - 0.25 if up else x - rx + 0.25
                sy2 = y - 3.5 * S if up else y + 3.5 * S
                stems[j] = (sx, y, sy2, up)
        for j in sorted(beamed):
            if j + 1 in beamed and heads[j][2] == 0.5 and (j + 1) in stems and j in stems and int(heads[j][4]) == int(heads[j + 1][4]):
                (sx1, y1, e1, up1), (sx2, y2, e2, up2) = stems[j], stems[j + 1]
                up = (dnum(heads[j][5]) + dnum(heads[j + 1][5])) / 2 < mid
                if up: e = min(y1, y2) - 3.5 * S; sx1, sx2 = heads[j][0] + rx - 0.25, heads[j + 1][0] + rx - 0.25
                else: e = max(y1, y2) + 3.5 * S; sx1, sx2 = heads[j][0] - rx + 0.25, heads[j + 1][0] - rx + 0.25
                stems[j] = (sx1, y1, e, up); stems[j + 1] = (sx2, y2, e, up)
                o += f'<line x1="{sx1}" x2="{sx2}" y1="{e}" y2="{e}" stroke="{N}" stroke-width="{S * 0.5}"/>'
        for j, (sx, y, e, up) in stems.items():
            o += f'<line x1="{sx}" x2="{sx}" y1="{y}" y2="{e}" stroke="{N}" stroke-width="0.32"/>'
            if heads[j][2] == 0.5 and j not in beamed:   # a single quaver: flag
                if up: o += f'<path d="M{sx},{e} c0.4,2.4 3.6,3.6 2.6,7.6 c0.7,-3.4 -1.6,-4.6 -2.6,-5.2 Z" fill="{N}"/>'
                else: o += f'<path d="M{sx},{e} c0.4,-2.4 3.6,-3.6 2.6,-7.6 c0.7,3.4 -1.6,4.6 -2.6,5.2 Z" fill="{N}"/>'
        for j, (x, y, d, up, ps, p) in enumerate(heads):
            o += box(x, by, txt='', h=bh, w=min(bh if NAMES == 'letters' else 12, (bw - 5.5) * wts[j] / tw - 0.8))
            if finger and bi == 0 and j == 0: pass
        last = bi == len(bars) - 1 and final
        ex = bx + bw - (1.2 if last else 0)
        o += f'<line x1="{bx + bw - (2.0 if last else 0)}" x2="{bx + bw - (2.0 if last else 0)}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="0.32"/>'
        if last: o += f'<line x1="{W - 0.6}" x2="{W - 0.6}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="1.2"/>'
    return svg(W, h, o), h

# ---------- keyboard ----------
WHITE = 'CDEFGAB'
def keyboard(lo, hi, marks, w=W, kh=34, label_marked=True, fingers=None, numbered=None, mc=True):
    """white keys from lo to hi (e.g. 'C3','B4'); marks: pitches to shade coral-pale and label;
    fingers: {pitch: finger number} written above the key; numbered: {pitch: n} small coral numbers (for matching)."""
    keys = []; d = dnum(lo)
    while d <= dnum(hi): keys.append(L[d % 7] + str(d // 7)); d += 1
    kw = w / len(keys); o = ''
    for i, k in enumerate(keys):
        x = i * kw; fill = '#fbe3da' if k in marks else '#fff'
        o += f'<rect x="{x}" y="0" width="{kw}" height="{kh}" fill="{fill}" stroke="{N}" stroke-width="0.4"/>'
        if k in marks and label_marked:
            o += f'<text x="{x + kw / 2}" y="{kh - 3}" text-anchor="middle" font-family="AH" font-weight="700" font-size="{min(5.2, kw * 0.5)}" fill="{N}">{name(k)}</text>'
        if k == 'C4' and mc:
            o += f'<text x="{x + kw / 2}" y="{kh + 4.2}" text-anchor="middle" font-family="AH" font-weight="700" font-size="3" fill="{MUTE}">middle C</text>'
        if numbered and k in numbered:
            o += f'<circle cx="{x + kw / 2}" cy="{kh - 6}" r="0.9" fill="{N}"/>'
    for i, k in enumerate(keys[:-1]):
        if k[0] in 'CDFGA':
            x = (i + 1) * kw - kw * 0.3
            o += f'<path d="M{x},0 h{kw * 0.6} v{kh * 0.62 - 0.9} q0,0.9 -0.9,0.9 h{-(kw * 0.6 - 1.8)} q-0.9,0 -0.9,-0.9 Z" fill="{N}"/>'
    return o, kh + (5 if 'C4' in keys and mc else 0), kw, keys

# ---------- page frame ----------
CSS = FONTS + f"""
@page{{size:A4;margin:0}} *{{box-sizing:border-box}}
body{{margin:0;font-family:AH,Arial,sans-serif;color:{N};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.page{{width:210mm;height:297mm;padding:10mm 14mm 9mm;position:relative;page-break-after:always;overflow:hidden;background:#fff;display:flex;flex-direction:column}}
.rh{{display:flex;justify-content:space-between;font-size:7.5pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{MUTE};border-bottom:.3mm solid {PALE};padding-bottom:1.6mm}}
.kick{{font-size:8pt;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:{C};margin:3.2mm 0 0}}
h1{{font-family:PF,serif;font-size:23pt;margin:.4mm 0 1.6mm;line-height:1.08}}
.rem{{display:flex;gap:3mm;align-items:baseline;font-size:10.5pt;border-left:1mm solid {C};background:#fdf6f2;padding:1.6mm 3mm;margin:0 0 2mm}}
.rem b{{font-size:7.5pt;letter-spacing:.16em;color:{C}}}
.act{{margin:2.4mm 0 0}}
.ah{{display:flex;justify-content:space-between;align-items:baseline}}
.ah .t{{font-size:12.5pt;font-weight:700}} .ah .t i{{font-style:normal;color:{C};margin-right:2mm}}
.stars{{color:{C};font-size:10pt;letter-spacing:.1em}} .stars .o{{color:{PALE}}}
.how{{font-size:10.5pt;margin:.6mm 0 1.4mm;line-height:1.3}}
.fig{{display:block;overflow:visible}}
.grow{{flex:1}}
.foot{{display:flex;justify-content:space-between;align-items:center;border-top:.3mm solid {PALE};padding-top:2mm;font-size:10pt;margin-top:auto}}
.foot .feel span{{display:inline-block;border:.35mm solid {PALE};border-radius:3mm;padding:.4mm 2.6mm;margin-left:1.6mm}}
.foot .chk{{display:flex;gap:5mm;align-items:center}} .foot .chk .ln{{display:inline-block;width:22mm;border-bottom:.3mm solid {N};margin-left:1.5mm}}
.pn{{position:absolute;bottom:3mm;left:0;right:0;text-align:center;font-size:8pt;color:{MUTE}}}
.timer{{display:flex;gap:2.4mm;font-size:9.5pt;align-items:center}} .timer span{{display:inline-flex;align-items:flex-end;gap:1mm;border:.35mm solid {PALE};border-radius:1.4mm;padding:1mm 2mm;min-width:27mm;height:9mm}} .timer em{{font-style:normal;color:{MUTE};font-size:8pt}}
.week{{display:grid;grid-template-columns:36mm repeat(7,1fr);gap:.6mm 0;font-size:10pt;align-items:center;margin-top:1mm}}
.week .d{{text-align:center;font-size:7.5pt;font-weight:700;letter-spacing:.1em;color:{MUTE}}}
.week .c{{width:7mm;height:7mm;border:.4mm solid {N};border-radius:50%;margin:0 auto}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:5mm}}
.card{{border:.4mm solid {PALE};border-radius:2mm;padding:2mm 3mm}}
"""

def page(rh_l, rh_r, kick, title, remember, body, pn, foot=True):
    f = ('<div class="foot"><span class="feel">How did it feel?<span>Easy</span><span>OK</span><span>Hard</span></span>'
         '<span class="chk"><span>Date<span class="ln"></span></span><span>Checked<span class="ln"></span></span></span></div>') if foot else ''
    rem = f'<div class="rem"><b>REMEMBER</b><span>{remember}</span></div>' if remember else ''
    return (f'<section class="page"><div class="rh"><span>{rh_l}</span><span>{rh_r}</span></div>'
            f'<div class="kick">{kick}</div><h1>{title}</h1>{rem}{body}{f}<div class="pn">{pn}</div></section>')
def act(n, title, how, fig, stars=1):
    st = '★' * stars + f'<span class="o">{"★" * (3 - stars)}</span>'
    return f'<div class="act"><div class="ah"><span class="t"><i>{n}</i>{title}</span><span class="stars">{st}</span></div><div class="how">{how}</div>{fig}</div>'

# ---------- answer sequences (book rule 7: varied, every note once before any repeats, no two the same side by side) ----------
def seq(pool, n, rng, weight=None, first=None):
    out = []
    while len(out) < n:
        bag = list(pool) + (list(weight) if weight else [])
        for _ in range(50):
            rng.shuffle(bag)
            if not out or bag[0][0] != out[-1][0]:
                if all(bag[i][0] != bag[i + 1][0] for i in range(len(bag) - 1)): break
        for p in bag:
            if out and out[-1][0] == p[0]: continue
            out.append(p)
            if len(out) == n: break
    if first and out[0] != first:
        for _ in range(400):
            o2 = seq(pool, n, rng, weight)
            if o2[0] == first: return o2
    return out

# ---------- the book's data: units follow the drills' Staff levels (STAFF_LEVELS in drills.src.html) ----------
UNITS = [
    dict(id=1, clef='treble', pool=['C4', 'D4', 'E4'], new=['C4', 'D4', 'E4'], title='Treble clef: {C}, {D}, {E}',
         remember='Middle {C} sits on its own little line under the treble staff. {D} hangs under the bottom line. {E} sits on the bottom line.',
         hand='Right hand: thumb on middle C.', fingers={'C4': 1, 'D4': 2, 'E4': 3},
         tune=('Hot Cross Buns', '4/4', [[('E4', 1), ('D4', 1), ('C4', 2)], [('E4', 1), ('D4', 1), ('C4', 2)],
                                         [('C4', .5), ('C4', .5), ('C4', .5), ('C4', .5), ('D4', .5), ('D4', .5), ('D4', .5), ('D4', .5)], [('E4', 1), ('D4', 1), ('C4', 2)]]),
         game='odd'),
    dict(id=2, clef='treble', pool=['C4', 'D4', 'E4', 'F4', 'G4'], new=['F4', 'G4'], title='Treble clef: {F} and {G}',
         remember='{F} sits in the bottom space. {G} sits on the second line: the line the treble clef curls round.',
         hand='Right hand: thumb on middle {C}, one finger a key, up to {G}.', fingers={'C4': 1, 'D4': 2, 'E4': 3, 'F4': 4, 'G4': 5},
         tune=('Ode to Joy (Beethoven)', '4/4', [[('E4', 1), ('E4', 1), ('F4', 1), ('G4', 1)], [('G4', 1), ('F4', 1), ('E4', 1), ('D4', 1)],
                                                 [('C4', 1), ('C4', 1), ('D4', 1), ('E4', 1)], [('E4', 1.5), ('D4', .5), ('D4', 2)]]),
         game='words', words=['EGG', 'FED', 'EDGE', 'FEED']),
]
def _fill(t): return t.format(**{k: name(k + '4') for k in L}) if isinstance(t, str) else t
for _u in UNITS:
    for _k in ('remember', 'hand', 'title'): _u[_k] = _fill(_u[_k])
TOTAL = 6   # units planned in Book 1 (see the plan in README.md)

def unit_pages(u, pn0):
    rng = random.Random(1000 + u['id'])
    cl = u['clef']; pool = u['pool']; new = u['new']
    rhL = 'The Piano Butler · Note Writer · Book 1'; rhR = f"Unit {u['id']} · {' '.join(name(p) for p in new)}"
    ans = {}
    pages = []
    padp = pool + (['C4'] if cl == 'treble' else [])

    # A. meet the notes: trace, then put them on the keys
    body = ''
    rows = ''
    for p in new:
        r, h = note_row(cl, [p] * 8, 'trace', pad_pitches=padp, bh=9 if len(new) >= 3 else 11)
        if len(new) < 3: r += '<div style="height:5mm"></div>'
        rows += r
    body += act(1, 'Trace, then draw', f'Trace the dotted notes and the grey names. Then draw the same note four more times, in the same place, and write its name.', rows, 1)
    # note -> key
    items = list(pool); rng.shuffle(items)
    ans['A2'] = items
    n = len(items); cw = W / n
    o = ''
    a, b = room(cl, padp)
    for i, p in enumerate(items):
        x0 = i * cw + 8.5; x1 = (i + 1) * cw - 2; top = a
        o += staff_lines(x0, x1, top) + clef(cl, x0 + 0.5, top)
        xm = x0 + 15 + (x1 - x0 - 15) / 2
        o += ledger_svg(p, cl, xm, top) + head(xm, ypos(p, cl, top))
        o += f'<circle cx="{x0 - 4.2}" cy="{top + 2 * S}" r="3.2" fill="{C}"/><text x="{x0 - 4.2}" y="{top + 2 * S + 1.5}" text-anchor="middle" font-family="AH" font-weight="700" font-size="4.2" fill="#fff">{i + 1}</text>'
    sh = a + 4 * S + b
    kb, kh, kw, keys = keyboard('C4', 'B4', [], kh=24 if len(new) >= 3 else 44, mc=False)
    o += f'<g transform="translate(0,{sh + 3})">{kb}'
    for i, k in enumerate(keys):
        o += box(i * kw + kw / 2, kh + 2, w=10, h=10, txt=(str(items.index(items[0]) + 1) if k == items[0] else ''), hand=True)
    o += '</g>'
    body += act(2, 'Which key?', 'Find the key for each note. Write the note\'s number in the box under that key. The first is done.', svg(W, sh + 3 + kh + 13, o), 2)
    body += '<div class="grow"></div>'
    pages.append(page(rhL, rhR, f"Unit {u['id']} · Meet the notes", u['title'], u['remember'], body, pn0))

    # B. name it: 4 rows of 10
    rowsB = []; o = ''
    for r_ in range(5):
        s = seq(pool, 10, rng, weight=new if len(new) < len(pool) else None, first=(new[-1] if r_ == 0 else None))
        rowsB.append(s)
    ans['B'] = rowsB
    figs = ''.join(note_row(cl, s, 'name', first_done=(i == 0), pad_pitches=padp)[0] + '<div style="height:1mm"></div>' for i, s in enumerate(rowsB))
    timer = '<div class="timer"><b>Say them aloud, fast.</b> Time yourself on three days:<span><em>Day 1</em> ___ s</span><span><em>Day 2</em> ___ s</span><span><em>Day 3</em> ___ s</span></div>'
    body = act(1, 'Name the notes', 'Write the name of each note in the box under it. The first is done.', figs, 1) + '<div class="grow"></div>' + timer
    pages.append(page(rhL, rhR, f"Unit {u['id']} · Name it", 'Fifty notes to name', None, body, pn0 + 1))

    # C. draw it: 4 rows of 8
    rowsC = [seq(pool, 8, rng, weight=new if len(new) < len(pool) else None, first=(new[0] if new[0] != new[-1] and len(new) < 3 else 'D4') if i == 0 else None) for i in range(5)]
    ans['C'] = rowsC
    figs = ''.join(note_row(cl, s, 'draw', first_done=(i == 0), pad_pitches=padp, bh=9)[0] + '<div style="height:2mm"></div>' for i, s in enumerate(rowsC))
    tip = f"{name('C4')} needs its own little line." if 'C4' in pool and cl == 'treble' else ''
    body = act(1, 'Draw the notes', f'Draw a note on the staff above each name. {tip} The first is done.', figs, 2)
    body += f'<div class="grow"></div><div class="card" style="font-size:10.5pt"><b style="color:{C}">Check it yourself.</b> Play every note you drew, in order, and say its name. Does the name match the box?</div>'
    pages.append(page(rhL, rhR, f"Unit {u['id']} · Write it", 'Forty notes to draw', None, body, pn0 + 2))

    # D. play it + a game
    tname, ts, bars = u['tune']
    half = len(bars) // 2
    tfig = tune_row(cl, ts, bars[:half], final=False)[0] + '<div style="height:2mm"></div>' + tune_row(cl, ts, bars[half:], tsig=False, final=True)[0]
    fing = ', '.join(f"{name(p)} = {f}" for p, f in u['fingers'].items())
    week = ('<div class="week"><span></span>' + ''.join(f'<span class="d">{d}</span>' for d in ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']) +
            '<span>I said the names</span>' + '<span class="c"></span>' * 7 + '<span>I played it</span>' + '<span class="c"></span>' * 7 +
            '<span>I sang the names</span>' + '<span class="c"></span>' * 7 + '</div>')
    ans['D1'] = [p for bar in bars for p, d in bar]
    body = act(1, f'Play it: {tname}', f'1. Write the name under every note. 2. Say the names in rhythm. 3. Play it with your right hand, thumb on middle C ({fing}). 4. Sing it with the names. Tick a circle for each, every day.', tfig + week, 2)
    if u['game'] == 'odd' or NAMES != 'letters':   # secret words spell with letters only
        sets = []; posl = [0, 1, 2] * 2; rng.shuffle(posl)
        for i in range(6):
            same = pool[i % 3]; odd = rng.choice([p for p in pool if p != same])
            trio = [same, same]; trio.insert(posl[i], odd)
            sets.append(trio)
        ans['D2'] = [t.index(next(p for p in t if t.count(p) == 1)) + 1 for t in sets]
        cw = (W - 2 * 5) / 3; o = ''
        a, b = room(cl, padp)
        bh_ = a + 4 * S + b + 4
        for i, trio in enumerate(sets):
            cx0 = (i % 3) * (cw + 5); cy0 = (i // 3) * (bh_ + 6)
            o += f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{bh_}" rx="2" fill="#fff" stroke="{PALE}" stroke-width="0.4"/>'
            top = cy0 + a
            o += staff_lines(cx0 + 2, cx0 + cw - 2, top) + clef(cl, cx0 + 3, top)
            for j, p in enumerate(trio):
                x = cx0 + 20 + j * (cw - 26) / 2.6 + 3
                o += ledger_svg(p, cl, x, top) + head(x, ypos(p, cl, top))
            o += f'<text x="{cx0 + 3}" y="{cy0 + 5}" font-family="AH" font-weight="700" font-size="4" fill="{C}">{i + 1}</text>'
            if i == 0:
                k = ans['D2'][0] - 1; x = cx0 + 20 + k * (cw - 26) / 2.6 + 3; y = ypos(trio[k], cl, top)
                o += f'<ellipse cx="{x}" cy="{y}" rx="5.2" ry="4.4" fill="none" stroke="{C}" stroke-width="0.6"/>'
        body += act(2, 'Odd one out', 'Two notes in each box have the same name. Circle the one that is different. The first is done.', svg(W, 2 * bh_ + 6, o), 2)
    else:
        words = u['words']; ans['D2'] = words
        o = ''; a, b = room(cl, padp); rowh = a + 4 * S + b + 2 + 11 + 4.5
        lay = [words[:2], words[2:]]
        for r_, row in enumerate(lay):
            cw = (W - 10 * (len(row) - 1)) / len(row)
            for i, wd in enumerate(row):
                k = words.index(wd); cx0 = i * (cw + 10); top = r_ * rowh + a
                o += staff_lines(cx0, cx0 + cw, top) + clef(cl, cx0 + 1, top)
                step = (cw - 17) / len(wd)
                for j, ch in enumerate(wd):
                    p = ch + '4'; x = cx0 + 15 + step * (j + .5)
                    o += ledger_svg(p, cl, x, top) + head(x, ypos(p, cl, top))
                    o += box(x, top + 4 * S + b + 2, w=10, h=10, txt=(ch if k == 0 else ''), hand=True)
        bh_ = 2 * rowh - 6
        body += act(2, 'Secret words', 'Each staff spells a word. Write the name under each note. If you get a real word, you got it right. The first is done.', svg(W, bh_ + 1, o), 2)
    body += '<div class="grow"></div>'
    pages.append(page(rhL, rhR, f"Unit {u['id']} · Play it", 'Play, sing, find', None, body, pn0 + 3))
    return pages, ans

def answers_page(all_ans, pn):
    body = ''
    for u, ans in all_ans:
        t = f'<div class="card" style="margin:2.2mm 0"><b style="font-size:12pt">Unit {u["id"]} · {u["title"]}</b>'
        t += f'<p style="margin:1mm 0;font-size:10pt"><b>Meet the notes, 2</b> &nbsp; ' + ' · '.join(f"{i + 1} → {name(p)}" for i, p in enumerate(ans['A2'])) + '</p>'
        t += '<p style="margin:1mm 0;font-size:10pt"><b>Name it</b></p>' + ''.join(f'<p style="margin:.3mm 0 .3mm 4mm;font-size:10.5pt;letter-spacing:.18em;font-weight:700">Row {i + 1}: ' + ' '.join(name(p) for p in r) + '</p>' for i, r in enumerate(ans['B']))
        t += '<p style="margin:1mm 0;font-size:10pt"><b>Write it</b> (the notes to draw)</p>' + ''.join(f'<p style="margin:.3mm 0 .3mm 4mm;font-size:10.5pt;letter-spacing:.18em;font-weight:700">Row {i + 1}: ' + ' '.join(name(p) for p in r) + '</p>' for i, r in enumerate(ans['C']))
        t += f'<p style="margin:1mm 0;font-size:10pt"><b>Play it</b> &nbsp; <span style="letter-spacing:.12em;font-weight:700">' + ' '.join(name(p) for p in ans['D1']) + '</span></p>'
        if isinstance(ans['D2'][0], int): t += f'<p style="margin:1mm 0;font-size:10pt"><b>Odd one out</b> (which note, from the left) &nbsp; ' + ' · '.join(f"{i + 1}: {k}" for i, k in enumerate(ans['D2'])) + '</p>'
        else: t += f'<p style="margin:1mm 0;font-size:10pt"><b>Secret words</b> &nbsp; ' + ', '.join(ans['D2']) + '</p>'
        body += t + '</div>'
    return page('The Piano Butler · Note Writer · Book 1', 'Answers', 'For the teacher or a grown-up', 'Answers', None, body, pn, foot=False)

def cover():
    kb, kh, kw, keys = keyboard('C3', 'B4', ['C4', 'D4', 'E4', 'F4', 'G4'], w=150, kh=46)
    return (f'<section class="page" style="background:{CR};justify-content:center;align-items:center;text-align:center">'
            f'<div style="font-size:9pt;font-weight:700;letter-spacing:.3em;color:{C}">THE PIANO BUTLER</div>'
            f'<div style="font-family:PF,serif;font-size:46pt;font-weight:700;line-height:1;margin:5mm 0 2mm">Note Writer</div>'
            f'<div style="font-family:PF,serif;font-size:22pt;color:{C};margin-bottom:8mm">Book 1 · Middle C</div>'
            f'<div style="font-size:12pt;max-width:130mm;line-height:1.45">Write, name, play and sing the notes, a few at a time, at home every day. '
            f'The range grows with your hand: C D E first, then F and G, then the left hand.</div>'
            f'<div style="margin-top:14mm">{svg(150, kh + 2, kb)}</div>'
            f'<div style="margin-top:16mm;font-size:10pt;color:{MUTE}">Goes with the Piano Butler Workbook and the drills · SAMPLE: Units 1 and 2 of {TOTAL}</div></section>')

def progress():
    units = ['Treble clef: C D E', 'Treble clef: F G', 'Bass clef: C B A', 'Bass clef: G F', 'Both staves round middle C', 'Review: both hands']
    cells = ''.join(f'<div style="display:grid;grid-template-columns:10mm 1fr repeat(4,15mm);align-items:center;border-bottom:.3mm solid {PALE};padding:5.2mm 0;font-size:12pt"><b style="color:{C};font-size:15pt">{i + 1}</b><span>{t}</span>' + ''.join(f'<span style="text-align:center;font-size:22pt;color:{PALE}">★</span>' for _ in range(4)) + '</div>' for i, t in enumerate(units))
    head = f'<div style="display:grid;grid-template-columns:10mm 1fr repeat(4,15mm);font-size:7.5pt;font-weight:700;letter-spacing:.12em;color:{MUTE};margin-top:6mm"><span></span><span>MY PROGRESS: COLOUR A STAR FOR EACH PAGE DONE</span><span style="text-align:center">MEET</span><span style="text-align:center">NAME</span><span style="text-align:center">WRITE</span><span style="text-align:center">PLAY</span></div>'
    return head + cells

def howto(pn):
    rows = [('Meet the notes', 'Trace the new notes, draw them, find their keys.'),
            ('Name it', 'Fifty notes to name. Then say them aloud, fast, and time yourself on three days.'),
            ('Write it', 'Forty notes to draw from their names. Check by playing them.'),
            ('Play it', 'A real tune with only the notes you know: name it, play it, sing it. Then a game.')]
    t = ''.join(f'<div style="display:grid;grid-template-columns:42mm 1fr;gap:4mm;padding:3mm 0;border-bottom:.3mm solid {PALE};font-size:11.5pt"><b>{a}</b><span>{b}</span></div>' for a, b in rows)
    body = (f'<p style="font-size:11.5pt;line-height:1.5">Every unit adds one or two notes and has the same four pages. Do one page a day: a unit is a week.</p>{t}'
            f'<p style="font-size:11.5pt;line-height:1.5;margin-top:5mm"><b>The first one is done</b> in red, so you can see what to do. <b>Stars</b> show how hard a task is. '
            f'Every page ends with <b>How did it feel?</b> Circle one; your teacher signs <b>Checked</b>. The answers are at the back.</p>'
            + progress())
    return page('The Piano Butler · Note Writer · Book 1', 'How to use this book', 'Start here', 'How to use this book', None, body, pn, foot=False)

if __name__ == '__main__':
    pages = [cover(), howto(2)]
    pn = 3; all_ans = []
    for u in UNITS:
        ps, ans = unit_pages(u, pn); pages += ps; pn += len(ps); all_ans.append((u, ans))
    pages.append(answers_page(all_ans, pn))
    open('note-writer.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>')
    json.dump({u['id']: a for u, a in all_ans}, open('answers.json', 'w'))
    print('pages', len(pages))
