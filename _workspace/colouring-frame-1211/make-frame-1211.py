#!/usr/bin/env python3
# "What is in the frame?": ONE sample week of the Practice Diary with its frame (her 11 Dec 20:18-20:32; claude/colouring-frame-2026-12-11.md;
# Director's note 22:16, job 3). Not a single sheet: no card, no page of its own, not the other eleven.
# The week = the diary's "This week" page (left, unchanged) + its right-hand page: the Draw it page keeps one grand staff and one keyboard,
# and the frame takes the lower half (so the week stays two facing pages and the diary keeps its page count).
# Frame: a double-line square frame, 11 x 11 = 121 numbered squares, numbers 1-7, one number a day (16-19 squares each).
# Hidden sign: two quavers joined by a beam (38 squares, numbers 3 and 6: one midweek, one at the weekend); background 83 squares, numbers 1, 2, 4, 5, 7.
# The line to learn from is in the Handbook's words (p. 40 Notes; p. 44 Triplets: "Two quavers: one beat cut in 2"), printed upside down.
# python3 make-frame-1211.py <_workspace/book-v3/practice-diary-src-1211.html> <out.html>
import re, sys, random
src, out = sys.argv[1:3]
FILL = sys.argv[3:4] == ['--coloured']   # a picture of the frame coloured in (for checking and for her), never printed
h = open(src).read()
head = h[:h.index('<section')]
secs = re.findall(r'<section\b.*?</section>', h, re.S)
WEEK = [s for s in secs if '>This week</h1>' in s][0]
DRAW = [s for s in secs if '>Draw it</h1>' in s][0]
SIGN = ['...........',
        '....######.',
        '....######.',
        '....#....#.',
        '....#....#.',
        '....#....#.',
        '..###..###.',
        '.####.####.',
        '.###..###..',
        '...........',
        '...........']
R, C = len(SIGN), len(SIGN[0])
cells = [(r, c) for r in range(R) for c in range(C)]
sign = [rc for rc in cells if SIGN[rc[0]][rc[1]] == '#']
back = [rc for rc in cells if SIGN[rc[0]][rc[1]] != '#']
assert (len(sign), len(back)) == (38, 83), (len(sign), len(back))
DARK, LIGHT = [3, 6], [1, 2, 4, 5, 7]
def deal(cs, nums, seed):
    # balanced counts, then shuffled with few same-number neighbours (so no number makes a shape of its own)
    best = None
    for k in range(400):
        rnd = random.Random(seed * 1000 + k)
        lab = [nums[i % len(nums)] for i in range(len(cs))]; rnd.shuffle(lab)
        m = dict(zip(cs, lab))
        bad = sum(1 for (r, c), v in m.items() for dr, dc in ((0, 1), (1, 0)) if m.get((r + dr, c + dc)) == v)
        if best is None or bad < best[0]: best = (bad, m)
    return best[1]
N = {}; N.update(deal(sign, DARK, 1)); N.update(deal(back, LIGHT, 2))
counts = {n: sum(1 for v in N.values() if v == n) for n in range(1, 8)}
S = 31.0                                   # square in CSS px (8.2 mm)
GW, GH = C * S, R * S
g = ['<svg viewBox="-9 -9 %.1f %.1f" style="display:block;width:%.1fpx;height:%.1fpx">' % (GW + 18, GH + 18, GW + 18, GH + 18),
     '<rect x="-7" y="-7" width="%.1f" height="%.1f" fill="none" stroke="#26296b" stroke-width="1.6"/>' % (GW + 14, GH + 14),
     '<rect x="-3" y="-3" width="%.1f" height="%.1f" fill="none" stroke="#26296b" stroke-width="0.8"/>' % (GW + 6, GH + 6)]
for (r, c), v in sorted(N.items()):
    fill = {1: '#ffe9a8', 2: '#cdeccf', 3: '#1f3f8f', 4: '#ffd1dc', 5: '#cfe3ff', 6: '#7a1f6b', 7: '#ffdcb8'}[v] if FILL else '#fff'
    g.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="#a9abc8" stroke-width="0.8"/>' % (c * S, r * S, S, S, fill))
    g.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="10" fill="#6d6f9c" font-family="Atkinson Hyperlegible, sans-serif">%d</text>' % (c * S + S / 2, r * S + S / 2 + 3.6, v))
g.append('</svg>')
grid = ''.join(g)
days = ''.join('<span style="display:flex;align-items:center;gap:5px"><b style="font-size:12px;color:#26296b">%d</b><span style="display:inline-block;width:18px;height:18px;border-radius:50%%;border:1.2px solid %s"></span></span>' % (n, '#26296b' if n in DARK else '#a9abc8') for n in range(1, 8))
# what the sign is: the Handbook's own words (p. 40, p. 44); upside down so it is not read before the colouring is done
answer = ('<div style="transform:rotate(180deg);font-size:10.5px;line-height:1.4;color:#4a4d86;margin-top:8px;border-top:1px dashed #c9c8da;padding-top:6px">'
          '<b style="color:#26296b">What was in the frame? Two quavers.</b> Quavers have a flag: one for a quaver. Side by side, the flags join into beams, '
          'one beam for quavers and two for semiquavers. A beam never changes the length. Quavers: ½ beat each. Two quavers: one beat cut in 2.</div>')
top = DRAW[:DRAW.index('<svg')]
svgs = re.findall(r'<svg\b.*?</svg>', DRAW, re.S)
assert len(svgs) >= 4
staff1, kb1 = svgs[0], svgs[1].replace('margin:0 0 34px', 'margin:0 0 4px')
frame = ('<div style="display:flex;gap:18px;align-items:flex-start;margin-top:14px">'
         '<div>%s</div>' % grid +
         '<div style="flex:1;min-width:0"><h2 style="font-family:\'Playfair Display\',Georgia,serif;font-size:24px;margin:2px 0 6px;color:#26296b">What is in the frame?</h2>'
         '<p style="font-size:12px;line-height:1.5;margin:0 0 10px;color:#26296b">Colour one number a day: every square with that number. Pick a colour for each day and fill in its circle. '
         'Light colours for 1, 2, 4, 5 and 7; dark colours for 3 and 6.</p>'
         '<div style="display:grid;grid-template-columns:repeat(2,auto);gap:7px 14px;justify-content:start">%s</div>' % days +
         '<p style="font-size:11px;line-height:1.45;margin:12px 0 0;color:#6d6f9c">By day 7 the frame shows a music sign. Turn the page round to read what it is.</p>'
         '</div></div>' + answer)
right = top.replace('<p class="lead" style="margin-bottom:8px">Notes, a rhythm, a chord, fingering: draw what you learned, your own way.</p>',
                    '<p class="lead" style="margin-bottom:8px">Draw what you learned, your own way.</p>') + staff1 + kb1 + frame
# close the page as the Draw it section closes (everything after its last keyboard svg)
tail = DRAW[DRAW.rindex('</svg>') + len('</svg>'):]
right += tail
doc = head + WEEK + right + '</body></html>'
open(out, 'w').write(doc)
print('counts', counts, 'sign', len(sign), 'background', len(back))
