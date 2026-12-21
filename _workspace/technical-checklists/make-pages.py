#!/usr/bin/env python3
# One page per technical work checklist: python3 make-pages.py <repo root> <made.json>
# Same template and look as the 22 single pages (printables/scale-fingering-chart.html, made by _workspace/printables-doors/make-pages.py).
# Writes printables/technical-work-checklist-<level>.html, all noindex (held for her check).
# 21 Dec 2026 (her 22:04-22:06): no exercise code, title or purpose line; the text says the exercises are written in, that the list is the
# Comprehensive syllabus and that Piano for Leisure has a smaller selection (the blank sheet). Plus the blank sheet's page.
# The PDF links open the site's viewer (printables/view.html), as d549cdb made them on 15 Dec.
import json, html, os, re, sys
ROOT, MADE = sys.argv[1], sys.argv[2]; e = html.escape
M = json.load(open(MADE)); BL = [m for m in M if m.get('blank')][0]; M = [m for m in M if not m.get('blank')]
tpl = open(os.path.join(ROOT, 'printables/scale-fingering-chart.html')).read()
CSS = tpl[tpl.index('<style>') + 7:tpl.index('</style>')]
BOW = '<svg viewBox="0 0 40 24" width="30" height="18" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
NOTE = re.search(r'<div class="note">.*?</div>', tpl).group(0)  # the closing note as the template has it
# D22 (her 11 Dec 14:44, replaces D21): sheets people print and hand out carry '© 2026 Piano Butler' alone
BOOK = {'Level 1': 'Piano Technical work Level 1', 'Level 2': 'Piano Technical work Level 2'}
BLANK_MINI = '<a class="mini" href="technical-work-checklist-blank.html?from=%s"><img src="img/sheets/technical-work-blank.jpg" alt="Blank technical work checklist to write in: the free printable page" loading="lazy" width="606" height="858"><span>Technical work: write your own</span></a>'
for i, m in enumerate(M):
    lab, slug, item = m['label'], m['slug'], 'sheet-' + m['name']
    pre = 'P' if slug == 'preliminary' else slug.split('-')[1]
    book = 'Level 1' if i < 5 else 'Level 2'
    fname = os.path.basename(m['page']); url = 'https://thepianobutler.com/printables/' + fname
    title = 'AMEB %s Piano Technical Work Checklist (Free PDF)' % lab
    desc = 'The %s for AMEB Piano %s (2026 syllabus) on one page, numbered %s.1-%s.%d, with lines to write in your technical exercises and tick circles.' % (m['what'], lab, pre, pre, m['rows'])
    img = 'img/sheets/%s-page-1.jpg' % m['name']; alt = 'AMEB %s piano technical work checklist: the free printable page' % lab
    ld = [{"@context": "https://schema.org", "@type": "LearningResource", "name": "%s technical work checklist" % lab, "description": desc, "learningResourceType": "Checklist", "isAccessibleForFree": True, "inLanguage": "en", "url": url, "image": "https://thepianobutler.com/printables/" + img, "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com/"}}]
    others = [M[j] for j in (i - 1, i + 1) if 0 <= j < len(M)]
    minis = ''.join('<a class="mini" href="%s?from=%s"><img src="img/sheets/%s.jpg" alt="%s technical work checklist: the free printable page" loading="lazy" width="606" height="858"><span>%s technical work</span></a>' % (os.path.basename(o['page']), item, o['name'], e(o['label']), e(o['label'])) for o in others)
    minis += BLANK_MINI % item
    if len(others) < 2: minis += '<a class="mini" href="scale-fingering-chart.html?from=%s"><img src="img/sheets/scale-fingering-chart.jpg" alt="Piano scale fingering chart: the free printable page" loading="lazy" width="606" height="858"><span>All 24 scales: the fingers</span></a>' % item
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
    <p class="lead">The numbered requirements (%(what)s) for AMEB Piano %(lab)s on one page, in the syllabus's own order and numbers, with lines to write in your technical exercises. Keep it on the piano.</p>
    <p class="lead">It lists the Comprehensive syllabus. Piano for Leisure candidates prepare a smaller selection: <a href="technical-work-checklist-blank.html?from=%(item)s">write your own list →</a></p>
    <ul class="facts"><li>One page</li><li>A4 PDF</li><li>AMEB 2026 syllabus</li></ul>
    <a class="btn" href="view.html?f=sheets/%(name)s.pdf&amp;from=%(page)s" data-pb-view="%(item)s">Download the PDF <span aria-hidden="true">↓</span></a>
    <p class="deeper">Want the fingers too? <a href="scales.html?from=%(item)s">Scales →</a> The free book of every major and minor scale, drawn on the keyboard with the fingers for both hands. Or look any scale up in the <a href="../drills.html?tool=scale-finder&amp;from=%(item)s">Scale finder →</a></p>
  </div>
  <a class="sheet" href="view.html?f=sheets/%(name)s.pdf&amp;from=%(page)s" data-pb-view="%(item)s"><img src="%(img)s" alt="%(alt)s" width="909" height="1286"></a>
</div>
<div class="sec two"><div><h2>On the page</h2><ul class="on"><li>Lines to write in your technical exercises</li><li>All %(rows)d numbered requirements (%(what)s), %(pre)s.1 to %(pre)s.%(rows)d, grouped as the syllabus groups them</li><li>Three tick circles a line</li></ul></div><div><h2>Where the list comes from</h2><p class="exam"><b>For exams</b>The list follows the AMEB publication <i>%(bookname)s</i> (2018), which the AMEB Piano Syllabus 2026 names for %(lab)s. The speeds, the exercise music and the full rules are in that book and the syllabus.</p></div></div>
<div class="sec"><h2>More single pages</h2><div class="minis">%(minis)s</div></div>
%(note)s
</div>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
''' % dict(title=e(title), desc=e(desc), url=url, img=img, alt=e(alt), ld=json.dumps(ld, ensure_ascii=False), css=CSS, bow=BOW, lab=e(lab), name=m['name'], item=item,
           ex=m['ex'], rows=m['rows'], pre=pre, what=e(m['what']), page=fname[:-5], bookname=BOOK[book], minis=minis, note=NOTE)
    open(os.path.join(ROOT, 'printables', fname), 'w').write(doc)
    print(fname, len(desc))

# ---- the blank sheet's page (her 21 Dec 22:04-22:06): same template, no exam content on the sheet ----
m = BL; item = 'sheet-' + m['name']; fname = os.path.basename(m['page']); url = 'https://thepianobutler.com/printables/' + fname
title = 'Technical Work Checklist: Write Your Own (Free PDF)'
desc = ('A blank technical work checklist on one page: write in your technical exercises, scales, arpeggios and more, with three tick circles a line. '
        'For Piano for Leisure, any exam board or a teacher\u2019s own list.')
img = 'img/sheets/%s-page-1.jpg' % m['name']; alt = 'Blank technical work checklist to write in: the free printable page'
ld = [{"@context": "https://schema.org", "@type": "LearningResource", "name": "Technical work checklist: write your own", "description": desc, "learningResourceType": "Checklist",
       "isAccessibleForFree": True, "inLanguage": "en", "url": url, "image": "https://thepianobutler.com/printables/" + img,
       "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com/"}}]
minis = ''.join('<a class="mini" href="%s?from=%s"><img src="img/sheets/%s.jpg" alt="%s technical work checklist: the free printable page" loading="lazy" width="606" height="858"><span>%s technical work</span></a>'
                % (os.path.basename(o['page']), item, o['name'], e(o['label']), e(o['label'])) for o in (M[0], M[-1]))
minis += ('<a class="mini" href="scale-fingering-chart.html?from=%s"><img src="img/sheets/scale-fingering-chart.jpg" alt="Piano scale fingering chart: the free printable page" '
          'loading="lazy" width="606" height="858"><span>All 24 scales: the fingers</span></a>' % item)
minis += '<a class="mini all" href="/printables.html?from=%s">All books and sheets \u2192</a>' % item
page_html = open(os.path.join(ROOT, 'printables', os.path.basename(M[0]['page'])), encoding='utf-8').read()   # the Preliminary page just written: same head and CSS
head = page_html.split('<body>', 1)[0]
head = re.sub(r'<title>.*?</title>', lambda _: '<title>%s | Piano Butler</title>' % e(title), head)
head = re.sub(r'<meta name="description" content="[^"]*">', lambda _: '<meta name="description" content="%s">' % e(desc), head)
head = re.sub(r'<link rel="canonical" href="[^"]*">', lambda _: '<link rel="canonical" href="%s">' % url, head)
head = re.sub(r'<meta property="og:type".*?<meta property="og:site_name" content="Piano Butler">', lambda _: (
    '<meta property="og:type" content="article"><meta property="og:url" content="%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
    '<meta property="og:image" content="https://thepianobutler.com/printables/%s"><meta property="og:image:alt" content="%s"><meta property="og:site_name" content="Piano Butler">'
    % (url, e(title), e(desc), img, e(alt))), head)
head = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>', lambda _: '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False), head)
assert head.count(url) >= 2 and e(title) in head and 'preliminary' not in head.split('<style>')[0], 'head not swapped'
body = ('<body><div class="wrap">\n'
 '<div class="crumb">' + BOW + '<a href="/">Piano Butler</a> \u203a <a href="/printables.html">Books &amp; Sheets</a> \u203a Technical work: write your own</div>\n'
 '<div class="top">\n  <div>\n    <div class="topic">Free printable \u00b7 One page</div>\n'
 '    <h1>Technical work checklist: write your own</h1>\n'
 '    <p class="lead">A blank checklist to write in: a line for the grade or exam, then technical exercises, scales, arpeggios and anything else, with three tick circles a line. '
 'It suits AMEB Piano for Leisure, any exam board, or a teacher\u2019s own list.</p>\n'
 '    <ul class="facts"><li>One page</li><li>A4 PDF</li><li>Write in your own</li></ul>\n'
 '    <a class="btn" href="view.html?f=sheets/%(name)s.pdf&amp;from=%(page)s" data-pb-view="%(item)s">Download the PDF <span aria-hidden="true">\u2193</span></a>\n'
 '    <p class="deeper">Want the fingers too? <a href="scales.html?from=%(item)s">Scales \u2192</a> The free book of every major and minor scale, drawn on the keyboard with the fingers for both hands. '
 'Or look any scale up in the <a href="../drills.html?tool=scale-finder&amp;from=%(item)s">Scale finder \u2192</a></p>\n  </div>\n'
 '  <a class="sheet" href="view.html?f=sheets/%(name)s.pdf&amp;from=%(page)s" data-pb-view="%(item)s"><img src="%(img)s" alt="%(alt)s" width="909" height="1286"></a>\n</div>\n'
 '<div class="sec two"><div><h2>On the page</h2><ul class="on"><li>A line for the grade or exam</li><li>Lines for technical exercises (%(ex)d), scales (%(sc)d), arpeggios (%(ar)d) and anything else (%(ot)d)</li>'
 '<li>Three tick circles a line</li></ul></div><div><h2>Which list to write in</h2><p class="exam"><b>For exams</b>For AMEB Comprehensive Piano, the graded checklists (Preliminary to Grade 8) '
 'already list every numbered scale and arpeggio. Piano for Leisure candidates prepare a smaller selection: write in what your syllabus sets, or what your teacher asks for.</p></div></div>\n'
 '<div class="sec"><h2>More single pages</h2><div class="minis">%(minis)s</div></div>\n%(note)s\n</div>\n'
 '<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>\n') % dict(
    name=m['name'], page=fname[:-5], item=item, img=img, alt=e(alt), ex=m['ex'], sc=m['sc'], ar=m['ar'], ot=m['ot'], minis=minis, note=NOTE)
open(os.path.join(ROOT, 'printables', fname), 'w', encoding='utf-8').write(head + body)
print(fname, len(desc))
