#!/usr/bin/env python3
"""Every tie is ONE note-on (Piano Butler, 16 Dec 2026; her 20:59 "타이도 플레이할 때 첫번째음빼고 들리면 안돼").
Engraves <ly> with tools/ties.ly (LilyPond logs every Tie grob: both note heads' moments and the pitch), then checks
notes.json, the file every Listen, practice loop, rhythm grid and clip plays:
  1. the first note of a tie (or tie chain) is in notes.json with that pitch, and lasts at least to the last tied note;
  2. no note of that pitch starts where a tied note continues (a tie never re-strikes);
and lists every tie. Usage: tie_check.py <file.ly> <notes.json> <beat length in whole notes> [offset in beats] [label]
Debussy: tie_check.py debussy/score/clair.ly debussy/score/notes.json 0.375
Mozart:  tie_check.py rondo/rondo.ly rondo/notes.json 0.25"""
import sys, os, json, re, shutil, subprocess, tempfile
ly, nj, unit = sys.argv[1], sys.argv[2], float(sys.argv[3])
off = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
label = sys.argv[5] if len(sys.argv) > 5 else os.path.basename(ly)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ties import ties_of
ties = [(a, b, p, p) for a, b, p in ties_of(ly, unit, off)]
N = json.load(open(nj))
def bar(b, bpb): return int(b // bpb + 1e-9) + 1
bpb = 3 if abs(unit - 0.375) < 1e-9 else 2
nxt = {(a, p): b for a, b, p, _ in ties}
heads = {(b, p) for a, b, p, _ in ties}
bad = []; rows = []
for a, b, p, pr in ties:
    if pr != p: bad.append(f'tie {a}->{b}: pitches differ {p} {pr} (a slur drawn as a tie?)'); continue
    if (a, p) in heads: continue                      # middle of a chain: checked from its start
    end = b
    while (end, p) in nxt: end = nxt[(end, p)]
    first = [n for n in N if abs(n[0] - a) < 1e-3 and n[2] == p]
    restr = [n for n in N if a + 1e-3 < n[0] <= end + 1e-3 and n[2] == p and n[0] < end + 1e-3 and any(abs(n[0] - h[0]) < 1e-3 for h in heads if h[1] == p)]
    ok = bool(first) and max(n[0] + n[1] for n in first) >= end - 1e-3 and not restr
    rows.append((a, end, p, ok, first, restr))
    if not first: bad.append(f'bar {bar(a,bpb)} beat {a}: tied note {p} not in notes.json at its start')
    elif max(n[0] + n[1] for n in first) < end - 1e-3: bad.append(f'bar {bar(a,bpb)} beat {a}: tied {p} ends at {max(n[0]+n[1] for n in first)}, the tie runs to {end}')
    if restr: bad.append(f'bar {bar(a,bpb)} beat {a}: tied {p} struck again at ' + ', '.join(str(n[0]) for n in restr))
NM = ['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B']
print(f'{label}: {len(ties)} tie arcs, {len(rows)} tied notes (chains joined)')
for a, end, p, ok, first, restr in rows:
    print(f"  bar {bar(a,bpb):>2}  beat {a:7.3f} -> {end:7.3f}  {NM[p%12]}{p//12-1:<2}  {'one note-on, held' if ok else 'WRONG'}")
print('ALL OK' if not bad else 'PROBLEMS:\n  ' + '\n  '.join(bad))
sys.exit(1 if bad else 0)
