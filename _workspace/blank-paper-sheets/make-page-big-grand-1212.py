#!/usr/bin/env python3
# Page and held card for the Big grand staff (make-big-grand-1212.py; her 12 Dec 13:38-13:40): python3 make-page-big-grand-1212.py <repo root>
# -> printables/big-grand-staff.html (noindex, nofollow: held for her look and yes), made from the held grand-staff-paper.html (the manuscript
# papers' template; "More to print" there links open pages only), and one hidden card (data-held) after the grand staff paper's card in the
# Manuscript paper group of printables.html. Every sentence about the sheet is read off the sheet. The page picture is landscape (1287 x 909).
import os, re, sys
ROOT = sys.argv[1]
P = os.path.join(ROOT, 'printables')
s = open(os.path.join(P, 'grand-staff-paper.html')).read()
def one(old, new, n=1):
    global s
    assert s.count(old) == n, (old[:90], s.count(old)); s = s.replace(old, new)
TITLE = 'Big Grand Staff: Free Printable Large Staff Paper for Beginners (PDF)'
DESC = ('Free printable big grand staff: one A4 landscape page with one large grand staff, treble and bass clef braced, '
        '10 mm between the lines, clefs to colour in. For young children and first notes.')
one('Grand Staff Paper: Free Printable Piano Manuscript Paper PDF', TITLE, 2)
one('Free printable piano manuscript paper: one A4 page with four grand staves, treble and bass clef braced, 4 mm between the lines.', DESC, 3)
s = s.replace('printables/grand-staff-paper.html', 'printables/big-grand-staff.html')
one('"name": "Grand staff paper"', '"name": "Big grand staff"')
one('› Grand staff paper</div>', '› Big grand staff</div>')
one('<h1>Grand staff paper</h1>', '<h1>Big grand staff</h1>')
one('<p class="lead">Piano manuscript paper: four grand staves, treble and bass clef joined by a brace, 4 mm between the lines (the medium size), to write music for both hands.</p>',
    '<p class="lead">One big grand staff across a landscape page: treble and bass clef joined by a brace, 10 mm between the lines, with room for middle C between the staves and for ledger lines above and below. The clefs are outlines to colour in.</p>')
one('<li>Four grand staves, 4 mm between the lines</li>', '<li>Landscape</li><li>One grand staff, 10 mm between the lines</li>')
one('pdf/sheets/grand-staff-paper.pdf', 'pdf/sheets/big-grand-staff.pdf', 2)
one('data-pb-item="sheet-grand-staff-paper"', 'data-pb-item="sheet-big-grand-staff"', 2)
one('<img src="img/sheets/grand-staff-paper-page-1.jpg" alt="Grand staff paper: the free printable page" width="909" height="1287">',
    '<img src="img/sheets/big-grand-staff-page-1.jpg" alt="Big grand staff: the free printable page" width="1287" height="909">')
one('<li>Four grand staves: treble clef above, bass clef below, joined by a brace</li><li>4 mm between the lines</li>',
    '<li>One grand staff: treble clef above, bass clef below, joined by a brace</li><li>10 mm between the lines</li><li>The two clefs drawn as outlines, to colour in</li>')
one('<h2>How to use it</h2><p>Right hand on the treble staff, left hand on the bass staff.</p>',
    '<h2>How to use it</h2><p>Colour in the clefs, then write big notes: right hand on the treble staff, left hand on the bass staff, middle C on its own little line between them.</p>')
s = s.replace('?from=sheet-grand-staff-paper', '?from=sheet-big-grand-staff')
one('img/sheets/grand-staff-paper-page-1.jpg', 'img/sheets/big-grand-staff-page-1.jpg', 2)   # og:image, ld+json image
one('content="Grand staff paper: the free printable page"', 'content="Big grand staff: the free printable page"')
assert 'grand-staff-paper' not in s and 'Four grand' not in s and '4 mm' not in s
assert '<meta name="robots" content="noindex, nofollow">' in s
open(os.path.join(P, 'big-grand-staff.html'), 'w').write(s)

# the held card, after the grand staff paper's card
f = os.path.join(ROOT, 'printables.html'); t = open(f).read()
anchor = re.search(r'  <a class="sh" hidden data-held href="/printables/grand-staff-paper\.html\?from=print">.*?</a>\n', t).group(0)
card = ('  <a class="sh" hidden data-held href="/printables/big-grand-staff.html?from=print"><span class="pg"><img src="/printables/img/sheets/big-grand-staff.jpg" alt="" loading="lazy" width="858" height="606"></span>'
        '<span class="cap"><b>Big grand staff</b><span>One page · PDF</span><em>One large grand staff across the page, 10 mm between the lines, clefs to colour in.</em></span></a>\n')
assert t.count(anchor) == 1 and 'big-grand-staff' not in t
open(f, 'w').write(t.replace(anchor, anchor + card))
print('ok')
