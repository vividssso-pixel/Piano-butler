#!/usr/bin/env python3
"""The site's Ear training keeps site=1 in the address (board, Dollhouse; found 12 Dec 21:00).
The address sync dropped site=1 as soon as drills.html?drill=listen-sing&site=1 opened, so a reload or a
copied address gave the whole app. One line: the metronome's MT_SOLO line also keeps site=1 for SITE_EAR
(read once at load). Usage: python3 patch.py <drills.src.html> [--write]"""
import sys
OLD = "      if (MT_SOLO) p.set('site', '1');   // her 12 Dec: the site's metronome stays on its own after a reload\n"
NEW = "      if (MT_SOLO || SITE_EAR) p.set('site', '1');   // her 12 Dec: the site's metronome and the site's Ear training stay on their own after a reload\n"
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
n = s.count(OLD)
if n != 1: sys.exit(f'expected the MT_SOLO address line once, found {n}: not patched')
if 'const SITE_EAR = ' not in s: sys.exit('SITE_EAR not defined: not patched')
s = s.replace(OLD, NEW)
if '--write' in sys.argv: open(f, 'w', encoding='utf-8').write(s); print('patched', f)
else: print('dry run OK (one line)')
