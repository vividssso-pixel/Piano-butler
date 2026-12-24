#!/usr/bin/env python3
"""Read & listen, Handbook p. 44 (Triplets): the three frames that light together also reach the counts
(24 Dec 2026, Library window 2).

    python3 _workspace/level-books/rl_marks_1224c.py          (dry run: says what it would change)
    python3 _workspace/level-books/rl_marks_1224c.py --go     (writes books/read/index.html and index-preview.html)

rl_marks_1224.py made the nine single frames over one pizza and its words 15.6 pt taller, to hold the new count line
(h 0.122 -> 0.142). Three marks light all three pizzas at once, with the three frames in one list; they were missed
and still ended at 0.742 of the page, on top of the "Count" line (found on 24 Dec by listing every mark on the page).
Same change, same places: h 0.122 -> 0.142 in those three lists. Nothing else: no recording, caption or time is touched.
Run _workspace/book-v3/check_read.py after it.
"""
import sys, io
GO = '--go' in sys.argv
FILES = ['books/read/index.html', 'books/read/index-preview.html']
OLD = '"r": [[0.085, 0.62, 0.27, 0.122], [0.362, 0.62, 0.278, 0.122], [0.645, 0.62, 0.27, 0.122]], "p": 44'
NEW = '"r": [[0.085, 0.62, 0.27, 0.142], [0.362, 0.62, 0.278, 0.142], [0.645, 0.62, 0.27, 0.142]], "p": 44'
ok = True; OUT = []
for f in FILES:
    s = io.open(f, encoding='utf-8', newline='').read()
    c, c2 = s.count(OLD), s.count(NEW)
    left = s.count(', 0.122]') - 3 * c                       # any other frame of that height on any page: only counted, never changed
    if c == 0 and c2 == 3: print(f'{f}: already done (3 lists)'); continue
    if c != 3 or c2 != 0: print(f'{f}: expected 3 lists to change and 0 changed, found {c} and {c2}'); ok = False; continue
    print(f'{f}: 3 lists of three frames, h 0.122 -> 0.142 (other rects of h 0.122 in the file, untouched: {left})')
    OUT.append((f, s, s.replace(OLD, NEW)))
for f, s, t in (OUT if ok else []):                         # both copies or neither
    assert len(s) == len(t)
    if GO: io.open(f, 'w', encoding='utf-8', newline='').write(t); print(f'  written: {f}')
    else: print(f'  (dry run) would write {f}')
print('RESULT:', 'ALL OK' if ok else 'PROBLEMS: nothing was written')
sys.exit(0 if ok else 1)
