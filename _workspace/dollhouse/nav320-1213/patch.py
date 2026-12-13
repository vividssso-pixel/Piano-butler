#!/usr/bin/env python3
"""The site views of drills.html at 320 px (board, Dollhouse item 8, found 13 Dec):
(1) the site's head menu (Find pieces · Learn & Practise · Books & Sheets) was one nowrap row, 339 px wide at 320 px, so
    the page scrolled sideways and "Books & Sheets" was cut: the menu may now wrap onto a second line (each link whole);
(2) The Butler's Metronome's −1 / Tap / +1 row was wider than the cream panel under about 370 px: the three buttons are a
    little narrower there (380 px and wider unchanged).
Usage: python3 patch.py <drills.src.html> [--write]"""
import sys
R = [
 ("      <nav style={{display:'flex',gap:14,fontSize:14,fontWeight:700,whiteSpace:'nowrap'}} aria-label=\"Sections\">\n",
  "      <nav style={{display:'flex',flexWrap:'wrap',gap:'4px 14px',fontSize:14,fontWeight:700,whiteSpace:'nowrap'}} aria-label=\"Sections\">\n"),
 (".md-btn:hover{background:rgba(38,41,107,.05)}.md-btn:active{background:rgba(38,41,107,.1)}\n",
  ".md-btn:hover{background:rgba(38,41,107,.05)}.md-btn:active{background:rgba(38,41,107,.1)}\n"
  "@media (max-width:379px){.md-row{gap:6px}.md-row .md-btn{min-width:56px!important;height:44px;font-size:15px}.md-row .md-btn[data-testid=\"mt-tap\"]{min-width:72px!important}}\n"),
]
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
for old, new in R:
    n = s.count(old)
    if n != 1: sys.exit(f'expected once, found {n}: {old[:60]!r}: not patched')
for old, new in R: s = s.replace(old, new)
if '--write' in sys.argv: open(f, 'w', encoding='utf-8').write(s); print('patched', f)
else: print('dry run OK (%d replacements)' % len(R))
