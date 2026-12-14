#!/usr/bin/env python3
"""sitemap.xml gains the 28 Scales key pages (lastmod 2026-12-15), after the scale fingering chart's entry."""
import sys, re, xml.dom.minidom
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
if 'printables/scale-c-major.html' in s: sys.exit('stop: the key pages are already in the sitemap')
MAJ = ['C', 'C♯', 'D♭', 'D', 'E♭', 'E', 'F', 'F♯', 'G♭', 'G', 'A♭', 'A', 'B♭', 'B']
MIN = ['C', 'C♯', 'D', 'D♯', 'E♭', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B♭', 'B']
def slug(k, m): return (k.replace('♯', '-sharp').replace('♭', '-flat') + '-' + m).lower()
urls = [slug(k, 'major') for k in MAJ] + [slug(k, 'minor') for k in MIN]
block = '\n  <!-- Scales: one page per key (15 Dec 2026) -->\n' + ''.join(
    f'  <url>\n    <loc>https://thepianobutler.com/printables/scale-{u}.html</loc>\n    <lastmod>2026-12-15</lastmod>\n'
    f'    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n' for u in urls)
if s.count('</urlset>') != 1: sys.exit('stop: </urlset>')
s = s.replace('</urlset>', block.lstrip('\n') + '\n</urlset>')
xml.dom.minidom.parseString(s.encode('utf-8'))
open(p, 'w', encoding='utf-8').write(s)
print(len(urls), 'added')
