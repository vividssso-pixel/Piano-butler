#!/usr/bin/env python3
"""Scale fingering chart, her 11 Dec (Director's note 20:53): column heads R · L · B, the key line names them,
the foot as the four diary sheets opened today (page address + © line left, QR right, no bow tie), and the
Scales book line moved from the foot to the end of the first side note. Finger numbers and side notes unchanged.

  python3 make-chart-1211b.py <scale-fingering-chart-src-1211.html> <out scale-fingering-chart-src-1211b.html>
Then: node printables-doors/print-chart.js <out.html> printables/pdf/sheets/scale-fingering-chart.pdf (Inter installed),
and the two pictures as printables-doors/make-pictures.sh (-r 110 page-1, -r 73.3 card).
"""
import re, sys
import segno

SRC, OUT = sys.argv[1], sys.argv[2]
s = open(SRC, encoding='utf-8').read()
SLUG = 'scale-fingering-chart'

def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)

# 1. column heads: R · L · B, each centred over its circle (the span is the circle's width and margin)
rep('<th class="tk"><span>R</span><span>L</span><span>BOTH</span></th>',
    '<th class="tk"><span>R</span><span>L</span><span>B</span></th>', 2)

rep('letter-spacing:.06em;display:inline-flex;justify-content:center}', 'letter-spacing:0;display:inline-flex;justify-content:center}')

# 2. the key line names the three circles
rep('<span><b>1</b> = thumb · <b>5</b> = little finger</span>',
    '<span><b>1</b> = thumb · <b>5</b> = little finger</span>'
    '<span><b>R</b> = right hand · <b>L</b> = left hand · <b>B</b> = both hands</span>')
rep('.key{display:flex;gap:6mm;', '.key{display:flex;flex-wrap:wrap;gap:1mm 4.5mm;')
# room for the taller foot (QR): rows 1.05 -> 1.0 mm padding, the gap between the tables 5 -> 4 mm
rep('padding:1.05mm 0;', 'padding:1mm 0;', 2)
rep('.cols{display:flex;flex-direction:column;gap:5mm;', '.cols{display:flex;flex-direction:column;gap:4mm;')

# 3. the Scales book line leaves the foot and ends the first side note
rep('On the black-key scales the thumbs play white keys only.</p>',
    'On the black-key scales the thumbs play white keys only.'
    '<span class="bk">The whole story, key by key on the keyboard: <b>Scales</b>, a free book at thepianobutler.com/printables</span></p>')
rep('.note{', '.note .bk{display:block;margin-top:2.2mm}\n.note{')

# 4. the foot, as the four diary sheets: address + © line left, QR right; no bow tie
url = 'https://thepianobutler.com/printables/%s.html?from=pdf' % SLUG
qr = segno.make(url, error='m').svg_inline(scale=3, dark='#26296b', border=0, omitsize=True)
qr = re.sub(r'^<svg ', '<svg style="display:block;width:12.5mm;height:12.5mm;flex:none" ', qr)
foot = ('<div class="ft"><p>Free to print again: <b>thepianobutler.com/printables/%s.html</b><br>'
        '© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. '
        'Please share the link, not the file.</p>%s</div>' % (SLUG, qr))
s, n = re.subn(r'<div class="ft">.*?</div>\n</div></body>', lambda m: foot + '\n</div></body>', s, count=1, flags=re.S)
assert n == 1
rep('.ft{display:flex;justify-content:space-between;align-items:center;font-size:7.5pt;color:#8a8cb0;border-top:1px solid #cfcfe2;padding-top:2.5mm;margin-top:4mm}',
    '.ft{display:flex;justify-content:space-between;align-items:flex-end;gap:7mm;margin-top:3mm}'
    '.ft p{margin:0;font-size:8.6pt;line-height:1.45;color:#4a4d86}.ft b{color:#26296b}')
assert 'svg viewBox="0 0 40 24"' not in s  # no bow tie left
open(OUT, 'w', encoding='utf-8').write(s)
print('wrote', OUT)
