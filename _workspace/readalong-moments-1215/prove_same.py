#!/usr/bin/env python3
"""Proof that only F8 changed in Read & listen: in <old> and <new> (index.html or index-preview.html) every chapter but F8
and REG are equal as JSON text, and the rest of the file differs only by the two engine insertions (drawMo).
Usage: prove_same.py <old> <new>"""
import sys, json, rl_io, build_f8
o, n = (open(f, encoding='utf-8').read() for f in sys.argv[1:3])
CO, io_, no = rl_io.get(o, 'CH'); CN, in_, nn = rl_io.get(n, 'CH')
assert [c['k'] for c in CO] == [c['k'] for c in CN]
for a, b in zip(CO, CN):
    if a['k'] != 'F8': assert json.dumps(a, ensure_ascii=False) == json.dumps(b, ensure_ascii=False), a['k']
assert rl_io.get(o, 'REG')[0] == rl_io.get(n, 'REG')[0]
ro = o[:io_] + o[io_ + no:]; rn = n[:in_] + n[in_ + nn:]
for a, b in (build_f8.ENG_HOOK, build_f8.ENG_FN): rn = rn.replace(b, a)
assert ro == rn, 'the rest of the file differs'
f8o = next(c for c in CO if c['k'] == 'F8'); f8n = next(c for c in CN if c['k'] == 'F8')
for a, b in zip(f8o['clips'], f8n['clips']):   # F8 itself: audio, words, times unchanged; only mk and lens
    for x, y in zip(a['l'], b['l']):
        assert {k: v for k, v in x.items() if k not in ('mk', 'lens')} == {k: v for k, v in y.items() if k not in ('mk', 'lens')}
    assert {k: v for k, v in a.items() if k != 'l'} == {k: v for k, v in b.items() if k != 'l'}
print(sys.argv[2], ': chapters', len(CN), '- all but F8 identical; REG identical; rest identical but for drawMo; F8 audio, words and times identical')
