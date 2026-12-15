#!/usr/bin/env python3
"""Page frame sample (15 Dec 2026): put the one-page sheets' top and bottom bands on two held pages.
Exact-once replacements; stops if a page was already framed. Usage: python3 patch.py <repo root>"""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
V = '1215'
HEAD = ('<link rel="stylesheet" href="/lib/pb-frame.css?v=%s">\n</head>' % V)

def head_band(name):
    return ('<body><div class="wrap">\n'
            '<header class="pbf-head"><div class="pbf-run"><span><b>Piano Butler</b> · Free printable<span class="pbf-site"> · thepianobutler.com</span></span>'
            '<span class="pbf-name">%s</span></div><div class="pbf-rules" aria-hidden="true"></div></header>\n' % name)

def title(h1):
    return ('<div class="pbf-title"><span class="pbf-stub" aria-hidden="true"></span><h1>%s</h1>'
            '<span class="pbf-fill" aria-hidden="true"></span></div>\n<div class="top">' % h1)

FOOT = '<div class="pbf-foot" aria-hidden="true"><span class="pbf-plaque">Piano Butler</span></div></div>'
JS = '<script src="/lib/pb-frame.js?v=%s" defer></script><script src="/lib/pb-measure.js' % V

PAGES = {
 'printables/key-signatures-chart.html': dict(name='Key signatures chart', h1='Key signatures chart',
    note='<div class="note">', note_end='please share a link to the page rather than the files.</div>'),
 'printables/practice-diary.html': dict(name='Practice diary', h1='Piano practice diary',
    note='<div class="note">', note_end='<a href="../learn/">Learn piano theory, one card at a time</a></div>'),
}

def once(s, a, b, f):
    n = s.count(a)
    if n != 1: sys.exit('%s: expected one %r, found %d' % (f, a[:60], n))
    return s.replace(a, b)

for f, d in PAGES.items():
    p = root / f; s = p.read_text(encoding='utf-8')
    if 'pb-frame.css' in s: sys.exit(f + ': already framed')
    s = once(s, '</head>', HEAD, f)
    s = once(s, '<body><div class="wrap">\n', head_band(d['name']), f)
    s = once(s, '    <h1>%s</h1>\n' % d['h1'], '', f)
    s = once(s, '\n<div class="top">', '\n' + title(d['h1']), f)
    s = once(s, d['note'], '<div class="note pbf-note">', f)
    s = once(s, d['note_end'], d['note_end'][:-len('</div>')] + FOOT, f)
    s = once(s, '<script src="/lib/pb-measure.js', JS, f)
    p.write_text(s, encoding='utf-8')
    print('framed', f)
