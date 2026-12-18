"""ONE copyright line in every page footer, and "Free. No sign-up." out (her 18 Dec 2026 22:08, 22:52).
Usage: patch_html.py <src root> <dst root>   pages from pages.txt; asserts every page changes only as listed."""
import sys, os, re
A, B = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); LINE = '© 2026 Piano Butler. All rights reserved.'
R = [('foot', '© 2026 Piano Butler. Made for everyone learning the piano, by a practising piano teacher. Free for personal practice and teaching; please share a link to the page rather than the files.', LINE),
     ('foot2', '© 2026 Piano Butler. Made by a piano teacher for lessons and home practice.', LINE),
     ('free3', 'Free. No sign-up. A4 PDF.', 'A4 PDF.'), ('free5', ' Free, with nothing to sign up for.</p>', '</p>'),
     ('lic1', ' Free for yourself, your family and your students: please don’t sell or re-upload it, share this page’s link instead.</p>', '</p>'),
     ('lic2', "<span>Free to print for your own students and your own children. Please don't sell them or post the files elsewhere -- share a link to this page instead.</span>", '<span>© 2026 Piano Butler. All rights reserved.</span>'),   # found by the fresh review
     ('free4', ' Free, with no sign-up.', '')]
P = re.compile(r'[ \t]*<p class="small">Free\. No sign-up\. Print it at home or in the studio\.</p>\r?\n?')
c = {}; held = []; live = []
for f in open(H + '/pages.txt').read().split():
    s = t = open(os.path.join(A, f), encoding='utf8', newline='').read(); k = []
    for n, a, b in R:
        if a in t: assert t.count(a) == 1, (f, n); t = t.replace(a, b); k.append(n)
    t, n = P.subn('', t); assert n < 2, f
    if n: k.append('free')
    assert k and not re.search(r'no sign-?up|rather than the files|for lessons and home practice', t, re.I), f
    assert t.count(LINE) == (1 if k[0].startswith('foot') or 'lic2' in k else 0), f
    (held if re.search(r'name="robots"[^>]*noindex', s) else live).append(f)
    for x in k: c[x] = c.get(x, 0) + 1
    o = os.path.join(B, f); os.makedirs(os.path.dirname(o) or '.', exist_ok=True); open(o, 'w', encoding='utf8', newline='').write(t)
open(H + '/held.txt', 'w').write('\n'.join(held) + '\n'); open(H + '/live.txt', 'w').write('\n'.join(live) + '\n')
print(c, 'held', len(held), 'live', len(live))
