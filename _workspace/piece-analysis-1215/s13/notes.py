#!/usr/bin/env python3
"""eng/heads.json -> notes.json: [bar, pos, len, midi, hand, loudness, sound length, flag (1 a tie starts, 2 held), id, name], in quavers.
Bach wrote no loud or soft: all loudness is ours, the tune (THEME) a little louder than the other voices. Bass quavers are a little short, all else joined.
The two short trills are note above, note, note above, note; the extra notes have ids from 9000. Checked against LilyPond's own MIDI."""
import json, mido
from score import *
H = json.load(open('eng/heads.json'))
# where the tune is: (voice as printed, first bar, first place, last bar); 0 top, 2 below it, 1 left hand (upper), 3 left hand (lower)
THEME = [(0, 1, 0, 3), (2, 5, 0, 7), (1, 13, 0, 13), (3, 14, 0, 15), (0, 21, 1, 23), (2, 21, 1, 23), (2, 25, 1, 27), (0, 25, 0, 27), (0, 29, 1, 31), (2, 33, 1, 35), (0, 33, 0, 35), (1, 41, 1, 41), (3, 42, 0, 43), (1, 42, 1, 44), (2, 43, 2, 44), (1, 49, 1, 51), (0, 53, 0, 55), (3, 53, 0, 55), (0, 60, 1, 62)]
tune = lambda n: any(n['v'] == v and (a, p) <= (n['bar'], n['col']) and n['bar'] <= z for v, a, p, z in THEME)
LEVEL = {**{b: .5 for b in range(1, 17)}, **{b: .46 for b in range(17, 21)}, **{b: .52 for b in range(21, 37)}, **{b: .46 for b in range(37, 41)}, **{b: .5 for b in range(41, 53)}, **{b: .58 for b in range(53, 57)}, **{b: .5 for b in range(57, 60)}, **{b: .56 for b in range(60, 65)}}
UP = {(15, 56): 57, (35, 79): 81}
nm = lambda m: ('C', 'C♯', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'B♭', 'B')[m % 12]
held, ties = {}, {}
for n in H:
    if '~' in n['marks']:
        t = (n['bar'] - 1) * 3 + n['pos'] + n['len']; m = [x for x in H if x['midi'] == n['midi'] and (x['bar'] - 1) * 3 + x['pos'] == t and x['hand'] == n['hand']]; assert len(m) == 1, (n, m); ties[n['id']] = m[0]; held[m[0]['id']] = 1
out, xid = [], 9000
for n in H:
    b, L, p, h, md = n['bar'], n['len'], n['pos'], n['hand'], n['midi']; th = tune(n)
    v = LEVEL[b] * (1.12 if th else .74 if h else .82) * (1.05 if p == 0 else 1); s = L * (.96 if th or L < 1 or not h else .8); fl = 0
    if n['id'] in ties:
        x, t = n, L
        while x['id'] in ties: x = ties[x['id']]; t += x['len']
        fl = 1; s = t * .97
    if n['id'] in held: fl = 2
    row = [b, round(p, 4), round(L, 4), md, h, round(v, 3), round(s, 3), fl, n['id'], n['name']]
    if 'P' in n['marks']:
        d = .25; u = UP[b, md]
        for k, m in enumerate((u, md, u)):
            if k == 1: row[1] = p + d; row[2] = row[6] = d; out.append(row); continue
            out.append([b, p + k * d, d, m, h, round(v, 3), d, 0, xid, nm(m)]); xid += 1
        out.append([b, p + 3 * d, L - 3 * d, md, h, round(v, 3), round((s if not fl else s) - 3 * d, 3), 0, xid, n['name']]); xid += 1
    else: out.append(row)
mid = mido.MidiFile('eng/full.midi'); got = []
for tr in mid.tracks:
    t = 0
    for x in tr:
        t += x.time
        if x.type == 'note_on' and x.velocity: got.append((round(t / mid.ticks_per_beat * 2, 3), x.note))
want = sorted((round((n['bar'] - 1) * 3 + n['col'], 3), n['midi']) for n in H if n['id'] not in held); from collections import Counter; A, B = Counter(want), Counter(got); print(A - B, B - A); assert not (B - A) and all(m == 62 or B[(t, m)] for t, m in (A - B)), 'the table and the MIDI differ'
hi, lo = max(n['midi'] for n in H), min(n['midi'] for n in H); print(len(H), 'heads', len(out), 'rows; highest', hi, sorted({n['bar'] for n in H if n['midi'] == hi}), 'lowest', lo, sorted({n['bar'] for n in H if n['midi'] == lo}))
json.dump(out, open('notes.json', 'w'), separators=(',', ':'))
