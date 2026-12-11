#!/usr/bin/env python3
# The staff and keyboard paper's page names both "manuscript paper" and "staff paper" in its title and description (her 20:44:
# "메뉴스크립트", the name people search). Open page, so run only by apply.sh on her word. python3 patch-staff-keyboard-title.py <repo>
import os, sys
p = os.path.join(sys.argv[1], 'printables/staff-and-keyboard-paper.html'); s = open(p, encoding='utf-8').read()
OT = 'Staff and Keyboard Paper: Free Printable Grand Staff PDF'
NT = 'Staff and Keyboard Paper: Free Printable Manuscript Paper (Staff Paper) PDF'
OD = 'One A4 page with two grand staves, each with a piano keyboard under it. Write notes on the grand staff, then find the same notes on the keyboard below it.'
ND = 'Free printable manuscript paper (staff paper) with a keyboard: one A4 page with two grand staves, each with a piano keyboard under it, to write notes and find them.'
if NT in s: sys.exit('already done')
assert s.count(OT) >= 1 and s.count(OD) >= 1, (s.count(OT), s.count(OD))
print('title x%d, description x%d' % (s.count(OT), s.count(OD)))
s = s.replace(OT, NT).replace(OD, ND)
open(p, 'w', encoding='utf-8').write(s)
