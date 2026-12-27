#!/usr/bin/env python3
"""Read & listen, Scales and keys (S2 S4 S5 S6): lights that were on the wrong note or key, put right in both copies of the reader. From the repo root:

    python3 _workspace/learn-screen-1223/s_marks.py [--root=.]      then: python3 _workspace/book-v3/check_read.py

Safe to run again. What was wrong:
  Minor scales 2: the natural and the harmonic scale were lit partly on the melodic staff, partly on their own.
  Finding the key 1: "One flat alone is F major" lit the F key of the picture that goes from G sharp to A.
  Relative minor 6: "Play C major, then A natural minor" was lit on the keyboard A to A: the top B and C were lit an octave too low.
  The circle of fifths 5: "C, G, D, A" lit D, C, D and A below; the four red keys go up."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import marks_kit
from marks_kit import write
from scales_screen import NA, HA, an, ah, nt, key
Q = 77; big = (.019, .0118)
S2 = {(1, 0): [], (1, 1): [nt(round(8.76 + .62 * i, 2), 14.02, Q, c, an[i], big) for i, c in enumerate(NA)],
      (1, 2): [nt(14.7, 17.45, Q, HA[6], 'G♯', big)], (1, 3): [nt(round(17.45 + .62 * i, 2), 22.71, Q, c, ah[i], big) for i, c in enumerate(HA)]}
w = lambda i: [.0407 + .02607 * i, .3751, .0261, .4381]
S6 = {(4, 0): [key(t, 12.27, 82, w(i), n, 'S6-5') for t, i, n in ((3.85, 0, 'C'), (4.24, 4, 'G'), (4.69, 8, 'D'), (5.04, 12, 'A'))]}
S5 = {(0, 3): [key(27.1, 30.31, 79, [.5434, .5138, .0869, .1631], 'A')]}
seq = [2, 3, 4, 5, 6, 7]                                               # the example's keyboard runs from A to A: the notes it does not have (B and C above) are not lit
a = lambda i: [round(.2134 + .0746 * i, 4), .1674, .0746, .3874]
S4 = {(5, 1): [key(round(8.17 + .62 * i, 2), round(8.79 + .62 * i, 2) if i < 15 else 18.31, 80, a(j), 'ABCDEFGA'[j], 'S4-3') for i, j in list(enumerate([2, 3, 4, 5, 6, 7])) + [(8 + n, n) for n in range(8)]]}
if __name__ == '__main__': write({'S2': S2, 'S4': S4, 'S5': S5, 'S6': S6}, 'Scales and keys')
