# 21 Dec 2026 (nightly rooms run, second): the Workbook's next smallest staves (feedback-inbox: pp. 15, 58, 63, about 2.0 mm).
# Starts from the 1221 html (exact-once); writes it back. No word, note or answer changes.
#  p. 15 ex. 1 'Note words': the six one-word staves, semibreves closer together, cropped to the ink, one scale for all six.
#  p. 63 ex. 2 'Read the map': the notes, bar lines and words closer together (each moved whole), so the one-line staff draws larger.
#  p. 58 is left as it is: its two rows are already as tall as the page holds without moving ex. 4 (17 Dec).
import re, sys
sys.path.insert(0, '/tmp/wbj')
from split import outer_svg
ST = '/tmp/claude-0/st/'
S15 = float(sys.argv[1]) if len(sys.argv) > 1 else 1.5     # px per viewBox unit on p. 15 (was 0.84)
GAP = int(sys.argv[2]) if len(sys.argv) > 2 else 760       # inner units between semibreves on p. 15 (was 1910)
F63 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.58    # p. 63: spacing kept after the time signature
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:80], s.count(a)); return s.replace(a, b)

P = open(ST + 'pitch.pre-story.html').read()
k = P.index('<b>Note words</b>'); assert P.count('<b>Note words</b>') == 1
end = P.index('<b>Name-it race</b>', k)
pos, done = k, 0
while True:
    j = P.find('<svg data-sh', pos)
    if j < 0 or j > end: break
    a, b = outer_svg(P, j); x = P[a:b]
    xs = [int(m) for m in re.findall(r'<g class="notehead">\s*<use height="720px" width="720px" x="(\d+)"', x)]
    assert len(xs) in (3, 4) and xs[1] - xs[0] == 1910, xs
    for i, ox in enumerate(xs[1:], 1):
        x = rep(x, f'width="720px" x="{ox}" ', f'width="720px" x="{xs[0] + GAP * i}" ')
    last = xs[0] + GAP * (len(xs) - 1)
    m = re.findall(r'<path d="M0 (\d+) L(\d+) ', x); assert len(m) == 5 and len({e for _, e in m}) == 1
    x = rep(x, f' L{m[0][1]} ', f' L{last + 860} ', 5)
    vb = re.search(r'viewbox="(-[\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)"', x)
    x0 = float(vb.group(1)); treble = float(vb.group(2)) < 20
    y0, h = (23.0, 66.5) if treble else (35.0, 40.5)          # the ink: clef top to the lowest note (measured, ink.py)
    w = (last + 860 + 100) / 20 - x0
    x = rep(x, vb.group(0), f'viewbox="{x0} {y0} {w:.1f} {h}"')
    st = re.search(r'style="height:[\d.]+px;width:[\d.]+px;max-width:100%;overflow:hidden"', x)
    x = rep(x, st.group(0), f'style="height:{h * S15:.1f}px;width:{w * S15:.1f}px;max-width:100%;overflow:hidden"')
    P = P[:a] + x + P[b:]; end += len(x) - (b - a); pos = a + len(x); done += 1
assert done == 6, done
open(ST + 'pitch.pre-story.html', 'w').write(P)
print('p15: six staves, gap', GAP, 'scale', S15, '; staff space', round(9 * S15 * 0.2646, 2), 'mm (was', round(9 * 73.8 / 87.8 * 0.2646, 2), ')')

E = open(ST + 'expression.pre-story.html').read()
KEY = '<b>Read the map</b>'; assert E.count(KEY) == 1
i = E.index(KEY); j = E.index('<svg', i); a, b = outer_svg(E, j); x = E[a:b]
assert 'max-height:93px' in x[:300] and 'viewbox="0 0 768 110"' in x[:300]
X0 = 1150                      # inner x after the time signature: everything right of it moves closer, nothing left of it
F = F63
mp = lambda v: v if v <= X0 else round(X0 + F * (v - X0))
def shift(el, dx):             # move every x in an element by dx (shapes keep their width)
    el = re.sub(r' x="(\d+)"', lambda m: f' x="{int(m.group(1)) + dx}"', el)
    return re.sub(r'([ML])(\d+) (\d+)', lambda m: f'{m.group(1)}{int(m.group(2)) + dx} {m.group(3)}', el)
def each(pat, ref):
    global x
    out, last = [], 0
    for m in re.finditer(pat, x, re.S):
        r = ref(m.group(0)); out.append(x[last:m.start()]); out.append(shift(m.group(0), mp(r) - r)); last = m.end()
    out.append(x[last:]); n = len(re.findall(pat, x, re.S)); x = ''.join(out); return n
n1 = each(r'<g class="note" id="n\d+">.*?</g>\s*</g>\s*(?=<g class="note"|</g>)', lambda e: int(re.search(r' x="(\d+)"', e).group(1)))
n2 = each(r'<path d="M\d+ 1440 L\d+ 1440"[^>]*>', lambda e: sum(map(int, re.findall(r'[ML](\d+) 1440', e))) // 2)
n3 = each(r'<g class="dir" id="\w+">.*?</g>', lambda e: int(re.search(r' x="(\d+)"', e).group(1)))
n4 = each(r'<g class="barLine" id="\w+">.*?</g>', lambda e: int(re.search(r'M(\d+) ', e).group(1)))
assert (n1, n2, n3, n4) == (11, 2, 2, 4), (n1, n2, n3, n4)
x, n5 = re.subn(r'<path d="M(\d+) (\d+) L(\d+) \2" stroke="currentColor" stroke-width="13">',
                lambda m: f'<path d="M{mp(int(m.group(1)))} {m.group(2)} L{mp(int(m.group(3)))} {m.group(2)}" stroke="currentColor" stroke-width="13">', x)
assert n5 == 20, n5
W = 768 - (1 - F) * (14967 - X0) / 20; y0, h = 11.0, 78.0     # 'rall.' / 'a tempo' (top about 13) to the C on its ledger line (about 87)
s = 654 / W
x = rep(x, 'viewbox="0 0 768 110"', f'viewbox="0 {y0} {W:.1f} {h}"')
x = x.replace('<svg class="definition-scale" color="black" viewbox="0 0 15360 2200">', '<svg class="definition-scale" color="black" x="0" y="0" width="768" height="110" viewbox="0 0 15360 2200">', 1)
x = rep(x, 'style="width:100%;height:auto;max-height:93px"', f'style="width:100%;height:auto;max-height:{h * s:.0f}px"')
E = E[:a] + x + E[b:]
open(ST + 'expression.pre-story.html', 'w').write(E)
print('p63: notes closer together (x', F, 'after the time signature), width', round(W), 'of 768; staff space', round(9 * s * 0.2646, 2), 'mm (was', round(9 * 93 / 110 * 0.2646, 2), '), height', round(h * s), 'px (was 93)')
