#!/usr/bin/env python3
"""Books shelf (Claude outputs/Books - latest/index.html): Note Writer Book 8 "F♯, C♯, G♯, F, B♭ and E♭ minor" after Book 7 on the
Note Writer shelf (letters only, her 21 Dec 21:56). Exact-once; stops if already done.
python3 shelf_nw2.py <index.html> <parts.json>"""
import sys, json, io
f, pj = sys.argv[1:3]
s = io.open(f, encoding='utf8').read()
assert 'id="p-nwb8"' not in s, 'already done'
P = json.load(open(pj))
D = '6 Note Writer/Book 8 (new)/'
cards = ''.join(
    f'<div class="card"><a class="sheet" href="{D}{p["fn"]}" target="_blank"><img src="_thumbs/nwb8-{p["k"]}.jpg" alt="" loading="lazy"></a><div class="txt"><div class="topic">{p["lab"]}</div><h3>{p["t"]}</h3><p></p>\n'
    f'<div class="foot"><span class="meta">{p["n"]} pages · pp. {p["a"]}–{p["b"]}</span><a class="btn" href="{D}{p["fn"]}" target="_blank">Open</a></div></div></div>' for p in P)
btn = ('<button type="button" class="book" data-book="nwb8" aria-expanded="false"><span class="cv nwx"><span class="fr"><span class="se">The Piano Butler</span>'
       '<span class="ki" style="color:#e4572e">Note Writer</span><span class="ti">Book 8</span><span class="dv" style="border-color:#26296b"></span><span class="bl">F♯, C♯, G♯, F, B♭ and E♭ minor · 12 weeks</span></span></span>'
       '<span class="cap"><b>Book 8 · F♯, C♯, G♯, F, B♭ and E♭ minor</b><span>12 weeks · tap to open</span></span></button>')
panel = (f'<section class="panel" id="p-nwb8" hidden><div class="ph"><h2>Note Writer · Book 8 · F♯, C♯, G♯, F, B♭ and E♭ minor</h2><a class="whole" href="{D}Note Writer Book 8 (letters).pdf" target="_blank">The whole book as one PDF</a></div>'
         f'<div class="grid">{cards}</div></section>')
j = s.index('<section class="series" id="s-nw"')
a = s.index('<span class="cap"><b>Book 7 · A, E, D, B, G and C minor</b><span>12 weeks · tap to open</span></span></button>', j)
a = s.index('</button>', a) + len('</button>')
assert s[a:a + 6] == '</div>'
s = s[:a] + btn + s[a:]
p1 = s.index('<section class="panel" id="p-nwb7"', j)
e = s.index('</section>', s.index('<div class="grid">', p1)) + len('</section>')   # the end of Book 1's panel (its cards hold no section)
s = s[:e] + panel + s[e:]
s = s.replace('<span class="whole">Books 1 to 7 rebuilt · Book 8 after your look</span>', '<span class="whole">Books 1 to 8 rebuilt, all 24 keys</span>', 1)
s = s.replace('<span class="cap"><b>Note Writer</b><span>Books 1 to 7 rebuilt · tap to open</span>', '<span class="cap"><b>Note Writer</b><span>Books 1 to 8 rebuilt · tap to open</span>', 1)
io.open(f, 'w', encoding='utf8').write(s); print('ok', len(s))
