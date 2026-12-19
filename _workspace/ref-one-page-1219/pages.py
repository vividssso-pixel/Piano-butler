#!/usr/bin/env python3
"""python3 pages.py <repo root>  (after print.js; run from this folder, pdf/ beside it)
1. copies pdf/*.pdf into printables/pdf/sheets/ and cuts the page and card pictures (110 and 73.3 dpi, as make-pictures.sh)
2. build-inventory.py + extras.json -> inventory.json; make-pages.py (ONLY) -> the 15 sheets' pages, all noindex
3. the two old addresses become small redirects (noindex); the shelf cards on printables.html (all still hidden);
   the viewer's file list (printables/view.html); "More single pages" links on the other held pages."""
import sys, os, re, json, html, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(sys.argv[1]); sys.path.insert(0, HERE)
from sheets import SHEETS
P = R + '/printables/'; D = R + '/_workspace/printables-doors'
rd = lambda f: open(f, encoding='utf-8').read()
def wr(f, t): open(f, 'w', encoding='utf-8').write(t)
old = {s['slug']: s for s in json.load(open(D + '/inventory.json'))['singles']}
for slug, m in SHEETS.items():
    f = f'{HERE}/pdf/{slug}.pdf'   # the prints themselves live in printables/pdf/sheets; shutil.copy(f, f'{P}pdf/sheets/{slug}.pdf')
    for dpi, q, out in ((110, 82, f"{m['page']}-page-1"), (73.3, 85, slug)):
        subprocess.run(['pdftoppm', '-r', str(dpi), '-jpeg', '-jpegopt', f'quality={q}', '-singlefile', f, f'{P}img/sheets/{out}'], check=True, stderr=subprocess.DEVNULL)
subprocess.run([sys.executable, 'build-inventory.py'], cwd=D, check=True)
new = {s['slug']: s for s in json.load(open(D + '/inventory.json'))['singles']}
assert all(new[k]['page'] == v['page'] for k, v in SHEETS.items())
subprocess.run([sys.executable, 'make-pages.py', R], cwd=D, check=True, env=dict(os.environ, ONLY=','.join(SHEETS)))
# old addresses
for a, b in (('staff-clefs-and-note-values', 'staff-and-notes'), ('rhythm-terms', 'rhythm')):
    to = new[b]['page']; t = html.escape(new[b]['h1'])
    wr(P + a + '.html', f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- moved 19 Dec 2026: one sheet, one page (her 16:16-16:19) -->
<meta name="viewport" content="width=device-width, initial-scale=1.0"><title>{t} | Piano Butler</title>
<link rel="canonical" href="https://thepianobutler.com/printables/{to}.html"><meta http-equiv="refresh" content="0; url={to}.html"></head>
<body><p>This sheet has moved: <a href="{to}.html">{t}</a>.</p></body></html>
''')
# "More single pages" on the other held pages
e = html.escape; n = 0
for f in sorted(os.listdir(P)):
    if not f.endswith('.html') or f[:-5] in {m['page'] for m in SHEETS.values()}: continue
    s0 = s = rd(P + f)
    for slug in SHEETS:
        if slug in old:
            o, w = old[slug], new[slug]
            s = re.sub(r'(<a class="mini" href=")' + re.escape(o['page']) + r'(\.html\?from=[^"]*"><img src="img/sheets/' + slug + r'\.jpg" alt=")[^"]*("[^>]*><span>)[^<]*(</span></a>)',
                       lambda m: m.group(1) + w['page'] + m.group(2) + e(w['h1']) + ': the free printable page' + m.group(3) + e(w['card']) + m.group(4), s)
    if s != s0:
        assert 'noindex' in s0, f; wr(P + f, s); n += 1; print('links', f)
# the shelf
CARD = {'staff-and-notes': 'Clefs, every white key on the grand staff, and the line-and-space rhymes.',
 'rhythm': 'Every note and rest with its beats, and the rhythm words, each with a drawn example.',
 'signs': 'Clefs, bars, repeats, road signs, sharps and flats, ornaments: every sign drawn.',
 'signs-loud-soft-touch': 'Dynamics, touch, speed, pauses and the pedals: every sign drawn.',
 'ornaments': 'Each ornament’s sign, and the notes it stands for written out.',
 'scales-and-intervals': 'Every scale as tones and semitones, and every interval by size.',
 'every-scale': 'The notes of all the major and minor scales.',
 'chords': 'The chord on every note of the scale, inversions and figured bass.',
 'kinds-of-chords': 'Triads, sevenths and sixths on any root, with their symbols.',
 'how-to-play': 'Tempo and dynamics words, each with a guide to saying it.',
 'words-touch-mood': 'Touch, mood and character words, each with a guide to saying it.',
 'periods': 'Renaissance to today: dates, sounds and composers.',
 'styles-in-between': 'From plainchant to minimalism: the styles between the periods.',
 'instruments': 'The orchestra’s families, their clefs and the order of a score.',
 'instrument-ranges': 'The lowest and highest note of each instrument and voice.'}
AFTER = {'signs-loud-soft-touch': 'signs', 'every-scale': 'scales-and-intervals', 'kinds-of-chords': 'chords', 'words-touch-mood': 'how-to-play', 'styles-in-between': 'periods', 'instrument-ranges': 'instruments'}
def card(slug):
    w = new[slug]
    return (f'  <a class="sh" hidden data-held href="/printables/{w["page"]}.html?from=print"><span class="pg"><img src="/printables/img/sheets/{slug}.jpg" alt="" loading="lazy" width="606" height="858"></span>'
            f'<span class="cap"><b>{e(w["card"])}</b><span>One page · PDF</span><em>{e(CARD[slug])}</em></span></a>')
s = rd(R + '/printables.html'); L = s.split('\n')
for i, l in enumerate(L):
    m = re.search(r'<a class="sh" hidden data-held href="[^"]*"><span class="pg"><img src="/printables/img/sheets/([a-z-]+)\.jpg"', l)
    if m and m.group(1) in SHEETS and m.group(1) not in AFTER:
        sl = m.group(1); L[i] = '\n'.join([card(sl)] + [card(k) for k, v in AFTER.items() if v == sl and f'/img/sheets/{k}.jpg' not in s])
t = '\n'.join(L); assert all(t.count(f'/img/sheets/{k}.jpg"') == 1 for k in SHEETS)
vis = lambda x: [l for l in x.split('\n') if 'class="sh"' in l and ' hidden data-held' not in l]
assert vis(t) == vis(s), 'an open card changed'
wr(R + '/printables.html', t)
# the viewer's list
v = rd(P + 'view.html'); m = re.search(r'(/\*FILES-BEGIN\*/)(.*?)(/\*FILES-END\*/)', v, re.S); d = json.loads(m.group(2)); n0 = len(d)
for slug in SHEETS: d[f'sheets/{slug}.pdf'] = dict(t=new[slug]['h1'], n=1, w=595, h=842, i='sheet-' + slug)
d = dict(sorted(d.items())) if list(json.loads(m.group(2))) == sorted(json.loads(m.group(2))) else d
wr(P + 'view.html', v[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + v[m.end(2):]); print('viewer', n0, '->', len(d))
