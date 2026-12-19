#!/usr/bin/env python3
"""eng/heads.json -> notes.json: [bar, pos, len, midi, hand, loudness, sound length, flag(0, 3 grace), id, name], in quavers.
Only pp (bars 0 and 77) is printed; every other loudness is ours. Checked against LilyPond's own MIDI of the whole engraving."""
import json, mido
from score import *
H = json.load(open('eng/heads.json'))
def vel(b, h, pos):
    tune = {0: .36, 1: .38, 2: .38, 3: .4, 4: .38, 5: .38, 6: .38, 7: .4, 8: .36, 108: .4}
    if b in tune: v = tune[b]
    elif b in (9, 46, 90): v = .56
    elif b in (10, 47, 91): v = .52
    elif b in (11, 48, 92): v = .47
    elif b in (12, 13, 49, 50, 93, 94): v = .42
    elif b in (14, 51, 95): v = .36
    elif b == 122: v = .46
    elif 23 <= b <= 29: v = {25: .64, 24: .62}.get(b, .58)
    elif 30 <= b <= 33: v = .62
    elif 34 <= b <= 37: v = {34: .56, 35: .46, 36: .4, 37: .36}[b]
    elif 59 <= b <= 76: v = {59: .42, 60: .6, 61: .58, 62: .62, 63: .66, 64: .6, 65: .62, 66: .56, 67: .5, 68: .64, 69: .62, 70: .64, 71: .7, 72: .74, 73: .7, 74: .66, 75: .58, 76: .48}[b]
    elif 77 <= b <= 81: v = {77: .34, 78: .38, 79: .42, 80: .42, 81: .38}[b]
    else: v = {102: .34, 103: .3}.get(b, .38)
    if h: v *= {1: .8}.get(0, .74 if b in range(59, 75) else .78 if 23 <= b <= 29 else .85)
    return v
SPED = dict(PED); SPED.update({b: b for b in (8, 108, 22, 39, 45, 47, 48, 53, 54, 55, 57, 58, 89)})      # unmarked bars that repeat a marked one: pedalled alike (ours)
out = []
for n in H:
    b, L, s = n['bar'], n['len'], n['len'] * .98
    for a, z in SPED.items():                                # the pedal keeps the notes ringing to its release
        i, j, k = ORDER.index(a), ORDER.index(z), ORDER.index(b)
        if i <= k <= j and not (a == 77 and n['hand'] == 0): s = max(s, (BL[b] - n['pos']) * .96)
    if b in range(59, 75) and n['hand']: s = L * .8
    v = vel(b, n['hand'], n['pos']) * (.8 if n['grace'] else 1)
    if n['hand'] == 0 and L <= .25 and b in (30, 32) and n['midi'] == 79: v *= .72     # the repeated high G under the moving notes
    out.append([b, round(n['pos'], 4), round(L, 4), n['midi'], n['hand'], round(v, 3), round(s, 3), 3 if n['grace'] else 0, n['id'], n['name']])
t0 = {}; t = 0
for b in ORDER: t0[b] = t; t += BL[b]
got = []; mid = mido.MidiFile('eng/full.midi')
for tr in mid.tracks:
    t = 0; on = {}
    for m in tr:
        t += m.time
        if m.type == 'note_on' and m.velocity: on.setdefault(m.note, []).append(t)
        elif m.type in ('note_off', 'note_on') and on.get(m.note): s = on[m.note].pop(0); got.append((s / mid.ticks_per_beat * 2, m.note, (t - s) / mid.ticks_per_beat * 2))
want = [(t0[n[0]] + n[1], n[3], n[2]) for n in out if n[7] != 3]
W = sorted((round(a, 2), p) for a, p, _ in want); G = sorted((round(a, 2), p) for a, p, _ in got)
miss = [x for x in W if not any(abs(x[0] - y[0]) < .02 and x[1] == y[1] for y in G)]; extra = [y for y in G if not any(abs(x[0] - y[0]) < .02 and x[1] == y[1] for x in W)]
print('noteheads', len(out), 'grace', sum(n[7] == 3 for n in out), 'midi', len(got), 'missing', miss, 'extra', extra)
assert not miss and len(extra) == sum(n[7] == 3 for n in out), 'table and MIDI differ'
# a bar that is cut for an upbeat: the notes from the cut on go to the bar's end part, which has its own key
for x in out:
    if x[0] in CUT and x[1] >= CUT[x[0]]: x[1] = round(x[1] - CUT[x[0]], 4); x[0] = TAIL[x[0]]
    elif x[0] in CUT: assert x[1] + x[2] <= CUT[x[0]] + 1e-6, x      # no note is held over the cut
json.dump(out, open('notes.json', 'w'), separators=(',', ':'))
