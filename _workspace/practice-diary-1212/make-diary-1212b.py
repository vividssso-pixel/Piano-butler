#!/usr/bin/env python3
# Practice Diary (12 weeks), her 12 Dec 14:47 (idea queue): the last page becomes a navy back cover matching the front:
# clean, a small bow tie, "thepianobutler.com" and one quiet line ("Free to print · thepianobutler.com/printables"), no more text.
# 31 -> 32 pages: in the booklet it is the outside back cover (was blank). Every other page unchanged.
# python3 make-diary-1212b.py <_workspace/book-v3/practice-diary-src-1212.html> <out: practice-diary-src-1212b.html>
import re, sys
src, out = sys.argv[1:3]
h = open(src).read()
secs = re.findall(r'<section\b.*?</section>', h, re.S)
assert len(secs) == 31 and secs[0].startswith('<section class="pg fcover"'), len(secs)
# the front cover's bow tie, drawn smaller (front: 120 x 72 px)
bow = re.search(r'<svg viewBox="0 0 40 24".*?</svg>', secs[0], re.S).group(0)
bow_small, n = re.subn(r'style="width:120px;height:72px;', 'style="width:64px;height:38px;', bow); assert n == 1
css = ('<style>.fback .fbu{font:600 22px "AH",Arial;letter-spacing:.06em;color:#fff;margin-top:22px}'
       '.fback .fcf{text-transform:none;letter-spacing:.08em;font-size:13px}</style>')
back = ('<section class="pg fcover fback" data-end="1"><div class="fcv">' + bow_small +
        '<div class="fbu">thepianobutler.com</div>'
        '<div class="fcf">Free to print · thepianobutler.com/printables</div></div>'
        '<div class="body"></div><div class="foot" style="visibility:hidden"><span></span></div></section>')
i = h.rindex('</section>') + len('</section>')
assert h.count('</head>') == 1
h2 = h[:i] + back + h[i:]
h2 = h2.replace('</head>', css + '</head>')
assert len(re.findall(r'<section\b.*?</section>', h2, re.S)) == 32
open(out, 'w').write(h2); print('pages 32')
