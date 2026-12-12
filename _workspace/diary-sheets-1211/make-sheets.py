#!/usr/bin/env python3
# Two Practice Diary single sheets (her 11 Dec 20:07-20:09, the diary opens as single sheets first; claude/diary-changes-2026-12-11.md):
#  - circle-of-fifths: the 12-week diary's own "My circle of fifths" page (p. 7), unchanged apart from head and foot;
#  - one-key-a-day: NEW, twelve octaves of seven white keys (five black keys drawn), one octave a week, M T W T F S S under the keys,
#    the week number beside each; no key names (part 2 of the changes doc).
# Head and foot as make-blank.py (staff and keyboard paper): page address (?from=pdf) + QR + "© 2026 Piano Butler".
# python3 make-sheets.py <_workspace/book-v3/practice-diary-src-1211.html> <out dir>; print each with r.js (Chromium, A4).
import re, sys, os, segno
src, out = sys.argv[1:3]
h = open(src).read()
head = h[:h.index('<section')]
secs = re.findall(r'<section\b.*?</section>', h, re.S)

def foot(slug):
    url = 'https://thepianobutler.com/printables/%s.html?from=pdf' % slug
    qr = segno.make(url, error='m').svg_inline(scale=3, dark='#26296b', border=0, omitsize=True)
    qr = re.sub(r'^<svg ', '<svg style="display:block;width:52px;height:52px" ', qr)
    return ('<div class="foot" style="left:58px;right:58px;bottom:30px;text-align:left;display:flex;justify-content:space-between;align-items:flex-end;gap:24px">'
            '<p class="sm" style="margin:0;font-size:11.5px!important;line-height:1.45">Free to print again: <b style="color:#26296b">thepianobutler.com/printables/%s.html</b><br>'
            '© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file.</p>'
            % slug + qr + '</div>')

def finish(s, slug, label):
    def one(old, new):
        nonlocal s
        assert s.count(old) == 1, (old, s.count(old)); s = s.replace(old, new)
    one('<span>PRACTICE DIARY</span>', '<span>%s</span>' % label)
    s, n = re.subn(r'<div class="foot"><span>\d+</span></div>', foot(slug).replace('\\', '\\\\'), s); assert n == 1
    open(os.path.join(out, slug + '.html'), 'w').write(head + s + '</body></html>')

# 1. My circle of fifths: the diary page itself
c = [x for x in secs if '<h1>My circle of fifths</h1>' in x]; assert len(c) == 1
s = c[0]
assert s.count('<div class="kick">My diary</div>') == 1
s = s.replace('<div class="kick">My diary</div>', '<div class="kick">Free to print</div>')
finish(s, 'circle-of-fifths-to-colour', 'MY CIRCLE OF FIFTHS')

# 2. One key a day: built here in the diary's look (the Draw it page is the shell)
d = [x for x in secs if '>Draw it</h1>' in x][0]
NAVY, MUTED = '#26296b', '#8a8cb0'
W, H, BW, BH = 40, 104, 24, 64          # white key 40 x 104 px (about 10.6 x 27.5 mm), black key 24 x 64
def octave():
    # her 12 Dec 13:24-13:27: the day letters sit INSIDE the white keys, near the foot of each key (below the black keys)
    g = ['<svg viewBox="-1 -1 %d %d" width="%d" height="%d" style="display:block">' % (7*W+2, H+2, 7*W+2, H+2)]
    for i in range(7):
        g.append('<rect x="%d" y="0" width="%d" height="%d" rx="3" fill="#fff" stroke="%s" stroke-width="1.4"/>' % (i*W, W, H, NAVY))
    for i in (0, 1, 3, 4, 5):          # black keys after the 1st, 2nd, 4th, 5th and 6th white keys
        g.append('<rect x="%.1f" y="0" width="%d" height="%d" rx="2" fill="%s"/>' % ((i+1)*W - BW/2, BW, BH, NAVY))
    for i, ch in enumerate('MTWTFSS'):
        g.append('<text x="%d" y="%d" text-anchor="middle" font-size="11" font-weight="700" fill="%s" style="letter-spacing:.06em">%s</text>' % (i*W + W//2, H-10, MUTED, ch))
    g.append('</svg>')
    return ''.join(g)
def week(n):
    return ('<div style="display:flex;align-items:center;gap:10px">'
            '<div style="width:34px;text-align:center;line-height:1"><div style="font-size:9.5px;font-weight:800;letter-spacing:.14em;color:%s">WEEK</div>'
            '<div style="font-size:24px;font-weight:800;color:%s;margin-top:2px">%d</div></div>%s</div>') % (MUTED, NAVY, n, octave())
def fill(s, bottom):
    # the page is a column: the body takes the height left above the foot (bottom = px kept free at the foot)
    assert s.count('<section class="pg">') == 1 and s.count('<div class="body">') == 1
    s = s.replace('<section class="pg">', '<section class="pg" style="display:flex;flex-direction:column">')
    return s.replace('<div class="body">', '<div class="body" style="flex:1;min-height:0;display:flex;flex-direction:column;padding-bottom:%dpx">' % bottom)
# her 12 Dec 13:24-13:27: the twelve keyboards balanced top to bottom on the page (the grid fills the body; rows spread evenly)
grid = ('<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(6,auto);align-content:space-between;gap:14px 22px;margin-top:18px">'
        + ''.join(week(n) for n in range(1, 13)) + '</div>')
body = ('<div class="kick">Free to print</div><h1 style="margin-top:2px">One key a day</h1>'
        '<p class="lead" style="margin-bottom:6px">Each week is seven white keys, Monday to Sunday. Colour a key every day you practise.</p>' + grid)
s = re.sub(r'(<div class="body">).*?(</div></div><div class="foot">)', lambda m: m.group(1) + '<div style="flex:1;display:flex;flex-direction:column">' + body + m.group(2), d, count=1, flags=re.S)
s = fill(s, 116)                       # the foot (page address, © line, QR) and its gap
assert 'One key a day' in s and 'Draw it' not in s
finish(s, 'one-key-a-day', 'ONE KEY A DAY')
print('ok')
