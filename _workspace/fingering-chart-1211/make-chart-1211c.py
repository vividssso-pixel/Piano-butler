#!/usr/bin/env python3
"""Scale fingering chart, her 11 Dec 20:53-20:54 (Director's note 21:07): the six keys where the sharp and the flat side of the
circle of fifths overlap carry both names, as on the My circle of fifths sheet: B / C♭, C♯ / D♭, F♯ / G♭ and G♯m / A♭m,
D♯m / E♭m, A♯m / B♭m (C♯m and F♯m keep one name). The second name is set a little smaller after a thin slash, so the key
column grows only a little; finger strings, row order, side notes, head, key line and foot unchanged.

  python3 make-chart-1211c.py <scale-fingering-chart-src-1211b.html> <out scale-fingering-chart-src-1211c.html>
Then: node _workspace/printables-doors/print-chart.js <out.html> printables/pdf/sheets/scale-fingering-chart.pdf (Inter installed),
and the two pictures as printables-doors/make-pictures.sh (-r 110 page-1, -r 73.3 card).
"""
import sys
SRC, OUT = sys.argv[1], sys.argv[2]
s = open(SRC, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)

def two(first, second, m=''):
    return '<th>%s<small>%s</small><span class="alt"><i>/</i>%s<small>%s</small></span></th>' % (first, m, second, m)

# majors (the sharp-side name first, as the circle of fifths sheet reads clockwise)
rep('<th>B<small></small></th>', two('B', 'C♭'))
rep('<th>D♭<small></small></th>', two('C♯', 'D♭'))
rep('<th>G♭<small></small></th>', two('F♯', 'G♭'))
# minors
rep('<th>G♯<small>m</small></th>', two('G♯', 'A♭', 'm'))
rep('<th>E♭<small>m</small></th>', two('D♯', 'E♭', 'm'))
rep('<th>B♭<small>m</small></th>', two('A♯', 'B♭', 'm'))
assert s.count('class="alt"') == 6
# the key column: a little wider in both tables (same width, so the tables stay aligned); second name 9.5 pt, thin slash
rep('tbody th{text-align:left;font-family:PF;font-weight:900;font-size:12pt;padding:1mm 0;width:16mm;white-space:nowrap}',
    'tbody th{text-align:left;font-family:PF;font-weight:900;font-size:12pt;padding:1mm 0;width:WIDTHmm;white-space:nowrap}'
    '\ntbody th .alt{font-size:9.5pt}tbody th .alt i{font-style:normal;font-weight:400;color:#8a8cb0;margin:0 .9mm 0 1.1mm}'
    'tbody th .alt small{font-size:6pt}')
W = sys.argv[3] if len(sys.argv) > 3 else '22'
s = s.replace('width:WIDTHmm', 'width:%smm' % W)
# both tables on one fixed grid (before, auto layout put the minor table's columns 0.75 mm to the right of the major's)
rep('table{width:100%;border-collapse:collapse}', 'table{width:100%;border-collapse:collapse;table-layout:fixed}')
rep('<thead><tr><th>KEY</th>', '<thead><tr><th style="width:%smm">KEY</th>' % W, 2)
rep('<th>RIGHT HAND</th><th>LEFT HAND</th>', '<th style="width:36mm">RIGHT HAND</th><th style="width:36mm">LEFT HAND</th>', 2)
open(OUT, 'w', encoding='utf-8').write(s)
print('wrote', OUT, 'key column', W, 'mm')
