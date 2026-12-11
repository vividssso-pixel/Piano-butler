# Practice Diary (12 weeks), her 11 Dec 00:31 changes (queue claude/next-run-2026-12-11.md item 6).
# In:  _workspace/book-v3/practice-diary-src-1201.html (the built, self-contained diary html)
# Out: practice-diary-src-1211.html; print it with Chromium page.pdf (A4, preferCSSPageSize, printBackground).
#  1. Draw it: staff, keyboard, staff, keyboard (two pairs; was three grand staves and one keyboard).
#  2. "How to use this diary" leaves the book (it moves to the download page). Page 2 keeps the page count
#     (31) so every week still faces its Draw it page: three short lines, a QR to the download page,
#     "Written by Clara Sohyun Park" and the copyright line (D21).
#  3. About me: "My teacher" and "Lesson day and time" removed; the freed room goes to
#     "Pieces I would love to play one day" (4 -> 7 lines).
#  4. Cover: "Written by Clara Sohyun Park" under the line.
# The "© 2026" glyph overlap was in the 5 Dec print only; a fresh Chromium print of the same html has none.
import re, sys, segno
src, out = sys.argv[1:3]
s = open(src).read()
SEC = r'<section\b.*?</section>'
secs = list(re.finditer(SEC, s, re.S))
assert len(secs) == 31, len(secs)

def one(old, new, text):
    assert text.count(old) == 1, (old[:60], text.count(old))
    return text.replace(old, new)

# 4. cover
cov = secs[0].group(0)
cov2 = one('<div class="fcf">Free to print · thepianobutler.com</div>',
           '<p class="fcs" style="margin-top:14px;font-size:15px;opacity:.85">Written by Clara Sohyun Park</p><div class="fcf">Free to print · thepianobutler.com</div>', cov)

# 2. page 2
URL = 'https://thepianobutler.com/printables/practice-diary.html?from=pdf'
qr = segno.make(URL, error='m').svg_inline(scale=3, dark='#26296b', border=2)
qr = re.sub(r'^<svg ', '<svg style="display:block;width:118px;height:118px" ', qr)
p2 = secs[1].group(0)
assert 'How to use this diary' in p2
body2 = ('<div class="kick">Before you start</div><h1>This diary</h1>'
         '<p class="lead">Two facing pages for each week: on the left, what to practise and what you did; on the right, staves and a keyboard to draw what you learned.</p>'
         '<p class="lead">Twelve weeks, with no dates to keep up with: start any week, skip a week, and print a new diary when this one is full.</p>'
         '<div style="display:flex;gap:18px;align-items:center;margin:18px 0 0;padding:12px 14px;border:1.5px solid #e3e1ee;border-radius:10px">' + qr +
         '<p style="margin:0;font-size:15px">How to use it, step by step, and a new copy:<br><b style="white-space:nowrap;font-size:13.5px">thepianobutler.com/printables/practice-diary.html</b></p></div>'
         '<div style="margin-top:300px"><p style="margin:0 0 6px;font-size:15px"><b>Written by Clara Sohyun Park</b></p>'
         '<p class="sm">© 2026 Clara Sohyun Park · Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file.</p></div>')
p2n = re.sub(r'<div style="zoom:1.3">.*?</div></div><div class="foot">', '<div style="zoom:1.3">' + body2.replace('\\', '\\\\') + '</div></div><div class="foot">', p2, count=1, flags=re.S)
assert p2n != p2 and 'How to use this diary' not in p2n

# 3. About me
p3 = secs[2].group(0)
dl = '<div class="dl"></div>'
p3n = one('<div><div class="dlab">My teacher</div>' + dl + '</div>\n<div><div class="dlab">Lesson day and time</div>' + dl + '</div>', '', p3)
p3n = one('<div class="dlab" style="margin-top:18px">Pieces I would love to play one day</div>' + dl * 4,
          '<div class="dlab" style="margin-top:18px">Pieces I would love to play one day</div>' + dl * 7, p3n)
assert 'My teacher' not in p3n and 'Lesson day' not in p3n

# 1. Draw it pages
def draw(sec):
    svgs = list(re.finditer(r'<svg\b.*?</svg>', sec, re.S))
    assert len(svgs) == 4, len(svgs)
    staff = svgs[0].group(0).replace('margin:0 0 16px', 'margin:0 0 10px')
    kb = svgs[3].group(0).replace('margin:0 auto', 'margin:0 0 34px')
    return sec[:svgs[0].start()] + staff + kb + staff + kb.replace('margin:0 0 34px', 'margin:0') + sec[svgs[3].end():]

parts, last = [], 0
for i, m in enumerate(secs):
    x = m.group(0)
    if i == 0: x = cov2
    elif i == 1: x = p2n
    elif i == 2: x = p3n
    elif '>Draw it<' in x: x = draw(x)
    parts.append(s[last:m.start()] + x); last = m.end()
parts.append(s[last:])
r = ''.join(parts)
assert r.count('>Draw it<') == 12
open(out, 'w').write(r); print('ok', out, len(r))
