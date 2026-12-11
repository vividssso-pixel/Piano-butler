#!/usr/bin/env python3
# Pages for blank-paper sheets (b) large staves and (c) grand staff paper: python3 make-page-bc.py <repo root>
# -> printables/large-staff-paper.html, printables/grand-staff-manuscript-paper.html (noindex, nofollow: held for her check and yes).
# Made from the open page printables/staff-and-keyboard-paper.html (same template, as 479f474 left it); every sentence about a sheet
# is read off the sheet itself (make-blank-bc.py). "More to print" links open pages only (no link to a held page, as 479f474).
import os, re, sys
ROOT = sys.argv[1]
base = open(os.path.join(ROOT, 'printables/staff-and-keyboard-paper.html')).read()
A = 'staff-and-keyboard-paper'
SHEETS = {
    'large-staff-paper': dict(
        item='sheet-large-staff-paper', crumb='Large staff paper', h1='Large staff paper',
        title='Large Staff Paper for Kids: Free Printable Big Staves PDF',
        desc='One A4 page with six big staves, 5.5 mm between the lines, for young children writing their first notes. Free to print.',
        alt='Large staff paper: the free printable page',
        lead='Six big staves with wide spaces, for young children writing their first notes. 5.5 mm between the lines, and no clef printed, so any clef can be written in.',
        facts='<li>One page</li><li>A4 PDF</li><li>Six staves, 5.5 mm between the lines</li>',
        on='<li>Six staves, 5.5 mm between the lines</li><li>No clef printed</li>',
        how='Write notes large on the staves. Write in the clef you are using.',
        ld_name='Large staff paper'),
    'grand-staff-manuscript-paper': dict(
        item='sheet-grand-staff-manuscript-paper', crumb='Grand staff paper', h1='Grand staff paper',
        title='Grand Staff Paper: Free Printable Piano Manuscript Paper PDF',
        desc='One A4 page with five grand staves, treble and bass clef, to write music for both hands. Free printable piano manuscript paper.',
        alt='Grand staff paper: the free printable page',
        lead='Five grand staves, treble and bass clef, to write music for both hands. 2.5 mm between the lines.',
        facts='<li>One page</li><li>A4 PDF</li><li>Five grand staves</li>',
        on='<li>Five grand staves: treble clef above, bass clef below</li><li>2.5 mm between the lines</li>',
        how='Write music for both hands: right hand on the treble staff, left hand on the bass staff.',
        ld_name='Grand staff paper'),
}
def one(s, old, new, n=1):
    assert s.count(old) == n, (old[:80], s.count(old)); return s.replace(old, new)
for slug, d in SHEETS.items():
    s = base
    s = one(s, '<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex, nofollow"><!-- held: her check, then her yes to open (blank-paper sheet, her 11 Dec 00:33) -->')
    t = re.search(r'<title>(.*?) \| Piano Butler</title>', s).group(1)
    s = s.replace(t, d['title'])
    od = re.search(r'<meta name="description" content="([^"]+)">', s).group(1)
    s = s.replace(od, d['desc'])
    s = s.replace('img/sheets/%s-page-1.jpg' % A, 'img/sheets/%s-page-1.jpg' % slug)
    s = s.replace('Staff and keyboard paper: the free printable page', d['alt'])
    s = s.replace('printables/%s.html' % A, 'printables/%s.html' % slug)
    s = s.replace('"name": "Staff and keyboard paper"', '"name": "%s"' % d['ld_name'])
    s = one(s, '› Staff and keyboard paper</div>', '› %s</div>' % d['crumb'])
    s = one(s, '<h1>Staff and keyboard paper</h1>', '<h1>%s</h1>' % d['h1'])
    s = re.sub(r'<p class="lead">.*?</p>', '<p class="lead">%s</p>' % d['lead'], s, count=1)
    s = re.sub(r'<ul class="facts">.*?</ul>', '<ul class="facts">%s</ul>' % d['facts'], s, count=1)
    s = one(s, 'pdf/sheets/%s.pdf' % A, 'pdf/sheets/%s.pdf' % slug, 2)
    s = one(s, 'data-pb-item="sheet-%s"' % A, 'data-pb-item="%s"' % d['item'], 2)
    s = re.sub(r'<p class="deeper">.*?</p>', '<p class="deeper">Want a keyboard under each staff? <a href="staff-and-keyboard-paper.html?from=%s">Staff and keyboard paper →</a></p>' % d['item'], s, count=1)
    s = re.sub(r'<ul class="on">.*?</ul>', '<ul class="on">%s</ul>' % d['on'], s, count=1)
    s = re.sub(r'(<h2>How to use it</h2><p>).*?(</p>)', r'\g<1>%s\g<2>' % d['how'], s, count=1)
    minis = ('<a class="mini" href="staff-and-keyboard-paper.html?from=%(i)s"><img src="img/sheets/staff-and-keyboard-paper.jpg" alt="Staff and keyboard paper: the free printable page" loading="lazy" width="606" height="858"><span>Staff and keyboard paper</span></a>'
             '<a class="mini" href="weekly-practice-sheet.html?from=%(i)s"><img src="img/sheets/weekly-practice.jpg" alt="Weekly piano practice sheet: the free printable page" loading="lazy" width="606" height="858"><span>Weekly practice sheet</span></a>'
             '<a class="mini all" href="/printables.html?from=%(i)s">All books and sheets →</a>') % {'i': d['item']}
    s = re.sub(r'<div class="sec"><h2>More from the diary</h2><div class="minis">.*?</div></div>', '<div class="sec"><h2>More to print</h2><div class="minis">%s</div></div>' % minis, s, count=1, flags=re.S)
    assert A not in s.replace('staff-and-keyboard-paper.html?from=', '').replace('img/sheets/staff-and-keyboard-paper.jpg', '').replace('Staff and keyboard paper', ''), slug
    open(os.path.join(ROOT, 'printables', slug + '.html'), 'w').write(s); print(slug, len(d['title']), len(d['desc']))
