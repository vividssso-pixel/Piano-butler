# 21 Dec 2026 (nightly rooms run, third): the Workbook's next smallest staves (board: pp. 22, 83, 134 at about 2.0-2.3 mm).
# Starts from the 1221b html (exact-once); writes it back. No word, note or answer changes.
#  p. 22 ex. 1 'Interval numbers' and ex. 2 'Melodic or harmonic?': each staff cropped to its ink (clef top to middle C),
#     the two melodic pairs' notes closer together, one scale for all twelve staves.
#  p. 83 ex. 1 'Lines or spaces?', ex. 2 'Is it a triad?', ex. 4 'Solid or broken?': the same; the two broken chords'
#     four crotchets closer together (each note moved whole with its stem).
# p. 134 is not touched here.
import re, sys
sys.path.insert(0, '/tmp/wbj')
from split import outer_svg
ST = '/tmp/claude-0/st/'
S = float(sys.argv[1]) if len(sys.argv) > 1 else 1.2        # px per viewBox unit (was 83/87.8 = 0.945)
MEL = int(sys.argv[2]) if len(sys.argv) > 2 else 700         # inner units between a melodic pair's notes (was 1910)
BRK = int(sys.argv[3]) if len(sys.argv) > 3 else 390         # inner units between a broken chord's notes (was 690)
Y0, H = 23.0, 66.5                                          # the ink of a treble staff: clef top to a middle C (as p. 15)
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:80], s.count(a)); return s.replace(a, b)
def ink_ok(x, moving=False):                                               # every notehead and stem inside y 23..89.5 (outer units)
    ys = [int(v) for v in re.findall(r'<use height="720px" width="720px" x="\d+" xlink:href="#E0A[24]-\w+" y="(\d+)"', x)]
    st = [int(v) for p in re.findall(r'<g class="stem"[^>]*>\s*<path d="M\d+ (\d+) L\d+ (\d+)"', x) for v in p]
    for v in ys: assert 23 <= (v + 200 - 90) / 20 and (v + 200 + 90) / 20 <= 89.5, ('note', v)
    for v in st: assert 23 <= (v + 200) / 20 <= 89.5, ('stem', v)
    if moving: assert 'ledger' not in x and 'accid' not in x and 'artic' not in x, 'unexpected element'
    return len(ys)
def respace(x, step):                                        # notes 2.. moved whole so they sit 'step' after the first
    xs = [int(m) for m in re.findall(r'<g class="notehead">\s*<use height="720px" width="720px" x="(\d+)"', x)]
    out, last = [], 0
    for k, m in enumerate(re.finditer(r'<g class="note" id="n\d+">.*?</g>\s*</g>', x, re.S)):
        dx = xs[0] + step * k - xs[k]
        el = re.sub(r' x="(\d+)"', lambda q: f' x="{int(q.group(1)) + dx}"', m.group(0))
        el = re.sub(r'([ML])(\d+) (\d+)', lambda q: f'{q.group(1)}{int(q.group(2)) + dx} {q.group(3)}', el)
        out += [x[last:m.start()], el]; last = m.end()
    out.append(x[last:]); x = ''.join(out)
    return x, xs[0] + step * (len(xs) - 1), xs
def one(x, step=None):
    n = ink_ok(x)
    vb = re.search(r'viewbox="(-[\d.]+) 12.4 ([\d.]+) 87.8"', x); x0, w = float(vb.group(1)), float(vb.group(2))
    if step:
        ink_ok(x, True); x, last, old = respace(x, step)
        m = re.findall(r'<path d="M0 (\d+) L(\d+) ', x); assert len(m) == 5 and len({e for _, e in m}) == 1
        end = last + (860 if step == MEL else 470)          # room after the last note: a semibreve's (as p. 15), a crotchet's
        x = rep(x, f' L{m[0][1]} ', f' L{end} ', 5)
        w = (end + 100) / 20 - x0
        ink_ok(x)
    x = rep(x, vb.group(0), f'viewbox="{x0} {Y0} {w:.1f} {H}"')
    st = re.search(r'style="(width:100%;height:auto;max-height:83px|height:83px;width:auto;max-width:100%)"', x)
    x = rep(x, st.group(0), f'style="height:{H * S:.1f}px;width:{w * S:.1f}px;max-width:100%;overflow:hidden"')
    x = x.replace('overflow="visible"', 'overflow="hidden"', 1)
    return x, n, w
def exercise(s, title, nxt, count, steps):
    k = s.index(title); assert s.count(title) == 1
    end = s.index(nxt, k); pos, i, ws = k, 0, []
    while True:
        j = s.find('<svg data-sh', pos)
        if j < 0 or j > end: break
        a, b = outer_svg(s, j); x, n, w = one(s[a:b], steps.get(i)); ws.append(round(w, 1))
        s = s[:a] + x + s[b:]; end += len(x) - (b - a); pos = a + len(x); i += 1
    assert i == count, (title, i); print(title, 'staves', i, 'widths', ws, 'max px', round(max(ws) * S))
    return s
P = open(ST + 'pitch.pre-story.html').read()
P = exercise(P, '<b>Interval numbers</b>', '<b>Melodic or harmonic?</b>', 8, {})
P = exercise(P, '<b>Melodic or harmonic?</b>', '<b>Draw the note above</b>', 4, {0: MEL, 3: MEL})
open(ST + 'pitch.pre-story.html', 'w').write(P)
C = open(ST + 'chords.pre-story.html').read()
C = exercise(C, '<b>Lines or spaces?</b>', '<b>Is it a triad?</b>', 3, {})
C = exercise(C, '<b>Is it a triad?</b>', '<b>Draw it</b>', 4, {})
C = exercise(C, '<b>Solid or broken?</b>', '<div class="ex2"', 4, {1: BRK, 3: BRK})
open(ST + 'chords.pre-story.html', 'w').write(C)
print('staff space', round(9 * S * 0.2646, 2), 'mm (was 2.25; ex. 2 / ex. 4 wide staves 2.03 / 1.98)')
