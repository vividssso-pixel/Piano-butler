#!/usr/bin/env python3
"""-> <site>/analysis/mozart-sonata-c-major-k545-first-movement.html and -practice.html (HELD). python3 engrave.py; python3 notes.py; python3 page.py <site>"""
import sys; sys.path.insert(0, '../onepage')
from lib import build, W
from content import *
from score import *
from engrave import P as PP, JOINS, B
for x, y in zip(PIECES, PP):
    s = B(y[1], y[2]); up = s[0] in BASE; x.update(id=y[0], show=s, sec={'A': 'A', 'B': 'A', 'C': 'C'}.get(y[3], 'R'), span=f"bars {LABEL[BASE.get(s[0], s[0])]}-{SLABEL[s[-1]]}" + (', from beat 2' if up else ''))
assert len(PIECES) == 18 and sum((x['show'] for x in PIECES), []) == SORDER
H = SHEARD; NH = len(H); n1, n2 = len(H1), len(H2); a2 = 2 * n1; b3 = a2 + n2; i1, i2 = H1.index, lambda b: a2 + H2.index(b)
def twice(f): return f(0) + f(1)
build(sys.argv[1], dict(count_at='mid', slug='mozart-sonata-c-major-k545-first-movement', ev='k545i', bpm=126, bar=4, order=SORDER, bl=SBL, label=SLABEL, tail=TAIL, cstart={TAIL[b]: x for b, x in CUT.items()}, next={28: 29},
 rep_start=REP_START, rep_end=REP_END, volta={}, heard=H, pieces=PIECES, joins=JOINS, pics=PICS, rates=[.35, .5, .7, .85, 1], stretch={12: [1, 1, 1, 1.05], 41: [1, 1, 1.03, 1.1], 73: [1, 1, 1.1, 1.3]},
 names={'A': 'Exposition', 'C': 'Development', 'R': 'Recapitulation'}, cls={'A': 'A', 'C': 'C', 'R': 'A'},
 parts=twice(lambda k: [(k * n1, (k + 1) * n1, 'A', 'Exposition again' if k else 'Exposition')]) +
       twice(lambda k: [(i2(29) + k * n2, i2(42) + k * n2, 'C', 'Development again' if k else 'Development'), (i2(42) + k * n2, a2 + (k + 1) * n2, 'R', 'Recapitulation again' if k else 'Recapitulation')]),
 keys=twice(lambda k: [(k * n1, k * n1 + i1(13), 'M', 'C major'), (k * n1 + i1(13), (k + 1) * n1, 'M', 'G major')]) +
      twice(lambda k: [(i2(29) + k * n2, i2(42) + k * n2, 'm', 'minor keys'), (i2(42) + k * n2, i2(50) + k * n2, 'M', 'F major'), (i2(50) + k * n2, i2(58) + k * n2, 'M', 'back to C'), (i2(58) + k * n2, a2 + (k + 1) * n2, 'M', 'C major')]),
 left0=lambda bars: 8 if bars[0] == 1 else 5.2,
 home={i1(13): 'The second subject, in a new key.', i1(25): 'The big trill …', n1: 'Back to the start.', n1 + i1(13): 'The second subject.', i2(29): 'The development. It is dark now.', i2(42): 'The first subject is back. But in F!', i2(50): 'Now the left hand runs.', i2(58): 'The second subject, at home in C.', b3 - 3: 'Home!', b3: 'Back to the development.', b3 + H2.index(42): 'The first subject is back, in F.', NH - 3: 'Home! The end.'},
 h1='Sonata in C, first movement', sub='Wolfgang Amadeus Mozart (1756-1791) · K. 545 · Allegro · Vienna, June 1788',
 title='Mozart: Sonata in C, K. 545, first movement — analysis, piece by piece, with score and sound', desc='The first movement of Mozart’s Sonata in C, K. 545, in eighteen small pieces: our own score, lit as it plays, plain words, how to count it, and the plan of the whole on one map.',
 ptitle='Mozart: Sonata in C, K. 545, first movement — practise it, piece by piece', pdesc='Practise the first movement of Mozart’s Sonata in C, K. 545, one small piece at a time: slowly or at speed, one hand or both, with a beat you can see and hear.',
 maptext='The score has 73 bars. There are two repeats: first the exposition, then the development and recapitulation together. So you hear 146.', count='Eighteen', slide=' On a phone, long pictures slide sideways. Pieces 7 and 18 start on beat 2: beat 1 is the last note of the piece before.',
 count_how=[f"Four beats in every bar ({W('fourfour', 'C means 4/4')}). Slowly, count <b>1 + 2 + 3 + 4 +</b>. At speed, just feel <b>1 2 3 4</b>.", "Four semiquavers fit in one beat ([[5|bar 5]]): say “one-ee-and-a”.", "In [[18|bars 18]] and [[63|63]] the groups start just after the beat. Say the number in the little rest."],
 big='The second subject begins in G major. When it comes back, it is at home in C major. That is the story of the whole piece: going away, getting a little lost, and coming home.',
 ptext='Eighteen small pieces, one at a time. A number like 1+2 is a join: the end of one piece and the start of the next. Pieces 11 and 12 are pieces 1 and 2, higher. Pieces 14 to 18 are close to pieces 3 to 7.',
 speedtext='The speed is beats in a minute. 126 is the speed of “Listen”. It is our choice: the edition of 1878 gives only the word Allegro. Where our sound slows a little, the beat slows with it.',
 about='We engraved the score ourselves. Every note, slur and dot comes from the edition of 1878. We left out its signs for loud and soft, because the first prints have none. We compared the notes with a print from about 1845 and, by computer, with two encodings made by other people. One of them agrees with ours except for a single sharp in bar 23, which the old edition has. The other writes a few small notes differently, and puts the left hand of bars 31 and 32 an octave higher. The sound plays this same score with sampled piano notes. Its loud and soft, its little slowings and its trills are ours.',
 topline=True, KNOW=KNOW, T=T, CHECK=CHECK, SOURCES=SOURCES))
