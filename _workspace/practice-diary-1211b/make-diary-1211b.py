#!/usr/bin/env python3
# Practice Diary (12 weeks), her second round (claude/diary-changes-2026-12-11.md parts 1, 2, 5; part 3 is replaced by the colouring frame,
# claude/colouring-frame-2026-12-11.md, which is a separate sample; Director's note 22:16, job 4).
#  1. About me: My name · This diary starts (day / month / year) · In these twelve weeks I want to… (two lines) · Pieces I would love to
#     play one day (five lines, a small star before each). Out: "My practice time and place". Larger line spacing fills the page.
#  2. "One key a day" (the open single sheet's twelve octaves) as the page after About me.
#  Head "The Piano Butler" and "© 2026 Piano Butler" alone: unchanged (already so since 8f6e18a).
#  So that every week still opens on a left-hand page (even page) with its Draw it page facing it, "My circle of fifths" moves from
#  p. 7 to the end, after week 12 (it comes after a few scales: her 16:03 note). 31 -> 32 pages.
# python3 make-diary-1211b.py <_workspace/book-v3/practice-diary-src-1211.html> <out: practice-diary-src-1211b.html>
import re, sys
src, out = sys.argv[1:3]
h = open(src).read()
head = h[:h.index('<section')]
tail = h[h.rindex('</section>') + len('</section>'):]
secs = re.findall(r'<section\b.*?</section>', h, re.S)
assert len(secs) == 31
def title(s):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s); return m.group(1) if m else ''
T = [title(s) for s in secs]
assert T[2] == 'About me' and T[3] == 'My goals' and T[6] == 'My circle of fifths' and T[7] == 'This week' and T[30] == 'Draw it', T
NAVY, MUTED = '#26296b', '#8a8cb0'
# 1. About me
star = '<span style="color:#e4572e;font-size:15px;margin-right:8px;line-height:1">★</span>'
# her 12 Dec 13:24 ("좋아"): the page filled by wider line spacing only (same fields, five stars): lines 52 -> 54 px, gaps 34 -> 36 px
L = '<div class="dl" style="height:54px"></div>'
SL = '<div style="display:flex;align-items:flex-end"><span style="padding-bottom:5px">%s</span><div class="dl" style="height:54px;flex:1"></div></div>' % star
date = ''.join('<div style="display:flex;align-items:flex-end;gap:6px;flex:%s"><span style="font-size:10px;font-weight:700;letter-spacing:.1em;color:%s;padding-bottom:5px">%s</span><div class="dl" style="height:54px;flex:1"></div></div>' % (f, MUTED, w) for w, f in (('DAY', 1), ('MONTH', 1.4), ('YEAR', 1.4)))
about = ('<div style="zoom:1.3"><div class="kick">My diary</div><h1>About me</h1>'
         '<div class="dlab" style="margin-top:20px">My name</div>' + L +
         '<div class="dlab" style="margin-top:36px">This diary starts</div><div style="display:flex;gap:18px">%s</div>' % date +
         '<div class="dlab" style="margin-top:36px">In these twelve weeks I want to…</div>' + L * 2 +
         '<div class="dlab" style="margin-top:36px">Pieces I would love to play one day</div>' + SL * 5 + '</div>')
A = secs[2]
A2 = re.sub(r'(<div class="body">).*?(</div><div class="foot">)', lambda m: m.group(1) + about + m.group(2), A, count=1, flags=re.S)
assert A2 != A and 'practice time' not in A2
# 2. One key a day (as the open single sheet, make-sheets.py; here with the diary's own head and page number)
W, H, BW, BH = 40, 104, 24, 64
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
okad = ('<div style="flex:1;display:flex;flex-direction:column"><div class="kick">My diary</div><h1 style="margin-top:2px">One key a day</h1>'
        '<p class="lead" style="margin-bottom:6px">Each week is seven white keys, Monday to Sunday. Colour a key every day you practise.</p>' + grid + '</div>')
D = secs[8]
K = re.sub(r'(<div class="body">).*?(</div><div class="foot">)', lambda m: m.group(1) + okad + m.group(2), D, count=1, flags=re.S)
K = fill(K, 96)                        # the page number and its gap
assert 'One key a day' in K and 'Draw it' not in K
order = [secs[0], secs[1], A2, K, secs[3], secs[4], secs[5]] + secs[7:31] + [secs[6]]
assert len(order) == 32
outp = []
for i, s in enumerate(order, 1):
    if i > 1:
        s, n = re.subn(r'<div class="foot"><span>\d+</span></div>', '<div class="foot"><span>%d</span></div>' % i, s); assert n == 1, (i, title(s))
    outp.append(s)
# every week opens on an even (left) page with its Draw it facing it
for i, s in enumerate(outp, 1):
    if title(s) == 'This week': assert i % 2 == 0 and title(outp[i]) == 'Draw it', i
open(out, 'w').write(head + ''.join(outp) + tail)
print('pages', len(outp), [title(s) for s in outp[:8]], '...', title(outp[-1]))
