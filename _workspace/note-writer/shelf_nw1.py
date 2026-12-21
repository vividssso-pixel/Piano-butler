#!/usr/bin/env python3
"""Books shelf (Claude outputs/Books - latest/index.html): the rebuilt Note Writer Book 1 on the Note Writer shelf;
the first 17 books move, unchanged, into Older versions (her 21 Dec 21:23: "Keep the old 17 books on the shelf under
Older versions (delete nothing)"). Exact-once; stops if already done.
python3 shelf_nw1.py <index.html> <parts.json>"""
import sys, json, io
f, pj = sys.argv[1:3]
s = io.open(f, encoding='utf8').read()
assert 'id="p-nwb1"' not in s, 'already done'
P = json.load(open(pj))
j = s.index('<section class="series" id="s-nw"'); k = s.index('<section class="series" id="s-', j + 10)
nw = s[j:k]
a = nw.index('<div class="shelf">'); b = nw.rindex('</section>')
old = nw[a:b]
assert old.count('data-book="nw') == 17
D = '6 Note Writer/Book 1 (new)/'
cards = ''.join(
    f'<div class="card"><a class="sheet" href="{D}{p["fn"]}" target="_blank"><img src="_thumbs/nwb1-{p["k"]}.jpg" alt="" loading="lazy"></a><div class="txt"><div class="topic">{p["lab"]}</div><h3>{p["t"]}</h3><p></p>\n'
    f'<div class="foot"><span class="meta">{p["n"]} pages · pp. {p["a"]}–{p["b"]}</span><a class="btn" href="{D}{p["fn"]}" target="_blank">Open</a></div></div></div>' for p in P)
new = ('<section class="series" id="s-nw" hidden><div class="ph"><h2>The Note Writer</h2><span class="whole">Book 1 rebuilt · Books 2 to 8 after your look</span></div>'
       '<p class="lead" style="margin:10px 0 0">Eight books over two years, one a term. Each book: twelve weeks, ten lesson weeks of five pages and two holiday weeks of light review. '
       'No songs: a new line to read every week, with only the notes and rhythms met so far. The first 17 books are under Older versions.</p>'
       '<div class="shelf"><button type="button" class="book" data-book="nwb1" aria-expanded="false"><span class="cv nwx"><span class="fr"><span class="se">The Piano Butler</span>'
       '<span class="ki" style="color:#e4572e">Note Writer</span><span class="ti">Book 1</span><span class="dv" style="border-color:#26296b"></span><span class="bl">Around middle C · 12 weeks</span></span></span>'
       '<span class="cap"><b>Book 1 · Around middle C</b><span>12 weeks · tap to open</span></span></button></div>'
       f'<section class="panel" id="p-nwb1" hidden><div class="ph"><h2>Note Writer · Book 1 · Around middle C</h2><a class="whole" href="{D}Note Writer Book 1 (letters).pdf" target="_blank">The whole book as one PDF</a></div>'
       f'<div class="nwl"><a href="{D}Note Writer Book 1 (letters).pdf" target="_blank">Book 1 · letter names (C D E)</a><a href="{D}Note Writer Book 1 (Do Re Mi).pdf" target="_blank">Book 1 · Do Re Mi</a></div>'
       f'<div class="grid">{cards}</div></section></section>\n')
s = s[:j] + new + s[k:]
o = s.index('id="s-old"'); e = s.index('</section>', o)
# the old section may contain panels (</section>) only after this edit; its first </section> before ours is its end
s = s[:e] + ('<h3 class="shl" style="margin-top:30px"><span>Note Writer, the first 17 books</span><em>Replaced by the rebuild (21 Dec): seven pages a week, a song a week</em></h3>' + old) + s[e:]
s = s.replace('<span class="cap"><b>Note Writer</b><span>17 books · tap to open</span>', '<span class="cap"><b>Note Writer</b><span>Book 1 rebuilt · tap to open</span>', 1)
s = s.replace('<span class="bl">Write, name, play: one page a day between lessons</span>', '<span class="bl">Write, name, read and play: five pages a week</span>', 1)
s = s.replace('<span class="whole">14 items · not in use</span>', '<span class="whole">14 items and the first Note Writer · not in use</span>', 1)
s = s.replace('<b>Older versions</b><span>14 items · tap to open</span>', '<b>Older versions</b><span>15 items · tap to open</span>', 1)
io.open(f, 'w', encoding='utf8').write(s); print('ok', len(s))
