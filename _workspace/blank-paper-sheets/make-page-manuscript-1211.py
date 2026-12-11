#!/usr/bin/env python3
# Pages for the manuscript paper in three sizes + grand staff paper (make-manuscript-1211.py): python3 make-page-manuscript-1211.py <repo root>
# -> printables/manuscript-paper-{large,medium,small}.html, printables/grand-staff-paper.html (noindex, nofollow: held for her look and yes).
# Made from the open page printables/staff-and-keyboard-paper.html (same template); every sentence about a sheet is read off the sheet.
# "More to print" links open pages only.
import os, re, sys
ROOT = sys.argv[1]
base = open(os.path.join(ROOT, 'printables/staff-and-keyboard-paper.html')).read()
A = 'staff-and-keyboard-paper'
def P(size, n, mm, extra):
    N = n[0].upper() + n[1:]
    return dict(
        item='sheet-manuscript-paper-%s' % size.lower(), crumb='Manuscript paper: %s' % size.lower(), h1='Manuscript paper: %s' % size.lower(),
        title='%s Manuscript Paper (%s mm Staff Paper): Free Printable PDF' % (size, mm),
        desc='Free printable blank manuscript paper (staff paper), %s size: one A4 page with %s staves, %s mm between the lines, no clef printed.' % (size.lower(), n, mm),
        alt='Manuscript paper, %s: the free printable page' % size.lower(),
        lead='Blank staff paper, %s size: %s staves with %s mm between the lines.%s No clef printed, so you write in the one you need.' % (size.lower(), n, mm, extra),
        facts='<li>One page</li><li>A4 PDF</li><li>%s staves, %s mm between the lines</li>' % (N, mm),
        on='<li>%s staves, %s mm between the lines</li><li>No clef printed</li>' % (N, mm),
        how='Write in the clef you are using, then your notes.',
        ld_name='Manuscript paper: %s' % size.lower())
SHEETS = {
    'manuscript-paper-large': P('Large', 'five', '5', ' Big enough for a child\'s first notes.'),
    'manuscript-paper-medium': P('Medium', 'six', '4', ''),
    'manuscript-paper-small': P('Small', 'seven', '3.5', ''),
    'grand-staff-paper': dict(
        item='sheet-grand-staff-paper', crumb='Grand staff paper', h1='Grand staff paper',
        title='Grand Staff Paper: Free Printable Piano Manuscript Paper PDF',
        desc='Free printable piano manuscript paper: one A4 page with three grand staves, treble and bass clef braced, 4 mm between the lines.',
        alt='Grand staff paper: the free printable page',
        lead='Piano manuscript paper: three grand staves, treble and bass clef joined by a brace, 4 mm between the lines (the medium size), to write music for both hands.',
        facts='<li>One page</li><li>A4 PDF</li><li>Three grand staves, 4 mm between the lines</li>',
        on='<li>Three grand staves: treble clef above, bass clef below, joined by a brace</li><li>4 mm between the lines</li>',
        how='Right hand on the treble staff, left hand on the bass staff.',
        ld_name='Grand staff paper'),
}
def one(s, old, new, n=1):
    assert s.count(old) == n, (old[:80], s.count(old)); return s.replace(old, new)
MINI = '<a class="mini" href="%s.html?from=%s"><img src="img/sheets/%s.jpg" alt="%s: the free printable page" loading="lazy" width="606" height="858"><span>%s</span></a>'
for slug, d in SHEETS.items():
    s = base
    s = one(s, '<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex, nofollow"><!-- held: her look, then her yes to open (manuscript paper, her 11 Dec 20:44-20:45) -->')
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
    minis = (MINI % ('staff-and-keyboard-paper', d['item'], 'staff-and-keyboard-paper', 'Staff and keyboard paper', 'Staff and keyboard paper') +
             MINI % ('weekly-practice-sheet', d['item'], 'weekly-practice', 'Weekly piano practice sheet', "This week’s practice") +
             '<a class="mini all" href="/printables.html?from=%s">All books and sheets →</a>' % d['item'])
    s, k = re.subn(r'<div class="sec"><h2>More from the diary</h2><div class="minis">.*?</div></div>', '<div class="sec"><h2>More to print</h2><div class="minis">%s</div></div>' % minis, s, count=1, flags=re.S)
    assert k == 1, slug
    assert A not in s.replace('staff-and-keyboard-paper.html?from=', '').replace('img/sheets/staff-and-keyboard-paper.jpg', '').replace('Staff and keyboard paper', ''), slug
    open(os.path.join(ROOT, 'printables', slug + '.html'), 'w').write(s); print(slug, len(d['title']), len(d['desc']))
