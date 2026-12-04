# python3 ly2notes.py <in.ly> <beats per bar> <beat unit in quarters>: compile with LilyPond to MIDI, print each track's notes bar by bar
import sys, subprocess, os, glob, mido
src, bpb, unit = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
d = os.path.dirname(src); base = os.path.splitext(os.path.basename(src))[0]
subprocess.run(['convert-ly', '-e', src], cwd=d, capture_output=True)
txt = open(src).read()
if '\\midi' not in txt: txt = txt.replace('\\layout', '\\midi { }\n  \\layout', 1); open(src, 'w').write(txt)
r = subprocess.run(['lilypond', '-s', '-o', base, os.path.basename(src)], cwd=d, capture_output=True, text=True)
mids = sorted(glob.glob(os.path.join(d, base + '*.mid*')))
if not mids: print(r.stderr[-1500:]); sys.exit(1)
m = mido.MidiFile(mids[0]); tpq = m.ticks_per_beat; bar = tpq * bpb * unit
NM = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
for ti, tr in enumerate(m.tracks):
    t = 0; on = {}; notes = []
    for msg in tr:
        t += msg.time
        if msg.type == 'note_on' and msg.velocity: on.setdefault(msg.note, []).append(t)
        elif msg.type in ('note_off', 'note_on') and msg.note in on and on[msg.note]:
            s = on[msg.note].pop(0); notes.append((s, t - s, msg.note))
    if not notes: continue
    notes.sort(); print(f'== track {ti} {tr.name}')
    cur = -1; line = ''
    for s, L, n in notes:
        b = int(s // bar) + 1
        if b != cur:
            if line: print(line)
            cur = b; line = f'{b:3d}:'
        line += f' {NM[n % 12]}{n // 12 - 1}@{(s % bar) / tpq / unit + 1:g}/{L / tpq:g}'
    print(line)
