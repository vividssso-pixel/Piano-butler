# The diary's download page follows her 12 Dec 13:53-13:55: 31 pages (My pieces on one page, the circle of fifths at the front),
# and the 12-week diary also as an A5 booklet (the same pages two to an A4 side), offered beside the A4 file.
# python3 patch-page-1212.py printables/practice-diary.html   (asserts each change once)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def one(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
one('<span>32 (12 weeks)</span>', '<span>31 (12 weeks)</span>')
one('my goals, a list of your pieces, and at the back a circle of fifths with all 12 major and 12 minor keys to colour as you learn them.',
    'my goals, a list of your pieces with circles to colour (keep going, done, memorised), and a circle of fifths with all 12 major and 12 minor keys to colour as you learn them.')
one('    <a class="btn" href="pdf/practice-diary.pdf" download>Download the PDF <span aria-hidden="true">↓</span></a>\n',
    '    <div class="btns"><a class="btn" href="pdf/practice-diary.pdf" download>Download the PDF <span aria-hidden="true">↓</span></a><a class="btn2" href="pdf/practice-diary-booklet.pdf" download>A5 booklet</a></div>\n')
one('<p class="small">A4. Print it double-sided and each week faces its drawing page.',
    '<p class="small">A4. Print it double-sided and each week faces its drawing page. A5 booklet: 8 sheets of A4; print double-sided, flipping on the short edge, then fold the stack in half and staple the fold.')
open(p, 'w', encoding='utf-8').write(s); print('ok')
