"""Bars 9-13 (#B10): the quaver chords written on top of the treble staff are played by the left hand, crossing over
the right hand's running semiquavers; the encoding keeps them in the upper staff as printed, so notes.json marks them
hand 1 (left) here, for the picture's colours and the 'loud left hand' balance. Run after mknotes.py: crossing.py notes.json"""
import json, sys, collections
f = sys.argv[1]; ns = json.load(open(f))
on = collections.Counter(round(n[0], 3) for n in ns if 32 <= n[0] < 50 and n[4] == 0 and n[1] >= 0.4)
k = 0
for n in ns:
    if 32 <= n[0] < 50 and n[4] == 0 and n[1] >= 0.4 and on[round(n[0], 3)] >= 2: n[4] = 1; k += 1
json.dump(ns, open(f, 'w'), separators=(',', ':')); print('chords to the left hand:', k)
