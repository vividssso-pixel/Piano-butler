#!/usr/bin/env python3
"""Nightly rooms run 24 Dec 2026 (Library): Read & listen, chapter P1, clip "Example: find B, E and G".

While Clara says "B is the last of F G A B" (11.7-13.93 s), the keys that lit were F G A B of the family on the RIGHT
(x 0.6486-0.8263 of pops/P1-4.webp), but the B the picture asks for (key 1) and its F (the red dot) are in the family on
the LEFT. Found by the Library's lesson-screen reviewer (23 Dec, _workspace/learn-screen-1223/README.md); measured again
here on the picture: white keys are 0.0593 wide, E = 0.5894 (already right), so F G A B to its left are
0.2339, 0.2932, 0.3524, 0.4117. Only these five x values change (y, width, height, times, letters as they were).
The later marks ("E is the last of C D E", "G is one key after F") were already on the right keys. No sound is attached
to these marks. Both copies: books/read/index.html and index-preview.html (the Learn preview's).
Run from the repo root. Stops without writing unless each old text is found exactly once in each file.
"""
import sys
FIX = [  # (time, letter, old x, new x)
 (11.7, 'B', 0.8263, 0.4117), (12.49, 'F', 0.6486, 0.2339), (12.66, 'G', 0.7079, 0.2932),
 (12.98, 'A', 0.7672, 0.3524), (13.17, 'B', 0.8263, 0.4117)]
E = {11.7: '13.93', 12.49: '13.93', 12.66: '13.93', 12.98: '13.93', 13.17: '13.97'}
out = {}
for p in ['books/read/index.html', 'books/read/index-preview.html']:
    s = open(p, encoding='utf-8').read()
    for t, n, ox, nx in FIX:
        old = '{"k": "key", "t": %s, "e": %s, "p": 22, "r": [[%s, 0.1794, 0.0593, 0.3542]], "n": "%s", "pop": "P1-4"}' % (t, E[t], ox, n)
        new = old.replace('[[%s,' % ox, '[[%s,' % nx)
        c = s.count(old)
        if c != 1: sys.exit('STOP %s: %r found %d times' % (p, old, c))
        s = s.replace(old, new)
    out[p] = s
for p, s in out.items():   # write only when both files passed
    open(p, 'w', encoding='utf-8').write(s)
    print('fixed', p)
