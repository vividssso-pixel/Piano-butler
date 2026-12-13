#!/usr/bin/env python3
"""printables/scales.html at 320 px: the two "Open the PDF" buttons (white-space:nowrap, 14 px, padding 16 px) made the
single grid column 312 px wide in a 280 px content box, so the open page scrolled 12 px sideways on the smallest phones.
Under 360 px the buttons get 12.5 px type and 10 px side padding (they fit their cards with 4 px to spare); 360 px and
wider unchanged. Usage: python3 patch.py printables/scales.html [--write]"""
import sys
OLD = "@media(max-width:760px){.top{grid-template-columns:1fr;gap:28px} .shelf{gap:16px;max-width:420px} .dl{white-space:nowrap}}\n"
NEW = OLD + ("/* 13 Dec (nightly run): at 320 px the two \"Open the PDF\" buttons pushed the page 12 px sideways */\n"
             "@media(max-width:359px){.dl{font-size:12.5px;padding:7px 10px}}\n")
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
if s.count(OLD) != 1: sys.exit(f'expected the 760 px rule once, found {s.count(OLD)}: not patched')
if '@media(max-width:359px){.dl{' in s: sys.exit('already patched')
s = s.replace(OLD, NEW)
if '--write' in sys.argv: open(f, 'w', encoding='utf-8').write(s); print('patched', f)
else: print('dry run OK (two lines added)')
