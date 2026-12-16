#!/usr/bin/env python3
"""Learn chapter pages: the Read & listen frame stops growing (nightly run 16 Dec 2026).

Found: feedback-inbox (15 Dec, "For Library"), measured 16 Dec in Chromium at 412 and 1280:
learn/t2.html's frame grew 2 px every 1.5 s for ever (1438, 1440, 1442 ... px). The read page
reports document.documentElement.scrollHeight, which is never less than the frame's inside
(frame height - 2 px for its 1 px border), and the page set the frame to that + 4.
Fix, as the drills rooms got in b7a14e1: + 2 (the border only) and a dead band (grow only past
2 px, shrink only past 40 px).

Run from the repo root: python3 _workspace/learn-frame-1216/fix-learn-frame-1216.py [--go]
Exact-once replacement per file; files changed by others within 24 h are left out by name.
"""
import sys, glob, os

OLD = "if(d.pb==='read-h'&&f)f.style.height=Math.max(500,d.h+4)+'px';"
NEW = ("if(d.pb==='read-h'&&f){const o=f.getBoundingClientRect().height,n=Math.max(500,d.h+2);"
       "if(n>o+2||n<o-40)f.style.height=n+'px';}")
SKIP = {'learn/s1-six-preview.html'}   # 1cf62c3, a room window's work of 15 Dec (24 h)
go = '--go' in sys.argv
files = sorted(glob.glob('learn/*.html')) + ['_workspace/learn-gen-1203.py']
done = 0
for p in files:
    if p in SKIP:
        continue
    s = open(p, encoding='utf-8').read()
    n = s.count(OLD)
    if n == 0:
        if NEW in s:
            print('already', p)
        continue
    assert n == 1, (p, n)
    if go:
        open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW))
    done += 1
print(('changed' if go else 'would change'), done, 'files')
