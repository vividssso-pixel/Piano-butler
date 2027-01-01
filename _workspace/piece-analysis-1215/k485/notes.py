#!/usr/bin/env python3
"""eng/heads.json -> notes.json: [bar, pos, len, midi, hand, loudness, sound length, flag (1 a tie starts, 2 held), id, name], in crotchets.
Printed loudness: f in 60 and 64, p in 62, 66, 156, 158, 162, cresc. in 157 and 161, calando in 164, pp in 166. All other loudness is ours.
Small notes start ON the beat and are quick (semiquaver, then the main note), as the little staff over bar 1 of her copy shows. Trills start on the written note; short trills are note, above, note;
turns are above, note, below, note. The notes of trills and turns that are not printed are extra rows with ids from 9000. Checked against LilyPond's own MIDI of the whole."""
import json, mido
from score import *
from engrave import SLUR
H = json.load(open('eng/heads.json')); V = {}
def put(a, z, x, y=None):
    for b in range(a, z + 1): V[b] = round(x + ((y if y is not None else x) - x) * (b - a) / max(1, z - a), 3)
put(1, 4, .44); put(5, 7, .48, .46); put(8, 8, .48); put(9, 12, .54); put(13, 16, .56, .5); put(17, 20, .4, .46); put(21, 24, .54, .5); put(25, 26, .52, .48); put(27, 33, .44, .36); put(34, 35, .38, .48)
put(36, 39, .55, .6); put(40, 42, .54, .48); put(43, 46, .54); put(47, 51, .58, .66); put(52, 53, .62, .5); put(54, 57, .44); put(58, 59, .44, .38); put(60, 61, .7); put(62, 63, .42); put(64, 65, .72); put(66, 67, .4, .44); put(68, 70, .42, .36)
put(71, 74, .44, .5); put(75, 78, .5, .44); put(79, 85, .38, .48); put(86, 89, .54, .6); put(90, 94, .5, .4); put(95, 98, .44); put(99, 101, .48, .44); put(102, 102, .5); put(103, 106, .56); put(107, 109, .5, .56); put(110, 111, .52, .38)
put(112, 113, .4); put(114, 117, .48); put(118, 119, .48, .58); put(120, 121, .66); put(122, 124, .5, .5); put(125, 129, .52); put(130, 135, .54, .66); put(136, 137, .38, .44); put(138, 139, .52); put(140, 141, .38); put(142, 143, .48, .58)
put(144, 147, .62, .66); put(148, 148, .5); put(149, 152, .44, .48); put(153, 155, .56, .5); put(156, 156, .36); put(157, 157, .4); put(158, 160, .36); put(161, 161, .44); put(162, 163, .36); put(164, 165, .34, .3); put(166, 167, .26, .24)
LTUNE = {43, 44, 45, 46, 60, 61, 64, 65, 125, 126, 127, 128, 129, 130, 131, 132}      # the left hand has the tune
UP = {52: 73, 135: 78, 147: 78}; TURN = {29: (74, 71), 31: (74, 71), 32: (72, 69), 33: (72, 69)}; SHORT = {83: 85, 79: 81, 76: 78}
inslur = {n['id'] for n in H for a, z in SLUR[n['v']] if a <= (n['bar'], n['col']) < z}
held = {}; ties = {}
seq = {v: sorted((n for n in H if n['v'] == v and n['k'] == 'n'), key=lambda n: (n['bar'], n['col'])) for v in range(4)}
for v, L in seq.items():
    for i, n in enumerate(L):
        if '~' in n['marks']:
            m = next(x for x in L[i + 1:] if (x['bar'], x['col']) > (n['bar'], n['col']) and x['midi'] == n['midi']); assert (m['bar'] - n['bar']) * 4 + m['pos'] == n['pos'] + n['len'], (n, m); ties[n['id']] = m; held[m['id']] = 1
out = []; xid = 9000; nm = lambda m: ('C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'B♭', 'B')[m % 12]
def extra(b, p, d, m, h, v):
    global xid; out.append([b, round(p, 4), round(d, 4), m, h, round(v, 3), round(d * .98, 3), 0, xid, nm(m)]); xid += 1
for n in H:
    b, L, p, h, m, md = n['bar'], n['len'], n['pos'], n['hand'], n['marks'], n['midi']
    v = V[b] * ((.7 if b not in LTUNE else 1.04) if h else (.72 if b in LTUNE and b not in (60, 61, 64, 65) else 1)) * (1.05 if p == 0 else 1) * (.8 if n['v'] == 3 else 1)
    if b in (157, 161): v *= 1 + .06 * p
    if n['k'] != 'n': v *= 1.03
    s = L * (.5 if '`' in m else .55 if '^' in m else .99 if n['id'] in inslur or n['k'] != 'n' or L < .5 or (h and L == .5) else .86); fl = 0
    if n['id'] in ties:
        x, t = n, L
        while x['id'] in ties: x = ties[x['id']]; t += x['len']
        fl = 1; s = t * .97
    if n['id'] in held: fl = 2
    row = [b, round(p, 4), round(L, 4), md, h, round(v, 3), round(s, 3), fl, n['id'], n['name']]
    if 'T' in m:
        end = 4 - 1 / 3; k = 21; d = (end - p) / k; row[6] = round(d * .98, 3); out.append(row)
        for i in range(1, k): extra(b, p + i * d, d, UP[b] if i % 2 else md, h, v * .92)
    elif '&' in m or 'n' in m:
        u, l = TURN[b]; d = L / 4; extra(b, p, d, u, h, v); row[1] = round(p + d, 4); row[2] = round(L - d, 4); row[6] = round(d * .98, 3); out.append(row); extra(b, p + 2 * d, d, l, h, v * .95); extra(b, p + 3 * d, d, md, h, v * .95)
    elif 'P' in m:
        d = 1 / 9; row[6] = round(d * .98, 3); out.append(row); extra(b, p + d, d, SHORT[md], h, v * .95); extra(b, p + 2 * d, L - 2 * d, md, h, v)
    else: out.append(row)
# against LilyPond's MIDI: every printed main note at its printed place (small notes stand before the beat there, so they are only counted)
mid = mido.MidiFile('eng/full.midi'); got = []
for tr in mid.tracks:
    t = 0
    for x in tr:
        t += x.time
        if x.type == 'note_on' and x.velocity: got.append((t / mid.ticks_per_beat, x.note))
want = [((n['bar'] - 1) * 4 + n['col'], n['midi']) for n in H if n['k'] == 'n' and n['id'] not in held]
want = [(t + (0 if 1 else 0), m) for t, m in want]; G = sorted(got); miss = []
shift = min(t for t, _ in G)
for t, m in sorted(want):
    i = next((i for i, g in enumerate(G) if g[1] == m and abs(g[0] - shift - t) < .02), None)
    if i is None: miss.append((int(t // 4) + 1, t % 4, m))
    else: G.pop(i)
print('noteheads', len(H), 'rows', len(out), 'struck', len(want), 'missing', miss[:8], 'left over', len(G), 'small', sum(n['k'] != 'n' for n in H)); assert not miss and len(G) == sum(n['k'] != 'n' for n in H)
hi, lo = max(n['midi'] for n in H), min(n['midi'] for n in H); print('highest', hi, sorted({n['bar'] for n in H if n['midi'] == hi}), 'lowest', lo, sorted({n['bar'] for n in H if n['midi'] == lo}))
for x in out:
    if x[0] in CUT and x[1] >= CUT[x[0]]: x[1] = round(x[1] - CUT[x[0]], 4); x[0] = TAIL[x[0]]
json.dump(out, open('notes.json', 'w'), separators=(',', ':'))
