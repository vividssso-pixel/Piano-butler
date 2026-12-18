"""The printed loudness for BOTH hands (19 Dec 2026). MIDI gave each staff only its own marks, so the left hand never heard the p, mf and f that stand
between the staves. Levels by score beat, from the 1878 edition (body.ly); the engine then plays the left hand a little below the right (x .78).
Usage: dynamics.py notes.json   (after mknotes.py; running it twice changes nothing)"""
import json, sys
P, MF, PF, F = .543, .677, .71, .748      # PF: poco f, a little loud: between mf and f
bb = lambda bar, beat=1: 1 + 2 * (bar - 1) + (beat - 1)
MARKS = [(0, MF), (bb(2, 2), P), (bb(4, 2), F), (bb(8, 2), MF), (bb(12, 2), P), (bb(20, 2), MF), (bb(22, 2), P), (bb(24, 2), F), (bb(28, 2), P), (bb(32, 2), MF),
         (bb(36, 2), F), (bb(40, 2), P), (bb(44), P), (bb(52), PF), (bb(54, 2), P), (bb(56, 2), F), (bb(68), F)]
RAMPS = [(bb(12), bb(12, 2), MF, P), (bb(46), bb(47), P, MF), (bb(47), bb(47, 2), MF, P), (bb(51), bb(52), P, MF)]   # the two hairpins, and cresc. in bar 51
ONE = {(bb(35) + .5, 0): 1.0, (bb(44), 0): .95}                                                                      # sf on the high C of bar 35; sfp: the first note of bar 44, then p
def level(b):
    for s, e, x, y in RAMPS:
        if s <= b < e: return x + (y - x) * (b - s) / (e - s)
    return [v for s, v in MARKS if s <= b + 1e-6][-1]
if __name__ == '__main__':
    N = json.load(open(sys.argv[1]))
    for n in N: n[3] = round(ONE.get((n[0], n[4]), level(n[0])), 3)
    assert sum((n[0], n[4]) in ONE for n in N) == 2
    json.dump(N, open(sys.argv[1], 'w'), separators=(',', ':')); print('both hands follow', len(MARKS), 'marks')
