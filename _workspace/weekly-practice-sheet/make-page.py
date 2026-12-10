#!/usr/bin/env python3
# The weekly practice sheet's own page: python3 make-page.py <repo root>  -> printables/weekly-practice-sheet.html (noindex, held)
# Same template and look as the single pages (printables/scale-fingering-chart.html, _workspace/printables-doors/make-pages.py).
# Every sentence about the sheet is read off the sheet itself (_workspace/book-v3/diary-line.py, the week page); the Practice
# Diary line is the diary's own (printables/practice-diary.html: two facing pages a week, 31 pages, 12 weeks).
import json, html, os, re, sys
ROOT = sys.argv[1]; e = html.escape
tpl = open(os.path.join(ROOT, 'printables/scale-fingering-chart.html')).read()
CSS = tpl[tpl.index('<style>') + 7:tpl.index('</style>')]
NOTE = re.search(r'<div class="note">.*?</div>', tpl).group(0)
# D21 (her 10 Dec 23:57, claude/decisions-2026-12-10-evening.md): her name on the © line
NOTE = NOTE.replace('© 2026 Piano Butler.', '© 2026 Clara Sohyun Park · Piano Butler.', 1)
BOW = '<svg viewBox="0 0 40 24" width="30" height="18" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
slug, name, item = 'weekly-practice-sheet', 'weekly-practice', 'sheet-weekly-practice'
url = 'https://thepianobutler.com/printables/%s.html' % slug
title = 'Weekly Piano Practice Sheet: Free Printable PDF'
desc = 'One A4 page for a week of piano practice: pieces, scales and tasks with a box for each day, the tricky spot, notes from the teacher and a question for next lesson.'
img = 'img/sheets/%s-page-1.jpg' % name; alt = 'Weekly piano practice sheet: the free printable page'
ld = [{"@context": "https://schema.org", "@type": "LearningResource", "name": "Weekly piano practice sheet", "description": desc, "learningResourceType": "Worksheet", "isAccessibleForFree": True, "inLanguage": "en", "url": url, "image": "https://thepianobutler.com/printables/" + img, "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com/"}}]
minis = ('<a class="mini" href="practice-diary.html?from=%(i)s"><img src="img/practice-diary-cover.jpg" alt="The Practice Diary: the cover of the free printable book" loading="lazy" width="910" height="1288"><span>Practice Diary: 12 weeks</span></a>'
         '<a class="mini" href="scale-fingering-chart.html?from=%(i)s"><img src="img/sheets/scale-fingering-chart.jpg" alt="Piano scale fingering chart: the free printable page" loading="lazy" width="606" height="858"><span>All 24 scales: the fingers</span></a>'
         '<a class="mini all" href="/printables.html?from=%(i)s">All books and sheets →</a>') % {'i': item}
doc = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- held: her own check, then her yes to open (Part B item 3, 10 Dec) -->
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
<div class="crumb">%(bow)s<a href="/">Piano Butler</a> › <a href="/printables.html">Books &amp; Sheets</a> › Weekly practice sheet</div>
<div class="top">
  <div>
    <div class="topic">Free printable · One page</div>
    <h1>Weekly piano practice sheet</h1>
    <p class="lead">One page for one week of practice. At the lesson, write each piece, scale or task with what to do and the goal. At home, tick a box each day you practise the line, then print a new sheet for the next week.</p>
    <ul class="facts"><li>One page</li><li>A4 PDF</li><li>A new sheet each week</li></ul>
    <a class="btn" href="pdf/sheets/%(name)s.pdf" data-pb-item="%(item)s" target="_blank" rel="noopener">Download the PDF <span aria-hidden="true">↓</span></a>
    <p class="small">Free. No sign-up. Print it at home or in the studio.</p>
    <p class="deeper">A whole term in one book? <a href="practice-diary.html?from=%(item)s">Practice Diary →</a> Twelve weeks, two facing pages a week: the week’s list on the left, a page to draw what you learned on the right. Free to print.</p>
  </div>
  <a class="sheet" href="pdf/sheets/%(name)s.pdf" data-pb-item="%(item)s" target="_blank" rel="noopener"><img src="%(img)s" alt="%(alt)s" width="909" height="1287"></a>
</div>
<div class="sec two"><div><h2>On the page</h2><ul class="on"><li>Your name, the lesson and the next lesson</li><li>Ten lines for pieces, scales or tasks, each with what to do and a goal, and a box for every day from Monday to Sunday</li><li>A row for the minutes each day</li><li>Four boxes: Listen for, The tricky spot, From my teacher, My question for next lesson</li><li>A grown-up’s check</li></ul></div><div><h2>How to use it</h2><p class="tip"><b>Try this</b>Fill it in together at the lesson. Write the question for next lesson during the week, while you still remember it.</p><p class="exam"><b>For teachers</b>Print one for each student each week. The “From my teacher” box is yours to fill in.</p></div></div>
<div class="sec"><h2>More to print</h2><div class="minis">%(minis)s</div></div>
%(note)s
</div>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
''' % dict(title=e(title), desc=e(desc), url=url, img=img, alt=e(alt), ld=json.dumps(ld, ensure_ascii=False), css=CSS, bow=BOW, name=name, item=item, minis=minis, note=NOTE)
open(os.path.join(ROOT, 'printables', slug + '.html'), 'w').write(doc); print(slug, len(title), len(desc))
