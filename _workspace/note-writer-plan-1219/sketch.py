# Note Writer rebuild: a SKETCH of the two new page types (19 Dec 2026). Not a book page; nothing on the shelf uses it.
# Run from a folder holding gen.py (Note Writer) and node_modules/@fontsource:  python3 sketch.py  -> sketch.html + answers on stdout
import os, sys
sys.path.insert(0, os.environ.get('NW', 'src'))
import gen
from gen import *
src = open(gen.__file__).read()
# the tune drawer dots 1.5 only: let it dot a dotted minim (3) too
fixed = src[src.index('def tune_row'):src.index('# ---------- keyboard')]
assert fixed.count('if d >= 1.5 and d % 1 == 0.5:') == 1
exec(fixed.replace('if d >= 1.5 and d % 1 == 0.5:', 'if d == 3 or (d >= 1.5 and d % 1 == 0.5):'), gen.__dict__)
NUM = {1: 'same', 2: '2nd', 3: '3rd', 4: '4th', 5: '5th'}
def iv(a, b): return NUM[abs(dnum(a) - dnum(b)) + 1]
RH = 'The Piano Butler · Note Writer · Book 2 · SKETCH'
def links(t): return f'<div style="font-size:10pt;color:{MUTE};margin:2mm 0 2.5mm"><b style="color:{N}">See also</b> &nbsp; {t}</div>'

# page 1: intervals by number
pairs = [('C4', 'F4'), ('G4', 'E4'), ('A4', 'B4'), ('C5', 'G4'), ('D4', 'F4'), ('E4', 'A4'), ('G4', 'F4'), ('B4', 'F4')]
pairs[7] = ('A4', 'E4')
pool = [p for q in pairs for p in q]
a, b = room('treble', pool); cols = 4; gap = 4; cw = (W - gap * (cols - 1)) / cols; bh = a + 4 * S + b + 12.5; o = ''
for i, (p, q) in enumerate(pairs):
    x0 = (i % cols) * (cw + gap); y0 = (i // cols) * (bh + 5); top = y0 + a + 2
    o += f'<rect x="{x0}" y="{y0}" width="{cw}" height="{bh}" rx="2" fill="#fff" stroke="{PALE}" stroke-width="0.4"/>'
    o += f'<text x="{x0 + 2}" y="{y0 + 5}" font-family="AH" font-weight="700" font-size="4" fill="{C}">{i + 1}</text>'
    o += staff_lines(x0 + 2, x0 + cw - 2, top) + clef('treble', x0 + 3, top)
    for x, n in ((x0 + 21.5, p), (x0 + 34.5, q)): o += ledger_svg(n, 'treble', x, top) + head(x, ypos(n, 'treble', top))
    o += box(x0 + cw / 2, y0 + bh - 11, w=20, h=9, txt=iv(p, q) if i == 0 else '', hand=True)
body = act(1, 'Which interval?', 'Count the first note as 1, then every line and space up or down to the second note. Write 2nd, 3rd or 4th. The first is done.', svg(W, 2 * bh + 5, o), 2)
given2 = [[('C4', 4, 1), ('G4', 3, 1), ('C5', 4, -1), ('E4', 2, 1), ('D4', 4, 1), ('B4', 3, -1)],
          [('A4', 2, -1), ('E4', 4, 1), ('C5', 3, -1), ('F4', 3, 1), ('G4', 4, -1), ('D4', 2, 1)]]
L2 = 'CDEFGAB'
def move(p, n, s): d = dnum(p) + s * (n - 1); return L2[d % 7] + str(d // 7)
RES = []; figs = ''
for r, given in enumerate(given2):
    res = [move(*g) for g in given]; RES.append(res)
    aa, bb = room('treble', [g[0] for g in given] + res); top = aa; step = (W - CLW) / 6; h = aa + 4 * S + bb + 8.5
    o = staff_lines(0, W, top) + clef('treble', 1.5, top)
    for i, (p, n, s) in enumerate(given):
        xl = CLW + step * i; xa = xl + step * .3; xb = xl + step * .72
        o += f'<line x1="{xl + step - .2}" x2="{xl + step - .2}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="0.3"/>'
        o += ledger_svg(p, 'treble', xa, top) + head(xa, ypos(p, 'treble', top))
        if r == i == 0: o += ledger_svg(res[0], 'treble', xb, top, col=C) + head(xb, ypos(res[0], 'treble', top), col=C)
        o += f'<text x="{xl + step / 2}" y="{top + 4 * S + bb + 6}" text-anchor="middle" font-family="AH" font-weight="700" font-size="4.6" fill="{N}">{NUM[n]} {"up" if s > 0 else "down"}</text>'
    figs += svg(W, h, o)
body += act(2, 'Draw the second note', 'Read the interval under the bar. Draw the note that far up or down from the first. The first is done.', figs, 2)
body += '<div class="grow"></div>' + links('Handbook p. 35, Intervals &nbsp;·&nbsp; Workbook p. 21')
P1 = page(RH, 'Week 5', 'Week 5 · Day 4 · How far?', '2nds, 3rds and 4ths', 'A 4th spans four notes, both ends counted: C D E F.', body, 'sketch 1')

# page 2: a new line to read, written for this page (no known tune)
B = [[('C4', 1), ('F4', 1), ('E4', 1)], [('F4', .5), ('G4', .5), ('A4', 2)], [('C5', 1), ('G4', 1), ('F4', 1)], [('G4', 3)],
     [('G4', 1), ('C5', 1), ('B4', 1)], [('A4', .5), ('G4', .5), ('E4', 2)], [('F4', 1), ('C4', 1), ('D4', 1)], [('C4', 3)]]
assert all(sum(d for _, d in x) == 3 for x in B)
fl = [p for x in B for p, _ in x]; ivs = [iv(x, y) for x, y in zip(fl, fl[1:])]
fig = gen.tune_row('treble', '3/4', B[:4], final=False)[0] + '<div style="height:2mm"></div>' + gen.tune_row('treble', '3/4', B[4:], tsig=False)[0]
how = (f'<b>1.</b> Clap the rhythm and count 1 2 3 in every bar. <b>2.</b> Circle every 4th: there are {ivs.count("4th")}. '
       '<b>3.</b> Write the names in the boxes. <b>4.</b> Play it slowly, looking at the page and not at your hand.')
wk = ('<div class="week" style="margin-top:6mm"><span></span>' + ''.join(f'<span class="d">{d}</span>' for d in ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']) +
      ''.join(f'<span>{t}</span>' + '<span class="c"></span>' * 7 for t in ('I clapped it', 'I played it')) + '</div>')
BB = [[('F3', 1), ('C3', 1), ('D3', 1)], [('E3', .5), ('F3', .5), ('G3', 2)], [('A3', 1), ('E3', 1), ('F3', 1)], [('C3', 3)]]
assert all(sum(d for _, d in x) == 3 for x in BB)
fb = [p for x in BB for p, _ in x]; ivb = [iv(x, y) for x, y in zip(fb, fb[1:])]
wk = wk.replace('margin-top:6mm', 'margin-top:3mm')
rm = gen.room; gen.room = lambda c, ps: (lambda q: (q[0] + 3, q[1] + 8))(rm(c, ps))   # stems and the beam hang under the bass staff: keep them clear of the boxes
tb = gen.tune_row('bass', '3/4', BB)[0]; gen.room = rm
body = act(1, 'Right hand: clap it, find the 4ths, play it', how, fig, 3)
body += act(2, 'Left hand: the same four steps', f'Clap, circle every 4th (there are {ivb.count("4th")}), write the names, play.', tb + wk, 3) + '<div class="grow"></div>' + links('Handbook p. 42, Dotted notes &nbsp;·&nbsp; In your diary, under This week, write: Note Writer, week 5')
P2 = page(RH, 'Week 5', 'Week 5 · Day 5 · Read and play', 'A new line to read', 'You have not heard this one before, so let the notes tell you. A dotted minim lasts three beats.', body, 'sketch 2')
open('sketch.html', 'w').write(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Note Writer sketch</title><style>{CSS}</style>{P1}{P2}</html>')
print('1:', [iv(*q) for q in pairs]); print('2:', RES); print('bass', ivb); print('tune intervals:', ivs, 'range', min(fl, key=dnum), max(fl, key=dnum))
