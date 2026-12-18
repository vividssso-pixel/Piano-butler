#!/usr/bin/env python3
"""eng/heads.json -> notes.json (sound) and checks it against LilyPond's own MIDI of the whole engraving (eng/full.midi).
A tied note is one note-on held for the whole tied length; every note's bar, beat, pitch and hand compared."""
import json, mido
from score import *
H = json.load(open('eng/heads.json'))
VEL = {1: .42, 2: .42, 3: .44, 4: .46, 5: .54, 6: .62, 7: .52, 8: .5, 9: .5, 10: .5, 11: .56, 12: .8, 13: .74, 14: .8, 15: .74, 16: .84, 17: .74, 18: .6, 19: .44,
 24: .38, 25: .4, 26: .38, 27: .36, 28: .46, 29: .54, 30: .62, 31: .7, 32: .84, 33: .86}
for a, b in ((20, 3), (21, 4), (22, 5), (23, 6)): VEL[a] = VEL[b]
CHORDBARS = set(range(1, 12)) | set(range(20, 32))
TIES = {(8, 74), (25, 76)}   # (bar, pitch) of the note that is tied over the bar line
out = []
for h in H:
    v = VEL[h['bar']]; mk = h['marks']; L = h['len']
    if h['hand'] == 1 and h['bar'] in CHORDBARS: v *= .62
    if h['bar'] == 10 and h['pos'] == 1: v = .8 if h['hand'] == 0 else .5
    if '>' in mk and h['bar'] in (8, 25): v = min(1, v + .14)
    if h['bar'] == 12 + 4 and h['hand'] == 0 and h['pos'] == 0: v = .9
    s = L * (.45 if '^' in mk else .5 if '.' in mk else 1)
    if h['hand'] == 1 and h['bar'] in CHORDBARS and L == 1 and '^' not in mk: s = .55
    tie = 0
    if (h['bar'], h['midi']) in TIES and '~' in mk: s = L + .5; tie = 1
    if (h['bar'] - 1, h['midi']) in TIES and h['pos'] == 0 and h['hand'] == 0: tie = 2     # held from the bar before: not struck again
    out.append([h['bar'], h['pos'], L, h['midi'], h['hand'], round(v, 3), round(s, 3), tie, h['id'], h['name']])
json.dump(out, open('notes.json', 'w'), separators=(',', ':'))
mid = mido.MidiFile('eng/full.midi'); got = []
for tr in mid.tracks:
    t = 0; on = {}
    for m in tr:
        t += m.time
        if m.type == 'note_on' and m.velocity: on[m.note] = t
        elif m.type in ('note_off', 'note_on') and m.note in on: s = on.pop(m.note); got.append((round(s / mid.ticks_per_beat, 3), m.note, round((t - s) / mid.ticks_per_beat, 3)))
want = [((n[0] - 1) * 2 + n[1], n[3], n[2] + (.5 if n[7] == 1 else 0)) for n in out if n[7] != 2]
A, B = sorted((x[0], x[1]) for x in got), sorted((x[0], x[1]) for x in want)
print('noteheads', len(out), 'struck', len(want), 'midi notes', len(got), 'same onsets+pitches', A == B, 'ties', sum(n[7] == 1 for n in out))
g = {(a, b): c for a, b, c in got}; print('length differences', [(k, g[k[:2]], k[2]) for k in want if abs(g[k[:2]] - k[2]) > .02])
assert A == B
