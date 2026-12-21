#!/usr/bin/env python3
"""Practice Diary (12 weeks, A4), her 21 Dec 20:56-21:04:
1. p. 7 circle of fifths, option B: the centre legend reads "Majors outside" / "minors inside" (two lines: one line does not
   fit the inner circle at the legend's size) in navy, and every sharp count is navy too: no coral left in the circle.
2. p. 2: "Written by Clara Sohyun Park" out; the copyright line stays.
3. Cover subtitle: "12 weeks".
python3 edit_diary.py <src.html> <out.html>   (exact counts; stops on any miss)"""
import sys
src, out = sys.argv[1:3]
s = open(src, encoding='utf-8').read()
i = s.find('My circle of fifths</h1>'); a = s.rfind('<section', 0, i); b = s.find('</section>', i) + 10
sec = s[a:b]
OLD_LEG = ('<text x="170" y="167" text-anchor="middle" font-size="9" font-weight="900" letter-spacing="1.2" fill="#26296b" font-family="AH,sans-serif">MAJOR</text>'
           '<text x="170" y="180" text-anchor="middle" font-size="9" font-weight="900" letter-spacing="1.2" fill="#e4572e" font-family="AH,sans-serif">MINOR</text>')
NEW_LEG = ('<text x="170" y="167" text-anchor="middle" font-size="9" font-weight="800" fill="#26296b" font-family="AH,sans-serif">Majors outside</text>'
           '<text x="170" y="180" text-anchor="middle" font-size="9" font-weight="800" fill="#26296b" font-family="AH,sans-serif">minors inside</text>')
assert sec.count(OLD_LEG) == 1, 'legend'
sec = sec.replace(OLD_LEG, NEW_LEG)
assert sec.count('#e4572e') == 7, sec.count('#e4572e')      # the seven sharp counts
sec = sec.replace('#e4572e', '#26296b')
s = s[:a] + sec + s[b:]
W = '<p style="margin:0 0 6px;font-size:15px"><b>Written by Clara Sohyun Park</b></p>'
assert s.count(W) == 1; s = s.replace(W, '')
C = '<p class="fcs">Twelve weeks of lessons and practice: what to practise, what you did, and what you learned.</p>'
assert s.count(C) == 1; s = s.replace(C, '<p class="fcs">12 weeks</p>')
open(out, 'w', encoding='utf-8').write(s); print('written', out)
