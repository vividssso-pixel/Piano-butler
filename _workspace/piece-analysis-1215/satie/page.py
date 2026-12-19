#!/usr/bin/env python3
"""-> <site>/analysis/satie-gymnopedie-1.html and -practice.html (HELD). python3 engrave.py; python3 notes.py; python3 page.py <site>"""
import sys; sys.path.insert(0, '../onepage')
from lib import build, W
from content import *
from score import *
from engrave import P as PP, JOINS, B
for x, y in zip(PIECES, PP):
    s = B(y[1], y[2]); up = s[0] in BASE; x.update(id=y[0], show=s, sec=y[3], span=('pickup, ' if up else '') + f"bars {SLABEL[s[up]]}-{SLABEL[s[-1]]}")
assert len(PIECES) == 12 and sum((x['show'] for x in PIECES), []) == SORDER
H = SORDER; NH = len(H); at = H.index; half = at(40); one = ['1', '2', '3']
build(sys.argv[1], dict(slug='satie-gymnopedie-1', ev='gym1', bpm=72, bar=3, order=SORDER, bl=SBL, label=SLABEL, tail=TAIL, cstart={TAIL[b]: x for b, x in CUT.items()},
 rep_start=(), rep_end=(), volta={}, heard=H, pieces=PIECES, joins=JOINS, pics=PICS, rates=[.35, .5, .7, .85, 1], grid_slow=.5,
 stretch={37: [1, 1.04, 1.1], 38: [1, 1, 1.12], 39: [1, 1, 1.35], 76: [1, 1.05, 1.12], 77: [1, 1, 1.15], 78: [1, 1.15, 1.7]},
 names={'A': 'A', 'B': 'B', 'B2': 'B′'}, cls={'A': 'A', 'B': 'B', 'B2': 'B'}, parts=[(0, at(22), 'A', 'A'), (at(22), half, 'B', 'B'), (half, at(61), 'A', 'A'), (at(61), NH, 'B2', 'B′')],
 keys=[(0, at(22), 'M', 'D major'), (at(22), at(231), 'm', 'C♮ and F♮'), (at(231), half, 'M', 'D major'), (half, at(61), 'M', 'D major'), (at(61), at(270), 'm', 'C♮ and F♮'), (at(270), NH, 'm', 'D minor')],
 dyn=[(0, at(9), 'pp'), (at(9), at(13), 'f'), (at(13), at(22), 'pp'), (at(22), half, 'p'), (half, at(48), 'pp'), (at(48), at(52), 'f'), (at(52), at(61), 'pp'), (at(61), NH, 'p')],
 left0=lambda bars: 8.6 if bars[0] == 1 else 5.6,
 home={at(5): 'Here is the tune.', at(9): 'One long note. Listen to the chords.', at(23): 'The low D stays.', at(39): 'A bright chord.', half: 'And again, from the start.', at(62): 'The low D stays.', at(72): 'Listen! F♮.', at(78): 'A dark chord. Let it fade.'},
 h1='Gymnopédie No. 1', sub='Erik Satie (1866-1925) · Lent et douloureux · written in 1888',
 title='Satie: Gymnopédie No. 1 — analysis, piece by piece, with score and sound', desc='Satie’s first Gymnopédie in twelve small pieces: our own score, lit as it plays, plain words, how to count it, and why the same music ends once bright and once dark.',
 ptitle='Satie: Gymnopédie No. 1 — practise it, piece by piece', pdesc='Practise Satie’s first Gymnopédie one small piece at a time: slowly or at speed, one hand or both, with a beat you can see and hear.',
 maptext='It has 78 bars and no repeat signs. The second half starts like the first, but ends in another colour.', count='Twelve', slide=' On a phone, long pictures slide sideways. Pieces 5, 6, 11 and 12 start with a pickup. Their first note is the last note of the bar before. The left hand still holds its chord there.',
 rhythm=f"<p>The piece is in {W('threefour', '3/4')}: three {W('beat', 'beats')} in every {W('bar', 'bar')}. It is slow. Count <b>1 2 3</b> and do not hurry.</p><p>The low note lasts three beats. The chord is a {W('minim', 'minim')}: it comes on 2 and lasts for 2 and 3.</p><p>The hard part is the waiting. Keep counting in the long notes.</p>",
 grids=[(1, 'The left hand', one, '<p>Low note on 1. Chord on 2. Hold on 3.</p>'), (5, 'The tune comes in late', one, '<p>The right hand waits on 1. It starts on 2, together with the chord.</p>'), (6, 'Both hands', one, '<p>The right hand plays on every beat.</p>'), (37, 'The bar that is different', one, '<p>The left hand plays on every beat. The right hand holds its F♯ and plays on 2 and 3 as well.</p>')],
 big='The same music comes twice. The first time it ends in D major, the second time in D minor. The big difference is one key: F♯ or F♮.',
 ptext='Twelve small pieces, one at a time. A number like 1+2 is a join: the end of one piece and the start of the next. Pieces 7-11 have the same notes as pieces 1-5. So learn pieces 1-6, and only piece 12 is new.',
 speedtext='The speed is beats in a minute. 72 is the speed of “Listen”. It is our choice: the print gives only words, “slow and sad”. Where our sound slows a little, the beat slows with it.',
 about='We engraved the score ourselves from the print that Satie published in 1895, with its slurs and its loud and soft signs. To make it easier to read, each chord stands on one staff here; the old print often splits it between the two. Slurs that the old print breaks at a line end are joined. We compared every note with Satie’s manuscript and with a second, free encoding. The pitches agree, but in the manuscript the left hand’s last chord of each half is an octave lower. The sound plays this same score with sampled piano notes; it lets the left hand ring to the end of each bar, as the pedal does.',
 KNOW=KNOW, T=T, CHECK=CHECK, SOURCES=SOURCES))
