# 21 Dec 2026 (nightly rooms run): the Workbook's two smallest staves, pp. 73 and 79, and the word that touched its box on p. 59.
# Starts from the 1217 html (exact-once); writes it back. No word, note or answer changes.
import re, sys
sys.path.insert(0, '/tmp/wbj')
from split import outer_svg
ST = '/tmp/claude-0/st/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); return s.replace(a, b)

S = open(ST + 'scales.pre-story.html').read()
# p. 73 ex. 1 'Fix the scale': the eight semibreves closer together (900 units apart, were 2230), so the staff draws about twice as large
KEY = '<b>Fix the scale</b>'; assert S.count(KEY) == 1
a = S.index('<svg', S.index(KEY)); a, b = outer_svg(S, a); x = S[a:b]
GAP, END = 900, 825 + 900 * 7 + 620
for i in range(8):
    ox, nx = 825 + 2230 * i, 825 + GAP * i
    if i: x = rep(x, f' x="{ox}" ', f' x="{nx}" ')
    x = rep(x, f' x="{ox + 145.8:.1f}" y="1915"', f' x="{nx + 145.8:.1f}" y="1800"')
x = rep(x, ' L18665 ', f' L{END} ', 5)
x = rep(x, 'font-size="378px"', 'font-size="230px"', 8)
W = (END + 100) / 20
x = rep(x, 'viewbox="-7.6 12.7 882.7 109.9"', f'viewbox="-4 16 {W + 8:.1f} 88"')
x = rep(x, 'style="width:100%;height:auto;max-height:92px"', 'style="width:100%;height:auto;max-height:150px"')
S = S[:a] + x + S[b:]
# p. 79 ex. 1 'Intervals and keys': the four staves at one size, the empty staff on the right cut off
KEY = '<b>Intervals and keys</b>'; assert S.count(KEY) == 1
p = S.index(KEY); END = 1650
for n in range(4):
    a = S.index('<svg', p); a, b = outer_svg(S, a); x = S[a:b]
    x, k = re.subn(r'(<path d="M0 \d+ L)\d+ ', rf'\g<1>{END} ', x); assert k == 5
    x, k = re.subn(r'style="height:6[34]px;width:auto;max-width:100%"', 'style="width:140px;height:134px;align-self:flex-start"', x, count=1); assert k == 1
    x, k = re.subn(r'viewBox="-7\.3 1[12]\.[46] [\d.]+ 8[78]\.[68]"', 'viewBox="-2 12 92 88"', x, count=1); assert k == 1
    S = S[:a] + x + S[b:]; p = a + len(x)
open(ST + 'scales.pre-story.html', 'w').write(S)
# p. 59 ex. 2: 'joined' inside its box
E = open(ST + 'expression.pre-story.html').read()
E = rep(E, '<span class="ab hasdone"><b class="done2">joined</b></span>', '<span class="ab hasdone" style="width:66px"><b class="done2">joined</b></span>')
E = rep(E, '<p>The last G has an <span class="ab"></span>.</p>', '<p>The last G has an <span class="ab" style="width:86px"></span>.</p>')   # room to write 'accent'
open(ST + 'expression.pre-story.html', 'w').write(E)
