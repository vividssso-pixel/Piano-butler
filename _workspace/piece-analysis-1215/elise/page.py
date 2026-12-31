#!/usr/bin/env python3
"""-> <site>/analysis/beethoven-fur-elise.html and -practice.html (HELD). python3 engrave.py; python3 notes.py; python3 page.py <site>"""
import sys; sys.path.insert(0, '../onepage')
from lib import build, W
from content import *
from score import *
from engrave import P as PP, JOINS, B
lab = lambda b: LABEL[b] or '1'
for x, y in zip(PIECES, PP):
    s = B(y[1], y[2]); up = s[0] == 0 or s[0] in BASE; x.update(id=y[0], show=s, sec=y[3], span=('pickup, ' if up else '') + f"bars {lab(s[up])}-{lab(s[-1])}")
assert len(PIECES) == 18 and sum((x['show'] for x in PIECES), []) == SORDER
HEARD = SHEARD
hi = {b: max(k for k, x in enumerate(HEARD) if x == b) for b in SORDER}; NH = len(HEARD); f9 = HEARD.index(9); u9 = HEARD.index(308); r1 = HEARD.index(0, 1); r2 = hi[9]      # u9: the upbeat to bar 9
assert HEARD[r1] == 0 and HEARD[f9] == 9
build(sys.argv[1], dict(count_at='mid', slug='beethoven-fur-elise', ev='elise', bpm=126, bar=3, order=SORDER, bl=SBL, label=SLABEL, tail=TAIL, next={8: -1, 7: 8, 22: -1, 21: 22}, cstart={0: 2} | {TAIL[b]: x for b, x in CUT.items()},
 rep_start=REP_START, rep_end=REP_END, volta=VOLTA, heard=HEARD, pieces=PIECES, joins=JOINS,
 stretch={37: [1.03, 1.08], 237: [1.16], 75: [1, 1.06, 1.12], 76: [1.12, 1.15, 1.2], 81: [1, 1.05, 1.12], 102: [1.05, 1.12, 1.25], 103: [1.8, 1]}, rates=[.35, .5, .7, .85, 1],
 names={'A': 'Refrain', 'B': 'Episode 1', 'C': 'Episode 2'}, cls={'A': 'A', 'B': 'B', 'C': 'C'},
 parts=[(0, r1, 'A', 'Refrain'), (r1, u9, 'A', 'Refrain again'), (u9, r2, 'A', 'Refrain, part 2'), (r2, hi[23], 'A', 'Refrain, part 2 again'), (hi[23], hi[237], 'B', 'Episode 1'), (hi[237], hi[59], 'A', 'Refrain'), (hi[59], hi[82], 'C', 'Episode 2'), (hi[82], NH, 'A', 'Refrain')],
 keys=[(0, u9, 'm', 'A minor'), (u9, f9 + 2, 'M', 'C'), (f9 + 2, r2, 'm', 'A minor'), (r2, r2 + 2, 'M', 'C'), (r2 + 2, hi[23], 'm', 'A minor'), (hi[23], hi[29], 'M', 'F major'), (hi[29], hi[34], 'M', 'C major'), (hi[34], hi[245], 'm', 'A minor'), (hi[245], hi[48], 'M', 'C'), (hi[48], hi[289], 'm', 'A minor'), (hi[289], hi[92], 'M', 'C'), (hi[92], NH, 'm', 'A minor')],
 dyn=[(0, r1, 'pp'), (hi[77], hi[82], 'pp')], left0=lambda bars: 6.4 if bars[0] == 0 else 3.6,
 home={r1: 'Back to the start.', HEARD.index(108): 'The second ending.', r2: 'Back to bar 9.', hi[122]: 'The second ending.', hi[15]: 'Home!', hi[23]: 'A new place, bright and warm.', hi[35]: 'Wait for it …', hi[38]: 'Home! The tune is back.', hi[59]: 'Now it turns dark.', hi[77]: 'Up, up …', hi[82]: 'Home again!'},
 h1='Für Elise', sub='Ludwig van Beethoven (1770-1827) · Bagatelle in A minor, WoO 59 · written around 1810, printed in 1867',
 title='Beethoven: Für Elise — analysis, piece by piece, with score and sound', desc='Für Elise in eighteen small pieces: our own score, lit as it plays, plain words, how to count it, and the whole rondo (A B A C A) on one map.',
 ptitle='Beethoven: Für Elise — practise it, piece by piece', pdesc='Practise Für Elise one small piece at a time: slowly or at speed, one hand or both, with a beat you can see and hear.',
 maptext='The score has 103 bars. With the repeats you hear bars 1-7 and bars 9-21 twice.', count='Eighteen', slide=' On a phone, long pictures slide sideways. Nine pieces start with a pickup. There the bar before is cut in two: its last notes stand at the start of the next piece.',
 count_how=[f"Three {W('beat', 'beats')} in every {W('bar', 'bar')} ({W('threeeight', '3/8')}). Slowly, count <b>1 + 2 + 3 +</b>. At speed, just feel <b>1 2 3</b>.", "In [[30|bar 30]] four notes fit in a beat: say “one-ee-and-a”.", "In [[77|bar 77]] three notes fit in a beat: say “one-and-a”. The beat itself never gets faster."],
 big='The music goes away twice, once to a bright place and once to a dark one. The first time, E and D♯ lead it home. The second time, a long run down leads it home.',
 ptext='Eighteen small pieces, one at a time. A number like 1+2 is a join: the end of one piece and the start of the next. Pieces 10-12 and 16-18 are the first tune again. Know pieces 1-5, and you know them too.',
 speedtext='The speed is quaver beats in a minute. 126 is the speed of “Listen”. It is our choice: the score gives no number. Where our sound slows a little, the beat slows with it.',
 about='We engraved the score ourselves. We compared every bar twice: once with the 1888 edition, and once, from the last bar back to the first, with the first edition of 1867. Bars are numbered as in modern scholarly editions: both endings of bar 8 are called 8, and both endings of bar 22 are called 22. The pedal marks are the ones printed in the old editions; a few bars have none, although the same music has them elsewhere. Our sound uses the pedal in those bars too. The sound plays this same score with sampled piano notes.',
 topline=True, royal=[dict(piece=0, dir='../../royal-talk-1219', id='1-whose-tune'), dict(piece=12, dir='../../royal-talk-1219', id='2-one-note')],
 KNOW=KNOW, T=T, CHECK=CHECK, SOURCES=SOURCES))
