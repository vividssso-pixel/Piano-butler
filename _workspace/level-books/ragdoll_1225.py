#!/usr/bin/env python3
"""Read & listen, warm-up 1 "Rag doll" (Handbook p. 19): the new words of her 25 Dec 16:36 (Library window 2).

    python3 _workspace/level-books/ragdoll_1225.py [--go]        (dry run by default)

"Flop forward ... Shake them loose" became "Sit tall ... Swing them from the shoulders". The Butler's sentence in
audio/BP/04-finger-numbers.mp3 was voiced again with the book's engine (bm_george, speed 1.04 instead of 0.98 so that it
fits the old slot; every other frame of the file is the old one, same length, so no later time moved). Here: the
line's text, phrase times and highlights, the clip's ?v=; and the two rag doll lines lose the moving drawing
`warm-ragdoll`, which still flops forward: the page's own picture shows instead. DOLLHOUSE: when warm.js holds the new
one, put "anim": "warm-ragdoll" back into the two cues with their "lens". The three older trial pages: text and times only.
"""
import sys, io, re, json
GO = '--go' in sys.argv; NEWV = 'v=1798177200'
OLD = 'One, rag doll: flop forward, arms hanging heavy. Shake them loose, then float the hands up onto the keys.'
NEW = 'One, rag doll: sit tall, arms hanging heavy. Swing them from the shoulders, then float the hands up onto the keys.'
a, b, c = NEW.index('sit tall'), NEW.index('Swing'), len(NEW)
SP = [[22.84, 0, a], [24.02, a, b], [26.21, b, c]]
MK = [{"k": "hi", "t": 22.84, "e": 24.02, "p": 19, "r": [[0.0984, 0.4109, 0.0716, 0.016]]},
      {"k": "hi", "t": 24.02, "e": 26.21, "p": 19, "r": [[0.073, 0.4313, 0.2088, 0.0149]]},
      {"k": "hi", "t": 26.21, "e": 27.86, "p": 19, "r": [[0.073, 0.4473, 0.2361, 0.0149]]},
      {"k": "hi", "t": 27.86, "e": 30.7, "p": 19, "r": [[0.073, 0.4634, 0.2469, 0.0149]]}]
ok = True; out = []
def obj(s, i):
    st = s.rfind('{"t0"', 0, i); o, n = json.JSONDecoder().raw_decode(s[st:]); return st, st + n, o
for f in ['index', 'index-preview', 'lesson', 'rhythm-lesson', 'demo-pictures']:
    p = f'books/read/{f}.html'; s = io.open(p, encoding='utf-8', newline='').read()
    if s.count(NEW) == 1 and OLD not in s: print(p, 'already done'); continue
    if s.count(OLD) != 1: print(p, 'old line found', s.count(OLD), 'times'); ok = False; continue
    st, en, o = obj(s, s.index(OLD)); same = json.dumps(o, ensure_ascii=False) == s[st:en]
    main = f.startswith('index'); o['text'] = NEW
    if 'sp' in o: o['sp'] = SP
    if main:
        o['mk'] = MK; o['cue'].pop('anim'); o.pop('lens')
    s2 = s[:st] + json.dumps(o, ensure_ascii=False) + s[en:]
    if main:
        st, en, q = obj(s2, s2.index('I’m a rag doll! Floppy, floppy.')); q['cue'].pop('anim'); q.pop('lens')
        s2 = s2[:st] + json.dumps(q, ensure_ascii=False) + s2[en:]
    s2, n = re.subn(r'(04-finger-numbers\.mp3\?)v=\d+', r'\g<1>' + NEWV, s2)
    print(p, 'to change; style kept:', same, '| ?v= set', n, '| keys', list(o)); out.append((p, s2))
if ok and GO:
    for p, t in out: io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('RESULT:', 'problem, nothing written' if not ok else 'written' if GO and out else 'nothing to do' if not out else 'dry run: add --go')
