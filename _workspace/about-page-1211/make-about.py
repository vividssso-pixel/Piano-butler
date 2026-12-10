#!/usr/bin/env python3
# About page DRAFT, held (noindex, linked from nowhere): D20 (her 10 Dec 23:52-23:55) and D21, claude/decisions-2026-12-10-evening.md.
# Facts about her only from her: every one is a marked blank [FILL ...] until she gives it. No Clara Music, no email.
# python3 make-about.py <repo root> -> about.html (noindex)
import html, os, re, sys
ROOT = sys.argv[1]; e = html.escape
tpl = open(os.path.join(ROOT, 'printables/scale-fingering-chart.html')).read()
CSS = tpl[tpl.index('<style>') + 7:tpl.index('</style>')]
NOTE = re.search(r'<div class="note">.*?</div>', tpl).group(0).replace('© 2026 Piano Butler.', '© 2026 Clara Sohyun Park · Piano Butler.', 1)
AUTHOR = 'Clara Sohyun Park'
def blank(what): return '<span class="fill">[FILL: %s]</span>' % e(what)
# What Piano Butler is: the home page's own line (465055a).
SITE = 'Piano exam repertoire lists for AMEB, ABRSM and Trinity, tools to learn and practise, and free books and sheets to print.'
POSTS = []   # (title, href) added as each post opens; none open yet
posts = ''.join('<li><a href="%s">%s</a></li>' % (h, e(t)) for t, h in POSTS) or '<li class="small">The first posts appear here as they open.</li>'
doc = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- DRAFT, held: her facts and her check first (D20) -->
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="color-scheme" content="light only">
<title>About Piano Butler | Piano Butler</title>
<meta name="description" content="Piano Butler is written by Clara Sohyun Park, a piano teacher. %(site)s">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Playfair+Display:wght@700;800;900&display=swap" rel="stylesheet">
<style>%(css)s
.post{max-width:760px} p.wk{font-size:17px;color:var(--navy-soft);margin:0 0 10px;line-height:1.6}
p.byline{margin:-4px 0 14px;font-size:15px;font-weight:600;color:var(--navy-soft)}
.fill{background:#fff3cd;border:1px dashed #c9a227;border-radius:4px;padding:0 4px;color:#6b5200;font-weight:600}
ul.posts{font-size:17px;color:var(--navy-soft);padding-left:20px}
</style>
</head>
<body><div class="wrap">
<div class="crumb"><a href="/">Piano Butler</a> › About</div>
<article class="post">
<h1>About Piano Butler</h1>
<p class="byline">By %(author)s</p>
<div class="sec"><h2>Who writes it</h2>
<p class="wk">I am %(author)s, a piano teacher. I have taught for %(years)s in %(city)s.</p>
<p class="wk">I teach %(students)s. %(quals)s</p>
<p class="wk">The scales, chords, theory and lesson material here are built because I use them in my own lessons.</p></div>
<div class="sec"><h2>What Piano Butler is</h2>
<p class="wk">%(site)s</p>
<p class="wk">The books and sheets are free to print for yourself, your family or your students.</p></div>
<div class="sec"><h2>Posts</h2><ul class="posts">%(posts)s</ul></div>
</article>
%(note)s
</div></body></html>
''' % dict(css=CSS, author=AUTHOR, site=e(SITE), posts=posts, note=NOTE,
           years=blank('years teaching'), city=blank('city'), students=blank('who you teach: ages, beginners, exam students…'),
           quals=blank('qualifications you want named, or delete this'))
open(os.path.join(ROOT, 'about.html'), 'w').write(doc); print('about.html written')
