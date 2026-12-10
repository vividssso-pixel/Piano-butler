#!/usr/bin/env python3
# The Scales book in pieces, ONE sample: No. 3 "Seven white keys, seven scales" (her 10 Dec 17:14 / 20:45, relayed by the Director room).
# python3 make-no3-page.py <repo root>  -> printables/scales-seven-white-keys.html (noindex, held; no card, not in the sitemap)
# Nothing new is written: the rule, the practice lines and the pictures are the book's own (printables/pdf/scales.pdf pp. 7-10).
# Same template family as the single pages (printables/scale-fingering-chart.html, _workspace/printables-doors/make-pages.py),
# so the other eight numbers can be made the same way after her OK (one dict per number: PIECE below).
import json, html, os, re, sys
ROOT = sys.argv[1]; e = html.escape
tpl = open(os.path.join(ROOT, 'printables/scale-fingering-chart.html')).read()
CSS = tpl[tpl.index('<style>') + 7:tpl.index('</style>')]
NOTE = re.search(r'<div class="note">.*?</div>', tpl).group(0)
BOW = '<svg viewBox="0 0 40 24" width="30" height="18" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
PIECE = dict(no=3, slug='seven-white-keys', book_pages='7-10', name='Seven white keys, seven scales',
  h1='How to play the seven white-key major scales',
  title='How to Play the Seven White-Key Major Scales: Fingering for Both Hands (Free PDF)',
  desc='The fingering for the major scales on C, D, E, F, G, A and B, both hands, on keyboard pictures: one rule, two exceptions (F and B). Free, from the Scales book.',
  rule=['<b>Right hand: 1 2 3 · 1 2 3 4 5</b> for C, D, E, G, A and B. The thumb tucks under after finger 3. <b>F major</b> is the one that changes: 1 2 3 4 · 1 2 3 4.',
        '<b>Left hand: 5 4 3 2 1 · 3 2 1</b> for C, D, E, F, G and A. From the top it reads 1 2 3 · 1 2 3 4 5: the right hand in a mirror. <b>B major</b> is the one that changes: 4 3 2 1 · 4 3 2 1.',
        'Why: the thumb always looks for a white key.'],
  pic='img/sheets/scales-seven-white-keys-c-major.jpg', picw=1438, pich=501, picalt='C major scale on the piano keyboard, left hand 5 4 3 2 1 3 2 1 and right hand 1 2 3 1 2 3 4 5',
  practise=['Play a major scale from every white key, C D E F G A B, one hand at a time.',
            'Hands together: practise the join alone: notes 3 4 5 of the scale, both hands, five times. Then the whole scale.',
            'One circle each time a scale is clean: slow, even, and without stopping.'],
  finder=('F', 'F major, the one that changes in the right hand'), npages=4)
P = PIECE; slug = 'scales-' + P['slug']; item = 'scales-no%d' % P['no']
url = 'https://thepianobutler.com/printables/%s.html' % slug
img = 'img/sheets/%s-page-3.jpg' % slug
ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": P['h1'], "description": P['desc'], "learningResourceType": "Worksheet", "isAccessibleForFree": True, "inLanguage": "en", "url": url, "image": "https://thepianobutler.com/printables/" + img, "isPartOf": {"@type": "Book", "name": "Scales", "url": "https://thepianobutler.com/printables/scales.html"}, "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com/"}}
pages = ''.join('<a class="sheet" href="pdf/sheets/%s.pdf" data-pb-item="%s" target="_blank" rel="noopener"><img src="img/sheets/%s-page-%d.jpg" alt="%s, page %d of %d" loading="lazy" width="909" height="1287"></a>' % (slug, item, slug, i, e(P['name']), i, P['npages']) for i in range(1, P['npages'] + 1))
doc = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- held: her own check, then her yes to open (Scales in nine pieces, sample No. 3, 10 Dec) -->
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="color-scheme" content="light only">
<title>%(title)s | Piano Butler</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(url)s">
<meta property="og:type" content="article"><meta property="og:url" content="%(url)s"><meta property="og:title" content="%(title)s"><meta property="og:description" content="%(desc)s"><meta property="og:image" content="https://thepianobutler.com/printables/%(img)s"><meta property="og:image:alt" content="%(name)s: the keyboard page of the free PDF"><meta property="og:site_name" content="Piano Butler"><meta name="twitter:card" content="summary_large_image">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-D232EW4QWF');</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Playfair+Display:wght@700;800;900&display=swap" rel="stylesheet">
<script type="application/ld+json">%(ld)s</script>
<style>%(css)s
.rule p{margin:0 0 8px;font-size:17px;color:var(--navy-soft)} .rule b{color:var(--navy)}
.kb{display:block;margin:18px 0 0;border:1px solid var(--line);border-radius:10px;padding:10px;background:#fff} .kb img{display:block;width:100%%;height:auto}
ol.pr{margin:0;padding-left:22px;font-size:17px;color:var(--navy-soft)} ol.pr li{margin:8px 0}
.pages4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px} @media(max-width:760px){.pages4{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style>
</head>
<body><div class="wrap">
<div class="crumb">%(bow)s<a href="/">Piano Butler</a> › <a href="/printables.html">Books &amp; Sheets</a> › <a href="scales.html?from=%(item)s">Scales</a> › No. %(no)d</div>
<div class="top">
  <div>
    <div class="topic">Free · No. %(no)d of the Scales book</div>
    <h1>%(h1)s</h1>
    <div class="rule">%(rule)s</div>
    <ul class="facts"><li>%(np)d pages</li><li>A4 PDF</li><li>Both hands</li></ul>
    <a class="btn" href="pdf/sheets/%(slug)s.pdf" data-pb-item="%(item)s" target="_blank" rel="noopener">Download No. %(no)d <span aria-hidden="true">↓</span></a>
    <p class="small">Free. No sign-up. The book's pages %(bp)s, on their own.</p>
  </div>
  <div><a class="kb" href="pdf/sheets/%(slug)s.pdf" data-pb-item="%(item)s" target="_blank" rel="noopener"><img src="%(pic)s" alt="%(picalt)s" width="%(pw)d" height="%(ph)d"></a></div>
</div>
<div class="sec two"><div><h2>Practise it like this</h2><ol class="pr">%(pr)s</ol></div><div><h2>Use it now</h2><p class="tip"><b>Scale finder</b>Any of the seven on the keyboard, with both hands' fingers: start with <a href="../drills.html?tool=scale-finder&amp;key=%(fk)s&amp;from=%(item)s">%(fl)s →</a></p><p class="deeper">The whole book: <a href="scales.html?from=%(item)s">Scales →</a> Every major and minor scale, number by number, free to print.</p></div></div>
<div class="sec"><h2>The %(np)d pages</h2><div class="pages4">%(pages)s</div></div>
%(note)s
</div>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
''' % dict(title=e(P['title']), desc=e(P['desc']), url=url, img=img, name=e(P['name']), ld=json.dumps(ld, ensure_ascii=False), css=CSS, bow=BOW, item=item, no=P['no'], h1=e(P['h1']),
           rule=''.join('<p>%s</p>' % r for r in P['rule']), np=P['npages'], slug=slug, bp=P['book_pages'], pic=P['pic'], picalt=e(P['picalt']), pw=P['picw'], ph=P['pich'],
           pr=''.join('<li>%s</li>' % e(x) for x in P['practise']), fk=P['finder'][0], fl=e(P['finder'][1]), pages=pages, note=NOTE)
open(os.path.join(ROOT, 'printables', slug + '.html'), 'w').write(doc); print(slug, len(P['title']), len(P['desc']))
