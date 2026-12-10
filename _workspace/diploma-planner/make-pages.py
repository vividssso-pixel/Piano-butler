#!/usr/bin/env python3
# One page per diploma programme planner: python3 make-pages.py <repo root> <made.json>
# Same template and look as the single pages (printables/scale-fingering-chart.html, technical-work-checklist-*.html).
# Writes printables/diploma-programme-planner-<board>.html, all noindex (held for her check).
import json, html, os, re, sys
ROOT, MADE = sys.argv[1], sys.argv[2]; e = html.escape
M = json.load(open(MADE))
tpl = open(os.path.join(ROOT, 'printables/scale-fingering-chart.html')).read()
CSS = tpl[tpl.index('<style>') + 7:tpl.index('</style>')]
BOW = '<svg viewBox="0 0 40 24" width="30" height="18" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
NOTE = re.search(r'<div class="note">.*?</div>', tpl).group(0)
# D21 (her 10 Dec 23:57, claude/decisions-2026-12-10-evening.md): her name on the © line
NOTE = NOTE.replace('© 2026 Piano Butler.', '© 2026 Clara Sohyun Park · Piano Butler.', 1)
LISTS = {'trinity': [('ATCL', 'Trinity/Diploma/piano-repertoire_trinity_atcl.html'), ('LTCL', 'Trinity/Diploma/piano-repertoire_trinity_ltcl.html'), ('FTCL', 'Trinity/Diploma/piano-repertoire_trinity_ftcl.html')],
         'abrsm': [('LRSM', 'ABRSM/Diploma/piano-repertoire_abrsm_lrsm.html'), ('FRSM', 'ABRSM/Diploma/piano-repertoire_abrsm_frsm.html')],
         'ameb': [('CertP', 'CertP/piano-repertoire_certp.html'), ('AMusA', 'AMusA/piano-repertoire_amusa.html'), ('LMusA', 'LMusA/piano-repertoire_lmusa.html')]}
INFO = {
 'trinity': dict(lead='Plan your Trinity ATCL, LTCL or FTCL piano recital on one page: the works in playing order, each one timed, and the board\'s rules beside them (32–38, 37–43 or 42–48 minutes, without repeats).',
   on=['The three recital times: ATCL 32–38, LTCL 37–43, FTCL 42–48 minutes', 'The rules that decide a programme: at least two works, own choice and approval, repeats, copies, the written programme', 'A table for seven works with a running total, and eight checks before the exam'],
   exam='The rules follow Trinity College London\'s <i>Classical Music Performance Diplomas Syllabus</i> (online edition, March 2026). Check the current syllabus and repertoire list on Trinity\'s site before you enter.'),
 'abrsm': dict(lead='Plan your ABRSM LRSM or FRSM piano performance on one page: the pieces in playing order, each one timed, and the half from the published list kept in view (45 or 55 minutes, plus or minus 10%).',
   on=['The two performance times: LRSM 45 and FRSM 55 minutes, plus or minus 10%, worked out in minutes', 'The rules that decide a programme: the 50% from the list, own choice, balance, complete works, Unit 2', 'A table for eight pieces with a running total, and eight checks before the exam'],
   exam='The rules follow ABRSM\'s <i>Performance LRSM and FRSM Qualification Specification</i> (from 2024). Check the current specification and repertoire list on ABRSM\'s site before you enter.'),
 'ameb': dict(lead='Plan your AMEB Piano Certificate of Performance, AMusA or LMusA program on one page: the works in playing order with their lists, each timed with its gap, and the list rules beside them.',
   on=['The three program times: CertP 25–35, AMusA 25–40, LMusA 35–50 minutes, gaps included', 'The list rules (A, B, C, D), three styles or periods, repeats, memory at LMusA, scores', 'A table for eight works with a running total, and eight checks before the exam'],
   exam='The rules follow the AMEB <i>Piano Syllabus 2026</i> and its Manual of Syllabuses. Check the current syllabus on AMEB\'s site before you enter.'),
}
for i, m in enumerate(M):
    slug, name, board = m['slug'], m['name'], m['board']; item = 'sheet-' + name
    fname = os.path.basename(m['page']); url = 'https://thepianobutler.com/printables/' + fname
    dips = ', '.join(m['dips'][:-1]) + ' and ' + m['dips'][-1] if len(m['dips']) > 2 else ' and '.join(m['dips'])
    title = '%s Piano Recital Programme Planner (Free PDF)' % ' / '.join(m['dips'])
    desc = 'A free one-page planner for the %s %s piano recital programme: works in order, timings with a running total, and the board\'s rules from its own syllabus.' % (board, dips)
    img = 'img/sheets/%s-page-1.jpg' % name; alt = '%s piano programme planner for %s: the free printable page' % (board, dips)
    I = INFO[slug]
    ld = [{"@context": "https://schema.org", "@type": "LearningResource", "name": m['title'], "description": desc, "learningResourceType": "Worksheet", "isAccessibleForFree": True, "inLanguage": "en", "url": url, "image": "https://thepianobutler.com/printables/" + img, "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com/"}}]
    lists = ' · '.join('<a href="../%s?from=%s">%s →</a>' % (p, item, d) for d, p in LISTS[slug])
    others = [o for o in M if o is not m]
    minis = ''.join('<a class="mini" href="%s?from=%s"><img src="img/sheets/%s.jpg" alt="%s programme planner: the free printable page" loading="lazy" width="606" height="858"><span>%s programme planner</span></a>' % (os.path.basename(o['page']), item, o['name'], e(o['board']), e(o['board'])) for o in others)
    minis += '<a class="mini all" href="/printables.html?from=%s">All books and sheets →</a>' % item
    doc = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- held: her own check, then her yes to open (Part B item 1, 10 Dec) -->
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
<div class="crumb">%(bow)s<a href="/">Piano Butler</a> › <a href="/printables.html">Books &amp; Sheets</a> › %(board)s programme planner</div>
<div class="top">
  <div>
    <div class="topic">Free printable · One page</div>
    <h1>%(h1)s</h1>
    <p class="lead">%(lead)s</p>
    <ul class="facts"><li>One page</li><li>A4 PDF</li><li>Rules from the board's own syllabus</li></ul>
    <a class="btn" href="pdf/sheets/%(name)s.pdf" data-pb-item="%(item)s" target="_blank" rel="noopener">Download the PDF <span aria-hidden="true">↓</span></a>
    <p class="small">Free. No sign-up. Print it at home or in the studio.</p>
    <p class="deeper">Choosing the works? Every piece on the board's lists, by list: %(lists)s</p>
  </div>
  <a class="sheet" href="pdf/sheets/%(name)s.pdf" data-pb-item="%(item)s" target="_blank" rel="noopener"><img src="%(img)s" alt="%(alt)s" width="909" height="1287"></a>
</div>
<div class="sec two"><div><h2>On the page</h2><ul class="on">%(on)s</ul></div><div><h2>How to use it</h2><p class="tip"><b>Try this</b>Time each work in a full run-through, in pencil, and add the running total as you go. Change the order until it works as a whole and the total sits inside the time.</p><p class="exam"><b>For exams</b>%(exam)s</p></div></div>
<div class="sec"><h2>More single pages</h2><div class="minis">%(minis)s</div></div>
%(note)s
</div>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
''' % dict(title=e(title), desc=e(desc), url=url, img=img, alt=e(alt), ld=json.dumps(ld, ensure_ascii=False), css=CSS, bow=BOW, board=e(board), h1=e(m['title']),
           lead=e(I['lead']), name=name, item=item, lists=lists, on=''.join('<li>%s</li>' % e(x) for x in I['on']), exam=I['exam'], minis=minis, note=NOTE)
    open(os.path.join(ROOT, 'printables', fname), 'w').write(doc)
    print(fname, len(title), len(desc))
