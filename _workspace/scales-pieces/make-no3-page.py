#!/usr/bin/env python3
# The Scales book in pieces, written as posts. ONE sample: No. 3 "Seven white keys, seven scales".
# History: built 10 Dec (1fa3fcb), to the post guideline (adbb932, 35f41b8), her name and her mistake (f209ee5).
# 11 Dec rewrite (queue claude/next-run-2026-12-11.md item 1, her 00:19 "it does not feel written by a person; too few pictures"):
#   her voice all through, in her order (her 11 Dec 00:09: fingers first -> play C major -> look at the pattern on the keys ->
#   find the next key by reading that pattern; one piece of information at a time); a picture at every step; four plain headings
#   in story order in place of the template boxes; her mistake as a lesson moment.
# Words: only claude/her-teaching-reasons.md, claude/her-lesson-notes.md and the books.
#   Facts: Scales printables/pdf/scales.pdf p. 1 (one number a week), p. 7 (right-hand rule, why F), p. 8 (left-hand rule, mirror, why B),
#   p. 9 (one hand at a time; C and D keyboards); Chords No. 4 (chords.pdf p. 11 left hand in C; p. 14 "one note always stays").
# python3 make-no3-page.py <repo root>  -> printables/scales-seven-white-keys.html (noindex, held; no card, not in the sitemap)
# The other eight numbers: one PIECE dict each, the same keys. Blocks in 'story': ('p', text) | ('fig', key) | ('tbl',) | ('mis', ...)
#   Text may use **bold**; everything else is escaped.
import json, html, os, re, sys
ROOT = sys.argv[1]; e = html.escape
tpl = open(os.path.join(ROOT, 'printables/scale-fingering-chart.html')).read()
CSS = tpl[tpl.index('<style>') + 7:tpl.index('</style>')]
NOTE = re.search(r'<div class="note">.*?</div>', tpl).group(0)

# D21 (her 10 Dec 23:57): her name on the © line and a byline on the posts. Not doubled once the footer line carries it (239dbcf apply).
AUTHOR = 'Clara Sohyun Park'
# D22 (her 11 Dec 14:44): the byline carries her name; the © line in the footer stays '© 2026 Piano Butler'
BYLINE = '<p class="byline">By ' + AUTHOR + '</p>'
BOW = '<svg viewBox="0 0 40 24" width="30" height="18" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'

# One real photo of her hand at the piano, if she sends one (queue item 1; never a stock photo). None = nothing shown.
# e.g. PHOTO = ('img/sheets/scales-seven-white-keys-her-hand.jpg', 1200, 800, 'My right hand on C, thumb on C', 'My right hand on C.')
PHOTO = None

PIECE = dict(no=3, slug='seven-white-keys', book_pages='7-10', name='Seven white keys, seven scales',
  h1='How to play the seven white-key major scales',
  title='How to Play the Seven White-Key Major Scales: Fingering for Both Hands (Free PDF)',
  desc='In each hand, six of the seven white-key major scales share one fingering; only F (right hand) and B (left hand) change. Steps for both hands, free PDF.',
  path_here=0,
  # Pictures, each cut from the book at 200 dpi (no change to the drawing). key: (file, w, h, alt, caption)
  figs={
    'rh': ('img/sheets/scales-seven-white-keys-c-right.jpg', 698, 336,
           'C major, right hand, on the piano keyboard: fingers 1 2 3 1 2 3 4 5, the thumb on C and F',
           'C major, right hand. The numbers are the fingers; the pale rings mark the thumb.'),
    'lh': ('img/sheets/scales-seven-white-keys-c-left.jpg', 696, 336,
           'C major, left hand, on the piano keyboard: fingers 5 4 3 2 1 3 2 1, the thumb on G and C',
           'C major, left hand. Coming down from the top C (right to left): 1 2 3, then 1 2 3 4 5.'),
    'd':  ('img/sheets/scales-seven-white-keys-d-right.jpg', 698, 338,
           'D major, right hand, on the piano keyboard: the thumb on D and G, finger 3 on F sharp, finger 4 on C sharp',
           'D major, right hand. The thumb on D and G; F♯ and C♯ under fingers 3 and 4.'),
    'f':  ('img/sheets/scales-seven-white-keys-why-f.jpg', 972, 316,
           'F major, right hand: thumb on F, fingers 2 3 on G A, finger 4 on B flat, then the thumb on C and 2 3 4 on D E F',
           'F major, right hand: finger 4 on B♭, the thumb on C.'),
    'b':  ('img/sheets/scales-seven-white-keys-why-b.jpg', 972, 312,
           'B major, left hand: finger 4 on B, fingers 3 2 on C sharp D sharp, the thumb on E, then 4 3 2 and the thumb on B',
           'B major, left hand: start on finger 4; the thumbs on E and B.'),
    # Chords No. 4 left hand in C, the three keyboards of the cut picture (primary-chords.jpg) one by one, so each reads on a phone.
    'i':  ('img/sheets/scales-seven-white-keys-chord-i.jpg', 570, 377, 'Left hand in C: chord I, C E G, fingers 5 3 1', ''),
    'iv': ('img/sheets/scales-seven-white-keys-chord-iv.jpg', 570, 377, 'Left hand in C: chord IV, C F A, fingers 5 2 1', ''),
    'v7': ('img/sheets/scales-seven-white-keys-chord-v7.jpg', 570, 377, 'Left hand in C: chord V7, B F G, fingers 5 2 1', ''),
  },
  numbers=[('Right hand', '1 2 3 · 1 2 3 4 5', 'C, D, E, G, A and B', 'F major: 1 2 3 4 · 1 2 3 4'),
           ('Left hand', '5 4 3 2 1 · 3 2 1', 'C, D, E, F, G and A', 'B major: 4 3 2 1 · 4 3 2 1')],
  # Opening: her own paragraph (claude/her-teaching-reasons.md, the wording shown to her 10 Dec 23:28), then one line on what follows.
  intro=['Most students learn scales one at a time, and exam students learn only the ones their grade asks for. Then they forget them. So I start everyone from the same place, exam or no exam: one rule you can see on the keyboard, played in all twelve keys. Because it is easier to remember, my students start to enjoy scales.',
         'Here are the seven major scales that start on a white key, C D E F G A B.'],
  story=[
    ('Fingers first, then C major', [
      ('p', 'I give the finger numbers first, and the student plays C major, one hand at a time as the book does.'),
      ('p', 'Right hand: thumb on C, play C D E with **1 2 3**. Then the thumb tucks under onto F, and F G A B C is **1 2 3 4 5**.'),
      ('fig', 'rh'),
      ('p', 'Left hand: finger 5 on C, play C D E F G with **5 4 3 2 1**. Then finger 3 crosses over the thumb onto A, and A B C is **3 2 1**.'),
      ('fig', 'lh'),
      ('p', 'Coming down, the left hand uses the same numbers as the right hand going up: **1 2 3**, then **1 2 3 4 5**. This is where I see one of the most common mistakes. Students play 1 2 3 4 and then 1 2 3. When I see it, I say the numbers again, and the student plays it again.'),
    ]),
    ('Then we look at the keys', [
      ('p', 'Most students take it in when the fingers come first and the rest follows one piece at a time. So only after C major do we look at the keyboard.'),
      ('p', 'In the right hand the thumb plays notes 1 and 4 of the scale. In C major that is C and F: both white keys. That pattern takes you to the next key. In D major the thumb plays D and G: both white again, with the same fingers.'),
      ('fig', 'd'),
      ('p', 'The same fingers work from C, D, E, G, A and B in the right hand, and from C, D, E, F, G and A in the left.'),
    ]),
    ('Where the pattern changes: F and B', [
      ('p', 'Reading the pattern also shows you where it breaks. In F major the 4th note is B♭, a black key, and with the usual fingers the thumb would land on it. So finger 4 plays B♭, and the thumb tucks under one note later, onto C: **1 2 3 4 · 1 2 3 4**.'),
      ('fig', 'f'),
      ('p', 'In the left hand it is B major. Its 5th note is F♯, a black key, and the usual left hand puts the thumb there. So the left hand starts on finger 4: **4 3 2 1 · 4 3 2 1**, and the thumbs land on E and B, white keys.'),
      ('fig', 'b'),
      ('p', 'The reason is the same in both hands: the thumb always looks for a white key. All seven, at a glance:'),
      ('tbl',),
    ]),
    ('After the scale: the three primary chords', [
      ('p', 'After each scale the left hand adds its three main chords. With those you can accompany almost any tune: they are the foundation of accompanying.'),
      ('p', 'In C major the left hand plays I (C E G, fingers **5 3 1**), IV (C F A, **5 2 1**) and V7 (G7 with the D left out: B F G, **5 2 1**). First I, V7, I. Then I, IV, V7, I.'),
      ('fig3', ['i', 'iv', 'v7'], 'The left hand in C, from the Chords book, No. 4. The numbers are the fingers; the pale ring is the thumb.'),
      ('p', 'One note always stays: from I to IV, finger 5 does not move; from I to V7, the thumb does not move.'),
    ]),
  ],
  # Closing, under its own heading: the book's plan (p. 1) and circle line (pp. 7-8), the Scale finder, the PDF.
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
def fig(k, lazy=True):
    f, w, h, alt, cap = P['figs'][k]
    return '<figure class="kb"><img src="%s" alt="%s" width="%d" height="%d"%s><figcaption>%s</figcaption></figure>' % (f, e(alt), w, h, ' loading="lazy"' if lazy else '', e(cap))
nums = '<table class="fg"><tbody>%s</tbody></table><p class="small">The dot shows where the thumb tucks under or a finger crosses over the thumb.</p>' % ''.join(
    '<tr><th scope="row">%s</th><td><b>%s</b><span>%s</span></td><td>%s</td></tr>' % (e(h), e(f), e(k), e(x)) for h, f, k, x in P['numbers'])
def block(b, first):
    if b[0] == 'p': return '<p class="wk">%s</p>' % t(b[1])
    if b[0] == 'fig': return fig(b[1], lazy=not first)
    if b[0] == 'tbl': return nums
    if b[0] == 'fig3': return '<figure class="kb three">%s<figcaption>%s</figcaption></figure>' % (''.join('<img src="%s" alt="%s" width="%d" height="%d" loading="lazy">' % (P['figs'][k][0], e(P['figs'][k][3]), P['figs'][k][1], P['figs'][k][2]) for k in b[1]), e(b[2]))
    raise ValueError(b)
story = []
for si, (h, blocks) in enumerate(P['story']):
    body = ''.join(block(b, si == 0 and bi < 3) for bi, b in enumerate(blocks))
    if si == 0 and PHOTO:
        body = '<figure class="kb photo"><img src="%s" alt="%s" width="%d" height="%d"><figcaption>%s</figcaption></figure>' % (PHOTO[0], e(PHOTO[3]), PHOTO[1], PHOTO[2], e(PHOTO[4])) + body
    if h.startswith('After the scale'): body += '<p class="small">%s</p>' % e(P['chords_more'])
    story.append('<div class="sec"><h2>%s</h2>%s</div>' % (e(h), body))
story = '\n'.join(story)
ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": P['h1'], "description": P['desc'], "learningResourceType": "Worksheet", "isAccessibleForFree": True, "inLanguage": "en", "url": url, "image": "https://thepianobutler.com/printables/" + img, "isPartOf": {"@type": "Book", "name": "Scales", "url": "https://thepianobutler.com/printables/scales.html"}, "author": {"@type": "Person", "name": AUTHOR}, "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com/"}}
pages = ''.join('<a class="sheet" href="pdf/sheets/%s.pdf" data-pb-item="%s" target="_blank" rel="noopener"><img src="img/sheets/%s-page-%d.jpg" alt="%s, page %d of %d" loading="lazy" width="909" height="1287"></a>' % (slug, item, slug, i, e(P['name']), i, P['npages']) for i in range(1, P['npages'] + 1))
PATH = ['One rule, seen on the keyboard', 'The scale in all twelve keys', 'The primary chords in the left hand', 'Accompanying a tune', 'The Chords book']
fits = '<p class="fits"><b>Where this fits</b> <a href="scales-to-chords-path.html?from=%s">The whole path</a>: %s</p>' % (item, ' → '.join(('<mark>%s</mark>' % e(x)) if i == P['path_here'] else e(x) for i, x in enumerate(PATH)))
nxt = '<p class="fits back"><a href="scales-to-chords-path.html?from=%s">← Back to the whole path</a></p>' % item + '<div class="nx"><span>Before: No. %d · %s <i>(coming)</i></span><span>Next: No. %d · %s <i>(coming)</i></span></div>' % (P['prev'][0], e(P['prev'][1]), P['nxt'][0], e(P['nxt'][1]))
doc = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- held: her own check, then her yes to open (Scales in nine pieces, sample No. 3, rewritten in her voice 11 Dec) -->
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
.ans p{margin:0 0 12px;font-size:18px;line-height:1.65;color:var(--navy-soft)}
table.fg{width:100%%;border-collapse:collapse;margin:6px 0 4px;font-size:16px} table.fg th,table.fg td{text-align:left;padding:10px 8px;border-top:1px solid var(--line);vertical-align:top}
table.fg th{font-size:13px;letter-spacing:.08em;text-transform:uppercase;white-space:nowrap} table.fg td b{display:block;font-size:19px;letter-spacing:.04em;color:var(--navy)} table.fg td span{font-size:14px;color:var(--navy-soft)}
figure.kb{margin:4px 0 18px;border:1px solid var(--line);border-radius:10px;padding:10px;background:#fff} figure.kb img{display:block;width:100%%;height:auto;max-width:520px;margin:0 auto} figure.kb figcaption{font-size:15px;color:var(--navy-soft);margin:10px 4px 2px;line-height:1.5}
figure.kb.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px} figure.kb.three figcaption{grid-column:1/-1} @media(max-width:520px){figure.kb.three{grid-template-columns:1fr}} figure.kb.photo img{max-width:100%%}
p.wk{font-size:17px;line-height:1.65;color:var(--navy-soft);margin:0 0 14px} p.wk b{color:var(--navy);white-space:nowrap}
.pages4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:18px} @media(max-width:760px){.pages4{grid-template-columns:repeat(2,minmax(0,1fr))}}
p.fits{font-size:15px;color:var(--navy-soft);margin:6px 0 18px;line-height:1.6} p.fits b{color:var(--navy);margin-right:4px} p.fits mark{background:#fdebe4;color:var(--navy);font-weight:700;padding:1px 4px;border-radius:4px} p.fits.back{margin:0 0 10px}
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
<div class="ans">%(intro)s</div>
%(story)s
<div class="sec"><h2>Take it with you</h2><p class="wk">%(week)s</p>
<p class="tip"><b>Hear it and check</b>The Scale finder shows any of the seven on the keyboard, with both hands’ fingers. Press Up and down to hear it, or tap through it note by note. Start with <a href="../drills.html?tool=scale-finder&amp;key=%(fk)s&amp;from=%(item)s">%(fl)s →</a></p>
<p class="wk">%(take)s</p>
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
           intro=''.join('<p>%s</p>' % t(x) for x in P['intro']), story=story, week=e(P['week']), fk=P['finder'][0], fl=e(P['finder'][1]),
           take=e(P['take']), fits=fits, slug=slug, np=P['npages'], pages=pages, nxt=nxt, note=NOTE, byline=BYLINE)
open(os.path.join(ROOT, 'printables', slug + '.html'), 'w').write(doc)
words = len(re.sub(r'<[^>]+>', ' ', doc[doc.index('<article'):doc.index('</article>')]).split())
print(slug, 'title', len(P['title']), 'desc', len(P['desc']), 'words', words, 'pictures', doc[doc.index('<article'):].count('<figure'))
