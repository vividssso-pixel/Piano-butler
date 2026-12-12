#!/usr/bin/env python3
# 12 Dec 14:58 run (her 14:38, Director's note 14:39): copy of make-big-grand-1212.py (the old file could not be overwritten from the run's shell) with the title on the
# explanation's last baseline (align-items: last baseline) and SHIFT, the system moved down so the space above and below it is equal.
# Big grand staff (her 12 Dec 13:38: "가로로 엄청 큰 그랜드 스태프 하나도 추가해줘. 어린 애들한테 쓰기 좋고 처음 오선 배우는 사람들한테도
# 큼지막한 게"; 13:40: the treble and bass clefs as OUTLINES, hollow inside, so a child can colour them in). Director's note 13:39.
# A4 LANDSCAPE, ONE grand staff (treble and bass braced), 10 mm between the lines, room above the treble staff and below the bass staff for
# ledger lines and a gap between the staves for middle C; no keyboard. Head and foot of the manuscript papers (make-manuscript-1211.py).
# python3 make-big-grand-1212.py <_workspace/book-v3/practice-diary-src-1211.html> <outdir>  -> <outdir>/big-grand-staff.html; print with r.js
import re, sys, os, segno
ARGS = sys.argv[1:3]                    # make-manuscript-1211 reads the same two arguments at import
here = os.path.dirname(os.path.abspath(__file__))
import importlib.util
spec = importlib.util.spec_from_file_location('mm', os.path.join(here, 'make-manuscript-1211.py'))
src, outdir = ARGS
mm = importlib.util.module_from_spec(spec); spec.loader.exec_module(mm)
MM, LINE, TREBLE, BASS, D, head = mm.MM, mm.LINE, mm.TREBLE, mm.BASS, mm.D, mm.head

PW, PH = 1123, 794                      # A4 landscape in CSS px
W = PW - 2 * 58                         # staff width between the side margins
TOP, BOTTOM = 166, 704                  # 12 Dec 14:10 run (her 14:09 "발란스 맞춰주고"): the drawing area runs from 8 px under the title block
                                        # (measured bottom 158.3 px) to 8 px above the foot (measured top 712 px); the system is centred in it,
                                        # so the room above the treble staff equals the room below the bass staff
S_MM, INNER = 10.0, 3.0                 # 10 mm between the lines; 3 spaces between the two staves (middle C on its ledger line, with room)
SHIFT = 25.17                            # her 14:38 ("아래쪽에 빈 공간이 더 있어서 살짝 아래로 땡겨도 될 듯"): the whole system (brace, staves, clefs)
                                        # moves down so the white space above its ink (under the title block) equals the space below it
                                        # (above the foot); measured in Chromium on the printed page, see the 12 Dec 14:58 run in the log
SW = 1.7                                # staff line width (px)

def staff(y, s, x0, x1):
    return ''.join('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%s"/>' % (x0, y + i * s, x1, y + i * s, LINE, SW) for i in range(5))

def clef_outline(path, x, y, s):
    # the diary's clef glyph drawn as an outline: white inside, navy edge of a fixed width on paper
    return ('<path d="%s" transform="translate(%.2f %.2f) scale(%.5f -%.5f)" fill="#fff" stroke="#26296b" stroke-width="1.6" '
            'stroke-linejoin="round" vector-effect="non-scaling-stroke"/>' % (path, x, y, 0.004 * s, 0.004 * s))

BRACE = open(os.path.join(here, 'bravura-brace-e000.txt')).read().strip()   # SMuFL U+E000 from Bravura (SIL Open Font License 1.1)

def brace_engraved(xr, y0, y1):
    # her 14:11 ("이음새도 더 그랜드 스태프답게 … 이쁘게"): the engraved brace of a printed score, Bravura's glyph (0..1000 units tall,
    # 69.35 wide) scaled evenly so it runs from the top line of the treble staff to the bottom line of the bass staff; xr = its right edge
    k = (y1 - y0) / 1000.0
    return '<path d="%s" transform="translate(%.2f %.2f) scale(%.5f -%.5f)" fill="#26296b"/>' % (BRACE, xr - 69.354 * k, y1, k, k)

def brace(x, y0, y1, w):
    # a curly brace from the top line of the treble staff to the bottom line of the bass staff, w wide (the curve tip at x - w)
    m = (y0 + y1) / 2; hh = (y1 - y0) / 2
    a, b, c, d, e, f = x, x - w * .55, x, x - w, x - w * .3, x + w * .35
    return ('<path d="M{a:.2f} {t:.2f} C{b:.2f} {t1:.2f} {c:.2f} {m1:.2f} {d:.2f} {m:.2f} C{c:.2f} {m2:.2f} {b:.2f} {b1:.2f} {a:.2f} {bt:.2f} '
            'C{e:.2f} {b1:.2f} {f:.2f} {m2:.2f} {d:.2f} {m:.2f} C{f:.2f} {m1:.2f} {e:.2f} {t1:.2f} {a:.2f} {t:.2f}Z" fill="#26296b"/>').format(
        a=a, b=b, c=c, d=d, e=e, f=f, t=y0, bt=y1, m=m, t1=y0 + hh * .25, m1=m - hh * .25, m2=m + hh * .25, b1=y1 - hh * .25)

def drawing():
    s = S_MM * MM; H = BOTTOM - TOP; sys_h = 8 * s + INNER * s
    room = (H - sys_h) / 2                                   # the same room above the treble staff and below the bass staff
    assert room >= 1.5 * s, ('not enough room for ledger lines', room / s)
    x0 = 52                                                  # the brace sits left of the staves
    y = room; yb = y + 4 * s + INNER * s; y1 = yb + 4 * s
    out = [staff(y, s, x0, W), staff(yb, s, x0, W),
           '<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="2"/>' % (x0, y, x0, y1, LINE),
           '<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%s"/>' % (W - 1, y, W - 1, y1, LINE, SW),
           brace_engraved(x0 - 5, y, y1),
           clef_outline(TREBLE, x0 + 0.6 * s, y + 3 * s, s),
           clef_outline(BASS, x0 + 0.6 * s, yb + s, s)]
    return H, ''.join(out), dict(s=S_MM, inner=INNER * S_MM, room_above=room / MM, room_spaces=room / s)

def page(label, title, lead, slug):
    H, svg, info = drawing()
    s = D[:D.index('<div class="body">')].replace('<span>PRACTICE DIARY</span>', '<span>%s</span>' % label)
    assert label in s and s.count('<section class="pg">') == 1
    s = s.replace('<section class="pg">', '<section class="pg" style="width:%dpx;height:%dpx">' % (PW, PH))
    hd = head.replace('@page { size: A4; margin: 0 }', '@page { size: A4 landscape; margin: 0 }')
    assert hd != head
    URL = 'https://thepianobutler.com/printables/%s.html?from=pdf' % slug
    qr = segno.make(URL, error='m').svg_inline(scale=3, dark='#26296b', border=0, omitsize=True)
    qr = re.sub(r'^<svg ', '<svg style="display:block;width:52px;height:52px" ', qr)
    body = ('<div class="body"><div class="tb" style="display:flex;align-items:last baseline;gap:26px"><div style="flex:none"><div class="kick">Free to print</div>'
            '<h1 style="margin-top:2px;margin-bottom:0">%s</h1></div><p class="lead" style="margin:0;flex:1">%s</p></div>' % (title, lead) +
            '<svg class="paper" viewBox="0 0 %d %.2f" style="position:absolute;left:58px;top:%.2fpx;width:%dpx;height:%.2fpx;overflow:visible">%s</svg>' % (W, H, TOP + SHIFT, W, H, svg) +
            '<div class="foot" style="left:58px;right:58px;bottom:30px;text-align:left;display:flex;justify-content:space-between;align-items:flex-end;gap:24px">'
            '<p class="sm" style="margin:0;font-size:11.5px!important;line-height:1.45">Free to print again: <b style="color:#26296b">thepianobutler.com/printables/%s.html</b><br>'
            '© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file.</p>' % slug
            + qr + '</div></div></section>')
    return hd + s + body + '</body></html>', URL, info

# Her 14:09 ("스태프가 뭔지 짧고 간략하게 설명"): the Handbook's own words, shortened (Part I Pitch 3, pp. 25-26: "Music is written on a
# staff: five lines and four spaces, counted from the bottom." / "The grand staff: Two staves joined by a brace: the treble staff on top,
# usually for the right hand, and the bass staff below, usually for the left."); the size moves to the card and the page.
LEAD = ('Music is written on a staff: five lines and four spaces, counted from the bottom. The grand staff is two staves joined by a brace: '
        'the treble staff on top, usually for the right hand, and the bass staff below, usually for the left. Colour in the clefs.')

if __name__ == '__main__':
    os.makedirs(outdir, exist_ok=True)
    doc, url, info = page('BIG GRAND STAFF', 'Big grand staff',
                          LEAD, 'big-grand-staff')
    open(os.path.join(outdir, 'big-grand-staff.html'), 'w').write(doc)
    print('big-grand-staff', url, {k: round(v, 2) for k, v in info.items()})
