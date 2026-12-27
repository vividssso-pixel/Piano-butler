#!/usr/bin/env python3
"""The page a locked chapter never had: its title, card, prints, share tags, drill and links, in the frame of t6.html, written into open-pages-1227/ (build_sample.py
reads it there). Called by the scripts of the parts (chords_screen.py and after). Every page is HELD: noindex; learn-go-public-1204.py does not touch it."""
import io, os, re, html as H
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, '..', '..')
HELD = '<meta name="robots" content="noindex, nofollow"><!-- held: not to be opened (her 27 Dec 2026) -->'
# key: number, name, title, description, the Butler's opening words, drill, previous, next
t = io.open(os.path.join(here, 'open-pages-1227', 't6.html'), encoding='utf8').read()
idx = io.open(os.path.join(root, 'learn', 'index.html'), encoding='utf8').read()
def sub(pat, new, s, n=1):
    s, k = re.subn(pat, lambda m: new, s, flags=re.S); assert k >= n, pat; return s
def source(part, sign, k, no, name, title, desc, hook, drill, pv, nx):
    e = H.escape; K = k.upper(); s = t
    s = sub(r'<meta name="robots".*?-->', HELD, s); s = s.replace('/learn/t6.html', '/learn/%s.html' % k)
    s = sub(r'<title>.*?</title>', '<title>%s | Piano Butler</title>' % e(title), s)
    s = sub(r'(?<=property="og:title" content=")[^"]*', e(title) + ' | Piano Butler', s)
    s = sub(r'(?<=name="description" content=")[^"]*', e(desc), s); s = sub(r'(?<=property="og:description" content=")[^"]*', e(desc), s)
    s = sub(r'<span class="ix"><b>2</b><i>[^<]*</i></span><span class="big">2</span>', '<span class="ix"><b>%d</b><i>%s</i></span><span class="big">%d</span>' % (no, sign, no), s)
    s = sub(r'<div class="kick">.*?</div>', '<div class="kick">Learn · %s · %d · %s</div>' % (part, no, e(name)), s); s = sub(r'<h1>.*?</h1>', '<h1>%s</h1>' % e(title), s)
    s = sub(r'<div class="dlg">.*?</div>', '<div class="dlg"><p class="b"><span>The Butler</span>“%s”</p></div>' % e(hook), s)
    s = s.replace('#T6"', '#%s"' % K).replace("CHK='T6'", "CHK='%s'" % K).replace('Read and listen: Time signatures', 'Read and listen: ' + e(name))
    s = sub(r'(?<=<iframe id="dr" src=")[^"]*', '../drills.html?drill=' + drill, s); s = s.replace('hb-t6.pdf', 'hb-%s.pdf' % k).replace('wb-t6.pdf', 'wb-%s.pdf' % k)
    s = sub(r'<div class="pn">.*?</div>', '<div class="pn"><a href="%s.html">‹ %s</a><a href="%s.html">%s ›</a></div>' % (pv[0], e(pv[1]), nx[0], e(nx[1])), s)
    left = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S); assert 't6' not in left and 'T6' not in left, re.findall(r'.{40}[tT]6.{20}', left)
    io.open(os.path.join(here, 'open-pages-1227', k + '.html'), 'w', encoding='utf8').write(s)
    # the page in learn/ keeps its own robots line when it is rebuilt: the first time, the locked page gets the held line
    p = os.path.join(root, 'learn', k + '.html'); q = io.open(p, encoding='utf8').read()
    if 'PB_LESSON' not in q: io.open(p, 'w', encoding='utf8').write(s)
