#!/usr/bin/env python3
# The "This week" practice sheet as a single page (Part B item 3, claude/printables-marketing-2026-12-10.md).
# python3 make-sheet.py <repo root> <out dir>  -> <out>/week.html (then print.js -> printables/pdf/sheets/weekly-practice.pdf)
# The sheet is the Practice Diary line's own one-week page, built by _workspace/book-v3/diary-line.py (7f445fb), taken from
# that file unchanged. Only its last line changes: the copyright line becomes a foot with the page's address (?from=pdf) and a QR.
# Fonts: diary-line.py reads /tmp/fonts/atk-r.ttf, atk-b.ttf, pf-b.ttf (Atkinson Hyperlegible, Playfair Display Bold); the
# woff2 files of @fontsource/atkinson-hyperlegible and @fontsource/playfair-display (700) at the same paths work too (FONT_EXT).
import io, os, re, sys, qrcode, qrcode.image.svg
ROOT, OUT = sys.argv[1], sys.argv[2]; FONT_EXT = os.environ.get('FONT_EXT', 'ttf')
src = open(os.path.join(ROOT, '_workspace/book-v3/diary-line.py')).read()
week = src[:src.index("open('week.html','w')")]
if FONT_EXT != 'ttf':
    week = re.sub(r'(/tmp/fonts/(?:atk-r|atk-b|pf-b))\.ttf', r'\1.' + FONT_EXT, week)
OLD = '<div class="sm" style="margin-top:auto">{COPY}</div>'
assert week.count(OLD) == 1, 'diary-line.py changed: the week sheet no longer ends with the copyright line'
URL = 'https://thepianobutler.com/printables/weekly-practice-sheet.html?from=pdf'
img = qrcode.make(URL, image_factory=qrcode.image.svg.SvgPathImage, border=0, box_size=10); b = io.BytesIO(); img.save(b)
qr = b.getvalue().decode(); qr = qr[qr.index('<svg'):]; qr = re.sub(r'(<path[^>]*?)fill="[^"]*"', r'\1', qr).replace('<path ', '<path fill="#26296b" ', 1)
qr = qr.replace('{', '{{').replace('}', '}}')   # the sheet's body is an f-string
NEW = ('<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;gap:8mm">'
       '<div class="sm">Free to print again: <b style="color:#26296b">thepianobutler.com/printables/weekly-practice-sheet.html</b><br>{COPY}</div>'
       '<div style="flex:none;width:13mm;height:13mm">' + qr.replace('<svg ', '<svg style="width:100%;height:100%;display:block" ', 1) + '</div></div>')
ns = {}; exec(week.replace(OLD, NEW), ns)
os.makedirs(OUT, exist_ok=True); open(os.path.join(OUT, 'week.html'), 'w').write(ns['doc']([ns['ws']])); print('ok', URL)
