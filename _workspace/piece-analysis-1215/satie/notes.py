#!/usr/bin/env python3
"""eng/heads.json -> notes.json: [bar, pos, len, midi, hand, loudness, sound length, flag (1 a tie starts, 2 held), id, name], in crotchets.
Loudness follows the printed pp, f, p and the hairpins; the numbers are ours. The left hand rings to the end of its bar, as with the pedal
(the print has no pedal marks: ours). Checked against LilyPond's MIDI of the whole and against Mutopia 37 (its repeat unfolded)."""
import json, os, subprocess, mido
from score import *
H = json.load(open('eng/heads.json'))
def level(b, p):
    k = b - 39 if b > 39 else b
    v = .36 if k <= 8 else .52 if k <= 12 else .36 if k <= 21 else .42
    for t, a, z in HAIR:
        a, z = a[0] * 3 + a[1], z[0] * 3 + z[1]; x = b * 3 + p
        if a <= x <= z: v += .12 * ((x - a) / (z - a) if t == '<' else 1 - (x - a) / (z - a))
    return v * (.92 if k == 39 else 1)
tied = {(n['bar'], n['midi']) for n in H if n['tie']}; out = []
for n in H:
    b, L, p = n['bar'], n['len'], n['pos']; v = level(b, p); fl = 0
    if n['v'] == 'c': v *= .66 if b not in (9, 10, 11, 12, 48, 49, 50, 51) else .8
    elif n['v'] in 'li': v *= .8
    s = L * .99 if n['v'] == 't' else (3 - p) * .98
    if n['v'] == 't':
        if b in (38, 39, 77, 78): v *= .8
        if (b - 1, n['midi']) in tied and p == 0: fl = 2
        elif n['tie']: fl = 1
        if n['tie']:
            x = b
            while (x, n['midi']) in tied: x += 1
            s = (x - b) * 3 + {26: 2, 31: 2, 65: 2, 70: 2}.get(x, 3) - .03
    out.append([b, round(p, 4), L, n['midi'], n['hand'], round(v, 3), round(s, 3), fl, n['id'], n['name']])
def events(f):
    mid = mido.MidiFile(f); got = []
    for tr in mid.tracks:
        t = 0; on = {}
        for m in tr:
            t += m.time
            if m.type == 'note_on' and m.velocity: on.setdefault((m.channel, m.note), []).append(t)
            elif m.type in ('note_off', 'note_on') and on.get((m.channel, m.note)): s = on[m.channel, m.note].pop(0); got.append((round(s / mid.ticks_per_beat, 2), m.note, round((t - s) / mid.ticks_per_beat, 2)))
    return sorted(got)
chain = lambda n: next((round(x * 3 - n[0] * 3 + {26: 2, 31: 2, 65: 2, 70: 2}.get(x, 3), 2) for x in [next(y for y in range(n[0], 80) if (y, n[3]) not in tied)]), 0) if n[7] == 1 else n[2]
want = sorted((round((n[0] - 1) * 3 + n[1], 2), n[3], round(chain(n), 2)) for n in out if n[7] != 2)
got = events('eng/full.midi')
def same(a, b, what):
    d = [(x, y) for x, y in zip(a, b) if abs(x[0] - y[0]) > .03 or x[1] != y[1] or (abs(x[2] - y[2]) > .06 and not (x[1] == 66 and (24 <= x[0] < 36 or 141 <= x[0] < 153)))]      # 9-12, 48-51: the same F sharp sounds in both hands, so MIDI cannot tell the lengths apart
    print(what, len(a), len(b), 'different:', d[:8]); assert len(a) == len(b) and not d
print('noteheads', len(out), 'struck', len(want)); ded = lambda x: sorted({(a, b): (a, b, c) for a, b, c in sorted(x, key=lambda q: q[2])}.values())
same(ded(want), ded(got), 'table = LilyPond MIDI')
M = os.environ.get('MUTOPIA', '/home/claude/mut/ftp/SatieE/gymnopedie_1/gymnopedie_1.ly')
if os.path.exists(M):
    import lilypond
    t = open(M).read().replace('\\score {\n  \\context PianoStaff <<', '\\score {\n  \\unfoldRepeats \\context PianoStaff <<'); assert 'unfoldRepeats' in t; open('eng/mut.ly', 'w').write(t)
    subprocess.run([lilypond.executable(), '-o', 'eng/mut', 'eng/mut.ly'], capture_output=True); m = events('eng/mut.midi' if os.path.exists('eng/mut.midi') else 'eng/mut.mid')
    a = {(x[0], x[1]) for x in want}; b = {(x[0], x[1]) for x in m}; print('Mutopia 37: onsets', len(b), 'only ours', sorted(a - b), 'only theirs', sorted(b - a))
# the cut bars: what starts after the cut belongs to the next phrase. The left hand's notes of those bars are held over the cut.
for x in out:
    if x[0] in CUT and x[1] >= CUT[x[0]]: x[1] = round(x[1] - CUT[x[0]], 4); x[0] = TAIL[x[0]]
json.dump(out, open('notes.json', 'w'), separators=(',', ':'))
