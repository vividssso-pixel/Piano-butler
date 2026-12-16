# ev.json (events.py on midi.midi) -> notes.json: [beat, length, midi, loudness 0-1, hand 0 right / 1 left]
# Beats are crotchets from the start of bar 1 (no anacrusis; bar n starts at 4*(n-1)).
# Pedal: articulate does not lengthen notes under the sustain pedal, so left-hand notes that start inside a printed
# Ped. ... * span are lengthened to the end of that span (PED below, from body.ly: Ped. on beat 1 of the bar,
# * under the bar's last quaver, taken as the release at the end of that quaver, i.e. the bar line).
import json, sys
ev = json.load(open(sys.argv[1])); tr = sorted(set(e[0] for e in ev))
notes = sorted([[round(s, 4), round(d, 4), n, round(v / 127, 3), 0 if t == tr[0] else 1] for t, s, d, n, v in ev], key=lambda x: (x[0], x[4], x[2]))
PED = [(5, 9)] + [(b, b) for b in range(10, 62)] + [(62, 62)]   # (first bar, last bar) of each Ped. ... * span
spans = [(4 * (a - 1), 4 * b) for a, b in PED]
ext = 0
for n in notes:
    if n[4] != 1: continue
    for s, e in spans:
        if s <= n[0] < e and n[0] + n[1] < e:
            n[1] = round(e - n[0], 4); ext += 1; break
json.dump(notes, open(sys.argv[2], 'w'), separators=(',', ':')); print(len(notes), 'notes;', ext, 'left-hand notes lengthened under the pedal')
