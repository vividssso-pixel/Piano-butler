#!/usr/bin/env python3
"""LilyPond file -> notes.json ([beat, length, midi, loudness 0-1, hand 0 RH / 1 LH]); beats = dotted crotchets.
Makes a copy of the .ly whose \\midi block keeps dynamics and writes one track per Voice; hand from the voice's
track order given on the command line (comma list of 0/1 per track that has notes, in order).
Usage: midi_notes.py in.ly out.json"""
import sys, re, os, subprocess, json, mido, lilypond
src, out = sys.argv[1:3]
t = open(src).read()
t = t.replace('\\remove "Dynamic_performer"', '')
t = re.sub(r'\\midi\s*\{', lambda m: m.group(0) + ' \\context { \\Staff \\remove "Staff_performer" } \\context { \\Voice \\consists "Staff_performer" } ', t)
# make every \score a midi-only score, so the layout is not needed
w = os.path.join(os.path.dirname(os.path.abspath(out)), '_midi_tmp')
os.makedirs(w, exist_ok=True)
open(f'{w}/m.ly', 'w').write(t)
subprocess.run([lilypond.executable(), '-dno-point-and-click', '-o', f'{w}/m', f'{w}/m.ly'], check=True, capture_output=True)
mf = mido.MidiFile(f'{w}/m.midi'); tpb = mf.ticks_per_beat
ev = []; names = []
for ti, tr in enumerate(mf.tracks):
    tt = 0; on = {}; nm = ''
    for msg in tr:
        tt += msg.time
        if msg.type == 'track_name': nm = msg.name
        if msg.type == 'note_on' and msg.velocity > 0: on[msg.note] = (tt, msg.velocity)
        elif msg.type in ('note_off', 'note_on') and msg.note in on:
            s, v = on.pop(msg.note); ev.append((ti, s / tpb / 1.5, (tt - s) / tpb / 1.5, msg.note, v / 127))
    names.append(nm)
print('tracks', names, {ti: sum(1 for e in ev if e[0] == ti) for ti in set(e[0] for e in ev)})
json.dump({'names': names, 'ev': ev}, open(f'{w}/ev.json', 'w'))
