#!/usr/bin/env python3
"""eng/heads.json -> notes.json: [bar, pos, len, midi, hand, loudness, sound length, flag (1 a tie starts, 2 held, 3 small note), id, name], in crotchets.
Loudness is ours (the first prints have none). Trills: the written note lights for its whole length and sounds first; the notes after it are extra rows with ids from 9000 (not on the score).
Checked against LilyPond's MIDI of the whole, and against two encodings by others, read only for this comparison and not in our repo (env KERN, MUTOPIA)."""
import json, os, re, subprocess, mido
from score import *
H = json.load(open('eng/heads.json'))
V = {1: .5, 2: .47, 3: .54, 4: .46, 5: .48, 6: .5, 7: .52, 8: .54, 9: .56, 10: .62, 11: .64, 12: .62, 13: .4, 14: .5, 15: .47, 16: .46, 17: .43, 18: .55, 19: .53, 20: .51, 21: .49, 22: .5, 23: .56, 24: .61, 25: .64, 26: .64, 27: .58, 28: .64,
     29: .6, 30: .54, 31: .54, 32: .58, 33: .62, 34: .56, 35: .55, 36: .59, 37: .6, 38: .57, 39: .54, 40: .5, 41: .45}
for b in range(42, 46): V[b] = V[b - 41]
for b in range(46, 54): V[b] = .48 + .01 * (b - 46)
for b in range(54, 67): V[b] = V[b - 45]
V |= {67: .5, 68: .57, 69: .61, 70: .64, 71: .64, 72: .58, 73: .66}
LSCALE = {31, 32, 35, 36, 37, 38, 39, 40, 50, 51, 52, 53}; out = []; xid = 9000
inslur = set()
from engrave import SLUR
for h in (0, 1):
    for n in H:
        if n['hand'] == h and any(a <= (n['bar'], n['pos']) < z for a, z in SLUR[h]): inslur.add(n['id'])
for n in H:
    b, L, p, h, m = n['bar'], n['len'], n['pos'], n['hand'], n['marks']; v = V[b] * (.72 if h and not (b in LSCALE) else .92 if h else 1) * (1.06 if p == 0 else 1)
    s = L * (.5 if '`' in m else .99 if n['id'] in inslur or (h and L < 1) else .86); fl = 0
    if n['ag']: s = L * .98; fl = 3
    if '~' in m: fl = 1; s = L + .5
    if b == 23 and p == 1 and h == 0: fl = 2
    row = [b, round(p, 4), L if not n['ag'] else round(L, 4), n['midi'], h, round(v, 3), round(s, 3), fl, n['id'], n['name']]
    if 'T' in m:
        up = {17: 81, 15: 81, 4: 79, 25: 83, 45: 84, 60: 74, 62: 74, 70: 76}[b]; span, k = {.5: (.5, 3), .75: (.75, 5), 4: (11 / 3, 21)}[L]; d = span / k; row[6] = round(d * .98, 3); out.append(row)
        nm = {81: 'A', 79: 'G', 83: 'B', 84: 'C', 74: 'D', 76: 'E'}[up]
        for i in range(1, k): out.append([b, round(p + i * d, 4), round(d, 4), up if i % 2 else n['midi'], h, round(v * .92, 3), round(d * .98, 3), 0, xid, nm if i % 2 else n['name']]); xid += 1
    else: out.append(row)
def events(f):
    mid = mido.MidiFile(f); got = []
    for tr in mid.tracks:
        t = 0; on = {}
        for m in tr:
            t += m.time
            if m.type == 'note_on' and m.velocity: on.setdefault((m.channel, m.note), []).append(t)
            elif m.type in ('note_off', 'note_on') and on.get((m.channel, m.note)): s = on[m.channel, m.note].pop(0); got.append((round(s / mid.ticks_per_beat, 2), m.note, round((t - s) / mid.ticks_per_beat, 2)))
    return sorted(got)
pr = [n for n in H if not n['ag']]; want = sorted((round((n['bar'] - 1) * 4 + n['pos'], 2), n['midi'], round(n['len'] * (.5 if '`' in n['marks'] else 1) + (.5 if '~' in n['marks'] else 0), 2)) for n in pr if not (n['bar'] == 23 and n['pos'] == 1 and n['hand'] == 0))
got = events('eng/full.midi'); small = [x for x in got if x[0] % 4 > 3.2 and (int(x[0] // 4) + 1, x[1]) in ((25, 79), (25, 81), (70, 72), (70, 74))]; got = [x for x in got if x not in small]
d = [(int(x[0] // 4) + 1, x, y) for x, y in zip(want, got) if abs(x[0] - y[0]) > .03 or x[1] != y[1] or (abs(x[2] - y[2]) > .06 and int(x[0] // 4) + 1 not in (25, 70))]
print('noteheads', len(H), 'rows', len(out), 'struck', len(want), 'MIDI', len(got), 'small', len(small), 'different', d[:6]); assert len(want) == len(got) and not d
assert max(n['midi'] for n in H) == 89 and {n['bar'] for n in H if n['midi'] == 89} == {44} and {n['bar'] for n in H if n['midi'] == min(x['midi'] for x in H)} == {73}      # the highest F, the lowest C, as the page says
for x in out:
    if x[0] in CUT and x[1] >= CUT[x[0]]: x[1] = round(x[1] - CUT[x[0]], 4); x[0] = TAIL[x[0]]
json.dump(out, open('notes.json', 'w'), separators=(',', ':'))
