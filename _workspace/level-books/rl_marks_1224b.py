#!/usr/bin/env python3
"""Read & listen, Handbook p. 80 (Relative minor, first page): the reader's own measures follow the page
(24 Dec 2026, Library window 2).

    python3 _workspace/level-books/rl_marks_1224b.py          (dry run: says what it would change)
    python3 _workspace/level-books/rl_marks_1224b.py --go     (writes books/read/index.html and index-preview.html)

fix_1224.py took the room's three foot lines (LISTEN, SEE ALSO, PRACTISE IT) off the room's first page: they stand on
its last page (p. 81). On p. 80 they sat inside the TRAP block, whose closing rule came under them (769.1 pt of 841.92);
the rule now closes the block under its one line (706.5 pt). Two of the reader's measures of page 80 ended at the old rule:
  1 REG["80"]["trap"]: 0.7822 + 0.1313 = 0.9135 (769.1 pt). Now h 0.057 (to 706.5 pt). No line is cued to it, so in a
    chapter shown as a slice it is the "later" veil over the TRAP block; the veil would cover 62 pt of empty paper.
  2 REG["80"]["body"]: 0.0748 + 0.8387 = 0.9135. Now h 0.7644 (to 706.5 pt), the page's last ink above the page number.
Nothing else: no recording, caption, mark or time is touched (no mark on p. 80 reaches below 0.84 of the page: checked
here before writing). Run _workspace/book-v3/check_read.py after it.
"""
import sys, re, io, json
GO = '--go' in sys.argv
FILES = ['books/read/index.html', 'books/read/index-preview.html']
EDITS = [('"80": {"body": {"b": [0.073, 0.0748, 0.8539, 0.8387]', '"80": {"body": {"b": [0.073, 0.0748, 0.8539, 0.7644]'),
         ('"trap": {"b": [0.073, 0.7822, 0.8539, 0.1313]', '"trap": {"b": [0.073, 0.7822, 0.8539, 0.057]')]
ok = True; OUT = []
for f in FILES:
    s = io.open(f, encoding='utf-8', newline='').read(); t = s
    a = t.find('"80": {"body"'); b = t.find('"81": {"body"')
    if not (0 < a < b and b - a < 900): print(f'{f}: page 80\'s measures not found where expected'); ok = False; continue
    low = [r for m in re.finditer(r'"p": 80, "r": (\[\[[^\]]*\](?:, \[[^\]]*\])*\])', t) for r in json.loads(m.group(1)) if r[1] + r[3] > 0.84]
    if low: print(f'{f}: a mark on p. 80 reaches the place of the old foot lines: {low[:3]}'); ok = False; continue
    if re.search(r'"cue": \{"p": 80, "r": "(trap|body)"\}', t): print(f'{f}: a line is cued to the trap or the body of p. 80: look before changing'); ok = False; continue
    for old, new in EDITS:
        c = t.count(old); c2 = t.count(new)
        if c == 0 and c2 == 1: print(f'{f}: already done: {new[:60]}'); continue
        if c != 1 or not (a <= t.index(old) < b): print(f'{f}: expected 1 of {old!r} inside page 80\'s measures, found {c}'); ok = False; continue
        t = t.replace(old, new); print(f'{f}: {old[:30]} ... {old[-7:]} -> {new[-7:]}')
    if t != s: OUT.append((f, s, t))
for f, s, t in (OUT if ok else []):                                # both copies or neither
    if GO: io.open(f, 'w', encoding='utf-8', newline='').write(t); print(f'  written: {f}')
    else: print(f'  (dry run) would write {f}: length {len(s)} -> {len(t)}')
print('RESULT:', 'ALL OK' if ok else 'PROBLEMS: nothing was written')
sys.exit(0 if ok else 1)
