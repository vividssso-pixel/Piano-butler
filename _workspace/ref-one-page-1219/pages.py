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
KEEP = {'scale-fingering-chart'}      # an open page: not rewritten here
for slug, m in SHEETS.items():
    f = f'{HERE}/pdf/{slug}.pdf'; shutil.copy(f, f'{P}pdf/sheets/{slug}.pdf')
    for dpi, q, out in ((110, 82, f"{m['page']}-page-1"), (73.3, 85, slug)):
        subprocess.run(['pdftoppm', '-r', str(dpi), '-jpeg', '-jpegopt', f'quality={q}', '-singlefile', f, f'{P}img/sheets/{out}'], check=True, stderr=subprocess.DEVNULL)
subprocess.run([sys.executable, 'build-inventory.py'], cwd=D, check=True)
INV = json.load(open(D + '/inventory.json')); new = {s['slug']: s for s in INV['singles']}; GONE = INV['withdrawn']
assert all(new[k]['page'] == v['page'] for k, v in SHEETS.items())
subprocess.run([sys.executable, 'make-pages.py', R], cwd=D, check=True, env=dict(os.environ, ONLY=','.join(k for k in new if k not in KEEP)))
# old addresses
for a, b in (('staff-clefs-and-note-values', 'staff-and-notes'), ('rhythm-terms', 'rhythm'), ('scales-and-intervals-chart', 'scales-and-intervals'), ('form-and-texture', 'form'), ('composers-by-period', 'periods')):
    to = new[b]['page']; t = html.escape(new[b]['h1'])
    wr(P + a + '.html', f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- moved 19 Dec 2026: one sheet, one page (her 16:16-16:19) -->
<meta name="viewport" content="width=device-width, initial-scale=1.0"><title>{t} | Piano Butler</title>
<link rel="canonical" href="https://thepianobutler.com/printables/{to}.html"><meta http-equiv="refresh" content="0; url={to}.html"></head>
<body><p>This sheet has moved: <a href="{to}.html">{t}</a>.</p></body></html>
''')
e = html.escape
# the shelf
CARD = {'staff-and-notes': 'Clefs, every white key on the grand staff, and the line-and-space rhymes.',
 'rhythm': 'Every note and rest with its beats, and the rhythm words, each with a drawn example.',
 'signs': 'Clefs, bars, repeats, road signs, sharps and flats, ornaments: every sign drawn.',
 'signs-loud-soft-touch': 'Dynamics, touch, speed, pauses and the pedals: every sign drawn.',
 'ornaments': 'Each ornament’s sign, and the notes it stands for written out.',
 'keys': 'Every major key, its signature on the staff, and its relative minor beside it.',
 'scales-and-intervals': 'Seven scales as tones and semitones, each drawn on the staff.',
 'intervals': 'Every interval and quality, drawn from C, with its semitones.',
 'every-scale': 'The notes of all the major and minor scales.',
 'chords': 'The triad on every note of a major and a minor key, with its numeral.',
 'inversions': 'Triads, V7, the cadential 6-4 and figured bass, every chord drawn.',
 'form': 'Eighteen forms with their plans drawn, and the parts of a piece.',
 'texture': 'Seven textures, each with a two-bar example.',
 'kinds-of-pieces': 'Twenty-three kinds of piece and sixteen dances.',
 'kinds-of-chords': 'Eleven kinds of chord on C: symbol, intervals and notes.',
 'how-to-play': 'Tempo and dynamics words, each with a guide to saying it.',
 'words-touch-mood': 'Touch, mood and character words, each with a guide to saying it.',
 'periods': 'Dates, sound, how to play it, and the composers of each period.',
 'styles-in-between': 'From plainchant to minimalism: the styles between the periods.',
 'instruments': 'The orchestra’s families, their clefs and the order of a score.',
 'instrument-ranges': 'The lowest and highest note of each instrument and voice.'}
ALIAS = {'form-and-texture': 'form', 'composers': None, 'technique': None, 'aural': None, 'words-about-music': None}   # old shelf cards: renamed or gone
AFTER = {'signs-loud-soft-touch': 'signs', 'intervals': 'scales-and-intervals', 'every-scale': 'scales-and-intervals', 'inversions': 'chords', 'kinds-of-chords': 'chords', 'texture': 'form', 'words-touch-mood': 'how-to-play', 'styles-in-between': 'periods', 'instrument-ranges': 'instruments'}
def card(slug):
    w = new[slug]
    return (f'  <a class="sh" hidden data-held href="/printables/{w["page"]}.html?from=print"><span class="pg"><img src="/printables/img/sheets/{slug}.jpg" alt="" loading="lazy" width="606" height="858"></span>'
            f'<span class="cap"><b>{e(w["card"])}</b><span>One page · PDF</span><em>{e(CARD[slug])}</em></span></a>')
s = rd(R + '/printables.html'); L = s.split('\n')
for i, l in enumerate(L):
    m = re.search(r'<a class="sh" hidden data-held href="[^"]*"><span class="pg"><img src="/printables/img/sheets/([a-z-]+)\.jpg"', l)
    if m and m.group(1) in ALIAS:
        if ALIAS[m.group(1)] is None: L[i] = None; continue
        m = re.match(r'(.*)', ALIAS[m.group(1)])
    if m and m.group(1) in SHEETS and m.group(1) not in AFTER:
        sl = m.group(1); L[i] = '\n'.join([card(sl)] + [card(k) for k, v in AFTER.items() if v == sl and f'/img/sheets/{k}.jpg' not in s])
t = '\n'.join(l for l in L if l is not None); assert all(t.count(f'/img/sheets/{k}.jpg"') == 1 for k in SHEETS)
t = re.sub(r'<section class="grp" id="g-playing".*?</section>\n', '', t, flags=re.S); t = re.sub(r'<a href="#g-playing"[^>]*>[^<]*</a>', '', t)   # its two sheets are withdrawn
assert 'g-playing' not in t
vis = lambda x: [l for l in x.split('\n') if 'class="sh"' in l and ' hidden data-held' not in l]
assert vis(t) == vis(s), 'an open card changed'
wr(R + '/printables.html', t)
# the viewer's list
v = rd(P + 'view.html'); m = re.search(r'(/\*FILES-BEGIN\*/)(.*?)(/\*FILES-END\*/)', v, re.S); d = json.loads(m.group(2)); n0 = len(d)
for slug in SHEETS: d[f'sheets/{slug}.pdf'] = dict(t=new[slug]['h1'], n=1, w=595, h=842, i='sheet-' + slug)
d = dict(sorted(d.items())) if list(json.loads(m.group(2))) == sorted(json.loads(m.group(2))) else d
wr(P + 'view.html', v[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + v[m.end(2):]); print('viewer', n0, '->', len(d))
