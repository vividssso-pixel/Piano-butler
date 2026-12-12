#!/usr/bin/env python3
# Mini Practice Diary (A5), her 12 Dec 19:33 (idea queue): no "Free to print" on the cover; its foot line is the address alone.
# The mini has no back cover (p. 32 is the certificate), so only p. 1 changes. The mini's html source does not reprint the live PDFs
# exactly (README-mini.md), so only the cover is rebuilt and put into the live files:
#   1. cover-old.html / cover-new.html: the head and CSS of mini-1211.py with page 1 alone (cover-old reprints the live p. 1 pixel-equal);
#      bk-old.html / bk-new.html: the same cover on one A4-landscape sheet, the booklet's own CSS (BCSS), for the right half of a sheet.
#   2. render each with ../practice-diary-1211/r.js (Chromium page.pdf).
#   3. this script: mini.pdf = cover-new p. 1 + live pp. 2-32; booklet and spreads: side 1 = live left half + bk-new right half
#      (with bk-old instead, side 1 equals the live side except one pixel column at the fold, an antialias seam).
# python3 mini-cover-1212c.py <src-1201.html> <mini-1211.py> <workdir>            (writes the four html files)
# python3 mini-cover-1212c.py --pdf <workdir> <live mini> <live booklet> <live spreads>   (after r.js; writes mini.pdf, mini-booklet.pdf, mini-spreads.pdf)
import re, sys, os
if sys.argv[1] != '--pdf':
    src1201, mini_py, wd = sys.argv[1:4]
    s = open(mini_py).read()
    i = s.index("CSS = '''"); j = s.index("'''", i + 10) + 3; CSS = eval(s[i + 6:j])
    BCSS = re.search(r"BCSS = '(.*?)'\n", s).group(1)
    src = open(src1201).read(); head = src[:src.index('<section')]
    cover = re.findall(r'<section[^>]*>.*?</section>', src, re.S)[0]
    p1 = (cover.replace('<div class="fct">Practice Diary</div>', '<div class="fct">My Practice Diary</div>')
          .replace(re.search(r'<p class="fcs">.*?</p>', cover, re.S).group(0), '<p class="fcs">Twelve weeks of practice, missions and drawing, with the Butler.</p><p class="fcs" style="margin-top:26px">This diary belongs to<br>____________________</p>'))
    a = '<div class="fcf">Free to print · thepianobutler.com</div>'; assert p1.count(a) == 1
    for nm, p in (('old', p1), ('new', p1.replace(a, '<div class="fcf">thepianobutler.com</div>'))):
        h = (head.replace('</head>', CSS + '</head>') + '<body>' + p + '</body></html>').replace('@page { size: A4; margin: 0 }', '')
        open(os.path.join(wd, f'cover-{nm}.html'), 'w').write(h)
        bh = h[:h.index('<body>')].replace('@page{size:A5;margin:0} html{zoom:0.7045}', '') + BCSS + '<body><div class="sheet">' + p + p + '</div></body></html>'
        open(os.path.join(wd, f'bk-{nm}.html'), 'w').write(bh)
    print('html written')
else:
    import fitz
    wd, lm, lb, ls = sys.argv[2:6]
    L = fitz.open(lm); o = fitz.open(); o.insert_pdf(fitz.open(os.path.join(wd, 'cover-new.pdf'))); o.insert_pdf(L, from_page=1)
    o.set_metadata(L.metadata); o.save(os.path.join(wd, 'mini.pdf'), garbage=3, deflate=True)
    def side(live, out):
        L = fitz.open(live); o = fitz.open(); o.insert_pdf(L); W, H = L[0].rect.width, L[0].rect.height
        o.delete_page(0); p = o.new_page(0, width=W, height=H); lr = fitz.Rect(0, 0, W / 2, H); rr = fitz.Rect(W / 2, 0, W, H)
        p.show_pdf_page(lr, L, 0, clip=lr); p.show_pdf_page(rr, fitz.open(os.path.join(wd, 'bk-new.pdf')), 0, clip=rr)
        o.set_metadata(L.metadata); o.save(out, garbage=3, deflate=True)
    side(lb, os.path.join(wd, 'mini-booklet.pdf')); side(ls, os.path.join(wd, 'mini-spreads.pdf')); print('pdfs written')
