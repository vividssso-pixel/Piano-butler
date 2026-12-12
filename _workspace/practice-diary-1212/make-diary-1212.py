#!/usr/bin/env python3
# Practice Diary (12 weeks), her 12 Dec 13:53-13:55 (idea queue): "My pieces" on ONE page with the columns
#   Piece · Composer · Started · Keep going ○ · Done ○ · Memorised ○  ("Learned" and "Played for someone" go; "continued" page goes),
# and "My circle of fifths" back at the front in the freed place (after My pieces, before week 1).
# Every week still opens on an even (left) page with its Draw it facing it. 32 -> 31 pages (the booklet's 32nd side is blank).
# python3 make-diary-1212.py <_workspace/book-v3/practice-diary-src-1211b.html> <out: practice-diary-src-1212.html> [rows]
import re, sys
src, out = sys.argv[1:3]
ROWS = int(sys.argv[3]) if len(sys.argv) > 3 else 26   # as many as fit one page at the old row height (measured: table ends 54 px above the page number)
RH = int(sys.argv[4]) if len(sys.argv) > 4 else 30     # row height in px, as the old two-page list
h = open(src).read()
head = h[:h.index('<section')]
tail = h[h.rindex('</section>') + len('</section>'):]
secs = re.findall(r'<section\b.*?</section>', h, re.S)
assert len(secs) == 32
def title(s):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s); return m.group(1) if m else ''
T = [title(s) for s in secs]
assert T[5] == 'My pieces' and T[6] == 'My pieces · continued' and T[31] == 'My circle of fifths' and T[7] == 'This week' and T[30] == 'Draw it', T
P = secs[5]
ring = '<span style="display:inline-block;width:16px;height:16px;border:1.5px solid #26296b;border-radius:50%;vertical-align:middle"></span>'
C = '<td style="text-align:center">%s</td>' % ring
th_c = '<th style="text-align:center;padding:4px 2px">%s</th>'
table = ('<table class="ht"><colgroup><col style="width:33%"><col style="width:22%"><col style="width:14%"><col style="width:11%"><col style="width:9%"><col style="width:11%"></colgroup>'
         '<thead><tr><th>Piece</th><th>Composer</th><th>Started</th>' + th_c % 'Keep going' + th_c % 'Done' + th_c % 'Memorised' + '</tr></thead><tbody>'
         + ('<tr><td style="height:%dpx"></td><td></td><td></td>' % RH + C * 3 + '</tr>') * ROWS + '</tbody></table>')
lead = '<p class="lead">Write the day you start each piece, then colour its circles as it grows.</p>'
P2, n = re.subn(r'<p class="lead">.*?</p><table class="ht">.*?</table>', lambda m: lead + table, P, count=1, flags=re.S)
assert n == 1 and 'Learned' not in P2 and 'Played for someone' not in P2
order = secs[:5] + [P2, secs[31]] + secs[7:31]
assert len(order) == 31
outp = []
for i, s in enumerate(order, 1):
    if i > 1:
        s, n = re.subn(r'<div class="foot"><span>\d+</span></div>', '<div class="foot"><span>%d</span></div>' % i, s); assert n == 1, (i, title(s))
    outp.append(s)
for i, s in enumerate(outp, 1):
    if title(s) == 'This week': assert i % 2 == 0 and title(outp[i]) == 'Draw it', i
assert sum(title(s) == 'This week' for s in outp) == 12
open(out, 'w').write(head + ''.join(outp) + tail)
print('pages', len(outp), [title(s) for s in outp[:9]], '...', title(outp[-1]))
