#!/usr/bin/env python3
"""Read & listen, Handbook pp. 18, 19, 20: the labels that moved with the new drawings (25 Dec 2026, Library window 2).

    python3 _workspace/level-books/rl_marks_1225.py          (dry run: says what it would change)
    python3 _workspace/level-books/rl_marks_1225.py --go     (writes books/read/index.html and index-preview.html)

The posture and finger-number pictures were drawn again (fix_1225.py, her 24 Dec 23:05). Their small labels ("key
level", "a soft ball", the ten finger numbers and "left hand" / "right hand", "elbow leads") now sit in other places,
so the reader's own measures of those labels (REG, the "l" lists of pp. 18, 19 and 20) are set to where the words are
on the new pages (taken from the new Handbook's own text boxes). The boxes of the parts ("b"), every mark, cue,
caption, recording and time stay as they are: no sentence moved. Run _workspace/book-v3/check_read.py after it.
"""
import sys, io
GO = '--go' in sys.argv
FILES = ['books/read/index.html', 'books/read/index-preview.html']
PAIRS = [
 [
  "p. 18, the player: \"key level\"",
  "[\"key level\", [0.0894, 0.3869, 0.0756, 0.0142], 0]",
  "[\"key level\", [0.0896, 0.3673, 0.0733, 0.0153], 0]"
 ],
 [
  "p. 18, the hand on a ball: \"a soft ball\"",
  "[\"a soft ball\", [0.6778, 0.6701, 0.0859, 0.0151], 0]",
  "[\"a soft ball\", [0.8051, 0.6725, 0.0853, 0.0155], 0]"
 ],
 [
  "p. 19, the two hands: ten numbers and two names",
  "[[\"2\", [0.2228, 0.1668, 0.005, 0.0071], 0], [\"3\", [0.1997, 0.1616, 0.0051, 0.0071], 0], [\"4\", [0.1767, 0.165, 0.0053, 0.0071], 0], [\"5\", [0.1538, 0.1727, 0.0052, 0.0071], 0], [\"1\", [0.266, 0.201, 0.0038, 0.0071], 0], [\"left hand\", [0.1723, 0.2371, 0.0397, 0.0107], 0], [\"2\", [0.3592, 0.1668, 0.005, 0.0071], 0], [\"3\", [0.3821, 0.1616, 0.0051, 0.0071], 0], [\"4\", [0.405, 0.165, 0.0053, 0.0071], 0], [\"5\", [0.428, 0.1727, 0.0052, 0.0071], 0], [\"1\", [0.3172, 0.201, 0.0038, 0.0071], 0], [\"right hand\", [0.3739, 0.2371, 0.0473, 0.0107], 0]]",
  "[[\"2\", [0.273, 0.1432, 0.007, 0.0105], 0], [\"3\", [0.2474, 0.1341, 0.0072, 0.0105], 0], [\"4\", [0.2194, 0.1395, 0.0075, 0.0105], 0], [\"5\", [0.1958, 0.1564, 0.0073, 0.0105], 0], [\"1\", [0.3007, 0.1777, 0.0053, 0.0105], 0], [\"left hand\", [0.2085, 0.2625, 0.0657, 0.0187], 0], [\"2\", [0.3722, 0.1432, 0.007, 0.0105], 0], [\"3\", [0.3975, 0.1341, 0.0072, 0.0105], 0], [\"4\", [0.4253, 0.1395, 0.0075, 0.0105], 0], [\"5\", [0.449, 0.1564, 0.0073, 0.0105], 0], [\"1\", [0.3461, 0.1777, 0.0053, 0.0105], 0], [\"right hand\", [0.372, 0.2625, 0.0776, 0.0187], 0]]"
 ],
 [
  "p. 19, arm glide: \"elbow leads\"",
  "[\"elbow leads\", [0.7998, 0.3747, 0.0417, 0.0053], 0]",
  "[\"elbow leads\", [0.8326, 0.3652, 0.076, 0.0118], 0]"
 ],
 [
  "p. 20, Example 2: three \"key level\"",
  "[[\"key level\", [0.0991, 0.2058, 0.0444, 0.0089], 1], [\"key level\", [0.377, 0.2058, 0.0444, 0.0089], 1], [\"key level\", [0.6549, 0.2058, 0.0444, 0.0089], 1]]",
  "[[\"key level\", [0.1029, 0.194, 0.0564, 0.0118], 1], [\"key level\", [0.3812, 0.194, 0.0564, 0.0118], 1], [\"key level\", [0.6592, 0.194, 0.0564, 0.0118], 1]]"
 ]
]
ok = True; OUT = []
for f in FILES:
    s = io.open(f, encoding='utf-8', newline='').read(); t = s; done = 0
    for name, old, new in PAIRS:
        c, c2 = t.count(old), t.count(new)
        if c == 0 and c2 == 1: done += 1; continue
        if c != 1: print(f'{f}: {name}: expected the old list once, found it {c} times'); ok = False; continue
        t = t.replace(old, new)
    if done == len(PAIRS): print(f'{f}: already done ({done} lists)'); continue
    print(f'{f}: {len(PAIRS) - done} label lists set to the new places ({len(t) - len(s):+d} characters)')
    OUT.append((f, s, t))
for f, s, t in (OUT if ok else []):                         # both copies or neither
    if GO: io.open(f, 'w', encoding='utf-8', newline='').write(t); print(f'  written: {f}')
print('RESULT:', 'problem: nothing written' if not ok else ('written' if GO and OUT else 'nothing to do' if not OUT else 'dry run: add --go'))
