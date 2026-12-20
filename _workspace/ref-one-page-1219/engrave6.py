#!/usr/bin/env python3
"""Chords that contain a 2nd (two neighbouring letters), engraved clear of each other (the Director's note of 20 Dec 20:03). Run after engrave2-5.py;
it rewrites only these examples in engraved2/3/4.json. LilyPond puts one note of the 2nd on the other side, as it should; but its whole-note heads
then overlap a little, the ledger line of the one runs into the other, accidentals nearly touch, and the next chord stands too close. Here: a small
gap between the two heads, short ledger lines, 0.4 of a space between accidentals, more room between chords.
The list is not typed: every chord of every example in engrave.py ... engrave5.py is read, and all that hold a 2nd (or a doubled step) are taken."""
import json, os, re
from concurrent.futures import ThreadPoolExecutor
import engrave as E1, engrave2 as E2, engrave3 as E3, engrave4 as E4
SRC = {'engraved.json': dict(E1.EX), 'engraved2.json': dict(E2.EX), 'engraved3.json': dict(E3.EX), 'engraved4.json': dict(E4.EX)}
import engrave5 as E5
SRC['engraved5.json'] = dict(E5.EX)
def second(src):
    for c in re.findall(r'(?<!<)<(?!<)([^<>]+)>(?!>)', src):
        c = re.sub(r"\\tweak\s+[\w.-]+\s+(?:\\coral|#\([^)]*\)|\S+)", ' ', c)
        st = sorted('cdefgab'.index(m[0]) + 7 * (m[1].count("'") - m[1].count(',')) for m in re.findall(r"(?<!\S)([a-g])(?:isis|eses|is|es|s)?([,']*)!?(?!\S)", c))
        if any(b - a < 2 for a, b in zip(st, st[1:])): return True
W = r'\new Staff \with { \override Stem.thickness = #-0.9 \override LedgerLineSpanner.length-fraction = #0.12 \override LedgerLineSpanner.minimum-length-fraction = #0.12 } {'
GAP = {'v7': ('1/1', '1/4'), 'v7home': ('1/1', '1/4'), 'x-fr': ('1/2', '1/4')}      # a smaller shortest note = more room
todo = {}
for f, ex in SRC.items():
    for k, s in ex.items():
        if not second(s): continue
        n = s.replace(r'\new Staff {', W + r' \override Score.AccidentalPlacement.padding = #0.4 '); assert n != s, k
        if k == 'x-fr': n = n.replace('#0.12', '#0.07')      # the ledger line of C stops before D
        if k.startswith('fb-'): n = n.replace(r'\with {', r"\with { \override Clef.space-alist.first-note = #'(minimum-fixed-space . 6.0)")      # away from the dots of the clef
        if k in GAP:
            a, b = ('common-shortest-duration = #(ly:make-moment %s)' % x for x in GAP[k]); assert a in n, k; n = n.replace(a, b)
        todo[k] = (f, n)
# Intervals: two notes side by side from middle C. C's ledger line stood right at the next accidental (unison to 4th): shorter ledger lines on all, more room where an accidental follows.
for k, s in SRC['engraved2.json'].items():
    if not k.startswith('iv-'): continue
    n = s.replace(r'\new Staff {', W); assert n != s, k
    if k == 'iv-1-perfect' or re.search(r"c'1 [a-g](is|es|s)", s): a = 'common-shortest-duration = #(ly:make-moment %s)'; assert a % '2/1' in n, k; n = n.replace(a % '2/1', a % '1/1')
    todo[k] = ('engraved2.json', n)
if __name__ == '__main__':
    print('chords with a 2nd in:', ' '.join(k for k in todo if not k.startswith('iv-')))
    with ThreadPoolExecutor(6) as ex: out = dict(ex.map(E1.run, [(k, s) for k, (f, s) in todo.items()]))
    for f in sorted({f for f, _ in todo.values()}):
        p = os.path.join(E1.HERE, f); d = json.load(open(p))
        for k in out:
            if todo[k][0] == f: print(k, round(d[k]['w'], 1), '->', round(out[k]['w'], 1)); d[k] = out[k]
        json.dump(d, open(p, 'w'))
