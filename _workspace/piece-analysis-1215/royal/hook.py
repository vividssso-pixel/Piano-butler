#!/usr/bin/env python3
"""One-time: teaches onepage/lib.py the royal clips (exact-once replacements; stops if lib.py differs). python3 royal/hook.py"""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'onepage', 'lib.py'); s = open(p).read()
if 'import royal' in s: raise SystemExit('already there')
def sub(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
sub("from beats import edges\n", "from beats import edges\nimport sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'royal')); import royal as RY\n")
sub("    body = ''\n    for i, p in enumerate(pieces):", "    body = ''; rbox, rdata = RY.make(SITE, c['slug'], c['royal'], label, {n[8]: n[2] * q for n in notes}) if c.get('royal') else ({}, [])\n    for i, p in enumerate(pieces):")
sub('<b class="time" aria-live="polite"></b></div>\n<div class="roll"></div><div class="words">', '<b class="time" aria-live="polite"></b></div>{rbox.get(i, "")}\n<div class="roll"></div><div class="words">')
sub("if (k[0] == 'j') == bool(kind)})\n", "if (k[0] == 'j') == bool(kind)})\n        ry = bool(rdata) and not kind\n        if ry: dd['royal'] = rdata\n")
sub("<style>{css}</style>", "<style>{css}{RY.css() if ry else ''}</style>")
sub("rd('engine.js') + '</script></body>", "rd('engine.js') + (RY.js() if ry else '') + '</script></body>")
open(p, 'w').write(s); print('hooked')
