#!/usr/bin/env python3
"""-> <site>/analysis/mozart-rondo-d-major-k485.html and -practice.html (HELD). python3 engrave.py; python3 notes.py; python3 page.py <site>"""
import sys; sys.path.insert(0, '../onepage')
from lib import build, W
from content import *
from score import *
from engrave import P as PP, JOINS, B
for x, y in zip(PIECES, PP):
    s = B(y[1], y[2]); up = s[0] in BASE; x.update(id=y[0], show=s, sec='A' if y[3] == 'B' else y[3], span=f"bars {LABEL[BASE.get(s[0], s[0])]}-{LABEL[BASE.get(s[-1], s[-1])]}" + (', from beat 2' if up else ''))
assert len(PIECES) == len(PP) == 27 and sum((x['show'] for x in PIECES), []) == SORDER
H = SHEARD; NH = len(H); n1 = len(H1); i1 = H1.index; i2 = lambda b: 2 * n1 + H2.index(b)
def twice(f): return f(0) + f(n1)
import json, re
_m = json.load(open('eng/meta.json')); vb = lambda n: float(re.search(r'viewBox="([^"]+)"', open(f'eng/svg/{n}.svg').read())[1].split()[2])
build(sys.argv[1], dict(maxw=lambda p, k: max([vb(n) for n, _ in _m[f"{p['id']}-{k}"]] + [{'w': 96, 'n': 50}[k]]), maxj=62, count_at='mid', slug='mozart-rondo-d-major-k485', ev='k485', bpm=132, bar=4, order=SORDER, bl=SBL, label=SLABEL, tail=TAIL, cstart={TAIL[b]: x for b, x in CUT.items()},
 rep_start=REP_START, rep_end=REP_END, volta={}, heard=H, pieces=PIECES, joins=JOINS, pics=PICS, rates=[.35, .5, .7, .85, 1],
 stretch={35: [1, 1, 1.02, 1.06], 52: [1, 1, 1, 1.06], 59: [1, 1.03, 1.06, 1], 94: [1, 1.02, 1.06, 1.12], 111: [1, 1, 1.03, 1.08], 124: [1, 1, 1.02, 1.05], 135: [1, 1, 1, 1.08], 147: [1, 1, 1, 1.08], 155: [1, 1, 1.03, 1.06], 164: [1, 1, 1.05, 1.08], 165: [1.1, 1.12, 1.16, 1.2], 166: [1.22, 1.22, 1.24, 1.24], 167: [1.3, 1.3, 1, 1]},
 names={'A': 'Exposition', 'C': 'Development', 'A2': 'Recapitulation', 'E': 'Coda'}, cls={'A': 'A', 'C': 'C', 'A2': 'A', 'E': 'B'},
 parts=twice(lambda k: [(k, k + n1, 'A', 'Exposition again' if k else 'Exposition')]) + [(i2(60), i2(95), 'C', 'Development'), (i2(95), i2(348), 'A2', 'Recapitulation'), (i2(348), NH, 'E', 'Coda')],
 keys=twice(lambda k: [(k, k + i1(21), 'M', 'D major'), (k + i1(21), k + i1(36), 'm', 'on the way'), (k + i1(36), k + n1, 'M', 'A major')]) +
      [(i2(60), i2(71), 'm', 'on the way'), (i2(71), i2(278), 'M', 'G major'), (i2(278), i2(95), 'm', 'back to D'), (i2(95), i2(103), 'M', 'D major'), (i2(103), i2(112), 'm', 'D minor'), (i2(112), i2(118), 'M', 'F'), (i2(118), i2(125), 'm', 'D min.'), (i2(125), i2(136), 'M', 'D major'), (i2(136), i2(142), 'M', 'B♭'), (i2(142), i2(348), 'M', 'D'), (i2(348), NH, 'M', 'D major')],
 left0=lambda bars: 10.6 if bars[0] == 1 else 7.8,
 home={i1(36): 'The theme, in A major.', i1(43): 'The left hand sings.', n1: 'Back to the start.', n1 + i1(36): 'The theme, in A major.', i2(60): 'Loud and low.', i2(71): 'The theme, in G major.', i2(95): 'Home again, in D.', i2(103): 'Suddenly minor.', i2(112): 'The theme, in F major.', i2(125): 'The left hand sings, in D.', i2(136): 'A surprise: B♭!', i2(148): 'Now it is true: D major.', i2(158): 'The theme says goodbye.', NH - 2: 'The end.'},
 h1='Rondo in D, K. 485', sub='Wolfgang Amadeus Mozart (1756-1791) · Allegro · Vienna, 10 January 1786',
 title='Mozart: Rondo in D, K. 485 — analysis, piece by piece, with score and sound', desc='Mozart’s Rondo in D major, K. 485, in twenty-seven small pieces: our own score, lit as it plays, plain words, how to count it, and the plan of the whole on one map.',
 ptitle='Mozart: Rondo in D, K. 485 — practise it, piece by piece', pdesc='Practise Mozart’s Rondo in D major, K. 485, one small piece at a time: slowly or at speed, one hand or both, with a beat you can see and hear.',
 maptext='The score has 167 bars. Bars 1 to 59 have a repeat sign, so you hear 226.', count='Twenty-seven', slide=' On a phone, long pictures slide sideways. Pieces 4, 10, 14, 16 and 25 start on beat 2: beat 1 is the last note of the piece before.',
 count_how=["Four beats in every bar. The C at the start means 4/4. Slowly, count <b>1 + 2 + 3 + 4 +</b>. At speed, just feel <b>1 2 3 4</b>.", "Four quick notes fit in one beat in [[8|bar 8]]: say “one-ee-and-a”.", "In [[111|bar 111]], [[120|bars 120 to 124]] and [[154|bar 154]] there are three notes in each beat: say “trip-a-let”."],
 big='One theme goes on a journey. It visits B minor, A major, G major, D minor, F major and B♭ major, and each time it sounds a little different. At the end it comes home to D, softly.',
 ptext='Twenty-seven small pieces, one at a time. A number like 1+2 is a join: the end of one piece and the start of the next. Piece 17 is pieces 1 and 2 again. Piece 13 is piece 3 in a new key, and piece 25 is close to piece 10.',
 speedtext='The speed is beats in a minute. 132 is the speed of “Listen”. It is our choice: Mozart wrote only the word Allegro. Where our sound slows a little, the beat slows with it.',
 about='We engraved the score ourselves. We typed the notes from a modern copy, and left out its fingering and its small, added signs for loud and soft. The signs we print are the ones it prints large. Two readers then compared our score with that copy, note by note. Two readers also compared it with the edition of 1871, every note of all 167 bars. The two agree except in a few small places, and there we follow the modern copy. In 1871 the fourth left-hand quaver of bars 5, 6, 13, 14, 99 and 100 is B, and in bars 75 and 76 it is E. The last left-hand chord of bar 41 has F♮. The left hand of bar 115 has C♮. In bar 89 the left-hand D is shorter, in bar 120 the low A starts on beat 1, and bar 154 begins with D and G together. Bar 27 has a turn, and bar 162 has no small note. The small notes of the theme are even quavers. The sound plays this same score with sampled piano notes. Most of its loud and soft, its little slowings and its trills are ours.',
 topline=True, KNOW=KNOW, T=T, CHECK=CHECK, SOURCES=SOURCES))
# after the build (the head lines, the look and the lock, come from onepage/lib.py)
for s in ('', '-practice'):
    f = sys.argv[1] + '/analysis/mozart-rondo-d-major-k485' + s + '.html'; t = open(f, encoding='utf-8').read()
    t = t.replace('Tap a letter or a number', 'Tap a name or a number')
    t = re.sub(r'(<b class="tl [^"]*">[^<]*</b><button class="btn ghost ptab">\d+</button>)', r'<span style="display:inline-flex;align-items:center;gap:5px;white-space:nowrap">\1</span>', t)   # a part's name never stands alone at the end of a row
    t = t.replace('</style><link', '\n@media (min-width:700px) and (max-width:1099px){#map .lscr.long .ls.wd{font-size:13px;padding:0 5px;width:auto;min-width:0}}</style><link', 1)   # iPad: four names and 27 numbers in two rows
    open(f, 'w', encoding='utf-8').write(t)
