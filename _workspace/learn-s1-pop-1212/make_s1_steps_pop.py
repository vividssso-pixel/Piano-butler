# Learn S1 pop-up keyboard (her 12 Dec 13:30-13:32, idea queue "Learn S1 / Handbook p. 75" item 2):
# one octave C to C with a T or S arc over each step, S in coral at E-F and B-C, as the Handbook p. 75 staircase.
# Words only from Handbook p. 75 (the REMEMBER box and the T / S line). Writes s1-steps.html; render with shot.js.
import sys
N, C = '#26296b', '#e4572e'
FONTS = sys.argv[1] if len(sys.argv) > 1 else 'node_modules/@fontsource/inter/files'
W, H, BW, BH = 84, 170, 50, 102           # white key, black key (as the Handbook's Example 1: about 0.6 of the white key)
X0, Y0 = (1040 - 8 * W) / 2, 196           # keyboard left and top in the 1040 px picture
LET = 'CDEFGABC'
STEPS = ['T', 'T', 'S', 'T', 'T', 'T', 'S']
BLACK_AFTER = {0, 1, 3, 4, 5}              # C, D, F, G, A have a black key to their right

svg = []
for i in range(8):
    x = X0 + i * W
    svg.append(f'<rect x="{x}" y="{Y0}" width="{W}" height="{H}" fill="#fff" stroke="{N}" stroke-width="2"/>')
    svg.append(f'<text x="{x + W / 2}" y="{Y0 + H - 18}" text-anchor="middle" font-size="22" font-weight="800" fill="{N}">{LET[i]}</text>')
for i in BLACK_AFTER:
    x = X0 + (i + 1) * W - BW / 2
    svg.append(f'<rect x="{x}" y="{Y0}" width="{BW}" height="{BH}" rx="2" fill="{N}"/>')
svg.append(f'<rect x="{X0}" y="{Y0}" width="{8 * W}" height="{H}" fill="none" stroke="{N}" stroke-width="3.4" rx="3"/>')
# arcs from one white key's centre to the next, above the keyboard
for i, s in enumerate(STEPS):
    col = C if s == 'S' else N
    x1, x2 = X0 + i * W + W / 2 + 6, X0 + (i + 1) * W + W / 2 - 6
    y = Y0 - 12; top = Y0 - 62
    svg.append(f'<path d="M{x1} {y} C{x1 + 10} {top}, {x2 - 10} {top}, {x2} {y}" fill="none" stroke="{col}" stroke-width="{3.2 if s == "S" else 2.4}" stroke-linecap="round"/>')
    svg.append(f'<path d="M{x2 - 9} {y - 11} L{x2} {y} L{x2 + 4} {y - 13}" fill="none" stroke="{col}" stroke-width="{3.2 if s == "S" else 2.4}" stroke-linecap="round" stroke-linejoin="round"/>')
    svg.append(f'<text x="{(x1 + x2) / 2}" y="{top + 2}" text-anchor="middle" font-size="24" font-weight="800" fill="{col}">{s}</text>')

html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Inter;font-weight:400;src:url({FONTS}/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:700;src:url({FONTS}/inter-latin-700-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:800;src:url({FONTS}/inter-latin-800-normal.woff2)}}
html,body{{margin:0;background:#fff}}
#pic{{width:1040px;height:470px;position:relative;font-family:Inter,Arial,sans-serif;color:{N}}}
.k{{position:absolute;left:18px;top:14px;font-size:15px;font-weight:800;letter-spacing:.14em;color:{C}}}
.t{{position:absolute;left:18px;top:38px;font-size:25px;font-weight:800}}
.f{{position:absolute;left:18px;right:18px;top:410px;border-top:1.5px solid #f3d9cf;padding-top:12px;font-size:21px}}
.f b.s{{color:{C}}}
svg{{position:absolute;left:0;top:0}}
</style></head><body><div id="pic"><div class="k">REMEMBER</div>
<div class="t">Every major scale: tone, tone, semitone, tone, tone, tone, semitone.</div>
<svg width="1040" height="470" font-family="Inter,Arial,sans-serif">{''.join(svg)}</svg>
<div class="f"><b>T</b> = tone: one key between. <b class="s">S</b> = semitone: the very next key, nothing between.</div></div></body></html>'''
open('s1-steps.html', 'w').write(html)
print('wrote s1-steps.html')
