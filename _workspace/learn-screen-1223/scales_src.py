#!/usr/bin/env python3
"""Scales and keys 1 to 6 (S1 S2 S3 S5 S4 S6): their pages were locked ("opens soon"), so there was no old page to take the title, card, prints and
share tags from. This writes that source into open-pages-1227/, in the frame of t6.html, with the words below. Run once, then build_sample.py.
The pages are HELD (her 27 Dec 2026, 18:19 "공개할 건 아니라"): noindex, and learn-go-public-1204.py does not touch them."""
import io, os, re, html as H
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, '..', '..')
HELD = '<meta name="robots" content="noindex, nofollow"><!-- held: Scales and keys, not to be opened (her 27 Dec 2026) -->'
# key: number, name, title, description, the Butler's opening words, drill, previous, next
P = {
 's1': (1, 'Major scales', 'Build a major scale from any note', 'Tone, tone, semitone, tone, tone, tone, semitone. Every major scale takes the same steps.',
        'A scale climbs from a home note, the key note, to the next note with the same name, using every letter once.', 'scales&tab=drill&level=3', ('e10', 'Grace notes'), ('s2', 'Minor scales')),
 's2': (2, 'Minor scales', 'Turn a major scale into a minor one', 'Same home note, a darker mood. Lower notes 3, 6 and 7 of the major scale by a semitone.',
        'Same home note, but the mood turns darker and more serious.', 'scales&tab=drill&level=9', ('s1', 'Major scales'), ('s3', 'Key signatures')),
 's3': (3, 'Key signatures', 'Know which notes are always sharp or flat', 'The key signature at the start of each line says it once, for the whole piece.',
        'The key signature at the start of each line says it once, for the whole piece.', 'key-signatures&tab=drill&level=2', ('s2', 'Minor scales'), ('s5', 'Finding the key')),
 's5': (4, 'Finding the key', 'Name the major key from its key signature', 'Last sharp, then the next key up. Second-last flat: that is the key.',
        'Every key signature names a major key, and two quick rules find it.', 'key-signatures&tab=drill&level=15', ('s3', 'Key signatures'), ('s4', 'Relative minor')),
 's4': (5, 'Relative minor', 'Find the minor key that shares the same notes', 'Every key signature belongs to two keys, a major and a minor. From the major key note, go down a minor third.',
        'Every key signature belongs to two keys: a major and a minor that share all its notes.', 'key-signatures&tab=drill&level=16', ('s5', 'Finding the key'), ('s6', 'The circle of fifths')),
 's6': (6, 'The circle of fifths', 'Read the circle of fifths like a clock', 'Twelve major keys round one clock. Go right, one more sharp. Go left, one more flat.',
        'Read this clock and you can name any key signature in seconds.', 'key-signatures&tab=drill&level=15', ('s4', 'Relative minor'), ('h1', 'Chords and triads')),
}
t = io.open(os.path.join(here, 'open-pages-1227', 't6.html'), encoding='utf8').read()
idx = io.open(os.path.join(root, 'learn', 'index.html'), encoding='utf8').read()
def sub(pat, new, s, n=1):
    s, k = re.subn(pat, lambda m: new, s, flags=re.S); assert k >= n, pat; return s
for k, (no, name, title, desc, hook, drill, pv, nx) in P.items():
    e = H.escape; K = k.upper(); s = t
    s = sub(r'<meta name="robots".*?-->', HELD, s); s = s.replace('/learn/t6.html', '/learn/%s.html' % k)
    s = sub(r'<title>.*?</title>', '<title>%s | Piano Butler</title>' % e(title), s)
    s = sub(r'(?<=property="og:title" content=")[^"]*', e(title) + ' | Piano Butler', s)
    s = sub(r'(?<=name="description" content=")[^"]*', e(desc), s); s = sub(r'(?<=property="og:description" content=")[^"]*', e(desc), s)
    s = sub(r'<span class="ix"><b>2</b><i>[^<]*</i></span><span class="big">2</span>', '<span class="ix"><b>%d</b><i>&#9839;</i></span><span class="big">%d</span>' % (no, no), s)
    s = sub(r'<div class="kick">.*?</div>', '<div class="kick">Learn · Scales and keys · %d · %s</div>' % (no, e(name)), s); s = sub(r'<h1>.*?</h1>', '<h1>%s</h1>' % e(title), s)
    s = sub(r'<div class="dlg">.*?</div>', '<div class="dlg"><p class="b"><span>The Butler</span>“%s”</p></div>' % e(hook), s)
    s = s.replace('#T6"', '#%s"' % K).replace("CHK='T6'", "CHK='%s'" % K).replace('Read and listen: Time signatures', 'Read and listen: ' + e(name))
    s = sub(r'(?<=<iframe id="dr" src=")[^"]*', '../drills.html?drill=' + drill, s); s = s.replace('hb-t6.pdf', 'hb-%s.pdf' % k).replace('wb-t6.pdf', 'wb-%s.pdf' % k)
    s = sub(r'<div class="pn">.*?</div>', '<div class="pn"><a href="%s.html">‹ %s</a><a href="%s.html">%s ›</a></div>' % (pv[0], e(pv[1]), nx[0], e(nx[1])), s)
    left = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S); assert 't6' not in left and 'T6' not in left, re.findall(r'.{40}[tT]6.{20}', left)
    io.open(os.path.join(here, 'open-pages-1227', k + '.html'), 'w', encoding='utf8').write(s)
    # the page in learn/ keeps its own robots line when it is rebuilt: the first time, the locked page gets the held line
    p = os.path.join(root, 'learn', k + '.html'); q = io.open(p, encoding='utf8').read()
    if 'PB_LESSON' not in q: io.open(p, 'w', encoding='utf8').write(s)
    print(k, title)
