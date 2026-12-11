#!/usr/bin/env python3
# The Practice Diary's four single sheets (her 11 Dec 20:07-20:09): this week, staff and keyboard paper, one key a day, my circle of fifths.
# python3 diary-sheet-pages.py <repo root>
#  - writes printables/one-key-a-day.html and printables/circle-of-fifths-to-colour.html from the staff and keyboard paper's page
#    (same template; every line read off the sheet itself, _workspace/diary-sheets-1211/make-sheets.py);
#  - on all four pages: no link to a held page (the Practice Diary book follows later: plain text), "More to print" = the other three.
# Pages stay noindex here; open-diary-sheets.py opens them (her yes).
import os, re, sys
ROOT = sys.argv[1]; P = lambda s: os.path.join(ROOT, 'printables', s + '.html')
FOUR = [('weekly-practice-sheet', 'img/sheets/weekly-practice.jpg', 'Weekly practice sheet', 'Weekly piano practice sheet'),
        ('staff-and-keyboard-paper', 'img/sheets/staff-and-keyboard-paper.jpg', 'Staff and keyboard paper', 'Staff and keyboard paper'),
        ('one-key-a-day', 'img/sheets/one-key-a-day.jpg', 'One key a day', 'One key a day: 12-week practice chart'),
        ('circle-of-fifths-to-colour', 'img/sheets/circle-of-fifths-to-colour.jpg', 'My circle of fifths', 'Circle of fifths to colour')]
ITEM = {'weekly-practice-sheet': 'sheet-weekly-practice', 'staff-and-keyboard-paper': 'sheet-staff-and-keyboard-paper',
        'one-key-a-day': 'sheet-one-key-a-day', 'circle-of-fifths-to-colour': 'sheet-circle-of-fifths'}
def one(s, old, new):
    assert s.count(old) == 1, (old[:70], s.count(old)); return s.replace(old, new)
tpl = open(P('staff-and-keyboard-paper')).read()
NEW = {
 'one-key-a-day': dict(name='one-key-a-day', title='One Key a Day: 12-Week Piano Practice Chart to Colour (Free PDF)',
   desc='Twelve weeks of piano practice on one A4 page: each week is seven white keys, Monday to Sunday. Colour a key every day you practise.',
   h1='One key a day', alt='One key a day, a 12-week piano practice chart: the free printable page',
   lead='Twelve weeks of practice on one page. Each week is seven white keys, Monday to Sunday. Colour a key every day you practise.',
   facts='<li>One page</li><li>A4 PDF</li><li>Twelve weeks</li>',
   on='<li>Twelve keyboards of seven white keys, with their black keys, one for each week</li><li>The days, Monday to Sunday, under the keys</li><li>The week number, 1 to 12, beside each keyboard</li>',
   how='Each week is seven white keys, Monday to Sunday. Colour a key every day you practise.'),
 'circle-of-fifths-to-colour': dict(name='circle-of-fifths-to-colour', title='Circle of Fifths to Colour: Free Printable Piano Page (PDF)',
   desc='The circle of fifths on one A4 page to colour: majors on the outside, minors on the inside, and the sharps or flats of every key.',
   h1='My circle of fifths', alt='My circle of fifths to colour: the free printable page',
   lead='The circle of fifths to colour in. Majors on the outside, minors on the inside. Colour a key when you can play it.',
   facts='<li>One page</li><li>A4 PDF</li><li>To colour</li>',
   on='<li>The twelve major keys on the outside, the minor keys on the inside</li><li>How many sharps or flats each key has, beside it</li>',
   how='Colour a key when you can play it. One step clockwise adds a ♯; one step anticlockwise adds a ♭.'),
}
for slug, v in NEW.items():
    s = tpl
    s = s.replace('staff-and-keyboard-paper', v['name']).replace('sheet-' + v['name'], ITEM[slug])
    assert s.count('Staff and Keyboard Paper: Free Printable Grand Staff PDF') == 2
    s = s.replace('Staff and Keyboard Paper: Free Printable Grand Staff PDF', v['title'])
    s = s.replace('One A4 page with two grand staves, each with a piano keyboard under it. Write notes on the grand staff, then find the same notes on the keyboard below it.', v['desc'])
    s = s.replace('Staff and keyboard paper: the free printable page', v['alt'])
    s = one(s, '"name": "Staff and keyboard paper"', '"name": "%s"' % v['h1'])
    s = one(s, '› Staff and keyboard paper</div>', '› %s</div>' % v['h1'])
    s = one(s, '<h1>Staff and keyboard paper</h1>', '<h1>%s</h1>' % v['h1'])
    s = one(s, '<p class="lead">The Practice Diary’s drawing page on its own: a grand staff with a keyboard under it, twice. Write notes on the grand staff, then find the same notes on the keyboard below it.</p>', '<p class="lead">%s</p>' % v['lead'])
    s = one(s, '<li>One page</li><li>A4 PDF</li><li>Blank, to fill in</li>', v['facts'])
    s = one(s, '<li>A grand staff (treble and bass clefs), then a keyboard</li><li>A second grand staff, then a second keyboard</li>', v['on'])
    s = one(s, '<p>Write notes on the grand staff, then find the same notes on the keyboard below it.</p>', '<p>%s</p>' % v['how'])
    s = s.replace('(blank-paper sheet (a), her 11 Dec 00:33)', '(Practice Diary single sheet, her 11 Dec 20:07-20:09)')
    open(P(slug), 'w').write(s)
DEEPER = '<p class="deeper">This page comes from the Piano Butler Practice Diary, a twelve-week book that follows later. Each page here is free to print on its own.</p>'
for slug, _, _, _ in FOUR:
    s = open(P(slug)).read(); it = ITEM[slug]
    s, n = re.subn(r'<p class="deeper">.*?</p>', DEEPER, s, count=1); assert n == 1, slug
    minis = ''.join('<a class="mini" href="%s.html?from=%s"><img src="%s" alt="%s: the free printable page" loading="lazy" width="606" height="858"><span>%s</span></a>'
                    % (o, it, img, alt, cap) for o, img, cap, alt in FOUR if o != slug) + '<a class="mini all" href="/printables.html?from=%s">All books and sheets →</a>' % it
    s, n = re.subn(r'<div class="minis">.*?<a class="mini all"[^>]*>[^<]*</a>', '<div class="minis">' + minis.replace('\\', '\\\\'), s, count=1, flags=re.S); assert n == 1, slug
    s = s.replace('More to print</h2>', 'More from the diary</h2>')
    assert 'practice-diary.html' not in s and 'scale-fingering-chart.html' not in s, slug
    open(P(slug), 'w').write(s)
print('ok')
# Hidden cards for the two new sheets on printables.html, after the staff and keyboard paper's card (held until opened)
p = os.path.join(ROOT, 'printables.html'); s = open(p).read()
CARDS = [('one-key-a-day', 'One key a day', 'Twelve weeks on one page: seven white keys a week, one to colour each day you practise.'),
         ('circle-of-fifths-to-colour', 'My circle of fifths', 'Majors outside, minors inside: colour a key when you can play it.')]
add = ''.join('  <a class="sh" hidden data-held href="/printables/%s.html?from=print"><span class="pg"><img src="/printables/img/sheets/%s.jpg" alt="" loading="lazy" width="606" height="858"></span><span class="cap"><b>%s</b><span>One page · PDF</span><em>%s</em></span></a>\n' % (sl, sl, b, e)
              for sl, b, e in CARDS if '/printables/%s.html' % sl not in s)
if add:
    i = s.index('href="/printables/staff-and-keyboard-paper.html?from=print"'); j = s.index('</a>\n', i) + 5
    s = s[:j] + add + s[j:]; open(p, 'w').write(s)
print('cards', add.count('<a '))
