#!/usr/bin/env python3
"""Bands on the repertoire lists: the free sheets that serve each list (Library, nightly run 10 Dec 2026).
Brief: claude/printables-marketing-2026-12-10.md, Part A step 6 (and Part B: "diploma lists -> the planner;
each grade list -> its technical checklist first").

  python3 _workspace/list-bands-1210/make-bands.py <repo root>          dry run: prints the table
  python3 _workspace/list-bands-1210/make-bands.py <repo root> --write  writes the data block into lib/pb-measure.js

Nothing here makes anything public:
- the bands are drawn by lib/pb-measure.js only where its <script> tag has data-sheets="1"; today that is only the
  hidden preview G8/piano-repertoire_g8-preview.html. The lists get the tag with the measuring kit, on her yes
  (_workspace/measure-kit-1205.py --go).
- an item is drawn on a public list only when its own page is open (robots "index, follow"), read from the page file
  when this script runs. Held items show only on a preview (address with "-preview", or ?preview=1).
  So: after opening sheets (e.g. _workspace/printables-doors/open-ready.py --go), run this again with --write.
- HOLD sheets (inventory.json "hold") are left out entirely.

Which sheet serves which list (sources, never guesses):
- single sheets: inventory.json "grades" (AMEB Manual of Syllabuses 2026, General Knowledge p. xii, and
  data_technical_ameb.js; see _workspace/director/printables-inventory-2026-12-10.md). AMEB lists only.
- technical work checklists: one per AMEB level, Preliminary to Grade 8 (804150d), first on that level's list.
- diploma programme planners (b22dc68): AMEB CertP/AMusA/LMusA, ABRSM LRSM/FRSM, Trinity ATCL/LTCL/FTCL.
- ABRSM and Trinity grade lists: nothing (their requirements were not read; inventory note).
"""
import html, json, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '.'
WRITE = '--write' in sys.argv
INV = json.load(open(os.path.join(ROOT, '_workspace/printables-doors/inventory.json'), encoding='utf-8'))

AMEB = [('Prelim', 'piano-repertoire_prelim', 'preliminary', 'Preliminary')] + \
       [('G%d' % g, 'piano-repertoire_g%d' % g, 'grade-%d' % g, 'Grade %d' % g) for g in range(1, 9)]
DIPLOMAS = [('CertP', 'piano-repertoire_certp', 'ameb'), ('AMusA', 'piano-repertoire_amusa', 'ameb'),
            ('LMusA', 'piano-repertoire_lmusa', 'ameb'), (None, 'piano-repertoire_abrsm_lrsm', 'abrsm'),
            (None, 'piano-repertoire_abrsm_frsm', 'abrsm'), (None, 'piano-repertoire_trinity_atcl', 'trinity'),
            (None, 'piano-repertoire_trinity_ltcl', 'trinity'), (None, 'piano-repertoire_trinity_ftcl', 'trinity')]
LIST_FILES = {'piano-repertoire_prelim': 'Prelim', 'piano-repertoire_certp': 'CertP', 'piano-repertoire_amusa': 'AMusA',
              'piano-repertoire_lmusa': 'LMusA', 'piano-repertoire_abrsm_lrsm': 'ABRSM/Diploma',
              'piano-repertoire_abrsm_frsm': 'ABRSM/Diploma', 'piano-repertoire_trinity_atcl': 'Trinity/Diploma',
              'piano-repertoire_trinity_ltcl': 'Trinity/Diploma', 'piano-repertoire_trinity_ftcl': 'Trinity/Diploma'}
for g in range(1, 9): LIST_FILES['piano-repertoire_g%d' % g] = 'G%d' % g

def page_file(page): return os.path.join(ROOT, 'printables', page + '.html')
SITEMAP = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
def is_open(page):
    # 21 Dec 2026: the reference shelf was opened (26f3460) by taking the robots line out, so "no robots line" is open too.
    # Open = no noindex on the page AND the page in sitemap.xml (both, so a held page never shows on a public list).
    t = open(page_file(page), encoding='utf-8').read()
    m = re.search(r'<meta name="robots" content="([^"]+)"', t)
    return (not m or 'noindex' not in m.group(1)) and ('/printables/' + page + '.html<') in SITEMAP
def meta_desc(page):
    t = open(page_file(page), encoding='utf-8').read()
    return html.unescape(re.search(r'<meta name="description" content="([^"]+)"', t).group(1))

items, lists = {}, {}
for s in INV['singles']:
    if s.get('hold'): continue
    items[s['page']] = {'t': s['card'], 'open': is_open(s['page'])}
for key, slug, lvl, name in AMEB:
    tw = 'technical-work-checklist-' + lvl
    d = meta_desc(tw)
    m = re.search(r'numbered ([A-Z0-9]+\.1-[A-Z0-9]+\.\d+)', d)
    # her 21 Dec 22:04-22:33: rebuilt without the AMEB book's exercise titles, then opened
    items[tw] = {'t': 'AMEB ' + name + ' technical work checklist',
                 'd': 'The numbered scales and arpeggios for ' + name + ' on one page (' + m.group(1) +
                      '), with lines to write in your technical exercises.', 'open': is_open(tw)}
    lists[slug] = {'lead': tw, 'more': [s['page'] for s in INV['singles'] if not s.get('hold') and key in s['grades']]}
for board in ('ameb', 'abrsm', 'trinity'):
    p = 'diploma-programme-planner-' + board
    items[p] = {'t': 'Recital programme planner',
                'd': 'Works in order, timings with a running total, and the rules from the board’s own syllabus.',
                'open': is_open(p)}
for key, slug, board in DIPLOMAS:
    lists[slug] = {'lead': 'diploma-programme-planner-' + board,
                   'more': [s['page'] for s in INV['singles'] if key and not s.get('hold') and key in s['grades']]}

for slug in lists:  # every list named must exist, every item named must have its page
    assert os.path.exists(os.path.join(ROOT, LIST_FILES[slug], slug + '.html')), slug
    for p in [lists[slug]['lead']] + lists[slug]['more']: assert os.path.exists(page_file(p)), p

data = json.dumps({'items': items, 'lists': lists}, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
for slug, l in lists.items():
    print('%-32s lead %-36s +%2d more   open now: %d' % (slug, l['lead'], len(l['more']),
          sum(items[p]['open'] for p in [l['lead']] + l['more'])))
print('items:', len(items), '| open now:', sum(i['open'] for i in items.values()))
js = os.path.join(ROOT, 'lib/pb-measure.js')
src = open(js, encoding='utf-8').read()
new = re.sub(r'/\*SHEETS-BEGIN\*/.*?/\*SHEETS-END\*/', lambda m: '/*SHEETS-BEGIN*/' + data + '/*SHEETS-END*/', src, count=1, flags=re.S)
assert '/*SHEETS-BEGIN*/' in src, 'marker not found in lib/pb-measure.js'
if WRITE:
    if new != src: open(js, 'w', encoding='utf-8').write(new); print('wrote lib/pb-measure.js')
    else: print('lib/pb-measure.js already up to date')
else:
    print('dry run: nothing written' + ('' if new == src else ' (lib/pb-measure.js would change)'))
