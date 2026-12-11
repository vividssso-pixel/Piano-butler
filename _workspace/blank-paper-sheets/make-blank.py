#!/usr/bin/env python3
# Blank-paper single sheet (a): staff and keyboard paper (her 11 Dec 00:33, relayed in the Director's 01:07 fire note).
# The 12-week Practice Diary's own Draw it page (grand staff, keyboard, grand staff, keyboard; her 00:31), on its own:
# head and title changed, the page number becomes a foot with the sheet page's address (?from=pdf), a QR and the © line (D22).
# python3 make-blank.py <_workspace/book-v3/practice-diary-src-1211.html> <out.html>
# Print: Chromium page.pdf, A4, preferCSSPageSize, printBackground (as the diary: _workspace/practice-diary-1211/r.js).
import re, sys, segno
src, out = sys.argv[1:3]
h = open(src).read()
head = h[:h.index('<section')]
secs = re.findall(r'<section\b.*?</section>', h, re.S)
d = [s for s in secs if '>Draw it</h1>' in s]
assert len(d) == 12, len(d)
s = d[0]
def one(old, new):
    global s
    assert s.count(old) == 1, (old, s.count(old)); s = s.replace(old, new)
one('<span>PRACTICE DIARY</span>', '<span>STAFF AND KEYBOARD PAPER</span>')
one('<div class="kick">My week</div>', '<div class="kick">Free to print</div>')
one('<h1 style="margin-top:2px">Draw it</h1>', '<h1 style="margin-top:2px">Staff and keyboard</h1>')
one('<p class="lead" style="margin-bottom:8px">Notes, a rhythm, a chord, fingering: draw what you learned, your own way.</p>',
    '<p class="lead" style="margin-bottom:8px">Write notes on the grand staff, then find the same notes on the keyboard below it.</p>')
URL = 'https://thepianobutler.com/printables/staff-and-keyboard-paper.html?from=pdf'
qr = segno.make(URL, error='m').svg_inline(scale=3, dark='#26296b', border=0, omitsize=True)
qr = re.sub(r'^<svg ', '<svg style="display:block;width:52px;height:52px" ', qr)
foot = ('<div class="foot" style="left:58px;right:58px;bottom:30px;text-align:left;display:flex;justify-content:space-between;align-items:flex-end;gap:24px">'
        '<p class="sm" style="margin:0;font-size:11.5px!important;line-height:1.45">Free to print again: <b style="color:#26296b">thepianobutler.com/printables/staff-and-keyboard-paper.html</b><br>'
        '© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file.</p>'
        + qr + '</div>')
s, n = re.subn(r'<div class="foot"><span>\d+</span></div>', foot.replace('\\', '\\\\'), s); assert n == 1
open(out, 'w').write(head + s + '</body></html>'); print('ok', URL)
