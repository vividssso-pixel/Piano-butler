#!/usr/bin/env python3
# The front post of the series: "the whole path" (guideline claude/post-guideline-2026-12-10.md rev. 22:45; her order and
# reasons in claude/her-teaching-reasons.md). Held: noindex, no card, not in the sitemap. Title is a working title (her open question).
# python3 make-path-page.py <repo root> -> printables/scales-to-chords-path.html
# Facts only from the books (printables/pdf/scales.pdf p. 1 and Nos. 3-5; chords.pdf p. 1 and No. 4) and her words (her-teaching-reasons.md).
import html, os, re, sys, json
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
item = 'scales-path'; slug = 'scales-to-chords-path'
url = 'https://thepianobutler.com/printables/%s.html' % slug
TITLE = 'How to Learn Piano Scales and Chords: the Whole Path, Step by Step'
DESC = 'One rule you can see on the keyboard, then all twelve keys, then the primary chords in the left hand: piano scales and chords as one path, with free books.'
H1 = 'Scales and chords: the whole path'
INTRO = ['Scales are often learned one at a time. This page shows the whole path in order, so you can see where each piece belongs.']
WHY = 'Most students learn scales one at a time, and exam students learn only the ones their grade asks for. Then they forget them. So I start everyone from the same place, exam or no exam: one rule you can see on the keyboard, played in all twelve keys. After each scale the left hand adds its three main chords, I, IV and V7. With those you can accompany almost any tune. It is easier to remember, and that is when my students start to enjoy scales.'
# (name, paragraph, link (href, text) or None, status)
STEPS = [
 ('One rule, seen on the keyboard',
  # Step 1 per her 11 Dec 00:09 (claude/her-lesson-notes.md): fingers first; after C major the student looks at the pattern on the keys;
  # that pattern carries them to the next key. The pattern only in the Scales book's own words (p. 7: 1 2 3 · 1 2 3 4 5, the thumb tucks
  # under after finger 3; "Everywhere else the thumb plays notes 1 and 4. In D major that is D and G: both white."; p. 9: one hand at a time).
  'Fingers first. Play C major with the book’s numbers, one hand at a time: in the right hand 1 2 3 · 1 2 3 4 5, the thumb tucking under after finger 3. Then look at the keys you played. In the right hand the thumb plays notes 1 and 4, both white keys. That pattern carries you to the next key: in D major the thumb plays D and G, both white. In each hand, six of the seven white-key major scales use one set of fingers. Only F major in the right hand and B major in the left hand change, because the thumb always looks for a white key. One rule, seven scales.',
  ('scales-seven-white-keys.html?from=' + item, 'Read it: Seven white keys, seven scales →'), None),
 ('The scale in all twelve keys',
  'Then the black-key scales, and all twelve in a row. The free Scales book takes them number by number: No. 4, The black-key family, and No. 5, Twelve in a row, then the minor scales.',
  ('scales.html?from=' + item, 'The free Scales book →'), None),
 ('The primary chords in the left hand',
  'After each scale, in the same key, the left hand plays three chords: I, IV and V7. In C major: C E G, C F A and B F G. First I, V7, I; then I, IV, V7, I. One note always stays, so the hand hardly moves.',
  None, 'A post on this step is coming.'),
 ('Accompanying a tune',
  'With the primary chords you can accompany almost any tune: they are the foundation of accompanying. A whole piece is not needed. A very short tune, taken round the twelve keys, makes changing key mean something.',
  None, 'Coming.'),
 ('The Chords book',
  'Then chords for their own sake, in twelve numbers: two kinds of third, the chord hidden in the scale, major and minor, three chords in one place, the chord that grows legs, the diminished and augmented chords, four chords on one note, the sevenths, and a chord on every note.',
  None, 'The free Chords book is coming.'),
]
ld = {"@context": "https://schema.org", "@type": "Article", "headline": H1, "description": DESC, "inLanguage": "en", "url": url, "isAccessibleForFree": True, "author": {"@type": "Person", "name": AUTHOR}, "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com/"}}
steps = ''.join('<li><h3>%s</h3><p>%s</p>%s</li>' % (e(n), e(p), ('<p class="go"><a href="%s">%s</a></p>' % (e(l[0]), e(l[1]))) if l else '<p class="soon">%s</p>' % e(s)) for n, p, l, s in STEPS)
doc = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- held: draft of the front post "the whole path" (Director, 10 Dec 22:45); her check, then her yes to open -->
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="color-scheme" content="light only">
<title>%(title)s | Piano Butler</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(url)s">
<meta property="og:type" content="article"><meta property="og:url" content="%(url)s"><meta property="og:title" content="%(title)s"><meta property="og:description" content="%(desc)s"><meta property="og:site_name" content="Piano Butler"><meta name="twitter:card" content="summary">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-D232EW4QWF');</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Playfair+Display:wght@700;800;900&display=swap" rel="stylesheet">
<script type="application/ld+json">%(ld)s</script>
<style>%(css)s
p.byline{margin:-4px 0 14px;font-size:15px;font-weight:600;color:var(--navy-soft)}
.post{max-width:760px}
.ans p{margin:0 0 10px;font-size:18px;line-height:1.6;color:var(--navy-soft)}
p.wk{font-size:17px;color:var(--navy-soft);margin:0 0 8px}
ol.path{list-style:none;counter-reset:st;margin:0;padding:0}
ol.path li{counter-increment:st;position:relative;padding:4px 0 18px 52px;border-left:2px solid var(--line);margin-left:17px}
ol.path li:last-child{border-left-color:transparent}
ol.path li:before{content:counter(st);position:absolute;left:-18px;top:0;width:34px;height:34px;border-radius:50%%;background:#fff;border:2px solid #e4572e;color:#e4572e;font:800 16px/30px Inter,system-ui,sans-serif;text-align:center}
ol.path h3{margin:4px 0 6px;font-size:19px;color:var(--navy)} ol.path p{margin:0 0 6px;font-size:17px;line-height:1.55;color:var(--navy-soft)}
ol.path p.soon{font-size:14px;color:var(--navy-soft);opacity:.75} ol.path p.go a{font-weight:700}
</style>
</head>
<body><div class="wrap">
<div class="crumb">%(bow)s<a href="/">Piano Butler</a> › <a href="/printables.html">Books &amp; Sheets</a> › The whole path</div>
<article class="post">
<div class="topic">Free · Scales and chords</div>
<h1>%(h1)s</h1>
%(byline)s
<div class="ans">%(intro)s</div>
<div class="sec"><h2>The path, step by step</h2><ol class="path">%(steps)s</ol></div>
<div class="sec"><h2>Why I teach it this way</h2><p class="wk">%(why)s</p></div>
</article>
%(note)s
</div>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
''' % dict(title=e(TITLE), desc=e(DESC), url=url, ld=json.dumps(ld, ensure_ascii=False), css=CSS, bow=BOW, h1=e(H1),
           intro=''.join('<p>%s</p>' % e(x) for x in INTRO), steps=steps, why=e(WHY), note=NOTE, byline=BYLINE)
open(os.path.join(ROOT, 'printables', slug + '.html'), 'w').write(doc)
print(slug, 'title', len(TITLE), 'desc', len(DESC), 'words', len(re.sub(r'<[^>]+>', ' ', doc[doc.index('<article'):doc.index('</article>')]).split()))
