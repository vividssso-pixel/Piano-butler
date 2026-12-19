#!/usr/bin/env python3
"""Third part (her 19 Dec 17:11, "겹치는 거 없이?"): examples for the sheets that gave an entry away -> engraved3.json. As engrave.py / engrave2.py."""
import json, os
from concurrent.futures import ThreadPoolExecutor
from engrave import run, HERE
from engrave2 import st, lab, semis, ACC, CO, NT, R, LY
EX = {}
SP = r"\override Score.SpacingSpanner.common-shortest-duration = #(ly:make-moment 1/2) \override Staff.Accidental.color = \coral"
# whole-tone scale
W = "c' d' e' fis' gis' ais' c''"; v = [semis(x) for x in W.split()]; assert [b - a for a, b in zip(v, v[1:])] == [2] * 6
EX['sc-whole'] = st(' '.join(x + '4' for x in W.split()), extra=SP)
# the modes on the white keys, the note that gives each its colour in coral; steps checked against the notes
MODES = {'ionian': ("c'", 'TTSTTTS', None), 'dorian': ("d'", 'TSTTTST', 5), 'phrygian': ("e'", 'STTTSTT', 1), 'lydian': ("f'", 'TTTSTTS', 3), 'mixolydian': ("g'", 'TTSTTST', 6), 'aeolian': ("a'", 'TSTTSTT', None), 'locrian': ("b'", 'STTSTTT', 4)}
for k, (first, steps, hot) in MODES.items():
    L = 'cdefgab'; i = L.index(first[0]); ns = [L[(i + j) % 7] + "'" * (1 + (i + j) // 7) for j in range(8)]
    v = [semis(x) for x in ns]; assert ''.join({1: 'S', 2: 'T'}[b - a] for a, b in zip(v, v[1:])) == steps, k
    EX['mo-' + k] = st(' '.join((CO if j == hot else '') + x + '4' for j, x in enumerate(ns)), extra=SP)
# V7 going home: V7b -> I, V7d -> Ib
EX['v7home'] = lab(f"<b' d'' f'' {R}g''>1 <{R}c'' e'' g''>1 <f' {R}g' b' d''>1 <e' g' {R}c''>1", ['V7b', 'I', 'V7d', 'Ib'])
# how long an accidental lasts: coral = sharp
C2 = r"\once \override NoteHead.color = \coral \once \override Stem.color = \coral "
EX['acc-bar'] = (r'\score { << \new Staff { \clef treble \numericTimeSignature \time 4/4 \override Staff.Accidental.color = \coral \new Voice = "v" { ' + C2 + "fis'4 g' " + C2 + r"fis' g' | f'4 g' f'2 } "
                 r'\bar "||" } \new Lyrics \lyricsto "v" { ' + LY + '"F♯" "G" "F♯" "G" "F" "G" "F" } >> }')
if __name__ == '__main__':
    with ThreadPoolExecutor(6) as ex: out = dict(ex.map(run, EX.items()))
    json.dump(out, open(os.path.join(HERE, 'engraved3.json'), 'w')); print(len(out), 'examples', {k: (round(v['w'], 1), round(v['h'], 1)) for k, v in out.items()})
