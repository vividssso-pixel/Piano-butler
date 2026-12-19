#!/usr/bin/env python3
"""The two Scales cards: "all 12 majors" / "all 12 minors" on a second line of their own (her 19 Dec 16:43).
python3 patch.py <folder that holds printables.html>   Each text must be found exactly once, or nothing is written."""
import sys, pathlib
R = pathlib.Path(sys.argv[1])
A = ('<span class="bl">Five fingers · chromatic · all 12 majors', '<span class="bl">Five fingers · chromatic<br>all 12 majors')
B = ('<span class="bl">Natural · harmonic · melodic · all 12 minors', '<span class="bl">Natural · harmonic · melodic<br>all 12 minors')
out = {}
for f in ('printables.html', 'printables/scales.html', 'printables-groups-preview.html'):
    s = (R / f).read_bytes().decode('utf-8')
    if all(s.count(n) == 1 and s.count(o) == 0 for o, n in (A, B)): continue
    for o, n in (A, B):
        if s.count(o) != 1: sys.exit(f'STOP: {f}: the card text is not as expected; nothing written')
        s = s.replace(o, n)
    out[f] = s
for f, s in out.items(): (R / f).write_bytes(s.encode('utf-8')); print('changed', f)
if not out: print('Already applied.')
