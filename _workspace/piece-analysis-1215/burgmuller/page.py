#!/usr/bin/env python3
"""-> <site>/analysis/burgmuller-arabesque-op100-2.html and -practice.html (HELD). python3 engrave.py; python3 notes.py; python3 page.py <site>"""
import sys; sys.path.insert(0, '../onepage')
from lib import build, W
from content import *
from score import *
for p in PIECES: p.update(show=list(range(p['bars'][0], p['bars'][1] + 1)), span='bars %d-%d' % p['bars'])
PIECES[5]['span'] = 'bars 24-27, and 28 the second time'
ALL = ['1', 'e', '+', 'a', '2', 'e', '+', 'a']
build(sys.argv[1], dict(slug='burgmuller-arabesque-op100-2', ev='arab', bpm=152, bar=2, order=list(range(1, 34)), bl={b: 2 for b in range(1, 34)}, label={b: str(b) for b in range(1, 34)}, next={10: 0, 27: 0, 9: 10},
 rep_start=REP_START, rep_end=REP_END, volta=VOLTA, heard=HEARD, pieces=PIECES, joins=[[6, 7], [11, 12], [15, 16], [19, 20], [23, 24], [26, 28], [31, 32]],
 stretch={18: [1.08, 1.18], 19: [1.35, 1.6], 33: [1.9, 1.9]}, rates=[.35, .5, .7, .85, 1], grid_slow=.4, names={'A': 'A', 'B': 'B', 'A′': 'A′', 'Coda': 'Coda'}, cls={'A': 'A', 'B': 'B', 'A′': 'A2', 'Coda': 'C'},
 parts=[(0, 10, 'A', 'A'), (10, 18, 'A', 'A again'), (18, 26, 'B', 'B'), (26, 34, 'A′', 'A′'), (34, 42, 'B', 'B again'), (42, 49, 'A′', 'A′ again'), (49, 55, 'Coda', 'Coda')],
 keys=[(0, 6, 'm', 'A minor'), (6, 10, 'M', 'C major'), (10, 14, 'm', 'A minor'), (14, 18, 'M', 'C major'), (18, 55, 'm', 'A minor')],
 dyn=[(0, 6, 'p, cresc.'), (6, 10, ''), (10, 14, 'p, cresc.'), (14, 18, ''), (18, 26, 'f … softer'), (26, 34, 'p … dolce'), (34, 42, 'f … softer'), (42, 49, 'p … dolce'), (49, 55, 'cresc. … f')],
 left0=lambda bars: 6.6 if bars[0] == 1 else 3.6, maxw=lambda p, k: None if k == 'w' and p['id'] != 'p1' else __import__('lib').LASTMAX[k],
 home={10: 'Back to bar 3. The runs again!', 17: 'The second ending.', 18: 'The hands swap.', 26: 'Home! The runs come back.', 34: 'Back to bar 12.', 42: 'Home again.', 49: 'The second ending: the coda begins.', 53: 'Both hands together!'},
 h1='L’arabesque', sub='Friedrich Burgmüller (1806-1874) · No. 2 of 25 easy studies, Op. 100 · printed in 1851',
 title='Burgmüller: L’arabesque, Op. 100 No. 2 — analysis, piece by piece, with score and sound', desc='Burgmüller’s L’arabesque in eight small pieces: our own score, lit as it plays, plain words, how to count it, and the whole piece on one map.',
 ptitle='Burgmüller: L’arabesque, Op. 100 No. 2 — practise it, piece by piece', pdesc='Practise Burgmüller’s L’arabesque one small piece at a time: slowly or at speed, one hand or both, with a beat you can see and hear.',
 maptext='The score has 33 bars, but you hear 55: bars 3-9 and bars 12-26 are played twice, each time with a new ending.', count='Eight',
 rhythm=f"<p>The piece is in {W('twofour', '2/4')}: two beats in every bar.</p><p>Slowly, count every small part: <b>1 e + a 2 e + a</b>. At speed, just feel <b>1</b> and <b>2</b>. (Say “and” for +.) The orange box on the score stands on each beat: four fast notes in each box.</p>",
 grids=[(3, 'The run', ALL, '<p>Four quick notes fill beat 1. The landing note is on beat 2. Then rest.</p>'), (7, 'The answer', ['1', '', '+', '', '2', '', '+', ''], '<p>The right hand waits on beat 1. It comes in on “and”.</p>'),
  (12, 'Long note, quick run', ALL, '<p>The right hand holds for one and a half beats, then plays a short note on the last “and”. The left hand runs.</p>')],
 big='One tiny run builds everything. The right hand has it, then the left hand, and at the end both hands play it together.',
 ptext='Eight small pieces, one at a time. A number like 1+2 is a join: the end of one piece and the start of the next.', speedtext='The speed is beats in a minute. 152 is the speed printed in the score. Bars 18 and 19 slow down, as the score asks, and the beat slows with them.',
 about='We typed every note from the first edition, then two readers compared every bar with the two old editions. The engraving and the bar numbers are ours, the fingering is his own (1851). Both endings are counted, so the last bar is 33. The sound plays this same score with sampled piano notes. The score prints very short marks on the left hand only in bars 1 and 2; we keep the left hand short and light after that too.',
 pics=dict(royal2a=[18, 19], royal2b=[20, 21]), royal=[dict(piece=2, dir='../royal/arabesque', id='1-who-runs-now'), dict(piece=4, dir='../royal/arabesque', id='2-do-not-leave-it-there', strip=['royal2a', 'royal2b'])],
 KNOW=KNOW, T=T, CHECK=CHECK, SOURCES=SOURCES))
