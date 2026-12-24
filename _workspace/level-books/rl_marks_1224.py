#!/usr/bin/env python3
"""Read & listen, Handbook p. 44 (Triplets): the reader's own measures follow the page (24 Dec 2026, Library window 2).

    python3 _workspace/level-books/rl_marks_1224.py          (dry run: says what it would change)
    python3 _workspace/level-books/rl_marks_1224.py --go     (writes books/read/index.html and index-preview.html)

fix_1224.py made the box under "Triplets" one line taller (15.6 pt of 841.92: 0.0185 of the page) and wrote a count
under each pizza. Two things in the reader were measured on the old page:
  1 REG["44"]["more"]: the part of the page that is veiled "later" until the reader reaches it. It ended at the old
    box's foot (0.5722 + 0.1806 = 0.7528 = 633.9 pt); the count row would show under the veil. Now 0.1991 (649.5 pt).
  2 the three yellow frames that light one pizza at a time ("k": "blk", h 0.122, to 624.7 pt): each would stop just
    above its count. Now h 0.142 (to 641.6 pt), so a frame holds the pizza, its words and its count.
Nothing else: no recording, caption or time is touched. Run _workspace/book-v3/check_read.py after it.
"""
import sys, re, io
GO = '--go' in sys.argv
FILES = ['books/read/index.html', 'books/read/index-preview.html']
EDITS = [('"more": {"b": [0.073, 0.5722, 0.8539, 0.1806]', '"more": {"b": [0.073, 0.5722, 0.8539, 0.1991]', 1, True),
         ('"r": [[0.085, 0.62, 0.27, 0.122]], "p": 44', '"r": [[0.085, 0.62, 0.27, 0.142]], "p": 44', 3, False),
         ('"r": [[0.362, 0.62, 0.278, 0.122]], "p": 44', '"r": [[0.362, 0.62, 0.278, 0.142]], "p": 44', 3, False),
         ('"r": [[0.645, 0.62, 0.27, 0.122]], "p": 44', '"r": [[0.645, 0.62, 0.27, 0.142]], "p": 44', 3, False)]
ok = True
for f in FILES:
    s = io.open(f, encoding='utf-8', newline='').read(); t = s
    for old, new, n, in_p44 in EDITS:
        c = t.count(old); c2 = t.count(new)
        if c == 0 and c2 == n: print(f'{f}: already done: {new[:44]}'); continue
        if c != n: print(f'{f}: expected {n} of {old!r}, found {c}'); ok = False; continue
        if in_p44:                                              # this measure must be page 44's (other pages may share the numbers)
            i = t.index(old); j = t.rindex('"body"', 0, i); k = t.rfind('"44": {', 0, i)
            if k < 0 or j - k > 12: print(f'{f}: the "more" measure found is not page 44\'s'); ok = False; continue
        t = t.replace(old, new); print(f'{f}: {n} x {old[:46]} -> {new[len(new) - 22:]}')
    if t != s and ok:
        if GO: io.open(f, 'w', encoding='utf-8', newline='').write(t); print(f'  written: {f}')
        else: print(f'  (dry run) would write {f}: {sum(1 for a, b in zip(s, t) if a != b)} characters differ, length {len(s)} -> {len(t)}')
print('RESULT:', 'ALL OK' if ok else 'PROBLEMS: nothing should be written')
sys.exit(0 if ok else 1)
