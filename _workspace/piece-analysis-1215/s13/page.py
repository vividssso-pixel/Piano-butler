#!/usr/bin/env python3
"""-> <site>/analysis/bach-sinfonia-13-a-minor-bwv-799.html and -practice.html (HELD). python3 engrave.py; python3 notes.py; python3 page.py <site>"""
import sys, json, re; sys.path.insert(0, '../onepage')
from lib import build, W
from content import *
from score import *
from engrave import P as PP, JOINS, B
for x, y in zip(PIECES, PP): x.update(id=y[0], show=B(y[1], y[2]), sec=y[3], span=f'bars {y[1]}-{y[2]}')
assert len(PIECES) == len(PP) == 16 and sum((x['show'] for x in PIECES), []) == ORDER
_m = json.load(open('eng/meta.json')); vb = lambda n: float(re.search(r'viewBox="([^"]+)"', open(f'eng/svg/{n}.svg').read())[1].split()[2])
build(sys.argv[1], dict(maxw=lambda p, k: max([vb(n) for n, _ in _m[f"{p['id']}-{k}"]] + [{'w': 96, 'n': 48}[k]]), maxj=52, slug='bach-sinfonia-13-a-minor-bwv-799', ev='s13', bpm=132, bar=3, order=ORDER, bl=BL, label=LABEL,
 rep_start=REP_START, rep_end=REP_END, volta={}, heard=ORDER, pieces=PIECES, joins=JOINS, pics=PICS, rates=[.35, .5, .7, .85, 1],
 stretch={62: [1, 1, 1.05], 63: [1.08, 1.15, 1.25], 64: [1.3, 1.3, 1.3]},
 names={'I': '1st exposition', 'II': '2nd exposition', 'III': '3rd exposition'}, cls={'I': 'A', 'II': 'B', 'III': 'C'},
 parts=[(0, 20, 'I', '1st exposition'), (20, 40, 'II', '2nd exposition'), (40, 64, 'III', '3rd exposition')],
 keys=[(0, 4, 'm', 'A minor'), (4, 8, 'm', 'E minor'), (8, 12, 'm', 'on the way'), (12, 16, 'm', 'A minor'), (16, 20, 'M', 'on the way'), (20, 28, 'M', 'C major'), (28, 36, 'm', 'D minor'), (36, 40, 'M', 'on the way'), (40, 44, 'M', 'G major'), (44, 48, 'm', 'on the way'), (48, 64, 'm', 'A minor')],
 left0=lambda bars: 7.9 if bars[0] == 1 else 5.2,
 home={0: 'The subject: top voice.', 4: 'The subject: middle voice.', 12: 'The subject: bass.', 20: 'The subject in C major: top voice.', 24: 'Changed places: middle voice.', 28: 'The subject in D minor: top voice.', 32: 'Changed places: middle voice.', 36: 'The quick idea.', 40: 'The subject in G major: bass, then middle.', 48: 'Home. The subject: middle voice.', 52: 'The subject: bass.', 56: 'The quick idea.', 59: 'The subject and the quick idea together.', 63: 'An A major chord at the end.'},
 h1='Sinfonia 13 in A minor, BWV 799', sub='Johann Sebastian Bach (1685-1750) · a three-part invention · neat copy of 1723',
 title='Bach: Sinfonia 13 in A minor, BWV 799 — analysis, piece by piece, with score and sound', desc='Bach’s Sinfonia (three-part invention) No. 13 in A minor in sixteen small pieces: our own score, lit as it plays, plain words, and where to find the subject in every voice.',
 ptitle='Bach: Sinfonia 13 in A minor, BWV 799 — practise it, piece by piece', pdesc='Practise Bach’s Sinfonia No. 13 in A minor one small piece at a time: slowly or at speed, one hand or both, with a beat you can see and hear.',
 maptext='It has 64 bars and no repeats.', count='Sixteen',
 count_how=["Three beats in every bar (3/8). Each beat is one quaver. Slowly, count <b>1 + 2 + 3 +</b>. At speed, feel <b>one</b> big beat in a bar.", "In [[21|bar 21]] the left hand has three quick notes, then a longer one that starts on the + of 2.", "In [[36|bar 36]] the first beat has one quick note and two very quick ones. Say “long, quick-quick”: the first note is as long as the other two together."],
 big='Seven notes, up and back. Every voice plays them, high, low and in the middle. At the end they sound together with the quick idea.',
 ptext='Sixteen small pieces, one at a time. A number like 1+2 is a join: the end of one piece and the start of the next. The middle voice is sometimes in the right hand and sometimes in the left, so play each hand alone first.',
 speedtext='The speed is quaver beats in a minute. 132 is the speed of “Listen”. It is our choice: Bach wrote no tempo.',
 about='We engraved the score ourselves. We started from a free score made by someone else, and compared every bar with the edition of 1853. Every note agrees with it. Two old editions differ from it in a few places: bar 44 (one A or two), the last note at the top of bar 51 (B or A), and the octave of the left hand in bars 37 and 38. We follow the edition of 1853. It prints no fingering, no tempo and no loud or soft, so our score has none. The sound plays this same score with sampled piano notes. The subject is a little louder than the other voices; that is our choice, and so is how much we slow down at the end.',
 topline=True, KNOW=KNOW, T=T, CHECK=CHECK, SOURCES=SOURCES))
