#!/usr/bin/env python3
# Technical work checklists, Preliminary to Grade 8 (Library, Part B item 2 of claude/printables-marketing-2026-12-10.md).
# python3 make-sheets.py <repo root> <out dir>
# Reads data_technical_ameb.js (checked row by row in _workspace/director/technical-work-check-2026-12-10.md: 219 rows, 0 differ)
# and the fonts and look of _workspace/scale-fingering-chart-src-1209.html; writes <out>/technical-work-<level>.html (A4 source pages).
# Then: node print.js <out dir> <repo>/printables/pdf/sheets  (fits each page to one A4 sheet).
import json, os, re, subprocess, sys, html, io
import qrcode, qrcode.image.svg
ROOT, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); e = html.escape
data = json.loads(subprocess.run(['node', '-e', "eval(require('fs').readFileSync(process.argv[1],'utf8').replace('const DATA_TECHNICAL_AMEB','globalThis.D'));console.log(JSON.stringify(D))", os.path.join(ROOT, 'data_technical_ameb.js')], capture_output=True, text=True, check=True).stdout)
src = open(os.path.join(ROOT, '_workspace/scale-fingering-chart-src-1209.html')).read()
FONTS = ''.join(re.findall(r'@font-face\{[^}]*\}', src))
LEVELS = [('Prelim', 'preliminary', 'P', 'Level 1'), ('G1', 'grade-1', '1', 'Level 1'), ('G2', 'grade-2', '2', 'Level 1'), ('G3', 'grade-3', '3', 'Level 1'), ('G4', 'grade-4', '4', 'Level 1'),
          ('G5', 'grade-5', '5', 'Level 2'), ('G6', 'grade-6', '6', 'Level 2'), ('G7', 'grade-7', '7', 'Level 2'), ('G8', 'grade-8', '8', 'Level 2')]
BOW = '<svg viewBox="0 0 40 24" width="30" height="18"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2.2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2.2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
CSS = '''@page{size:A4;margin:0}
*{box-sizing:border-box}body{margin:0;font-family:Inter,sans-serif;color:#26296b;font-variant-numeric:lining-nums tabular-nums}
.pg{width:210mm;height:297mm;padding:13mm 14mm 11mm;display:flex;flex-direction:column;--r:1.6mm;--f:10pt}
.rh{display:flex;justify-content:space-between;font-size:7.5pt;font-weight:800;letter-spacing:.2em;color:#8a8cb0;padding-bottom:2mm;border-bottom:1px solid #26296b;box-shadow:0 2px 0 -1px #fff,0 3px 0 -1px #26296b}
h1{font-family:PF;font-weight:900;font-size:27pt;margin:6mm 0 1mm;line-height:1}
.sub{font-size:10pt;color:#4a4d86;margin:0 0 4mm}
.key{display:flex;gap:6mm;font-size:8.5pt;color:#4a4d86;margin-bottom:2mm} .key b{color:#26296b}
.f64{display:inline-flex;flex-direction:column;font-size:.52em;line-height:.9;vertical-align:.45em;margin:0 .05em;letter-spacing:0;color:inherit} .f64 i{font-style:normal;font-family:PF}
.body{flex:1;min-height:0;overflow:hidden}
.two .cols{column-count:2;column-gap:8mm} .cols table{break-inside:avoid} table.ex{margin-bottom:1mm}
table{width:100%;border-collapse:collapse}
tr.h th{font-family:PF;font-weight:900;font-size:calc(var(--f) + 3.5pt);text-align:left;padding:calc(var(--r) * 2.2) 0 calc(var(--r) * .6);border-bottom:1.2px solid #26296b}
tr.h th span.c{font-family:Inter;font-size:7pt;font-weight:800;letter-spacing:.14em;color:#e4572e;margin-left:2mm;vertical-align:2px}
table.ex tr.h:first-child th{padding-top:1mm} .two .cols table:first-child tr.h th{padding-top:calc(var(--r) * 2.2)}
td{font-size:var(--f);font-weight:600;padding:var(--r) 0;border-bottom:.6px dotted #b9b9d4;vertical-align:top}
td.n{width:13mm;font-size:calc(var(--f) - 2pt);font-weight:800;color:#8a8cb0;letter-spacing:.04em;padding-top:calc(var(--r) + .5mm)}
td.it b{font-weight:700} td.it .o{color:#6d6f9c;font-weight:500;margin-left:1.6mm}
td.it .pc{display:block;font-size:calc(var(--f) - 1.5pt);font-weight:500;color:#4a4d86;font-style:italic;margin-top:.4mm}
td.tk{text-align:right;white-space:nowrap;width:16mm} .tk span{display:inline-block;width:3.2mm;height:3.2mm;border:1px solid #26296b;border-radius:50%;margin-left:1mm;vertical-align:-1px}
.src{font-size:7.5pt;color:#6d6f9c;line-height:1.5;margin:3mm 0 0;padding-left:3mm;border-left:2px solid #e4572e}
.ft{display:flex;justify-content:space-between;align-items:center;gap:5mm;font-size:7.5pt;color:#8a8cb0;border-top:1px solid #cfcfe2;padding-top:2.5mm;margin-top:3mm}
.ft .l{display:flex;align-items:center;gap:2.5mm;flex:1} .ft b{color:#26296b} .ft .q{display:flex;align-items:center;gap:2mm;text-align:right} .ft .q svg{width:15mm;height:15mm}'''

def qr_svg(url):
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, border=0, box_size=10)
    b = io.BytesIO(); img.save(b); s = b.getvalue().decode()
    s = s[s.index('<svg'):]
    return re.sub(r'(<path[^>]*?)fill="[^"]*"', r'\1', s).replace('<path ', '<path fill="#26296b" ', 1)

def split(item):
    if ' - ' in item:
        a, b = item.rsplit(' - ', 1); return a, b
    return item, ''

def what(L):
    t = ' '.join(s['title'] for s in L['sections']); w = ['exercise', 'scale']
    if 'rpeggio' in t: w.append('arpeggio')
    if 'progression' in t: w.append('chord progression')
    return ', '.join(w[:-1]) + ' and ' + w[-1]

made = []
for key, slug, pre, book in LEVELS:
    L = data[key]; label = L['label']; name = 'technical-work-' + slug
    page = 'printables/technical-work-checklist-%s.html' % slug
    rows = []; blocks = []
    rows.append('<tr class="h"><th colspan="3">Technical exercises <span class="c">%d</span></th></tr>' % len(L['exercises']))
    for x in L['exercises']:
        p = x['purpose']; p = p[0].upper() + p[1:]
        rows.append('<tr><td class="n">%s</td><td class="it"><b>%s</b><span class="pc">%s</span></td><td class="tk"><span></span><span></span><span></span></td></tr>' % (e(x['code']), e(p), e(' · '.join(x['pieces']))))
    blocks.append('<table class="ex"><tbody>%s</tbody></table>' % ''.join(rows)); rows = []
    n = 0
    for sec in L['sections']:
        if rows: blocks.append('<table class="sc"><tbody>%s</tbody></table>' % ''.join(rows)); rows = []
        rows.append('<tr class="h"><th colspan="3">%s</th></tr>' % e(sec['title']).replace('I⁶₄', 'I<span class="f64"><i>6</i><i>4</i></span>'))
        for it in sec['items']:
            n += 1; a, b = split(it)
            rows.append('<tr><td class="n">%s.%d</td><td class="it"><b>%s</b>%s</td><td class="tk"><span></span><span></span><span></span></td></tr>' % (pre, n, e(a), ('<span class="o">%s</span>' % e(b)) if b else ''))
    blocks.append('<table class="sc"><tbody>%s</tbody></table>' % ''.join(rows))
    two = n > 14
    total = n
    url = 'https://thepianobutler.com/%s?from=pdf' % page
    doc = '''<!DOCTYPE html><html><head><meta charset="utf-8"><title>%(label)s technical work checklist</title><style>%(fonts)s
%(css)s</style></head><body><div class="pg">
<div class="rh"><span>THE PIANO BUTLER</span><span>TECHNICAL WORK · %(LABEL)s</span></div>
<h1>%(label)s technical work</h1>
<p class="sub">Every %(what)s set for AMEB Piano %(label)s in the 2026 syllabus: %(ne)d technical exercises and %(total)d requirements (%(pre)s.1-%(pre)s.%(total)d). Colour a circle each time one is clean.</p>
<div class="key"><span><b>○○○</b> = three clean days in a row</span><span>Exercise music: the AMEB book named below</span></div>
<div class="body%(two)s"><div class="in">%(ex)s<div class="cols">%(secs)s</div></div></div>
<p class="src">Requirements as listed in the AMEB publication <i>Piano Technical work %(book)s</i> (2018), which the AMEB Piano Syllabus 2026 names for %(label)s. Speeds, the exercise music and the full rules are in that book and the syllabus. Piano Butler is independent and is not affiliated with AMEB.</p>
<div class="ft"><span class="l">%(bow)s<span>The fingers for every scale: <b>Scales</b>, a free book, and the <b>Scale finder</b>.<br>Free at thepianobutler.com/%(page)s</span></span><span class="q">%(qr)s</span></div>
</div></body></html>''' % dict(label=e(label), LABEL=e(label.upper()), fonts=FONTS, css=CSS, ex=blocks[0], secs=''.join(blocks[1:]), two=' two' if two else '', total=total, ne=len(L['exercises']), pre=pre, book=book,
        what=what(L),
        bow=BOW, page=page, qr=qr_svg(url))
    open(os.path.join(OUT, name + '.html'), 'w').write(doc)
    made.append(dict(key=key, slug=slug, name=name, page=page, label=label, rows=total, ex=len(L['exercises']), url=url))
json.dump(made, open(os.path.join(OUT, 'made.json'), 'w'), indent=1)
print('\n'.join('%s %s rows=%d ex=%d' % (m['name'], m['page'], m['rows'], m['ex']) for m in made))
