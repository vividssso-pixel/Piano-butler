#!/usr/bin/env python3
# The Scales book in pieces, written as posts (guideline claude/post-guideline-2026-12-10.md, her 10 Dec 20:48).
# ONE sample: No. 3 "Seven white keys, seven scales" (her 10 Dec 17:14 / 20:45; revised to the guideline 10 Dec night).
# python3 make-no3-page.py <repo root>  -> printables/scales-seven-white-keys.html (noindex, held; no card, not in the sitemap)
# Facts (notes, fingers, rules) only from the book: printables/pdf/scales.pdf pp. 7-10 (No. 3), p. 1 (one number a week).
# The other eight numbers: one PIECE dict each, same shape (answer, see, steps, wrong, week, finder, take, next).
# Optional parts: 'wrong' only if the book or her notes name the mistake; 'week' only if the book has it. Leave a list empty to drop it.
import json, html, os, re, sys
ROOT = sys.argv[1]; e = html.escape
tpl = open(os.path.join(ROOT, 'printables/scale-fingering-chart.html')).read()
CSS = tpl[tpl.index('<style>') + 7:tpl.index('</style>')]
NOTE = re.search(r'<div class="note">.*?</div>', tpl).group(0)

# D21 (her 10 Dec 23:57, Director's record claude/decisions-2026-12-10-evening.md): her name on the © line and a byline on the posts.
AUTHOR = 'Clara Sohyun Park'
NOTE = NOTE.replace('© 2026 Piano Butler.', '© 2026 ' + AUTHOR + ' · Piano Butler.', 1)
BYLINE = '<p class="byline">By ' + AUTHOR + '</p>'
BYCSS = 'p.byline{margin:-4px 0 14px;font-size:15px;font-weight:600;color:var(--navy-soft)}'
BOW = '<svg viewBox="0 0 40 24" width="30" height="18" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
PIECE = dict(no=3, slug='seven-white-keys', book_pages='7-10', name='Seven white keys, seven scales',
  h1='How to play the seven white-key major scales',
  title='How to Play the Seven White-Key Major Scales: Fingering for Both Hands (Free PDF)',
  desc='In each hand, six of the seven white-key major scales share one fingering; only F (right hand) and B (left hand) change. Steps for both hands, free PDF.',
  # 2. The answer first: the rule in words, then the numbers (book p. 7 right hand, p. 8 left hand; "the thumb always looks for a white key", p. 7).
  answer=['In each hand, six of the seven white-key major scales use one set of fingers. In the right hand, the thumb tucks under after finger 3. In the left hand, finger 3 crosses over the thumb.',
          'Only two scales change: F major in the right hand and B major in the left hand. The reason is the same for both: the thumb always looks for a white key.'],
  numbers=[('Right hand', '1 2 3 · 1 2 3 4 5', 'C, D, E, G, A and B', 'F major: 1 2 3 4 · 1 2 3 4'),
           ('Left hand', '5 4 3 2 1 · 3 2 1', 'C, D, E, F, G and A', 'B major: 4 3 2 1 · 4 3 2 1')],
  # 3. See it: the C major keyboards of p. 9.
  pic='img/sheets/scales-seven-white-keys-c-major.jpg', picw=1438, pich=501,
  picalt='C major scale on the piano keyboard, left hand 5 4 3 2 1 3 2 1 and right hand 1 2 3 1 2 3 4 5',
  caption='C major, both hands, from the book. Look at the thumbs (the pale rings): the right thumb plays C and F, the left thumb plays G and C. Every thumb is on a white key.',
  # 4. Do it now: one hand at a time (p. 9), going up; fingers from pp. 7-9.
  steps=['Right hand: put your thumb on C. Play C D E with fingers 1 2 3.',
         'Tuck your thumb under onto F. Play F G A B C with fingers 1 2 3 4 5.',
         'Left hand: put finger 5 on C. Play C D E F G with fingers 5 4 3 2 1.',
         'Cross finger 3 over your thumb onto A. Play A B C with fingers 3 2 1.',
         'Play the same fingers from D, E, G and A, one hand at a time. F and B come last: F changes in the right hand, B in the left (see the next part).'],
  # 5. What usually goes wrong: what the book names (F: p. 7; B: p. 8) and her own lesson note (left hand coming down).
  wrong=[('F major, right hand.', 'With the usual fingers, the thumb would land on B♭, a black key.', 'Finger 4 plays B♭. The thumb tucks under one note later, onto C: 1 2 3 4 · 1 2 3 4.'),
         ('B major, left hand.', 'With the usual fingers, the thumb lands on F♯, a black key.', 'Start on finger 4: 4 3 2 1 · 4 3 2 1. The thumb lands on E and B, both white keys.'),
         # her lesson note (10 Dec 23:37/23:44, claude/her-lesson-notes.md): one of the most common mistakes; replaces 'Hands together feels wobbly'.
         ('Left hand, coming down.', 'Students often play 1 2 3 4 and then 1 2 3. It is 1 2 3, then 1 2 3 4 5: the same numbers as the right hand going up.', 'Say the numbers again, then play it again.')],
  # 6. A week: the book's own plan (p. 1) and circle line (pp. 7-8). No day-by-day split: the book has none.
  week=['The book’s plan is one number a week. This week, read the rule. Then play the seven scales on pages 9 and 10, one hand at a time.',
        'On page 7 or 8, colour a circle each time a scale is clean: slow, even, and without stopping.'],
  finder=('F', 'F major, the one that changes in the right hand'),
  take='The book’s pages 7-10: both rules, the “why” pictures, and all seven scales on the keyboard for each hand.',
  prev=(2, 'Every key: the chromatic scale'), nxt=(4, 'The black-key family'), npages=4,
  # 2. Where this fits (guideline rev. 22:45; her order in claude/her-teaching-reasons.md). The step this post covers is marked.
  path_here=0,
  # 4. Why I teach it this way: the draft paragraph in claude/her-teaching-reasons.md, word for word (not yet approved by her).
  why=['Most students learn scales one at a time, and exam students learn only the ones their grade asks for. Then they forget them. So I start everyone from the same place, exam or no exam: one rule you can see on the keyboard, played in all twelve keys. After each scale the left hand adds its three main chords, I, IV and V7. With those you can accompany almost any tune. It is easier to remember, and that is when my students start to enjoy scales.'],
  # 9. After the scale: the primary chords (her 22:41). Notes and fingers from the Chords book No. 4 (chords.pdf p. 11, left hand in C; the rule 'One note always stays', p. 14).
  #    The book shows the dominant as V7 (B F G, the D left out); it has no plain V. Plain text, no link while Chords is held.
  chords_key='C major',
  chords=[('I', 'Tonic', 'C E G', '5 3 1'), ('IV', 'Subdominant', 'C F A', '5 2 1'), ('V7', 'Dominant', 'B F G', '5 2 1')],
  chords_lines=['First I, V7, I. Then I, IV, V7, I.',
                'One note always stays: from I to IV, finger 5 does not move; from I to V7, the thumb does not move.',
                'Why: with these three chords you can accompany almost any tune. They are the foundation of accompanying.'],
  chords_more='The Chords book (coming) shows them in No. 4, “Three chords, one place”, and then I, IV and V7 in G and in F.')
P = PIECE; slug = 'scales-' + P['slug']; item = 'scales-no%d' % P['no']
url = 'https://thepianobutler.com/printables/%s.html' % slug
img = 'img/sheets/%s-page-3.jpg' % slug
ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": P['h1'], "description": P['desc'], "learningResourceType": "Worksheet", "isAccessibleForFree": True, "inLanguage": "en", "url": url, "image": "https://thepianobutler.com/printables/" + img, "isPartOf": {"@type": "Book", "name": "Scales", "url": "https://thepianobutler.com/printables/scales.html"}, "author": {"@type": "Person", "name": AUTHOR}, "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com/"}}
pages = ''.join('<a class="sheet" href="pdf/sheets/%s.pdf" data-pb-item="%s" target="_blank" rel="noopener"><img src="img/sheets/%s-page-%d.jpg" alt="%s, page %d of %d" loading="lazy" width="909" height="1287"></a>' % (slug, item, slug, i, e(P['name']), i, P['npages']) for i in range(1, P['npages'] + 1))
nums = ''.join('<tr><th scope="row">%s</th><td><b>%s</b><span>%s</span></td><td>%s</td></tr>' % (e(h), e(f), e(k), e(x)) for h, f, k, x in P['numbers'])
wrong = ('<div class="sec"><h2>What usually goes wrong</h2><ul class="wr">%s</ul></div>' % ''.join('<li><b>%s</b> %s <span class="fix">Fix: %s</span></li>' % (e(a), e(b), e(c)) for a, b, c in P['wrong'])) if P['wrong'] else ''
week = ('<div><h2>This week</h2>%s</div>' % ''.join('<p class="wk">%s</p>' % e(x) for x in P['week'])) if P['week'] else ''
PATH = ['One rule, seen on the keyboard', 'The scale in all twelve keys', 'The primary chords in the left hand', 'Accompanying a tune', 'The Chords book']
fits = '<p class="fits"><b>Where this fits</b> <a href="scales-to-chords-path.html?from=%s">The whole path</a>: %s</p>' % (item, ' → '.join(('<mark>%s</mark>' % e(x)) if i == P['path_here'] else e(x) for i, x in enumerate(PATH)))
why = '<div class="sec"><h2>Why I teach it this way</h2>%s</div>' % ''.join('<p class="wk">%s</p>' % e(x) for x in P['why']) if P.get('why') else ''
crd = ''.join('<tr><th scope="row">%s <span>%s</span></th><td><b>%s</b></td><td>fingers %s</td></tr>' % (e(a), e(b), e(c), e(d)) for a, b, c, d in P['chords'])
chords = ('<div class="sec"><h2>After the scale: the primary chords</h2><p class="wk">In %s, the left hand plays three chords (the numbers are the fingers):</p><table class="fg ch"><tbody>%s</tbody></table><figure class="kb"><img src="img/sheets/scales-seven-white-keys-primary-chords.jpg" alt="Left hand in C major: C E G with fingers 5 3 1, C F A with 5 2 1, B F G with 5 2 1" width="1915" height="377" loading="lazy"><figcaption>The left hand in C, from the Chords book, No. 4. The numbers are the fingers; the pale ring is the thumb.</figcaption></figure>%s<p class="small">%s</p></div>'
          % (e(P['chords_key']), crd, ''.join('<p class="wk">%s</p>' % e(x) for x in P['chords_lines']), e(P['chords_more']))) if P.get('chords') else ''
nxt = '<p class="fits back"><a href="scales-to-chords-path.html?from=%s">← Back to the whole path</a></p>' % item + '<div class="nx"><span>Before: No. %d · %s <i>(coming)</i></span><span>Next: No. %d · %s <i>(coming)</i></span></div>' % (P['prev'][0], e(P['prev'][1]), P['nxt'][0], e(P['nxt'][1]))
doc = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- held: her own check, then her yes to open (Scales in nine pieces, sample No. 3, to the post guideline of 10 Dec) -->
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
p.byline{margin:-4px 0 14px;font-size:15px;font-weight:600;color:var(--navy-soft)}
.post{max-width:760px}
.ans p{margin:0 0 10px;font-size:18px;line-height:1.6;color:var(--navy-soft)}
table.fg{width:100%%;border-collapse:collapse;margin:14px 0 4px;font-size:16px} table.fg th,table.fg td{text-align:left;padding:10px 8px;border-top:1px solid var(--line);vertical-align:top}
table.fg th{font-size:13px;letter-spacing:.08em;text-transform:uppercase;white-space:nowrap} table.fg td b{display:block;font-size:19px;letter-spacing:.04em;color:var(--navy)} table.fg td span{font-size:14px;color:var(--navy-soft)}
figure.kb{margin:0;border:1px solid var(--line);border-radius:10px;padding:10px;background:#fff} figure.kb img{display:block;width:100%%;height:auto} figure.kb figcaption{font-size:15px;color:var(--navy-soft);margin:10px 4px 2px;line-height:1.5}
ol.pr{margin:0;padding-left:24px;font-size:17px;color:var(--navy-soft)} ol.pr li{margin:10px 0;padding-left:4px}
ul.wr{margin:0;padding-left:20px;font-size:17px;color:var(--navy-soft)} ul.wr li{margin:12px 0} ul.wr b{color:var(--navy)} ul.wr .fix{display:block;margin-top:4px;color:var(--navy)}
p.wk{font-size:17px;color:var(--navy-soft);margin:0 0 8px}
.pages4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:18px} @media(max-width:760px){.pages4{grid-template-columns:repeat(2,minmax(0,1fr))}}
p.fits{font-size:15px;color:var(--navy-soft);margin:6px 0 18px;line-height:1.6} p.fits b{color:var(--navy);margin-right:4px} p.fits mark{background:#fdebe4;color:var(--navy);font-weight:700;padding:1px 4px;border-radius:4px} p.fits.back{margin:0 0 10px}
table.ch th span{display:block;font-size:12px;letter-spacing:0;text-transform:none;color:var(--navy-soft);font-weight:500}
.nx{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:15px;color:var(--navy-soft)} .nx i{font-style:normal;opacity:.7}
table.fg td b,table.fg td:last-child{white-space:nowrap}
@media(max-width:520px){table.fg tr{display:grid;grid-template-columns:1fr;border-top:1px solid var(--line);padding:8px 0} table.fg th,table.fg td{border:0;padding:3px 4px}}
</style>
</head>
<body><div class="wrap">
<div class="crumb">%(bow)s<a href="/">Piano Butler</a> › <a href="/printables.html">Books &amp; Sheets</a> › <a href="scales.html?from=%(item)s">Scales</a> › No. %(no)d</div>
<article class="post">
<div class="topic">Free · No. %(no)d of the Scales book</div>
<h1>%(h1)s</h1>
%(byline)s
%(fits)s
<div class="ans">%(answer)s</div>
<table class="fg"><tbody>%(nums)s</tbody></table>
<p class="small">The dot shows where the thumb tucks under or finger 3 crosses over.</p>
%(why)s
<div class="sec"><h2>See it</h2><figure class="kb"><img src="%(pic)s" alt="%(picalt)s" width="%(pw)d" height="%(ph)d"><figcaption>%(cap)s</figcaption></figure></div>
<div class="sec"><h2>Do it now</h2><ol class="pr">%(steps)s</ol></div>
%(wrong)s
<div class="sec">%(week)s</div>
%(chords)s
<div class="sec"><div><h2>Hear it and check</h2><p class="tip"><b>Scale finder</b>Any of the seven on the keyboard, with both hands’ fingers. Press Up and down to hear it, or tap through it note by note with both hands. Start with <a href="../drills.html?tool=scale-finder&amp;key=%(fk)s&amp;from=%(item)s">%(fl)s →</a></p></div></div>
<div class="sec"><h2>Take it with you</h2><p class="wk">%(take)s</p>
<a class="btn" href="pdf/sheets/%(slug)s.pdf" data-pb-item="%(item)s" target="_blank" rel="noopener">Download No. %(no)d, %(np)d pages <span aria-hidden="true">↓</span></a>
<p class="small">Free. No sign-up. A4 PDF.</p>
<div class="pages4">%(pages)s</div>
<p class="deeper">The whole book: <a href="scales.html?from=%(item)s">Scales →</a> Every major and minor scale, number by number, free to print.</p></div>
<div class="sec">%(nxt)s</div>
</article>
%(note)s
</div>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
''' % dict(title=e(P['title']), desc=e(P['desc']), url=url, img=img, name=e(P['name']), ld=json.dumps(ld, ensure_ascii=False), css=CSS, bow=BOW, item=item, no=P['no'], h1=e(P['h1']),
           answer=''.join('<p>%s</p>' % e(x) for x in P['answer']), nums=nums, pic=P['pic'], picalt=e(P['picalt']), pw=P['picw'], ph=P['pich'], cap=e(P['caption']),
           steps=''.join('<li>%s</li>' % e(x) for x in P['steps']), wrong=wrong, week=week, fk=P['finder'][0], fl=e(P['finder'][1]),
           take=e(P['take']), fits=fits, why=why, chords=chords, slug=slug, np=P['npages'], pages=pages, nxt=nxt, note=NOTE, byline=BYLINE)
open(os.path.join(ROOT, 'printables', slug + '.html'), 'w').write(doc)
words = len(re.sub(r'<[^>]+>', ' ', doc[doc.index('<article'):doc.index('</article>')]).split())
print(slug, 'title', len(P['title']), 'desc', len(P['desc']), 'words', words)
