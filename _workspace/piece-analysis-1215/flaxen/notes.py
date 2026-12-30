#!/usr/bin/env python3
"""eng/heads.json -> notes.json: [bar, pos, len, midi, hand, loudness, sound length, flag, id, name, sound length inside the bar], in crotchets; cols.json: the printed place of notes that sound a little later (rolled chords).
flag 1 a tie goes over the bar line, 2 held from the bar before, 4 held inside the bar (never struck). Loudness follows the printed p, pp, mf and hairpins; the numbers are ours, and the tune is louder than the rest.
Bar 35 rings on, as with the pedal. Checked against LilyPond's own MIDI."""
import json, mido
from collections import Counter
from score import *
H = json.load(open('eng/heads.json')); T0 = lambda n: (n['bar'] - 1) * 3 + n['pos']
LEVEL = {**{b: .44 for b in range(1, 40)}, 5: .42, 6: .46, 11: .38, 14: .36, 15: .4, 19: .46, 20: .5, 21: .56, 22: .6, 24: .32, 25: .34, 26: .42, 27: .44, 28: .3, 29: .34, 30: .36, 31: .36, 32: .34, 33: .3, 34: .28, 35: .27, 36: .27, 37: .27, 38: .27, 39: .25}
def shape(b, p):
    if b == 21: return .85 + .1 * p if p < 2 else 1.14
    if b in (15, 20, 26): return .94 + .07 * p
    if b in (13, 16, 17, 22, 23, 27, 32): return 1.06 - .06 * p
    return 1
ROLL = {12: [n['id'] for n in sorted(H, key=lambda n: n['midi']) if n['bar'] == 12 and n['pos'] == 0 and n['v'] in (1, 2, 3)], 36: [n['id'] for n in sorted(H, key=lambda n: n['midi']) if n['bar'] == 36 and n['hand'] == 1], 37: [n['id'] for n in sorted(H, key=lambda n: n['midi']) if n['bar'] == 37 and n['v'] == 5], 38: [n['id'] for n in sorted(H, key=lambda n: n['midi']) if n['bar'] == 38 and n['v'] == 2]}
late = {i: k * .09 + (.125 if b > 36 else 0) for b, r in ROLL.items() for k, i in enumerate(r)}; COL = {**late, **{n['id']: 0 for n in H if n['k'] == 'c'}}; COL = {i: 0 for i in late}
nxt, held = {}, set()
for n in H:
    if n['tie'] or 'L' in n['marks']:
        m = [x for x in H if x['midi'] == n['midi'] and abs(T0(x) - T0(n) - n['len'] - (.25 if 'W' in n['marks'] else 0)) < 1e-6 and x['hand'] == n['hand'] and x['id'] != n['id'] and 'H' not in x['marks']]; m.sort(key=lambda x: -x['len'])
        if 'L' in n['marks'] and not m: continue
        assert m, n; nxt[n['id']] = m[0]; held |= {x['id'] for x in m}
twin = set()
for n in H:
    for m in H:
        if n['id'] != m['id'] and (n['bar'], n['pos'], n['midi'], n['hand']) == (m['bar'], m['pos'], m['midi'], m['hand']) and n['bar'] != 37 and (n['len'], -n['id']) < (m['len'], -m['id']): twin.add(n['id'])
out = []
for n in H:
    b, L, p = n['bar'], n['len'], n['pos']; x, t = n, L + (.25 if 'W' in n['marks'] else 0)
    while x['id'] in nxt: x = nxt[x['id']]; t += x['len']
    over = p + t > 3 + 1e-6; inbar = min(t, 3 - p); prev = [m for m in H if m['id'] in nxt and nxt[m['id']]['id'] == n['id'] or m['id'] in nxt and n['id'] in held and m['midi'] == n['midi'] and abs(T0(n) - T0(m) - m['len']) < 1e-6]
    fl = 4 if n['id'] in twin or (n['id'] in held and any(m['bar'] == b for m in prev)) else 2 if n['id'] in held else 1 if over else 0
    top = n['v'] == 0 or (b in (24, 25, 26) and n['v'] == 0)
    v = LEVEL[b] * shape(b, p) * (1.12 if top else .8 if n['hand'] == 0 else .74) * (1.12 if '-' in n['marks'] else 1)
    if b in (24, 25, 26, 27) and n['v'] == 0 and any(m['bar'] == b and m['pos'] == p and m['v'] == 0 and m['midi'] > n['midi'] for m in H): v *= .8
    s = (3 - p) if b == 35 else t * .985
    d = late.get(n['id'], 0); out.append([b, round(p + d, 4), round(L - d, 4), n['midi'], n['hand'], round(v, 3), round(s - d, 3), fl, n['id'], n['name'], round(inbar - d, 3)])
mid = mido.MidiFile('eng/full.midi'); got = []
for tr in mid.tracks:
    t = 0
    for x in tr:
        t += x.time
        if x.type == 'note_on' and x.velocity: got.append((round(t / mid.ticks_per_beat, 2), x.note))
want = [(round((n['bar'] - 1) * 3 + n['col'] + (.125 if 'H' in n['marks'] else 0), 2), n['midi']) for n in H if n['id'] not in held]; A, B = Counter(want), Counter(got); print('table only', A - B, 'midi only', B - A)
# expected: two voices on one key (bars 8, 9, 10, 19), the small note of bar 16, two ties drawn to another voice (bars 11, 20)
assert set(A - B) == {(23.0, 63), (25.0, 63), (28.0, 61), (54.5, 46), (45.0, 35)} and set(B - A) == {(30.0, 49), (44.89, 35), (59.0, 58)}, 'the table and the MIDI differ'
hi, lo = max(n['midi'] for n in H), min(n['midi'] for n in H); print(len(H), 'heads; highest', hi, sorted({n['bar'] for n in H if n['midi'] == hi}), 'lowest', lo, sorted({n['bar'] for n in H if n['midi'] == lo}), 'flags', Counter(r[7] for r in out))
json.dump(out, open('notes.json', 'w'), separators=(',', ':')); json.dump(COL, open('cols.json', 'w'))
