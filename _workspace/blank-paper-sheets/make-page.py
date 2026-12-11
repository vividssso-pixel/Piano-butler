#!/usr/bin/env python3
# Staff and keyboard paper's own page: python3 make-page.py <repo root>  -> printables/staff-and-keyboard-paper.html (noindex, held)
# Same template and look as the single pages (printables/scale-fingering-chart.html, _workspace/printables-doors/make-pages.py).
# Made from _workspace/weekly-practice-sheet/make-page.py (11 Dec nightly run). Every sentence about the sheet is read off the sheet
# itself (make-blank.py: the 12-week diary's Draw it page); the Practice Diary line is the diary's own (printables/practice-diary.html).
import json, html, os, re, sys
ROOT = sys.argv[1]; e = html.escape
tpl = open(os.path.join(ROOT, 'printables/scale-fingering-chart.html')).read()
CSS = tpl[tpl.index('<style>') + 7:tpl.index('</style>')]
NOTE = re.search(r'<div class="note">.*?</div>', tpl).group(0)
# D22 (her 11 Dec 14:44, replaces D21): sheets people print and hand out carry '© 2026 Piano Butler' alone
BOW = '<svg viewBox="0 0 40 24" width="30" height="18" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
slug, name, item = 'staff-and-keyboard-paper', 'staff-and-keyboard-paper', 'sheet-staff-and-keyboard-paper'
url = 'https://thepianobutler.com/printables/%s.html' % slug
title = 'Staff and Keyboard Paper: Free Printable Grand Staff PDF'
desc = 'One A4 page with two grand staves, each with a piano keyboard under it. Write notes on the grand staff, then find the same notes on the keyboard below it.'
img = 'img/sheets/%s-page-1.jpg' % name; alt = 'Staff and keyboard paper: the free printable page'
ld = [{"@context": "https://schema.org", "@type": "LearningResource", "name": "Staff and keyboard paper", "description": desc, "learningResourceType": "Worksheet", "isAccessibleForFree": True, "inLanguage": "en", "url": url, "image": "https://thepianobutler.com/printables/" + img, "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com/"}}]
minis = ('<a class="mini" href="practice-diary.html?from=%(i)s"><img src="img/practice-diary-cover.jpg" alt="The Practice Diary: the cover of the free printable book" loading="lazy" width="910" height="1288"><span>Practice Diary: 12 weeks</span></a>'
         '<a class="mini" href="weekly-practice-sheet.html?from=%(i)s"><img src="img/sheets/weekly-practice.jpg" alt="Weekly piano practice sheet: the free printable page" loading="lazy" width="606" height="858"><span>Weekly practice sheet</span></a>'
         '<a class="mini all" href="/printables.html?from=%(i)s">All books and sheets →</a>') % {'i': item}
doc = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- held: her own check, then her yes to open (blank-paper sheet (a), her 11 Dec 00:33) -->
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
<div class="crumb">%(bow)s<a href="/">Piano Butler</a> › <a href="/printables.html">Books &amp; Sheets</a> › Staff and keyboard paper</div>
<div class="top">
  <div>
    <div class="topic">Free printable · One page</div>
    <h1>Staff and keyboard paper</h1>
    <p class="lead">The Practice Diary’s drawing page on its own: a grand staff with a keyboard under it, twice. Write notes on the grand staff, then find the same notes on the keyboard below it.</p>
    <ul class="facts"><li>One page</li><li>A4 PDF</li><li>Blank, to fill in</li></ul>
    <a class="btn" href="pdf/sheets/%(name)s.pdf" data-pb-item="%(item)s" target="_blank" rel="noopener">Download the PDF <span aria-hidden="true">↓</span></a>
    <p class="small">Free. No sign-up. Print it at home or in the studio.</p>
    <p class="deeper">This page faces every week in the <a href="practice-diary.html?from=%(item)s">Practice Diary →</a> Twelve weeks, two facing pages a week: the week’s list on the left, a page to draw what you learned on the right. Free to print.</p>
  </div>
  <a class="sheet" href="pdf/sheets/%(name)s.pdf" data-pb-item="%(item)s" target="_blank" rel="noopener"><img src="%(img)s" alt="%(alt)s" width="909" height="1287"></a>
</div>
<div class="sec two"><div><h2>On the page</h2><ul class="on"><li>A grand staff (treble and bass clefs), then a keyboard</li><li>A second grand staff, then a second keyboard</li></ul></div><div><h2>How to use it</h2><p>Write notes on the grand staff, then find the same notes on the keyboard below it.</p></div></div>
<div class="sec"><h2>More to print</h2><div class="minis">%(minis)s</div></div>
%(note)s
</div>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
''' % dict(title=e(title), desc=e(desc), url=url, img=img, alt=e(alt), ld=json.dumps(ld, ensure_ascii=False), css=CSS, bow=BOW, name=name, item=item, minis=minis, note=NOTE)
open(os.path.join(ROOT, 'printables', slug + '.html'), 'w').write(doc); print(slug, len(title), len(desc))
