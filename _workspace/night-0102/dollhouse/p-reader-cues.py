#!/usr/bin/env python3
"""Read & listen (books/read/index.html and index-preview.html): the two rag doll lines get their moving drawing back,
now that warm.js draws warm-up 1 as Handbook p. 19 does (p-armswing.py + make_read.py). Undoes only the part of
_workspace/level-books/ragdoll_1225.py that took it away: "anim": "warm-ragdoll" in each line's cue, and the line's
"lens" {"k": "warm-ragdoll", "at": [], "full": true} right after the cue (as the other five warm-ups have it).
Words, times, marks and recordings are untouched. THESE ARE THE LIBRARY'S FILES: run it only together with the warm.js
of p-armswing.py (the old warm.js would play the old forward flop under the new words).

  python3 _workspace/night-0102/dollhouse/p-reader-cues.py [--go]     (dry run by default; says "already done" twice when done)"""
import io, json, sys
GO = '--go' in sys.argv
KEYS = ['One, rag doll: sit tall, arms hanging heavy.', 'I’m a rag doll! Floppy, floppy.']
LENS = {"k": "warm-ragdoll", "at": [], "full": True}
ok = True; out = []
for f in ['index', 'index-preview']:
    p = f'books/read/{f}.html'; s = io.open(p, encoding='utf-8', newline='').read()
    for key in KEYS:
        if s.count(key) != 1: print(p, 'line not found once:', key[:30]); ok = False; continue
        i = s.index(key); st = s.rfind('{"t0"', 0, i); o, n = json.JSONDecoder().raw_decode(s[st:])
        if json.dumps(o, ensure_ascii=False) != s[st:st + n]: print(p, 'line not in the expected style'); ok = False; continue
        if o['cue'].get('anim') == 'warm-ragdoll' and o.get('lens') == LENS: print(p, key[:24], 'already done'); continue
        if 'anim' in o['cue'] or 'lens' in o or o['cue'] != {'p': 19, 'r': 'wu6'}: print(p, 'unexpected cue/lens', o['cue'], o.get('lens')); ok = False; continue
        q = {}
        for k, v in o.items():
            q[k] = dict(v, anim='warm-ragdoll') if k == 'cue' else v
            if k == 'cue': q['lens'] = LENS
        s = s[:st] + json.dumps(q, ensure_ascii=False) + s[st + n:]
        print(p, key[:24], 'to change')
    out.append((p, s))
if not ok: sys.exit('stopped: nothing written')
if GO:
    for p, s in out: io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('written; then run check_read.py as usual')
else: print('dry run: nothing written (--go writes)')
