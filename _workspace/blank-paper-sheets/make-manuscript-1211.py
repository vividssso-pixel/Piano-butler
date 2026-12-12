#!/usr/bin/env python3
# Blank manuscript paper in three sizes + one grand-staff sheet (her 11 Dec 20:44-20:45: "오선지도 추가해줘", "줄 칸이 너무 작지 않게",
# "종류별로 만들면 더 좋긴 하겠다. 한 3가지"; Director's note 22:16). Replaces e5cd0fd's two sheets (large staff paper 5.5 mm,
# grand staff paper 2.5 mm: too small), which are set aside under _workspace/blank-paper-sheets/set-aside-e5cd0fd/.
# Plain staves, no clef: Large 5 mm between the lines, Medium 4 mm, Small 3.5 mm (no smaller); fewer staves rather than tighter ones (the gap between staves about five line spaces, so staves never read as pairs).
# Grand staff: treble and bass, braced, at the Medium size (4 mm). The four open sheets' head and foot (make-blank-bc.py's shell:
# the 12-week diary's head and top bar; page address, QR to ?from=pdf, "© 2026 Piano Butler"). Staves drawn in CSS px (exact on paper).
# python3 make-manuscript-1211.py <_workspace/book-v3/practice-diary-src-1211.html> <outdir>  -> <outdir>/<slug>.html; print with r.js
import re, sys, os, segno
src, outdir = sys.argv[1:3]
h = open(src).read()
head = h[:h.index('<section')]
secs = re.findall(r'<section\b.*?</section>', h, re.S)
d = [s for s in secs if '>Draw it</h1>' in s]
assert len(d) == 12, len(d)
D = d[0]
paths = re.findall(r'<path d="([^"]+)" transform="translate\((\d+) (\d+)\) scale\(0\.04 -0\.04\)" fill="#26296b"/>', D)
TREBLE = [p for p, x, y in paths if y == '54'][0]
BASS = [p for p, x, y in paths if y == '144'][0]
MM = 96 / 25.4
W = 678
TOP, BOTTOM = 196, 1018
LINE = '#7d7fa6'   # 12 Dec (her 13:22, Director's note): darker, navy #26296b at 60% on white (was #a9abc8, about 40%: printed faint)

def staff(y, s, sw, x0=0, x1=W):
    return ''.join('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%s"/>' % (x0, y + i * s, x1, y + i * s, LINE, sw) for i in range(5))

def ends(y0, y1, x0=0.7, sw=1.3):
    return ('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%s"/>' % (x0, y0, x0, y1, LINE, sw) +
            '<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%s"/>' % (W - 0.7, y0, W - 0.7, y1, LINE, sw))

def clef(path, x, y, s):
    return '<path d="%s" transform="translate(%.2f %.2f) scale(%.5f -%.5f)" fill="#26296b"/>' % (path, x, y, 0.004 * s, 0.004 * s)

def plain(mm, n):
    s = mm * MM; H = BOTTOM - TOP; g = (H - n * 4 * s) / n
    out = []
    for k in range(n):
        y = g / 2 + k * (4 * s + g)
        out.append(staff(y, s, 1.2)); out.append(ends(y, y + 4 * s))
    return H, ''.join(out), dict(s=s / MM, g=g / MM, n=n, x0=0)

def grand(mm, n, inner_spaces=4):
    s = mm * MM; H = BOTTOM - TOP; inner = inner_spaces * s; sys_h = 8 * s + inner; g = (H - n * sys_h) / n
    bx = 14                      # the brace sits in the margin left of the staves; staves start at x = 22
    x0 = 22
    out = []
    for k in range(n):
        y = g / 2 + k * (sys_h + g); yb = y + 4 * s + inner; y1 = yb + 4 * s
        out.append(staff(y, s, 1.2, x0)); out.append(staff(yb, s, 1.2, x0))
        out.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="1.4"/>' % (x0, y, x0, y1, LINE))
        out.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="1.2"/>' % (W - 0.7, y, W - 0.7, y1, LINE))
        m = (y + y1) / 2; hh = (y1 - y) / 2
        # a curly brace from the top line of the treble staff to the bottom line of the bass staff
        out.append('<path d="M{a:.2f} {t:.2f} C{b:.2f} {t1:.2f} {c:.2f} {m1:.2f} {d:.2f} {m:.2f} C{c:.2f} {m2:.2f} {b:.2f} {b1:.2f} {a:.2f} {bt:.2f} '
                   'C{e:.2f} {b1:.2f} {f:.2f} {m2:.2f} {d:.2f} {m:.2f} C{f:.2f} {m1:.2f} {e:.2f} {t1:.2f} {a:.2f} {t:.2f}Z" fill="#26296b"/>'.format(
                       a=bx + 4, t=y, bt=y1, m=m, b=bx - 4, c=bx + 4, d=bx - 8, e=bx + 1, f=bx + 9.5,
                       t1=y + hh * 0.25, m1=m - hh * 0.25, m2=m + hh * 0.25, b1=y1 - hh * 0.25))
        out.append(clef(TREBLE, x0 + 0.8 * s, y + 3 * s, s))
        out.append(clef(BASS, x0 + 0.8 * s, yb + s, s))
    return H, ''.join(out), dict(s=s / MM, g=g / MM, n=n, inner=inner / MM, x0=x0)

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

# 12 Dec (her 13:22, "짝수로 있으면 좋을 듯"): an even number of staves on every sheet: Large 6 (was 5), Medium 6, Small 8 (was 7),
# grand staff 4 systems (was 3; the two staves of a system 2.75 spaces apart, was 3.5, so the gap between systems stays the larger).
# Line spacing unchanged; the gaps between staves close up evenly.
SHEETS = {
    'manuscript-paper-large': ('MANUSCRIPT PAPER · LARGE', 'Manuscript paper: large', 'Six staves, 5 mm between the lines, for first notes. No clef printed: write in the one you need.', plain(5, 6)),
    'manuscript-paper-medium': ('MANUSCRIPT PAPER · MEDIUM', 'Manuscript paper: medium', 'Six staves, 4 mm between the lines. No clef printed: write in the one you need.', plain(4, 6)),
    'manuscript-paper-small': ('MANUSCRIPT PAPER · SMALL', 'Manuscript paper: small', 'Eight staves, 3.5 mm between the lines. No clef printed: write in the one you need.', plain(3.5, 8)),
    'grand-staff-paper': ('GRAND STAFF PAPER · MEDIUM', 'Grand staff paper: medium', 'Four grand staves, treble and bass, 4 mm between the lines: music for both hands.', grand(4, 4, 2.75)),
}
if __name__ == '__main__':
    os.makedirs(outdir, exist_ok=True)
    for slug, (label, title, lead, drawing) in SHEETS.items():
        doc, url, info = page(label, title, lead, slug, drawing)
        open(os.path.join(outdir, slug + '.html'), 'w').write(doc)
        print(slug, url, {k: round(v, 2) for k, v in info.items()})
