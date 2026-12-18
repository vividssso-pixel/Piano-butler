#!/usr/bin/env python3
"""-> <site>/analysis/mozart-minuet-f-major-k2.html and -practice.html (HELD). python3 engrave.py; python3 notes.py; python3 page.py <site>"""
import sys; sys.path.insert(0, '../onepage')
from lib import build, W
from content import *
from score import *
from engrave import P as PP, JOINS, B
for x, y in zip(PIECES, PP): x.update(id=y[0], show=B(y[1], y[2]), sec=y[3], span=f'bars {y[1]}-{y[2]}')
six = ['1', '+', '2', '+', '3', '+']
build(sys.argv[1], dict(slug='mozart-minuet-f-major-k2', ev='k2', bpm=108, bar=3, order=ORDER, bl=BL, label={b: str(b) for b in ORDER}, next={8: 9},
 rep_start=(), rep_end=REP_END, volta={}, heard=HEARD, pieces=PIECES, joins=JOINS, pics=PICS, stretch={20: [1, 1, 2.4], 24: [1, 1.05, 1.6]}, rates=[.35, .5, .7, .85, 1], grid_slow=.45,
 names={'A': 'A', 'B': 'B', 'A2': 'A′'}, cls={'A': 'A', 'B': 'B', 'A2': 'A2'}, parts=[(0, 8, 'A', 'A'), (8, 16, 'A', 'A again'), (16, 24, 'B', 'B'), (24, 32, 'A2', 'A′')],
 keys=[(0, 16, 'M', 'F major'), (16, 20, 'm', 'G minor'), (20, 32, 'M', 'F major')], left0=lambda bars: 7.4 if bars[0] == 1 else 4.7,
 home={8: 'Again, from the start.', 16: 'A darker colour.', 20: 'The same, one step lower.', 24: 'Home! The first tune is back.', 27: 'A surprise! Wait …', 28: 'And home again.'},
 h1='Minuet in F', sub='Wolfgang Amadeus Mozart (1756-1791) · K. 2 · January 1762, the month he turned six',
 title='Mozart: Minuet in F, K. 2 — analysis, piece by piece, with score and sound', desc='Mozart’s Minuet in F, K. 2, in six small pieces: our own score, lit as it plays, plain words, how to count it, and the whole piece on one map.',
 ptitle='Mozart: Minuet in F, K. 2 — practise it, piece by piece', pdesc='Practise Mozart’s Minuet in F, K. 2, one small piece at a time: slowly or at speed, one hand or both, with a beat you can see and hear.',
 maptext='The score has 24 bars. You hear bars 1-8 twice, so you hear 32. (Your own book may repeat the second half too. The old editions do not.)', count='Six',
 rhythm=f"<p>The piece is in {W('threefour', '3/4')}: three {W('beat', 'beats')} in every {W('bar', 'bar')}.</p><p>Slowly, count <b>1 + 2 + 3 +</b>. At speed, just feel <b>1 2 3</b>. (Say “and” for +.)</p><p>A {W('crotchet', 'crotchet')} lasts one beat. Two {W('quaver', 'quavers')} fit in one beat. A {W('minim', 'minim')} lasts two beats.</p>",
 grids=[(1, 'The pattern', six, '<p>Right hand: two quick notes on beat 1, then one note on 2 and one on 3.</p>'), (4, 'The long stop', six, '<p>The right hand holds its first note for two beats. The left hand plays on every beat.</p>'),
  (7, 'Three in a beat', ['1', '+', 'a', '2', '+', 'a', '3', '+', 'a'], '<p>The triplet: three even notes on beat 1. Say “one-and-a”. The beat stays the same.</p>')],
 big='One little pattern makes most of the piece. It comes down, climbs and turns dark. Then the first tune comes back two times: once it stops on a surprise, once it really goes home.',
 ptext='Six small pieces, one at a time. A number like 1+2 is a join: the end of one piece and the start of the next. Pieces 5 and 6 have the same right hand as piece 1. Piece 4 is piece 3, one step lower.',
 speedtext='The speed is beats in a minute. 108 is the speed of “Listen”. It is our choice: the edition of 1878 gives no speed. At the pause in bar 20 the beat waits too.',
 about='We engraved the score ourselves from the edition of 1878, with its slurs and its pause. We compared every note with a second, free encoding of that edition, and with the first print of 1828 in the bars we could read there. The edition of 1878 gives no speed, no loud and soft, and no fingering. The sound plays this same score with sampled piano notes; its loud and soft are ours.',
 KNOW=KNOW, T=T, CHECK=CHECK, SOURCES=SOURCES))
