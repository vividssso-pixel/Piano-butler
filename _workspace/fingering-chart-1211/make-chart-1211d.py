#!/usr/bin/env python3
"""Scale fingering chart, her 11 Dec 21:35 ("크기 맞춰줘", Director's note 21:36): on the six rows with two names the second name
is set the same size and weight as the first and as every single name (PF 900, 12 pt); the slash stays light (weight 400, grey);
the small "m" is the same 7 pt Inter as on every other minor row. The key column widens and the two finger columns move right by
the same amount in both tables; finger strings, row order, side notes, head, key line and foot unchanged.

  python3 make-chart-1211d.py <scale-fingering-chart-src-1211c.html> <out scale-fingering-chart-src-1211d.html> [key column mm]
Then print and pictures as in README.md.
"""
import sys
SRC, OUT = sys.argv[1], sys.argv[2]
W = sys.argv[3] if len(sys.argv) > 3 else '27'
s = open(SRC, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)

# second name: no smaller size, its "m" back to the ordinary 7 pt small
rep('tbody th .alt{font-size:9.5pt}', '')
rep('tbody th .alt small{font-size:6pt}', 'tbody th small:empty{margin-left:0}')  # majors: no stray gap before the slash
# key column wider (same in both tables, the head cell and the body cells)
rep('padding:1mm 0;width:22mm;white-space:nowrap}', 'padding:1mm 0;width:%smm;white-space:nowrap}' % W)
rep('<thead><tr><th style="width:22mm">KEY</th>', '<thead><tr><th style="width:%smm">KEY</th>' % W, 2)
assert s.count('class="alt"') == 6
open(OUT, 'w', encoding='utf-8').write(s)
print('wrote', OUT, 'key column', W, 'mm')
