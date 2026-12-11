#!/usr/bin/env python3
# Blank-paper single sheets (b) large staves and (c) grand staff manuscript paper (her 11 Dec 00:33, relayed in the
# Director's 01:07 fire note; (a) staff and keyboard paper opened by her on 11 Dec, 955a9cc, so (b) and (c) follow in its look).
# Same page shell as (a) (make-blank.py): the 12-week Practice Diary's head, top bar, kick, title, one line, and the foot with the
# sheet page's address (?from=pdf), a QR and "© 2026 Piano Butler" (D22). The staves are drawn in CSS px (1 mm = 3.7795 px) so
# their size on paper is exact; the staff lines and clefs are the diary's own (colour #a9abc8, the clef outlines of its Draw it page).
# python3 make-blank-bc.py <_workspace/book-v3/practice-diary-src-1211.html> <outdir>
#   -> <outdir>/blank-b.html, <outdir>/blank-c.html; print each with r.js (Chromium, A4, printBackground)
import re, sys, os, segno
src, outdir = sys.argv[1:3]
h = open(src).read()
head = h[:h.index('<section')]
secs = re.findall(r'<section\b.*?</section>', h, re.S)
d = [s for s in secs if '>Draw it</h1>' in s]
assert len(d) == 12, len(d)
D = d[0]
# the diary's clef outlines (drawn for a staff space of 10 units: treble at translate(22 54), bass at translate(22 144), scale 0.04)
paths = re.findall(r'<path d="([^"]+)" transform="translate\((\d+) (\d+)\) scale\(0\.04 -0\.04\)" fill="#26296b"/>', D)
TREBLE = [p for p, x, y in paths if y == '54'][0]
BASS = [p for p, x, y in paths if y == '144'][0]
MM = 96 / 25.4                     # CSS px per mm
W = 678                            # inner width of the page (794 - 2 x 58)
TOP, BOTTOM = 196, 1018            # the drawing area, between the title block and the foot (checked on the render)
LINE = '#a9abc8'

def staff(y, s, sw, x0=0, x1=W):
    return ''.join('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%s"/>' % (x0, y + i * s, x1, y + i * s, LINE, sw) for i in range(5))

def clef(path, x, y, s):
    return '<path d="%s" transform="translate(%.2f %.2f) scale(%.5f -%.5f)" fill="#26296b"/>' % (path, x, y, 0.004 * s, 0.004 * s)

def sheet_b():
    # six single staves, 5.5 mm between the lines (her "about 5 mm or more", fewer systems); no clef, so any clef can be written in
    s = 5.5 * MM; n = 6; sw = 1.3
    H = BOTTOM - TOP; g = (H - n * 4 * s) / n
    out = []
    for k in range(n):
        y = g / 2 + k * (4 * s + g)
        out.append(staff(y, s, sw))
        out.append('<line x1="0.7" y1="%.2f" x2="0.7" y2="%.2f" stroke="%s" stroke-width="1.4"/>' % (y, y + 4 * s, LINE))
        out.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="1.3"/>' % (W - 0.7, y, W - 0.7, y + 4 * s, LINE))
    return H, ''.join(out), dict(s=s, g=g, n=n)

def sheet_c():
    # five grand staves (treble and bass clefs as the diary's), 2.5 mm between the lines, 4.5 spaces between the two staves (less than between two grand staves)
    s = 2.5 * MM; n = 5; inner = 4.5 * s; sw = 1
    H = BOTTOM - TOP; sys_h = 8 * s + inner; g = (H - n * sys_h) / n
    out = []
    for k in range(n):
        y = g / 2 + k * (sys_h + g); yb = y + 4 * s + inner
        out.append(staff(y, s, sw)); out.append(staff(yb, s, sw))
        out.append('<line x1="0.7" y1="%.2f" x2="0.7" y2="%.2f" stroke="%s" stroke-width="1.4"/>' % (y, yb + 4 * s, LINE))
        out.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="1"/>' % (W - 0.5, y, W - 0.5, y + 4 * s, LINE))
        out.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="1"/>' % (W - 0.5, yb, W - 0.5, yb + 4 * s, LINE))
        out.append(clef(TREBLE, 0.8 * s, y + 3 * s, s))     # the G line: second line from the bottom
        out.append(clef(BASS, 0.8 * s, yb + s, s))          # the F line: second line from the top
    return H, ''.join(out), dict(s=s, g=g, n=n)

def page(label, title, lead, slug, drawing):
    H, svg, info = drawing
    s = D[:D.index('<div class="body">')].replace('<span>PRACTICE DIARY</span>', '<span>%s</span>' % label)
    assert label in s
    URL = 'https://thepianobutler.com/printables/%s.html?from=pdf' % slug
    qr = segno.make(URL, error='m').svg_inline(scale=3, dark='#26296b', border=0, omitsize=True)
    qr = re.sub(r'^<svg ', '<svg style="display:block;width:52px;height:52px" ', qr)
    body = ('<div class="body"><div style="zoom:1.1"><div class="kick">Free to print</div>'
            '<h1 style="margin-top:2px">%s</h1><p class="lead" style="margin-bottom:8px">%s</p></div>' % (title, lead) +
            '<svg class="paper" viewBox="0 0 %d %.2f" style="position:absolute;left:58px;top:%dpx;width:%dpx;height:%.2fpx">%s</svg>' % (W, H, TOP, W, H, svg) +
            '<div class="foot" style="left:58px;right:58px;bottom:30px;text-align:left;display:flex;justify-content:space-between;align-items:flex-end;gap:24px">'
            '<p class="sm" style="margin:0;font-size:11.5px!important;line-height:1.45">Free to print again: <b style="color:#26296b">thepianobutler.com/printables/%s.html</b><br>'
            '© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file.</p>' % slug
            + qr + '</div></div></section>')
    return head + s + body + '</body></html>', URL, info

os.makedirs(outdir, exist_ok=True)
for key, args in {
    'b': ('LARGE STAFF PAPER', 'Large staves', 'Six big staves with wide spaces, for young children writing their first notes.', 'large-staff-paper', sheet_b()),
    'c': ('MANUSCRIPT PAPER', 'Grand staff paper', 'Five grand staves, treble and bass clef, to write music for both hands.', 'grand-staff-manuscript-paper', sheet_c()),
}.items():
    doc, url, info = page(*args)
    open(os.path.join(outdir, 'blank-%s.html' % key), 'w').write(doc)
    print(key, url, 'space %.2f mm, gap %.1f mm, %d' % (info['s'] / MM, info['g'] / MM, info['n']))
