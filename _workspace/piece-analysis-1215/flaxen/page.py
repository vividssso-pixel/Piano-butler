#!/usr/bin/env python3
"""-> <site>/analysis/debussy-la-fille-aux-cheveux-de-lin.html and -practice.html (HELD). python3 engrave.py; python3 notes.py; python3 page.py <site>"""
import sys, json, re; sys.path.insert(0, '../onepage')
from lib import build, W
from content import *
from score import *
from engrave import P as PP, JOINS, B
for x, y in zip(PIECES, PP): x.update(id=y[0], show=B(y[1], y[2]), sec='A' if y[2] <= 18 else 'B' if y[2] <= 23 else 'A2', span=f'bars {y[1]}-{y[2]}')
assert len(PIECES) == len(PP) == 12 and sum((x['show'] for x in PIECES), []) == ORDER
json.dump(dict(heard=[str(b) for b in ORDER], pieces=[[str(b) for b in x['show']] for x in PIECES]), open('order.json', 'w'))
_m = json.load(open('eng/meta.json')); vb = lambda n: float(re.search(r'viewBox="([^"]+)"', open(f'eng/svg/{n}.svg').read())[1].split()[2])
build(sys.argv[1], dict(maxw=lambda p, k: max([vb(n) for n, _ in _m[f"{p['id']}-{k}"]] + [{'w': 100, 'n': 50}[k]]), maxj=60, slug='debussy-la-fille-aux-cheveux-de-lin', ev='flaxen', bpm=66, bar=3, order=ORDER, bl=BL, label=LABEL, col={int(k): v for k, v in json.load(open('cols.json')).items()},
 rep_start=REP_START, rep_end=REP_END, volta={}, heard=ORDER, pieces=PIECES, joins=JOINS, pics=PICS, rates=[.5, .67, .8, .9, 1],
 stretch={4: [1, 1.03, 1.05], 7: [1, 1.03, 1.08], 11: [1, 1.08, 1.2], 16: [1, 1, 1.08], 18: [1, 1.02, 1.08], 19: [.92] * 3, 20: [.9] * 3, 21: [.88, .88, 1], 22: [.96, .98, 1.02], 23: [1, 1.08, 1.2], 27: [1, 1.12, 1.22], 32: [1, 1.03, 1.06], 33: [1.03, 1.05, 1.07], 34: [1.1, 1.13, 1.16], 35: [1.18, 1.22, 1.3], 36: [1.25] * 3, 37: [1.25] * 3, 38: [1.25] * 3, 39: [1.25] * 3},
 names={'A': 'A', 'B': 'B', 'A2': 'A′'}, cls={'A': 'A', 'B': 'B', 'A2': 'A2'},
 parts=[(0, 18, 'A', 'A'), (18, 23, 'B', 'B'), (23, 39, 'A2', 'A′')],
 keys=[(0, 11, 'M', 'G♭ major'), (11, 18, 'm', 'on the way'), (18, 21, 'M', 'E♭ major'), (21, 23, 'm', 'moving'), (23, 39, 'M', 'G♭ major')],
 left0=lambda bars: 14 if bars[0] == 1 else 11.4,
 home={0: 'The tune, alone.', 4: 'An answer in chords.', 7: 'The tune again.', 11: 'The climb.', 13: 'Quick, quick, long.', 16: 'Down the steps.', 18: 'E♭ major: a little livelier.', 21: 'The top line, twice.', 23: 'Very soft chords.', 27: 'The tune, high above.', 32: 'A whisper.', 35: 'The last chord.'},
 h1='The girl with the flaxen hair', sub='Claude Debussy (1862-1918) · Preludes, Book 1, No. 8 · 1910',
 title='Debussy: The girl with the flaxen hair — analysis, piece by piece, with score and sound', desc='Debussy’s prelude The girl with the flaxen hair (La fille aux cheveux de lin) in twelve small pieces: our own score, lit as it plays, plain words, the French words explained, and how to count it.',
 ptitle='Debussy: The girl with the flaxen hair — practise it, piece by piece', pdesc='Practise Debussy’s prelude The girl with the flaxen hair one small piece at a time: slowly or at speed, one hand or both, with a beat you can see and hear.',
 maptext='It has 39 bars and no repeats.', count='Twelve',
 count_how=["Three beats in every bar (3/4). Each beat is one crotchet. Slowly, count <b>1 + 2 + 3 +</b>.", "The tune has one quaver and two semiquavers in a beat. Say “long, quick-quick”.", "In [[22|bar 22]] there are three quick notes on the + of 1. Fit them evenly into half a beat."],
 big='A tune of five notes, played alone, then with new chords, then high above a held chord. The loudest place is only mf. Listen for the colours, not for power.',
 ptext='Twelve small pieces, one at a time. A number like 1+2 is a join: the end of one piece and the start of the next. The key signature has six flats, so check every B, E, A, D, G and C before you play.',
 speedtext='The speed is beats in a minute. 66 is the speed Debussy printed. Where our sound slows a little (Cédez, and the end), the beat slows with it.',
 about='We engraved the score ourselves, from the first edition of 1910. It prints no fingering and no pedal signs, so our score has none. A few ties and long slurs that cross from one hand to the other are left out, and so are a bracket in bar 18 and the small words “très peu” in bar 15. The sound plays this same score with sampled piano notes. The printed p, pp and mf are followed; how loud each note is, and how much we slow down, is our choice.',
 topline=True, KNOW=KNOW, T=T, CHECK=CHECK, SOURCES=SOURCES))
