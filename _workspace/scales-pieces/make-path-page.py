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
# D22 (her 11 Dec 14:44): the byline carries her name; the © line in the footer stays '© 2026 Piano Butler'
BYLINE = '<p class="byline">By ' + AUTHOR + '</p>'
BYCSS = 'p.byline{margin:-4px 0 14px;font-size:15px;font-weight:600;color:var(--navy-soft)}'
BOW = '<svg viewBox="0 0 40 24" width="30" height="18" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
item = 'scales-path'; slug = 'scales-to-chords-path'
url = 'https://thepianobutler.com/printables/%s.html' % slug
TITLE = 'How to Learn Piano Scales and Chords: the Whole Path, Step by Step'
DESC = 'One rule you can see on the keyboard, then all twelve keys, then the primary chords in the left hand: piano scales and chords as one path, with free books.'
H1 = 'Scales and chords: the whole path'
# 11 Dec rewrite (queue claude/next-run-2026-12-11.md item 2): her voice and a picture per step, like the No. 3 post (917ea75).
# Order of steps approved by her (11 Dec 00:21). Words only from her-teaching-reasons.md, her-lesson-notes.md and the books.
# Her opening paragraph first (with the No. 3 reviewer's fix: "Because it is easier to remember", her 왜냐면).
INTRO = ['Most students learn scales one at a time, and exam students learn only the ones their grade asks for. Then they forget them. So I start everyone from the same place, exam or no exam: one rule you can see on the keyboard, played in all twelve keys. After each scale the left hand adds its three main chords, I, IV and V7. With those you can accompany almost any tune. Because it is easier to remember, my students start to enjoy scales.',
         'Here is the whole path, step by step.']
WHY = ''
FIG = {
 # (file, w, h, alt, caption); each cut from the books unchanged
 'c':   ('img/sheets/scales-seven-white-keys-c-right.jpg', 698, 336, 'C major, right hand, on the piano keyboard: fingers 1 2 3 1 2 3 4 5, the thumb on C and F',
         'C major, right hand, from the Scales book (No. 3). The pale rings mark the thumb: C and F, both white.'),
 'fam': None,  # the three families, three boxes cut one by one so each reads on a phone (below)
 'ch':  None,  # the three left-hand chords, shown as three keyboards (below)
 'th':  ('img/sheets/scales-path-two-thirds.jpg', 1395, 420, 'C major chord C E G: a major third then a minor third; C minor chord C E flat G: a minor third then a major third',
         'From the Chords book, No. 1: two thirds, one on top of the other.'),
}
FAM3 = [('img/sheets/scales-path-family-1.jpg', 458, 'Family 1, the five friends: C D E G A. Right hand 1 2 3 · 1 2 3 4 5, left hand 5 4 3 2 1 · 3 2 1'),
        ('img/sheets/scales-path-family-2.jpg', 457, 'Family 2, the two odd ones: F and B. F: right hand 1 2 3 4 · 1 2 3 4. B: left hand 4 3 2 1 · 4 3 2 1'),
        ('img/sheets/scales-path-family-3.jpg', 457, 'Family 3, the black-key family: D flat, E flat, G flat, A flat, B flat. Thumbs on white keys only. The right hand starts on 2')]
CHORDS3 = [('img/sheets/scales-seven-white-keys-chord-i.jpg', 'Left hand in C: chord I, C E G, fingers 5 3 1'),
           ('img/sheets/scales-seven-white-keys-chord-iv.jpg', 'Left hand in C: chord IV, C F A, fingers 5 2 1'),
           ('img/sheets/scales-seven-white-keys-chord-v7.jpg', 'Left hand in C: chord V7, B F G, fingers 5 2 1')]
# (name, paragraphs, picture key or None, link (href, text) or None, status)
STEPS = [
 ('One rule, seen on the keyboard',
  # her 11 Dec 00:09: fingers first; after C major look at the pattern on the keys; that pattern carries you to the next key.
  # The pattern in the Scales book's own words (p. 7: "Everywhere else the thumb plays notes 1 and 4. In D major that is D and G: both white."; p. 9 one hand at a time).
  ['I give the finger numbers first, and the student plays C major, one hand at a time as the book does. In the right hand that is 1 2 3 · 1 2 3 4 5: the thumb tucks under after finger 3.',
   'Then, for most students, we look at the keys. In the right hand the thumb plays notes 1 and 4, both white keys. That pattern carries you to the next key: in D major the thumb plays D and G, both white again. In each hand, six of the seven white-key major scales use one set of fingers. Only F major in the right hand and B major in the left hand change, because the thumb always looks for a white key.'],
  'c', ('scales-seven-white-keys.html?from=' + item, 'Read it: Seven white keys, seven scales →'), None),
 ('The scale in all twelve keys',
  # Scales book p. 14 (No. 5, the rule): "You do not need twelve fingerings. You need three ideas."
  ['Then all twelve keys. As the book puts it, you do not need twelve fingerings: you need three ideas. The five white-key scales that share one fingering, the two odd ones, F and B, and the black-key family, where the thumbs play white keys only.',
   'The free Scales book takes them number by number: No. 4, The black-key family, and No. 5, Twelve in a row, then the minor scales.'],
  'fam', ('scales.html?from=' + item, 'The free Scales book →'), None),
 ('The primary chords in the left hand',
  # her 22:41 and "V7" (her-teaching-reasons.md); notes and fingers from Chords No. 4 (p. 11), "one note always stays" (p. 14).
  ['After each scale, in the same key, the left hand plays the three primary chords: I, IV and V7. In C major: C E G, C F A, and B F G (G7, with the D left out). First I, V7, I; then I, IV, V7, I. One note always stays, so the hand hardly moves.'],
  'ch', None, 'A post on this step is coming.'),
 ('Accompanying a tune',
  # her 22:35-22:41: Hot Cross Buns with I V7 I, then Twinkle with I IV V7 I, very short, round the twelve keys; a whole piece is not needed.
  ['With the primary chords you can accompany almost any tune: they are the foundation of accompanying. A whole piece is not needed.',
   'In my lessons it starts with Hot Cross Buns and the left hand playing I, V7, I. Then Twinkle, Twinkle, Little Star with I, IV, V7, I. I keep them very short and take them round all twelve keys. That is when changing key starts to mean something.'],
  None, None, 'A post on this step is coming.'),
 ('The Chords book',
  # Chords book contents, Nos. 1-12 (chords.pdf p. 1).
  ['Then chords for their own sake, in twelve numbers, among them: two kinds of third, the chord hidden in the scale, one finger makes it minor, three chords in one place, the chord that grows legs, the diminished and augmented chords, four chords on one note, the sevenths, and a chord on every note.'],
  'th', None, 'The free Chords book is coming.'),
]
def figure(k):
    if k is None: return ''
    if k == 'ch':
        return '<figure class="kb three">%s<figcaption>The left hand in C, from the Chords book, No. 4. The numbers are the fingers; the pale ring is the thumb.</figcaption></figure>' % ''.join(
            '<img src="%s" alt="%s" width="570" height="377" loading="lazy">' % (f, e(a)) for f, a in CHORDS3)
    if k == 'fam':
        return '<figure class="kb three">%s<figcaption>From the Scales book, No. 5: three families, twelve scales.</figcaption></figure>' % ''.join(
            '<img src="%s" alt="%s" width="%d" height="426" loading="lazy">' % (f, e(a), w) for f, w, a in FAM3)
    f, w, h, a, c = FIG[k]
    return '<figure class="kb"><img src="%s" alt="%s" width="%d" height="%d" loading="lazy"><figcaption>%s</figcaption></figure>' % (f, e(a), w, h, e(c))
ld = {"@context": "https://schema.org", "@type": "Article", "headline": H1, "description": DESC, "inLanguage": "en", "url": url, "isAccessibleForFree": True, "author": {"@type": "Person", "name": AUTHOR}, "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com/"}}
steps = ''.join('<li><h3>%s</h3>%s%s%s</li>' % (e(n), ''.join('<p>%s</p>' % e(x) for x in ps), figure(k), ('<p class="go"><a href="%s">%s</a></p>' % (e(l[0]), e(l[1]))) if l else '<p class="soon">%s</p>' % e(s)) for n, ps, k, l, s in STEPS)
doc = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- held: draft of the front post "the whole path" (Director, 10 Dec 22:45; rewritten in her voice with pictures 11 Dec); her check, then her yes to open -->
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
figure.kb{margin:6px 0 12px;border:1px solid var(--line);border-radius:10px;padding:10px;background:#fff} figure.kb img{display:block;width:100%%;height:auto;max-width:520px;margin:0 auto} figure.kb figcaption{font-size:15px;color:var(--navy-soft);margin:10px 4px 2px;line-height:1.5}
figure.kb img[width="1395"]{max-width:100%%} figure.kb.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px} figure.kb.three figcaption{grid-column:1/-1} @media(max-width:520px){figure.kb.three{grid-template-columns:1fr} ol.path li{padding-left:30px}}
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
</article>
%(note)s
</div>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
''' % dict(title=e(TITLE), desc=e(DESC), url=url, ld=json.dumps(ld, ensure_ascii=False), css=CSS, bow=BOW, h1=e(H1),
           intro=''.join('<p>%s</p>' % e(x) for x in INTRO), steps=steps, why=e(WHY), note=NOTE, byline=BYLINE)
open(os.path.join(ROOT, 'printables', slug + '.html'), 'w').write(doc)
print(slug, 'title', len(TITLE), 'desc', len(DESC), 'words', len(re.sub(r'<[^>]+>', ' ', doc[doc.index('<article'):doc.index('</article>')]).split()))
