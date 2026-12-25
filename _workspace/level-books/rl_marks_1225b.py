#!/usr/bin/env python3
"""Read & listen, Handbook pp. 18 and 19: the labels after her 25 Dec 10:20 changes (Library window 2).

    python3 _workspace/level-books/rl_marks_1225b.py          (dry run: says what it would change)
    python3 _workspace/level-books/rl_marks_1225b.py --go     (writes books/read/index.html and index-preview.html)

Run after rl_marks_1225.py (it starts from the lists that script wrote). Her 25 Dec 10:20 ("1,2,3,4 추천대로 그리고
새끼손가락 팔이랑 파인거 없이 잘 이어지도록 고쳐줘"): the list's numbers 1 to 5 now stand on the p. 18 player, so that
part's label list gains five labels; the cues that name them (lab ["1"] ... ["5"], in the file since the chapter was
made) now ring the numbers on the picture. The two hands were drawn again a little smaller, so their ten numbers and
two names moved. Measures are taken from the new Handbook's own text boxes. The boxes of the parts ("b"), every mark,
cue, caption, recording and time stay as they are. Run _workspace/book-v3/check_read.py after it.
"""
import sys, io
GO = '--go' in sys.argv
FILES = ['books/read/index.html', 'books/read/index-preview.html']
PAIRS = [
 [
  "p. 18, the player: \"key level\" and the numbers 1 to 5 on the picture",
  "\"l\": [[\"key level\", [0.0896, 0.3673, 0.0733, 0.0153], 0]]",
  "\"l\": [[\"key level\", [0.0896, 0.3673, 0.0733, 0.0153], 0], [\"1\", [0.3421, 0.3516, 0.006, 0.0118], 0], [\"2\", [0.3105, 0.3682, 0.0079, 0.0118], 0], [\"3\", [0.2742, 0.4269, 0.0081, 0.0118], 0], [\"4\", [0.3756, 0.4723, 0.0084, 0.0118], 0], [\"5\", [0.2507, 0.3496, 0.0082, 0.0118], 0]]"
 ],
 [
  "p. 19, the two hands: ten numbers and two names",
  "[[\"2\", [0.273, 0.1432, 0.007, 0.0105], 0], [\"3\", [0.2474, 0.1341, 0.0072, 0.0105], 0], [\"4\", [0.2194, 0.1395, 0.0075, 0.0105], 0], [\"5\", [0.1958, 0.1564, 0.0073, 0.0105], 0], [\"1\", [0.3007, 0.1777, 0.0053, 0.0105], 0], [\"left hand\", [0.2085, 0.2625, 0.0657, 0.0187], 0], [\"2\", [0.3722, 0.1432, 0.007, 0.0105], 0], [\"3\", [0.3975, 0.1341, 0.0072, 0.0105], 0], [\"4\", [0.4253, 0.1395, 0.0075, 0.0105], 0], [\"5\", [0.449, 0.1564, 0.0073, 0.0105], 0], [\"1\", [0.3461, 0.1777, 0.0053, 0.0105], 0], [\"right hand\", [0.372, 0.2625, 0.0776, 0.0187], 0]]",
  "[[\"2\", [0.2728, 0.1423, 0.0079, 0.0118], 0], [\"3\", [0.247, 0.1331, 0.0081, 0.0118], 0], [\"4\", [0.2188, 0.1385, 0.0084, 0.0118], 0], [\"5\", [0.195, 0.1555, 0.0082, 0.0118], 0], [\"1\", [0.3029, 0.1746, 0.006, 0.0118], 0], [\"left hand\", [0.2085, 0.2625, 0.0657, 0.0187], 0], [\"2\", [0.3715, 0.1423, 0.0079, 0.0118], 0], [\"3\", [0.397, 0.1331, 0.0081, 0.0118], 0], [\"4\", [0.4249, 0.1385, 0.0084, 0.0118], 0], [\"5\", [0.449, 0.1555, 0.0082, 0.0118], 0], [\"1\", [0.3432, 0.1746, 0.006, 0.0118], 0], [\"right hand\", [0.372, 0.2625, 0.0776, 0.0187], 0]]"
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
