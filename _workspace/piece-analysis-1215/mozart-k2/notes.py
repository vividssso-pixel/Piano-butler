#!/usr/bin/env python3
"""eng/heads.json -> notes.json: [bar, pos, len, midi, hand, loudness, sound length, 0, id, name], in crotchets. The old editions print no loudness: all ours.
Checked three ways: LilyPond's MIDI of our engraving; our own table against the public-domain encoding Mutopia 1770 (Nicolas Morant, from the same 1878 edition)."""
import json, re, mido
from score import *
from engrave import heads as H, midi
V = {1: .52, 2: .5, 3: .47, 4: .42, 5: .44, 6: .5, 7: .56, 8: .48, 9: .56, 10: .52, 11: .52, 12: .46, 13: .48, 14: .45, 15: .46, 16: .4, 17: .54, 18: .52, 19: .5, 20: .42, 21: .5, 22: .47, 23: .44, 24: .38}
END = {4, 8, 12, 16, 20, 24}; out = []
for n in H:
    b, L, h = n['bar'], n['len'], n['hand']; v = V[b] * (.74 if h else 1) * (.8 if b in END and n['pos'] == 2 else 1) * (1.08 if n['pos'] == 0 else 1)
    s = L * (.98 if (h == 0 and (L < 1 or b in END)) else .9 if h == 0 else .92)
    if h == 0 and L == 1 and n['pos'] == 1 and b not in END: s = .8          # the end of the slur: let go, then play the note again
    if b == 20: s = L * .98
    out.append([b, round(n['pos'], 4), round(L, 4), n['midi'], h, round(v, 3), round(s, 3), 0, n['id'], n['name']])
json.dump(out, open('notes.json', 'w'), separators=(',', ':'))
mid = mido.MidiFile('eng/full.midi'); got = []
for tr in mid.tracks:
    t = 0; on = {}
    for m in tr:
        t += m.time
        if m.type == 'note_on' and m.velocity: on.setdefault(m.note, []).append(t)
        elif m.type in ('note_off', 'note_on') and on.get(m.note): s = on[m.note].pop(0); got.append((round(s / mid.ticks_per_beat, 2), m.note, round((t - s) / mid.ticks_per_beat, 2)))
want = sorted((round((n[0] - 1) * 3 + n[1], 2), n[3], round(n[2], 2)) for n in out)
print('noteheads', len(out), 'midi', len(got), 'same', [w for w, g in zip(want, sorted(got)) if abs(w[0] - g[0]) > .02 or w[1] != g[1] or abs(w[2] - g[2]) > .02]); assert len(got) == len(want)
# Mutopia 1770, its relative notes made absolute here
MR = "f'8 a c,4 c d8 f bes,4 bes a8 c f,4 e e2 f4 c8 e g4 g c,8 f a4 a c,8 e g bes4 a a2 g4 c8 ees a,4 a bes8 d g,4 g a8 c fis,4 fis fis2 g4 bes8 d g,4 g a8 c f,4 f g8 bes e,4 e e2 f4 f'8 a c,4 c d8 f bes,4 bes a8 c f,4 e e2 f4 f'8 a c,4 c d8 f bes,4 bes a8 c f,4 e e2 f4"
ML = "f2 a4 bes2 bes4 c2 c,4 f c f, c'2. c2. c4 e f c' g c, fis2. g2. c4 d d, g d g, e'2. f2. bes4 c c, f c f, a'2. bes2. c2 c,4 d2. a'2. bes2. c2 c,4 f c f,"
def rel(txt, start):
    S = 'cdefgab'; i = start; r = []                        # i = diatonic index of the last note
    for t in txt.split():
        m = re.fullmatch(r"([a-g])(is|es)?([',]*)[\d.]*", t); k = S.index(m[1]); c = min((k + 7 * o for o in range(0, 10)), key=lambda x: abs(x - i)); c += 7 * (m[3].count("'") - m[3].count(',')); i = c
        r.append(12 * (c // 7 + 1) + [0, 2, 4, 5, 7, 9, 11][c % 7] + {'is': 1, 'es': -1, None: 0}[m[2]])
    return r
assert rel(MR, 28) == [n[3] for n in out if n[4] == 0], 'right hand differs'; assert rel(ML, 21) == [n[3] for n in out if n[4] == 1], 'left hand differs'
print('every pitch equal to Mutopia 1770')
