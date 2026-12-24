#!/usr/bin/env python3
"""24 Dec 2026, her "여기서" (do it here): Read & listen P1 "Example: higher or lower?" plays what its picture shows.

The picture (pops/P1-1.webp, the Handbook p. 22 example) marks G ("first") and the E above it ("second"). The recording
played C4 then G4 and lit C and G (measured: 261.8 Hz, 392.6 Hz). Now it plays G3 then E4 (the reader's own mapping of
this picture: the C at x 0.4773 is C4, so its G below is G3 and the E above is E4) and lights those keys:
x 0.2978 and 0.5970 (white keys 0.05983 wide, from the C at 0.4773 and the G at 0.7166).
The piano line (14.73-16.27 s) was rendered again with the book's engine (FluidSynth, FluidR3 GM grand, slot 0.62 s,
the same renderer as _workspace/read-time-src-2026-11-20.tgz build_time.py piano2: "C4 G4" rendered there matches the old
recording, correlation 0.92 through the MP3) and spliced in; the spoken part is untouched; length unchanged.
The new MP3 is put in place by the caller; this script changes the data in both copies and gives this one clip a new ?v=.
"""
import sys
OLD = '"mk": [{"k": "key", "t": 14.73, "e": 16.19, "p": 22, "r": [[0.4773, 0.2052, 0.0599, 0.3853]], "n": "C", "snd": 1, "pop": "P1-1"}, {"k": "key", "t": 15.35, "e": 16.19, "p": 22, "r": [[0.7166, 0.2052, 0.0599, 0.3853]], "n": "G", "snd": 1, "pop": "P1-1"}]'
NEW = OLD.replace('[[0.4773,', '[[0.2978,').replace('"n": "C"', '"n": "G"', 1)
NEW = NEW.replace('[[0.7166,', '[[0.5970,').replace('"n": "G", "snd": 1, "pop": "P1-1"}]', '"n": "E", "snd": 1, "pop": "P1-1"}]')
F_OLD = 'audio/P1/03-example-higher-or-lower.mp3?v=1795579333'; F_NEW = 'audio/P1/03-example-higher-or-lower.mp3?v=1798100000'
out = {}
for p in ['books/read/index.html', 'books/read/index-preview.html']:
    s = open(p, encoding='utf-8').read()
    for a, b in [(OLD, NEW), (F_OLD, F_NEW)]:
        c = s.count(a)
        if c != 1: sys.exit('STOP %s: %r found %d times' % (p, a[:70], c))
        s = s.replace(a, b)
    out[p] = s
for p, s in out.items():
    open(p, 'w', encoding='utf-8').write(s); print('fixed', p)
