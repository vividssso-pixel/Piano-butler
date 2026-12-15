# ev.json (events.py on midi.midi) -> notes.json: [beat, length, midi, loudness 0-1, hand 0 right / 1 left]
import json, sys
ev = json.load(open(sys.argv[1])); tr = sorted(set(e[0] for e in ev))
notes = sorted([[round(s, 4), round(d, 4), n, round(v / 127, 3), 0 if t == tr[0] else 1] for t, s, d, n, v in ev], key=lambda x: (x[0], x[4], x[2]))
json.dump(notes, open(sys.argv[2], 'w'), separators=(',', ':')); print(len(notes), 'notes')
