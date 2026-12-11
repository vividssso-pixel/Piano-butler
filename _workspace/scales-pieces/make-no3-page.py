#!/usr/bin/env python3
# The Scales book in pieces, written as posts. ONE sample: No. 3 "Seven white keys, seven scales".
# History: built 10 Dec (1fa3fcb), to the post guideline (adbb932, 35f41b8), her name and her mistake (f209ee5),
#   her voice and a picture per step (917ea75, 0f26818), D22 footer (8f6e18a).
# 11 Dec 15:30 rebuild on post template B (claude/post-template-b-2026-12-11.md; her pick 14:53 "b가 더 확실히 눈에 더 띄인다",
#   after her 14:49 "잘 눈에 딱 안보이고 안읽히는데 … 딱 보자마자 읽고싶게 해야하는데"):
#   first screen = navy band (label, title, her one sentence as the pull line, one keyboard on a white card), byline under it;
#   body #26296b at 18 px, paragraphs of at most two sentences, a bold line opens each part, the pictures and captions carry
#   the notes and fingers (no strings of them in prose), steps as short numbered lists, her lesson moment in a tinted box;
#   the path, before/after and breadcrumb at the foot. Visible title her pick 14:57: "One rule for the white-key scales";
#   the searched words stay in <title> and the description.
# Words: only the previous post, claude/her-teaching-reasons.md, claude/her-lesson-notes.md and the books.
#   Facts: Scales printables/pdf/scales.pdf p. 1 (one number a week; clean = slow, even, without stopping), p. 7 (right-hand rule,
#   why F), p. 8 (left-hand rule, why B), p. 9 (one hand at a time; C and D keyboards); Chords No. 4 (chords.pdf p. 11 left hand
#   in C; p. 14 "one note always stays").
# python3 make-no3-page.py <repo root>  -> printables/scales-seven-white-keys.html (noindex, held; no card, not in the sitemap)
# Text may use **bold**; everything else is escaped.
import json, html, os, re, sys
ROOT = sys.argv[1]; e = html.escape
tpl = open(os.path.join(ROOT, 'printables/scale-fingering-chart.html')).read()
CSS = tpl[tpl.index('<style>') + 7:tpl.index('</style>')]
NOTE = re.search(r'<div class="note">.*?</div>', tpl).group(0)   # "© 2026 Piano Butler. …" (D22)
assert NOTE.startswith('<div class="note">© 2026 Piano Butler.')

AUTHOR = 'Clara Sohyun Park'
BOW = '<svg viewBox="0 0 40 24" width="30" height="18" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'

# One real photo of her hand at the piano, if she sends one (never a stock photo). None = nothing shown.
PHOTO = None

PIECE = dict(no=3, slug='seven-white-keys', name='Seven white keys, seven scales',
  label='Lesson notes · Clara Sohyun Park',
  h1='One rule for the white-key scales',
  pull='Most students learn scales one at a time. Then they forget them.',
  title='How to Play the Seven White-Key Major Scales: Fingering for Both Hands (Free PDF)',
  desc='In each hand, six of the seven white-key major scales share one fingering; only F (right hand) and B (left hand) change. Steps for both hands, free PDF.',
  path_here=0,
  # Pictures, each cut from the book at 200 dpi (no change to the drawing). key: (file, w, h, alt, caption)
  figs={
    'rh': ('img/sheets/scales-seven-white-keys-c-right.jpg', 698, 336,
           'C major, right hand, on the piano keyboard: fingers 1 2 3 1 2 3 4 5, the thumb on C and F',
           'C major, right hand. The numbers are the fingers; the thumb tucks under onto F.'),
    'lh': ('img/sheets/scales-seven-white-keys-c-left.jpg', 696, 336,
           'C major, left hand, on the piano keyboard: fingers 5 4 3 2 1 3 2 1, the thumb on G and C',
           'C major, left hand. Coming down: 1 2 3, then 1 2 3 4 5.'),
    'd':  ('img/sheets/scales-seven-white-keys-d-right.jpg', 698, 338,
           'D major, right hand, on the piano keyboard: the thumb on D and G, finger 3 on F sharp, finger 4 on C sharp',
           'D major, right hand: the thumb on D and G, both white. F♯ and C♯ fall under fingers 3 and 4.'),
    'f':  ('img/sheets/scales-seven-white-keys-why-f.jpg', 972, 316,
           'F major, right hand: thumb on F, fingers 2 3 on G A, finger 4 on B flat, then the thumb on C and 2 3 4 on D E F',
           'F major, right hand: finger 4 on B♭, the thumb on C.'),
    'b':  ('img/sheets/scales-seven-white-keys-why-b.jpg', 972, 312,
           'B major, left hand: finger 4 on B, fingers 3 2 on C sharp D sharp, the thumb on E, then 4 3 2 and the thumb on B',
           'B major, left hand: start on finger 4; the thumbs land on E and B.'),
    'i':  ('img/sheets/scales-seven-white-keys-chord-i.jpg', 570, 377, 'Left hand in C: chord I, C E G, fingers 5 3 1', ''),
    'iv': ('img/sheets/scales-seven-white-keys-chord-iv.jpg', 570, 377, 'Left hand in C: chord IV, C F A, fingers 5 2 1', ''),
    'v7': ('img/sheets/scales-seven-white-keys-chord-v7.jpg', 570, 377, 'Left hand in C: chord V7, B F G, fingers 5 2 1', ''),
  },
  hero='rh',
  # Opening under the band: her own reasons (claude/her-teaching-reasons.md), two sentences a paragraph at most.
  intro=[('key', 'So I start everyone from one rule.'),
         ('p', 'Exam students often learn only the scales their grade asks for. Exam or no exam, I start from the same place: one rule you can see on the keyboard, played in all twelve keys.'),
         ('p', 'Because it is easier to remember, my students start to enjoy scales.'),
         ('p', 'This post is about the seven major scales that start on a white key: C, D, E, F, G, A and B.')],
  story=[
    ('Fingers first, then C major', [
      ('key', 'One piece of information at a time.'),
      ('p', 'Most students take it in best when the fingers come first and the rest follows one piece at a time. So we start with C major, one hand at a time, as the book does.'),
      ('ol', ['Right hand alone: C major up and down, with the fingers in the picture at the top.',
              'Left hand alone: the same, with the fingers in the picture below.',
              'Slow and even, without stopping.']),
      ('fig', 'lh'),
      ('say', 'Left hand, coming down.', ['Students often play 1 2 3 4 and then 1 2 3. It is 1 2 3, then 1 2 3 4 5: the same numbers as the right hand going up.',
                                          'When I see it, I say the numbers again, and the student plays it again.']),
    ]),
    ('Then we look at the keys', [
      ('key', 'In the right hand, the thumb plays notes 1 and 4: both white keys.'),
      ('p', 'In C major those are C and F. That pattern takes you to the next key.'),
      ('fig', 'd'),
      ('p', 'The same fingers work for six of the seven scales in each hand. Only one scale in each hand changes.'),
    ]),
    ('Where the pattern changes: F and B', [
      ('key', 'The thumb always looks for a white key.'),
      ('p', 'In F major, the usual fingers would put the right thumb on B♭, a black key. So finger 4 takes B♭, and the thumb moves on to C.'),
      ('fig', 'f'),
      ('p', 'In the left hand it is B major: the usual fingers would put the thumb on F♯. So the left hand starts on finger 4.'),
      ('fig', 'b'),
      ('glance',),
    ]),
    ('After the scale: the primary chords', [
      ('key', 'Then the left hand adds three chords.'),
      ('p', 'With I, IV and V7 you can accompany almost any tune. They are the foundation of accompanying.'),
      ('ol', ['First I, V7, I.', 'Then I, IV, V7, I.']),
      ('fig3', ['i', 'iv', 'v7'], 'The left hand in C, from the Chords book, No. 4. V7 is G7 with the D left out.'),
      ('p', 'One note always stays. From I to IV, finger 5 does not move; from I to V7, the thumb does not move.'),
    ]),
  ],
  glance=[('Right hand', '1 2 3 · 1 2 3 4 5', 'C, D, E, G, A, B', 'F: 1 2 3 4 · 1 2 3 4'),
          ('Left hand', '5 4 3 2 1 · 3 2 1', 'C, D, E, F, G, A', 'B: 4 3 2 1 · 4 3 2 1')],
  week='The book’s plan is one number a week. Colour one circle each time a scale is clean: slow, even, and without stopping.',
  finder=('F', 'F major, the one that changes in the right hand'),
  take='The book’s pages 7-10: both rules, the “why” pictures, and all seven scales on the keyboard for each hand.',
  chords_more='The Chords book (coming) shows them in No. 4, “Three chords, one place”.',
  prev=(2, 'Every key: the chromatic scale'), nxt=(4, 'The black-key family'), npages=4)

P = PIECE; slug = 'scales-' + P['slug']; item = 'scales-no%d' % P['no']
url = 'https://thepianobutler.com/printables/%s.html' % slug
img = 'img/sheets/%s-page-3.jpg' % slug
def t(x):  # escape, then **bold**
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', e(x))
def fig(k, lazy=True, cls='kb'):
    f, w, h, alt, cap = P['figs'][k]
    return '<figure class="%s"><img src="%s" alt="%s" width="%d" height="%d"%s>%s</figure>' % (
        cls, f, e(alt), w, h, ' loading="lazy"' if lazy else '', ('<figcaption>%s</figcaption>' % e(cap)) if cap else '')
glance = ('<div class="glance"><p class="gl-h">All seven, at a glance</p>' + ''.join(
    '<p><b>%s</b> <span class="n">%s</span> for %s. <span class="x">%s</span></p>' % (e(h), e(f), e(k), e(x)) for h, f, k, x in P['glance'])
    + '<p class="gl-s">The dot shows where the thumb tucks under or a finger crosses over the thumb.</p></div>')
def block(b):
    k = b[0]
    if k == 'p': return '<p>%s</p>' % t(b[1])
    if k == 'key': return '<p class="key">%s</p>' % t(b[1])
    if k == 'fig': return fig(b[1])
    if k == 'ol': return '<ol class="do">%s</ol>' % ''.join('<li>%s</li>' % t(x) for x in b[1])
    if k == 'say': return '<aside class="say"><p class="say-h">What I see most</p><p class="key">%s</p>%s</aside>' % (t(b[1]), ''.join('<p>%s</p>' % t(x) for x in b[2]))
    if k == 'glance': return glance
    if k == 'fig3': return '<figure class="kb three">%s<figcaption>%s</figcaption></figure>' % (''.join('<img src="%s" alt="%s" width="%d" height="%d" loading="lazy">' % (P['figs'][x][0], e(P['figs'][x][3]), P['figs'][x][1], P['figs'][x][2]) for x in b[1]), e(b[2]))
    raise ValueError(b)
story = []
for si, (h, blocks) in enumerate(P['story']):
    body = ''.join(block(b) for b in blocks)
    if si == 0 and PHOTO:
        body = '<figure class="kb photo"><img src="%s" alt="%s" width="%d" height="%d"><figcaption>%s</figcaption></figure>' % (PHOTO[0], e(PHOTO[3]), PHOTO[1], PHOTO[2], e(PHOTO[4])) + body
    if h.startswith('After the scale'): body += '<p class="small">%s</p>' % e(P['chords_more'])
    story.append('<section class="part"><h2>%s</h2>%s</section>' % (e(h), body))
story = '\n'.join(story)
ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": P['h1'], "headline": P['title'], "description": P['desc'], "learningResourceType": "Worksheet", "isAccessibleForFree": True, "inLanguage": "en", "url": url, "image": "https://thepianobutler.com/printables/" + img, "isPartOf": {"@type": "Book", "name": "Scales", "url": "https://thepianobutler.com/printables/scales.html"}, "author": {"@type": "Person", "name": AUTHOR}, "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com/"}}
pages = ''.join('<a class="sheet" href="pdf/sheets/%s.pdf" data-pb-item="%s" target="_blank" rel="noopener"><img src="img/sheets/%s-page-%d.jpg" alt="%s, page %d of %d" loading="lazy" width="909" height="1287"></a>' % (slug, item, slug, i, e(P['name']), i, P['npages']) for i in range(1, P['npages'] + 1))
PATH = ['One rule, seen on the keyboard', 'The scale in all twelve keys', 'The primary chords in the left hand', 'Accompanying a tune', 'The Chords book']
fits = '<p class="fits"><b>Where this fits</b> <a href="scales-to-chords-path.html?from=%s">The whole path</a>: %s</p>' % (item, ' → '.join(('<mark>%s</mark>' % e(x)) if i == P['path_here'] else e(x) for i, x in enumerate(PATH)))
nxt = '<p class="fits back"><a href="scales-to-chords-path.html?from=%s">← Back to the whole path</a></p>' % item + '<div class="nx"><span>Before: No. %d · %s <i>(coming)</i></span><span>Next: No. %d · %s <i>(coming)</i></span></div>' % (P['prev'][0], e(P['prev'][1]), P['nxt'][0], e(P['nxt'][1]))
hf, hw, hh, halt, hcap = P['figs'][P['hero']]
doc = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- held: her own check, then her yes to open (Scales in nine pieces, sample No. 3; post template B, 11 Dec) -->
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="color-scheme" content="light only">
<meta name="theme-color" content="#1c1e4f">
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
/* Post template B (claude/post-template-b-2026-12-11.md) */
body{background:#fffefa}
.hero{background:#1c1e4f;color:#fff}
.hero-in{max-width:760px;margin:0 auto;padding:26px 22px 22px}
.hero .tag{font:800 11px/1.3 Inter,sans-serif;letter-spacing:2px;text-transform:uppercase;color:#f6b49f;margin:0 0 10px}
.hero h1{font:900 clamp(34px,5vw,46px)/1.12 'Playfair Display',Georgia,serif;color:#fff;margin:0 0 16px}
.hero .q{font:700 clamp(22px,3vw,27px)/1.3 'Playfair Display',Georgia,serif;border-left:5px solid #e4572e;padding-left:14px;color:#fff;margin:0 0 18px}
.hero .fig{background:#fff;border-radius:14px;padding:12px 12px 10px;margin:0}
.hero .fig img{display:block;width:100%%;height:auto;max-width:520px;margin:0 auto}
.hero .fig figcaption{font-size:14px;line-height:1.45;color:#26296b;margin:8px 4px 0}
.post{max-width:760px;margin:0 auto}
.post p.by{font-size:13px;color:#6d6f9c;margin:12px 0 22px;font-weight:600}
.post p{font-size:18px;line-height:1.55;color:#26296b;margin:0 0 14px}
.post p.key{font-weight:800;font-size:20px;line-height:1.4;margin:0 0 10px}
.post p.small{font-size:14px;color:#6d6f9c}
.part{margin-top:34px}
.part h2{font:900 25px/1.2 'Playfair Display',Georgia,serif;color:#26296b;margin:0 0 12px}
ol.do{list-style:none;counter-reset:d;margin:4px 0 18px;padding:0}
ol.do li{counter-increment:d;position:relative;padding:10px 0 10px 44px;border-top:1px solid #e3e3ef;font-size:18px;line-height:1.45;color:#26296b}
ol.do li:last-child{border-bottom:1px solid #e3e3ef}
ol.do li:before{content:counter(d);position:absolute;left:0;top:8px;width:30px;height:30px;border-radius:50%%;background:#26296b;color:#fff;font:800 15px/30px Inter,sans-serif;text-align:center}
figure.kb{margin:6px 0 18px;border:1px solid #e3e3ef;border-radius:14px;padding:12px;background:#fff}
figure.kb img{display:block;width:100%%;height:auto;max-width:520px;margin:0 auto}
figure.kb figcaption{font-size:15px;color:#4a4d86;margin:10px 4px 2px;line-height:1.5}
figure.kb.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px} figure.kb.three figcaption{grid-column:1/-1}
@media(max-width:520px){figure.kb.three{grid-template-columns:1fr}} figure.kb.photo img{max-width:100%%}
aside.say{background:#fdf1ec;border-radius:14px;padding:16px 18px 4px;margin:6px 0 18px}
aside.say .say-h{font:800 11px/1.3 Inter,sans-serif;letter-spacing:2px;text-transform:uppercase;color:#c0431f;margin:0 0 8px}
.glance{border-left:4px solid #e3e3ef;padding:2px 0 2px 14px;margin:4px 0 14px}
.glance p{font-size:15px;line-height:1.5;color:#4a4d86;margin:0 0 6px}
.glance .gl-h{font-weight:800;color:#26296b;margin-bottom:4px}
.glance .n{white-space:nowrap;font-weight:700;color:#26296b}
.glance .x{white-space:nowrap}
.glance .gl-s{font-size:13px;color:#6d6f9c}
.take{margin-top:40px;padding-top:22px;border-top:1.5px solid #26296b}
.take .tip{font-size:16px}
.pages4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:18px} @media(max-width:760px){.pages4{grid-template-columns:repeat(2,minmax(0,1fr))}}
.foot{margin-top:36px;padding-top:18px;border-top:1px solid #e3e3ef}
p.fits{font-size:15px;color:#4a4d86;margin:0 0 14px;line-height:1.6} p.fits b{color:#26296b;margin-right:4px} p.fits mark{background:#fdebe4;color:#26296b;font-weight:700;padding:1px 4px;border-radius:4px}
.nx{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:15px;color:#4a4d86;margin:0 0 14px} .nx i{font-style:normal;opacity:.7}
.foot .crumb{margin-top:6px}
.wrap{padding-top:0}
</style>
</head>
<body>
<header class="hero"><div class="hero-in">
<p class="tag">%(label)s</p>
<h1>%(h1)s</h1>
<p class="q">%(pull)s</p>
<figure class="fig"><img src="%(hf)s" alt="%(halt)s" width="%(hw)d" height="%(hh)d" fetchpriority="high"><figcaption>%(hcap)s</figcaption></figure>
</div></header>
<div class="wrap">
<article class="post">
<p class="by">By %(author)s · piano teacher</p>
%(intro)s
%(story)s
<section class="take"><h2>Take it with you</h2><p>%(week)s</p>
<p class="tip"><b>Hear it and check</b>The Scale finder shows any of the seven on the keyboard, with both hands’ fingers; press Up and down to hear it. Start with <a href="../drills.html?tool=scale-finder&amp;key=%(fk)s&amp;from=%(item)s">%(fl)s →</a></p>
<p>%(take)s</p>
<a class="btn" href="pdf/sheets/%(slug)s.pdf" data-pb-item="%(item)s" target="_blank" rel="noopener">Download No. %(no)d, %(np)d pages <span aria-hidden="true">↓</span></a>
<p class="small">Free. No sign-up. A4 PDF.</p>
<div class="pages4">%(pages)s</div>
<p class="deeper">The whole book: <a href="scales.html?from=%(item)s">Scales →</a> Every major and minor scale, number by number, free to print.</p></section>
<div class="foot">%(fits)s%(nxt)s
<div class="crumb">%(bow)s<a href="/">Piano Butler</a> › <a href="/printables.html">Books &amp; Sheets</a> › <a href="scales.html?from=%(item)s">Scales</a> › No. %(no)d</div></div>
</article>
%(note)s
</div>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
''' % dict(title=e(P['title']), desc=e(P['desc']), url=url, img=img, name=e(P['name']), ld=json.dumps(ld, ensure_ascii=False), css=CSS, bow=BOW, item=item, no=P['no'],
           label=e(P['label']), h1=e(P['h1']), pull=e(P['pull']), hf=hf, halt=e(halt), hw=hw, hh=hh, hcap=e(hcap), author=AUTHOR,
           intro=''.join(block(b) for b in P['intro']), story=story, week=e(P['week']), fk=P['finder'][0], fl=e(P['finder'][1]),
           take=e(P['take']), fits=fits, slug=slug, np=P['npages'], pages=pages, nxt=nxt, note=NOTE)
open(os.path.join(ROOT, 'printables', slug + '.html'), 'w').write(doc)
art = re.sub(r'<[^>]+>', ' ', doc[doc.index('<header class="hero">'):doc.index('<section class="take">')])
paras = re.findall(r'<p(?: class="key")?>(.*?)</p>', doc[doc.index('<article'):doc.index('<section class="take">')])
longest = max(len(re.findall(r'[.!?](?:\s|$)', re.sub(r'<[^>]+>', '', p))) for p in paras)
print(slug, 'title', len(P['title']), 'desc', len(P['desc']), 'words before Take it', len(art.split()), 'pictures', doc.count('<figure'), 'max sentences/para', longest)
