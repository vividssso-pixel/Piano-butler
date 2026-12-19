#!/usr/bin/env python3
"""The note-and-rest table's pictures, drawn from LilyPond's Emmentaler outlines (SIL OFL) on one fixed grid:
every note the same size, the head in the second space (A), every stem 3.5 staff spaces (the standard length; three and four
flags need 4.25 and 5, as LilyPond and the printed editions do), every rest at its own height on the staff.
  from notes import note, rest   -> svg strings, viewBox in staff spaces; same box for every picture."""
import os, lilypond
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
F = TTFont(str(lilypond.executable().parent.parent / 'share/lilypond/2.25.12/fonts/otf/emmentaler-20.otf'))
GS, U = F.getGlyphSet(), 250.0
NAVY, SOFT = '#26296b', '#9ea1c7'
def bb(n):
    p = BoundsPen(GS); GS[n].draw(p); return [v / U for v in p.bounds]
def g(n, x, y, c=NAVY):            # x, y in staff spaces, y up from the middle line
    p = SVGPathPen(GS); GS[n].draw(p)
    return f'<path fill="{c}" transform="translate({x:.3f} {-y:.3f}) scale({1/U:.6f} {-1/U:.6f})" d="{p.getCommands()}"/>'
def box(inner, w=6.4, top=-4.9, h=7.4, cls='nt'):
    lines = ''.join(f'<rect x="0" y="{i-0.045}" width="{w}" height="0.09" fill="{SOFT}"/>' for i in range(-2, 3))
    return f'<svg class="{cls}" viewBox="0 {top} {w} {h}" xmlns="http://www.w3.org/2000/svg">{lines}{inner}</svg>'
HEAD = {-1: 'noteheads.sM1', 0: 'noteheads.s0', 1: 'noteheads.s1', 2: 'noteheads.s2'}
STEM = {1: 3.5, 2: 3.5, 3: 3.5, 4: 3.5, 5: 4.25, 6: 5.0}
X, Y = 3.2, -0.5
def note(log, dot=False, w=6.4, **k):
    n = HEAD[min(log, 2)]; b = bb(n); x0 = w / 2 - (b[0] + b[2]) / 2 - (0.35 if dot else 0)
    s = g(n, x0, Y)
    if log > 0:
        xr = x0 + b[2]; t = .13; top = Y + STEM[log]
        s += f'<rect x="{xr-t:.3f}" y="{-top:.3f}" width="{t}" height="{STEM[log]-0.17:.3f}" fill="{NAVY}"/>'
        if log > 2: s += g(f'flags.u{log}', xr - t / 2, top)
    if dot: s += g('dots.dot', x0 + b[2] + (.95 if log > 2 else .45), Y)
    return box(s, w, **k)
REST = {-1: 'rests.M1', 0: 'rests.0', 1: 'rests.1', 2: 'rests.2', 3: 'rests.3', 4: 'rests.4', 5: 'rests.5', 6: 'rests.6'}
def rest(log, dot=False, w=6.4, **k):
    n = REST[log]; b = bb(n); x0 = w / 2 - (b[0] + b[2]) / 2 - (0.35 if dot else 0)
    s = g(n, x0, 1 if log == 0 else 0)          # the semibreve rest hangs from line 4; the rest sit on or round line 3
    if dot: s += g('dots.dot', x0 + b[2] + .4, .5)
    return box(s, w, **k)
if __name__ == '__main__':
    for k, v in {**HEAD, **{('r', a): b for a, b in REST.items()}, **{('f', i): f'flags.u{i}' for i in range(3, 7)}, 'd': 'dots.dot'}.items(): print(k, v, [round(q, 2) for q in bb(v)])
    L = [(-1, 0), (0, 1), (0, 0), (1, 1), (1, 0), (2, 1), (2, 0), (3, 1), (3, 0), (4, 0), (5, 0), (6, 0)]
    open('nprev.html', 'w').write('<body style="width:1200px">' + ''.join(f'<span style="display:inline-block;width:90px;margin:5px">{note(a,b)}{rest(a,b)}</span>' for a, b in L))
