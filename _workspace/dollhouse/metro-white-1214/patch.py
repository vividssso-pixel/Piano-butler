#!/usr/bin/env python3
"""The Butler's Metronome on white (her 14 Dec 00:02 "다른건 다 흰바탕이라 메트로놈도 원 안만 저색 남기고 흰색으로 바꾸자";
Director's note 00:03). Only the site view (?tool=metronome&site=1):
(1) the panel around the watch (.md) is white with the Scale finder panel's thin border (1px #cbcbe0, radius 10px), not cream;
(2) the watch face inside the ring takes the cream the panel had (#f8f1de; it was #fffbf1, which would read as white on white).
Ring, ticks, bow, cameo, numbers, beat dots, buttons, pills, menus and Start unchanged.
Usage: python3 patch.py <drills.src.html> [--write]"""
import sys
R = [
 (".md{max-width:460px;margin:0 auto;text-align:center;color:#26296b;background:#f8f1de;border:1.5px solid rgba(38,41,107,.18);border-radius:28px;padding:18px 16px 24px;",
  ".md{max-width:460px;margin:0 auto;text-align:center;color:#26296b;background:#ffffff;border:1px solid #cbcbe0;border-radius:10px;padding:18px 16px 24px;"),
 ('          <circle cx="150" cy="150" r={MD_R} fill="#fffbf1"/>\n',
  '          <circle cx="150" cy="150" r={MD_R} fill="#f8f1de"/>\n'),
]
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
for old, new in R:
    n = s.count(old)
    if n != 1: sys.exit(f'expected once, found {n}: {old[:60]!r}: not patched')
for old, new in R: s = s.replace(old, new)
if '--write' in sys.argv: open(f, 'w', encoding='utf-8').write(s); print('patched', f)
else: print('dry run OK (%d replacements)' % len(R))
