#!/usr/bin/env python3
"""Open Ear training to visitors, or close it again. Run from the repo root, only on Sohyun's word:

    python3 _workspace/dollhouse/ear-access-1225/open.py          # shows what would change
    python3 _workspace/dollhouse/ear-access-1225/open.py --open   # the search robots line, the sitemap, the card on Learn & Practise
    python3 _workspace/dollhouse/ear-access-1225/open.py --close  # all three back
Then commit the four files and she pushes. Closed, the page still works for anyone who has its address (her students' links)."""
import io, os, re, sys, datetime
HERE = {'flag': 'tools/ear-open.json', 'page': 'ear-training/index.html', 'map': 'sitemap.xml', 'card': 'practise.html'}
rd = lambda f: io.open(f, encoding='utf-8', newline='').read()
URL, OPEN, HELD = 'https://thepianobutler.com/ear-training/', '<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex, nofollow">'
A_HELD = '<a class="item" hidden data-tool="ear-training" href="/drills.html?drill=listen-sing&amp;site=1&amp;from=practise">'
A_OPEN = '<a class="item" data-tool="ear-training" href="/ear-training/?from=practise">'
P_OLD = 'Listen, then answer: higher or lower, the same or different, intervals, chords and cadences, level by level.'
P_NEW = 'Listen, sing, choose: one small step at a time, from the first beats to Grade 8. Free: the first test of every grade and step 1 of every skill.'
C_OLD = '<!-- Ear training: held until her own check (her 10 Dec "청음은 아직 확인안했는데 체크하고 오픈해야해"). To open: remove the hidden attribute below. -->'
C_NEW = '<!-- Ear training: opened and closed with _workspace/dollhouse/ear-access-1225/open.py -->'
want = 'open' if '--open' in sys.argv else 'close' if '--close' in sys.argv else None
page, smap, card = rd(HERE['page']), rd(HERE['map']), rd(HERE['card'])
if 'data-ear-lock' not in rd('drills.app.js'): sys.exit('STOP: the visitor lock (p50) is not in this build')
is_open = OPEN in page
print('now:', 'OPEN' if is_open else 'held', '| sitemap', URL in smap, '| card', 'shown' if A_OPEN in card else 'hidden')
if want is None: sys.exit()
def swap(s, a, b):
    if s.count(a) != 1: sys.exit('STOP, nothing written: expected 1, found %d: %s' % (s.count(a), a[:70]))
    return s.replace(a, b)
if (want == 'open') == is_open: sys.exit('nothing to do')
entry = '  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n\n'
if want == 'open':
    page = swap(page, HELD, OPEN); card = swap(card, A_HELD, A_OPEN); card = swap(card, P_OLD, P_NEW); card = swap(card, C_OLD, C_NEW)
    smap = swap(smap, '</urlset>', entry % (URL, datetime.date.today().isoformat()) + '</urlset>')
else:
    page = swap(page, OPEN, HELD); card = swap(card, A_OPEN, A_HELD); card = swap(card, P_NEW, P_OLD); card = swap(card, C_NEW, C_OLD)
    smap, n = re.subn(r'  <url>\s*<loc>' + re.escape(URL) + r'</loc>.*?</url>\n\n?', '', smap, flags=re.S)
    if n != 1: sys.exit('STOP, nothing written: sitemap entry')
for f, s in ((HERE['page'], page), (HERE['map'], smap), (HERE['card'], card), (HERE['flag'], '{"open": %s}\n' % ('true' if want == 'open' else 'false'))): io.open(f, 'w', encoding='utf-8', newline='').write(s)
print('done:', want, '- commit', ' '.join(HERE.values()))
