#!/usr/bin/env python3
"""Outlines of a few music glyphs from Noto Music (SIL Open Font License; @fontsource/noto-music, music subset),
saved as SVG path data in font units (y up, 1000 units to the em) so the Signs sheet draws them as shapes and does
not depend on a font being present when the PDF is printed.

  python3 make-glyph-paths.py <noto-music-music-400-normal.woff2> glyph_paths.json      (needs fonttools + brotli)
"""
import sys, json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
f = TTFont(sys.argv[1]); gs = f.getGlyphSet(); cmap = f.getBestCmap()
want = {'treble': 0x1D11E, 'bass': 0x1D122, 'common': 0x1D134, 'cut': 0x1D135, 'sharp': 0x266F}
out = {}
for k, cp in want.items():
    g = cmap[cp]; p = SVGPathPen(gs); gs[g].draw(p); b = BoundsPen(gs); gs[g].draw(b)
    out[k] = {'cp': hex(cp), 'd': p.getCommands(), 'bbox': b.bounds, 'adv': gs[g].width}
json.dump(out, open(sys.argv[2], 'w'), indent=1)
for k, v in out.items(): print(k, v['bbox'])
