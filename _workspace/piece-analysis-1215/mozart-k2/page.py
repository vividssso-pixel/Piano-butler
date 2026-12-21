#!/usr/bin/env python3
"""-> <site>/analysis/mozart-minuet-f-major-k2.html and -practice.html (HELD). python3 engrave.py; python3 notes.py; python3 page.py <site>"""
import sys; sys.path.insert(0, '../onepage')
from lib import build, W
from content import *
from score import *
from engrave import P as PP, JOINS, B
for x, y in zip(PIECES, PP): x.update(id=y[0], show=B(y[1], y[2]), sec=y[3], span=f'bars {y[1]}-{y[2]}')
build(sys.argv[1], dict(count_at='mid', slug='mozart-minuet-f-major-k2', ev='k2', bpm=108, bar=3, order=ORDER, bl=BL, label={b: str(b) for b in ORDER}, next={8: 9},
 rep_start=(), rep_end=REP_END, volta={}, heard=HEARD, pieces=PIECES, joins=JOINS, pics=PICS, stretch={20: [1, 1, 2.4], 24: [1, 1.05, 1.6]}, rates=[.35, .5, .7, .85, 1],
 names={'A': 'A', 'B': 'B', 'A2': 'A′'}, cls={'A': 'A', 'B': 'B', 'A2': 'A2'}, parts=[(0, 8, 'A', 'A'), (8, 16, 'A', 'A again'), (16, 24, 'B', 'B'), (24, 32, 'A2', 'A′')],
 keys=[(0, 16, 'M', 'F major'), (16, 20, 'm', 'G minor'), (20, 32, 'M', 'F major')], left0=lambda bars: 7.4 if bars[0] == 1 else 4.7,
 home={8: 'Again, from the start.', 16: 'A darker colour.', 20: 'The same, one step lower.', 24: 'Home! The first tune is back.', 27: 'A surprise! Wait …', 28: 'And home again.'},
 h1='Minuet in F', sub='Wolfgang Amadeus Mozart (1756-1791) · K. 2 · January 1762, the month he turned six',
 title='Mozart: Minuet in F, K. 2 — analysis, piece by piece, with score and sound', desc='Mozart’s Minuet in F, K. 2, in six small pieces: our own score, lit as it plays, plain words, how to count it, and the whole piece on one map.',
 ptitle='Mozart: Minuet in F, K. 2 — practise it, piece by piece', pdesc='Practise Mozart’s Minuet in F, K. 2, one small piece at a time: slowly or at speed, one hand or both, with a beat you can see and hear.',
 maptext='The score has 24 bars. You hear bars 1-8 twice, so you hear 32. (Your own book may repeat the second half too. The old editions do not.)', count='Six',
 count_how=[f"Three beats in every bar ({W('threefour', '3/4')}). Slowly, count <b>1 + 2 + 3 +</b>. At speed, just feel <b>1 2 3</b>.", f"Two quavers fit in one beat ([[1|bar 1]]). A {W('minim', 'minim')} lasts two beats ([[4|bar 4]]).", "In [[7|bar 7]] three notes fit in beat 1: say “one-and-a”."],
 big='One little pattern makes most of the piece. It comes down, climbs and turns dark. Then the first tune comes back two times: once it stops on a surprise, once it really goes home.',
 ptext='Six small pieces, one at a time. A number like 1+2 is a join: the end of one piece and the start of the next. Pieces 5 and 6 have the same right hand as piece 1. Piece 4 is piece 3, one step lower.',
 speedtext='The speed is beats in a minute. 108 is the speed of “Listen”. It is our choice: the edition of 1878 gives no speed. At the pause in bar 20 the beat waits too.',
 about='We engraved the score ourselves from the edition of 1878, with its slurs and its pause. We compared every note with a second, free encoding of that edition, and with the first print of 1828 in the bars we could read there. The edition of 1878 gives no speed, no loud and soft, and no fingering. The sound plays this same score with sampled piano notes; its loud and soft are ours.',
 topline=True, KNOW=KNOW, T=T, CHECK=CHECK, SOURCES=SOURCES))
