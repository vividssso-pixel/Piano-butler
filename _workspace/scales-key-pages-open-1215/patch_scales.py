#!/usr/bin/env python3
"""printables/scales.html gains "One page per key": a grid of the 28 Scales key pages (12 majors and 12 minors, the four
enharmonic twins beside their pair). Exact-once replacements; stops if the page is not the one it was made for."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit(f'stop: expected once, found {s.count(a)}: {a[:60]}')
    s = s.replace(a, b)
def slug(k, m): return (k.replace('♯', '-sharp').replace('♭', '-flat') + '-' + m).lower()
MAJ = ['C', 'G', 'D', 'A', 'E', 'B', 'F♯|G♭', 'C♯|D♭', 'A♭', 'E♭', 'B♭', 'F']
MIN = ['A', 'E', 'B', 'F♯', 'C♯', 'G♯', 'D♯|E♭', 'A♯|B♭', 'F', 'C', 'G', 'D']
def cells(keys, m):
    out = []
    for k in keys:
        links = [f'<a href="scale-{slug(x, m)}.html">{x}<span class="vh"> {m}</span></a>' for x in k.split('|')]
        out.append(f'<li{" class=\"tw\"" if "|" in k else ""}>' + '<span aria-hidden="true">/</span>'.join(links) + '</li>')
    return ''.join(out)
css = ('/* 15 Dec (Experiment 1): one page per key */\n'
       '.keys{margin-top:44px;border-top:1.5px solid var(--navy);padding-top:18px} .keys h2{font-size:26px;font-weight:900;margin-bottom:6px}\n'
       '.keys h3{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:18px 0 8px}\n'
       '.kgrid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}\n'
       '.kgrid li{display:flex;justify-content:center;align-items:center;gap:2px;border:1.5px solid var(--line);border-radius:10px;background:var(--paper);font-weight:800;font-size:17px;min-height:46px}\n'
       '.kgrid li:hover{border-color:var(--navy)} .kgrid a{text-decoration:none;padding:10px 6px;flex:1;text-align:center} .kgrid li.tw a{padding:10px 2px} .kgrid li.tw span{color:var(--muted);font-weight:500}\n'
       '.kgrid a:hover{color:var(--coral)} .vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}\n'
       '@media(max-width:760px){.kgrid{grid-template-columns:repeat(4,minmax(0,1fr))}}\n'
       '@media(max-width:359px){.kgrid{grid-template-columns:repeat(3,minmax(0,1fr))}}\n')
rep('.fr .ki.sub{font-size:6.4cqw;margin-top:5%}\n</style>', '.fr .ki.sub{font-size:6.4cqw;margin-top:5%}\n' + css + '</style>')
sec = ('<section class="keys" id="keys"><h2>One page per key</h2>'
       '<p class="small">Each key on its own page: the notes, the key signature, the fingering for each hand, and a button to hear it.</p>'
       f'<h3>Major keys</h3><ul class="kgrid">{cells(MAJ, "major")}</ul>'
       f'<h3>Minor keys</h3><ul class="kgrid">{cells(MIN, "minor")}</ul></section>\n')
rep('<div class="more"><h2>Inside</h2>', sec + '<div class="more"><h2>Inside</h2>')
open(p, 'w', encoding='utf-8').write(s)
