#!/usr/bin/env python3
"""butler-metro-all.jsx (The Butler's Metronome) = the 18:59 run's CSS, sound helper and menu (../metro-site-1212/metro-site.jsx, 9c53172, up to its
MetroSiteView) with the pill's word kept for screen readers only, + metro-dial.jsx (the dial)."""
import os
here = os.path.dirname(os.path.abspath(__file__))
base = open(os.path.join(here, '../metro-site-1212/metro-site.jsx'), encoding='utf-8').read()
head = base[:base.index('function MetroSiteView(')]
for a, b in [("<span>{label}</span><b className={glyph ? 'g' : undefined}>{value}</b>", "<span className=\"mt-sr\">{label}</span><b className={glyph ? 'g' : undefined}>{value}</b>"),
             (".mt{max-width:460px;", ".mt-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}\n.mt{max-width:460px;"),
             ("// her 12 Dec 18:58 (Director's note 18:59): the site's metronome", "// From 9c53172 (the 18:59 run): its CSS, sound helper and menu, reused by the dial below (MetroSiteView itself not used).\n// her 12 Dec 18:58 (Director's note 18:59): the site's metronome")]:
    assert head.count(a) == 1, a[:60]
    head = head.replace(a, b)
import base64
cameo = open(os.path.join(here, '../../book-v3/level/cameo.svg'), 'rb').read()   # the original cameo, unchanged
body = open(os.path.join(here, 'butler-metro.jsx'), encoding='utf-8').read()
assert body.count('__CAMEO_DATA_URI__') == 1
body = body.replace('__CAMEO_DATA_URI__', 'data:image/svg+xml;base64,' + base64.b64encode(cameo).decode())
open(os.path.join(here, 'butler-metro-all.jsx'), 'w', encoding='utf-8').write(head + body)
print('butler-metro-all.jsx written')
