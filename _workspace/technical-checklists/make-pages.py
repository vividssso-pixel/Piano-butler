#!/usr/bin/env python3
# One page per technical work checklist: python3 make-pages.py <repo root> <made.json>
# Same template and look as the 22 single pages (printables/scale-fingering-chart.html, made by _workspace/printables-doors/make-pages.py).
# Writes printables/technical-work-checklist-<level>.html, all noindex (held for her check).
import json, html, os, re, sys
ROOT, MADE = sys.argv[1], sys.argv[2]; e = html.escape
M = json.load(open(MADE))
tpl = open(os.path.join(ROOT, 'printables/scale-fingering-chart.html')).read()
CSS = tpl[tpl.index('<style>') + 7:tpl.index('</style>')]
BOW = '<svg viewBox="0 0 40 24" width="30" height="18" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
NOTE = re.search(r'<div class="note">.*?</div>', tpl).group(0)  # the closing note as the template has it
# D21 (her 10 Dec 23:57, claude/decisions-2026-12-10-evening.md): her name on the © line
NOTE = NOTE.replace('© 2026 Piano Butler.', '© 2026 Clara Sohyun Park · Piano Butler.', 1)
BOOK = {'Level 1': 'Piano Technical work Level 1', 'Level 2': 'Piano Technical work Level 2'}
for i, m in enumerate(M):
    lab, slug, item = m['label'], m['slug'], 'sheet-' + m['name']
    pre = 'P' if slug == 'preliminary' else slug.split('-')[1]
    book = 'Level 1' if i < 5 else 'Level 2'
    fname = os.path.basename(m['page']); url = 'https://thepianobutler.com/printables/' + fname
    title = 'AMEB %s Piano Technical Work Checklist (Free PDF)' % lab
    desc = 'Every technical exercise and numbered requirement for AMEB Piano %s (2026 syllabus) on one page, numbered %s.1-%s.%d, with circles to colour each time one is clean.' % (lab, pre, pre, m['rows'])
    img = 'img/sheets/%s-page-1.jpg' % m['name']; alt = 'AMEB %s piano technical work checklist: the free printable page' % lab
    ld = [{"@context": "https://schema.org", "@type": "LearningResource", "name": "%s technical work checklist" % lab, "description": desc, "learningResourceType": "Checklist", "isAccessibleForFree": True, "inLanguage": "en", "url": url, "image": "https://thepianobutler.com/printables/" + img, "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com/"}}]
    others = [M[j] for j in (i - 1, i + 1) if 0 <= j < len(M)]
    minis = ''.join('<a class="mini" href="%s?from=%s"><img src="img/sheets/%s.jpg" alt="%s technical work checklist: the free printable page" loading="lazy" width="606" height="858"><span>%s technical work</span></a>' % (os.path.basename(o['page']), item, o['name'], e(o['label']), e(o['label'])) for o in others)
    minis += '<a class="mini" href="scale-fingering-chart.html?from=%s"><img src="img/sheets/scale-fingering-chart.jpg" alt="Piano scale fingering chart: the free printable page" loading="lazy" width="606" height="858"><span>All 24 scales: the fingers</span></a>' % item
    minis += '<a class="mini all" href="/printables.html?from=%s">All books and sheets →</a>' % item
    doc = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- held: her own check, then her yes to open (Part B item 2, 10 Dec) -->
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="color-scheme" content="light only">
<title>%(title)s | Piano Butler</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(url)s">
<meta property="og:type" content="article"><meta property="og:url" content="%(url)s"><meta property="og:title" content="%(title)s"><meta property="og:description" content="%(desc)s"><meta property="og:image" content="https://thepianobutler.com/printables/%(img)s"><meta property="og:image:alt" content="%(alt)s"><meta property="og:site_name" content="Piano Butler"><meta name="twitter:card" content="summary_large_image">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-D232EW4QWF');</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Playfair+Display:wght@700;800;900&display=swap" rel="stylesheet">
<script type="application/ld+json">%(ld)s</script>
<style>%(css)s</style>
</head>
<body><div class="wrap">
<div class="crumb">%(bow)s<a href="/">Piano Butler</a> › <a href="/printables.html">Books &amp; Sheets</a> › %(lab)s technical work</div>
<div class="top">
  <div>
    <div class="topic">Free printable · One page</div>
    <h1>%(lab)s technical work checklist</h1>
    <p class="lead">Every technical exercise and numbered requirement (scales and more) for AMEB Piano %(lab)s on one page, in the syllabus's own order and numbers. Keep it on the piano and colour a circle each time one comes out clean.</p>
    <ul class="facts"><li>One page</li><li>A4 PDF</li><li>AMEB 2026 syllabus</li></ul>
    <a class="btn" href="pdf/sheets/%(name)s.pdf" data-pb-item="%(item)s" target="_blank" rel="noopener">Download the PDF <span aria-hidden="true">↓</span></a>
    <p class="small">Free. No sign-up. Print it at home or in the studio.</p>
    <p class="deeper">Want the fingers too? <a href="scales.html?from=%(item)s">Scales →</a> The free book of every major and minor scale, drawn on the keyboard with the fingers for both hands. Or look any scale up in the <a href="../drills.html?tool=scale-finder&amp;from=%(item)s">Scale finder →</a></p>
  </div>
  <a class="sheet" href="pdf/sheets/%(name)s.pdf" data-pb-item="%(item)s" target="_blank" rel="noopener"><img src="%(img)s" alt="%(alt)s" width="909" height="1286"></a>
</div>
<div class="sec two"><div><h2>On the page</h2><ul class="on"><li>The %(ex)d technical exercises, each with what it is for and the pieces' names</li><li>All %(rows)d numbered requirements (scales and more), %(pre)s.1 to %(pre)s.%(rows)d, grouped as the syllabus groups them</li><li>Three circles a line: colour one for each clean day</li></ul></div><div><h2>How to use it</h2><p class="tip"><b>Try this</b>Pick three lines a day and play each one slowly and cleanly. Colour a circle only when it is clean.</p><p class="exam"><b>For exams</b>The list follows the AMEB publication <i>%(bookname)s</i> (2018), which the AMEB Piano Syllabus 2026 names for %(lab)s. The speeds, the exercise music and the full rules are in that book and the syllabus.</p></div></div>
<div class="sec"><h2>More single pages</h2><div class="minis">%(minis)s</div></div>
%(note)s
</div>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
''' % dict(title=e(title), desc=e(desc), url=url, img=img, alt=e(alt), ld=json.dumps(ld, ensure_ascii=False), css=CSS, bow=BOW, lab=e(lab), name=m['name'], item=item,
           ex=m['ex'], rows=m['rows'], pre=pre, bookname=BOOK[book], minis=minis, note=NOTE)
    open(os.path.join(ROOT, 'printables', fname), 'w').write(doc)
    print(fname, len(desc))
