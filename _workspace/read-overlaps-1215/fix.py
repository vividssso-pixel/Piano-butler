#!/usr/bin/env python3
"""Read & listen: the two marks outside F8 that check_read.py section 9 (15 Dec) finds painting a spot twice.
- S3 clip 1 line 3 mark 2 (p. 78, "The key signature at the start of each line says it once, for the whole piece."):
  a box over the end of line 1 AND a two-line box over lines 1-2 from the margin. Now: line 1 from "key signature" to
  its end ("the"), and line 2's "whole piece." only (ends read off p078.webp: line 1 ink to x 0.898; "piece." to 0.188).
- T2 clip 6 line 1 mark 1 (p. 41, the semibreve and minim rest boxes, 'blk'): the two boxes overlapped by 0.0118 of the
  page between the rows; each now ends at the middle of that strip, so they touch.
Exact-once replacements in books/read/index.html and index-preview.html; nothing else changes.
Usage (repo root): python3 _workspace/read-overlaps-1215/fix.py [--write]"""
import sys
R = [('{"k": "hi", "t": 13.86, "e": 19.41, "p": 78, "r": [[0.3497, 0.1372, 0.5138, 0.0193], [0.073, 0.1372, 0.8265, 0.042]]}',
      '{"k": "hi", "t": 13.86, "e": 19.41, "p": 78, "r": [[0.3497, 0.1372, 0.5498, 0.0193], [0.073, 0.1599, 0.117, 0.0193]]}'),
     ('{"k": "blk", "t": 0.2, "e": 10.46, "p": 41, "r": [[0.305, 0.2618, 0.095, 0.064], [0.305, 0.314, 0.095, 0.064]]}',
      '{"k": "blk", "t": 0.2, "e": 10.46, "p": 41, "r": [[0.305, 0.2618, 0.095, 0.0581], [0.305, 0.3199, 0.095, 0.0581]]}')]
for f in ('books/read/index.html', 'books/read/index-preview.html'):
    s = open(f, encoding='utf-8').read()
    for a, b in R:
        assert s.count(a) == 1, (f, s.count(a), a[:50]); s = s.replace(a, b)
    if '--write' in sys.argv: open(f, 'w', encoding='utf-8').write(s)
    print(f, 'ok')
