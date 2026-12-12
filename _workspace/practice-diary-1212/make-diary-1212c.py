#!/usr/bin/env python3
# Practice Diary (12 weeks), her 12 Dec 19:33 (idea queue: "프리 투 프린트는 빼는 게 낫지 않을까?"): no "Free to print" on the covers.
# Front cover: the foot line is the address alone (shown in capitals by its style: THEPIANOBUTLER.COM).
# Back cover (p. 32, c1bb801): the bow tie and "thepianobutler.com" stay; its foot line goes. The free-to-print sentence stays on p. 2.
# python3 make-diary-1212c.py <_workspace/book-v3/practice-diary-src-1212b.html> <out: practice-diary-src-1212c.html>
import re, sys
src, out = sys.argv[1:3]
h = open(src).read()
secs = re.findall(r'<section\b.*?</section>', h, re.S)
assert len(secs) == 32 and secs[0].startswith('<section class="pg fcover"') and 'fback' in secs[31]
a, b = '<div class="fcf">Free to print · thepianobutler.com</div>', '<div class="fcf">thepianobutler.com</div>'
assert h.count(a) == 1 and secs[0].count(a) == 1; h = h.replace(a, b)
a = '<div class="fcf">Free to print · thepianobutler.com/printables</div>'
assert h.count(a) == 1 and secs[31].count(a) == 1; h = h.replace(a, '')
assert 'Free to print as many copies' in re.findall(r'<section\b.*?</section>', h, re.S)[1]   # p. 2 keeps it
assert len(re.findall(r'<section\b.*?</section>', h, re.S)) == 32
open(out, 'w').write(h); print('ok: covers without "Free to print"')
