#!/usr/bin/env python3
# Music Box Book 1, her answers 12 Dec 14:35 (idea queue): short listening clips so she can just listen and say yes or no.
#  - Au Clair de la Lune: the B section ("Ma chandelle est morte ...") exactly as the book's song grid has it (me3.json), and the whole song.
#  - Mary Had a Little Lamb, line 1 in context two ways: bar 4 as the book has it now (E G G) and as the source (E E E).
# The notes and rhythms are read from the book's own song_grid (one token a beat, "-" holds, "<" an octave lower); nothing typed by hand
# except the one E E E bar for the comparison. Plain sine-piano tone, melody only, at the book's listening tempo (mbaudio.py BPM).
# python3 mbclip-1212.py <me2.json> <me3.json> <outdir>     (writes .wav; ffmpeg makes the .mp3)
import json, sys, math, wave, struct, os
me2, me3, outdir = sys.argv[1:4]
SR = 44100
STEP = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def midi(tok):                      # 'C' = middle C (C4); '<A' = A3
    o = 4 - tok.count('<') + tok.count('>'); n = tok.strip('<>')
    return 12 * (o + 1) + STEP[n[0]] + n[1:].count('#') - n[1:].count('b')
def events(bars):                   # [(midi or None, beats)]
    ev = []
    for b in bars:
        for k, t in enumerate(b['r'].split()):
            if t == '-': ev[-1][1] += 1; continue
            ev.append([None if t == 'r' else midi(t), 1])
    return ev
def render(ev, bpm, name):
    beat = 60 / bpm; total = sum(b for _, b in ev) * beat + 1.2
    buf = [0.0] * int(total * SR); t0 = 0.0
    for m, b in ev:
        if m is not None:
            f = 440 * 2 ** ((m - 69) / 12); dur = b * beat * 0.96 + 0.35
            s0 = int(t0 * SR)
            for i in range(int(dur * SR)):
                t = i / SR
                env = min(1, t / 0.006) * math.exp(-t * 2.6) * (1 if t < b * beat * 0.96 else math.exp(-(t - b * beat * 0.96) * 18))
                v = env * (math.sin(2 * math.pi * f * t) + 0.35 * math.sin(4 * math.pi * f * t) + 0.12 * math.sin(6 * math.pi * f * t))
                if s0 + i < len(buf): buf[s0 + i] += 0.32 * v
        t0 += b * beat
    p = os.path.join(outdir, name + '.wav')
    with wave.open(p, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b''.join(struct.pack('<h', int(max(-1, min(1, x)) * 32000)) for x in buf))
    print(p, round(total, 1), 's')
g3 = json.load(open(me3))['gig']['song_grid']; assert json.load(open(me3))['title'] == 'Au Clair de la Lune'
B = g3[2]; assert B[0]['w'].startswith('Ma chan'), B[0]
print('Au Clair B section:', ' | '.join(b['r'] for b in B))
render(events(B), 84, 'au-clair-B-section-as-in-the-book')
render(events([b for line in g3 for b in line]), 84, 'au-clair-whole-song-as-in-the-book')
g2 = json.load(open(me2))['gig']['song_grid']; assert json.load(open(me2))['title'] == 'Mary Had a Little Lamb'
L1 = g2[0]; assert L1[3]['r'] == 'E G G -', L1[3]
print('Mary line 1 (book):', ' | '.join(b['r'] for b in L1))
render(events(L1), 96, 'mary-line-1-bar-4-E-G-G-book-now')
L1s = L1[:3] + [dict(L1[3], r='E E E -')]
render(events(L1s), 96, 'mary-line-1-bar-4-E-E-E-source')
