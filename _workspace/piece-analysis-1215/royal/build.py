#!/usr/bin/env python3
"""The royal clips of a piece: script -> mp3s + clips.json (MODEL.md section 11). Voices: book-v3/audio.py (Q Queen, K King, B Butler); turns: characters-1218/turns.py;
music: the piece's own notes.json with the site's piano samples, at the page's speed, slowings included.
Usage: build.py <script module, e.g. arabesque> <dir with audio.py and turns.py> <audio/piano> <out dir>
The module gives NOTES (path), BPM, ORDER, BL (beats in each bar), STRETCH and CLIPS; a line is (who, text, gap) or ('M', (hands, (bar, beat), (bar, beat)), gap), the end not played."""
import sys, json, os, importlib, subprocess, numpy as np, soundfile as sf
MOD, LIB, PIANO, OUT = sys.argv[1:5]; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), LIB]
import audio as A, turns as T
S = importlib.import_module(MOD); SR = A.SR; NOTES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), S.NOTES))); Q = 60 / S.BPM
FILES = [(f'{n}{o}', (o + 1) * 12 + k) for o in (2, 3, 4, 5, 6) for n, k in (('C', 0), ('Ds', 3), ('Fs', 6), ('A', 9)) if (n, o) != ('A', 7)] + [('C7', 96)]
BUF = {}; AT = {}; t = 0.0
for b in S.ORDER:                                          # seconds at every beat, as the page's own clock
    AT[b] = [t]
    for k in range(S.BL[b]): t += Q * S.STRETCH.get(b, [1] * S.BL[b])[k]; AT[b].append(t)
def at(b, p):
    if p < 0: return AT[b][0] + p * Q
    if p >= S.BL[b]: return AT[b][-1] + (p - S.BL[b]) * Q
    k = int(p); return AT[b][k] + (p - k) * (AT[b][k + 1] - AT[b][k])
def sample(name):
    if name not in BUF:
        w = f'/tmp/pb-{name}.wav'; subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{PIANO}/{name}.mp3', '-ac', '1', '-ar', str(SR), w], check=True)
        a = sf.read(w)[0].astype(np.float32); j = np.where(np.abs(a) > np.abs(a).max() * .05)[0]; BUF[name] = a[max(0, j[0] - 40):]
    return BUF[name]
def wave(m, dur):
    name, base = min(FILES, key=lambda f: abs(f[1] - m)); a = sample(name); r = 2 ** ((m - base) / 12)
    idx = np.arange(int(SR * (dur + .3))) * r; idx = idx[idx < len(a) - 1]; y = np.interp(idx, np.arange(len(a)), a)
    k = int(SR * dur); env = np.ones(len(y)); env[k:] = np.exp(-np.arange(max(0, len(y) - k)) / (SR * .07)); return y * env
def music(hands, s, e):
    a, z = at(*s), at(*e); ev = [n for n in NOTES if a - 1e-6 <= at(n[0], n[1]) < z - 1e-6 and 'RL'[n[4]] in hands and n[7] != 2]; assert ev
    out = np.zeros(int(SR * (z - a + 1.4)), np.float32); lights = []
    for n in ev:
        t0 = at(n[0], n[1]) - a; d = min(at(n[0], n[1] + n[6]), z + .25) - a - t0; w = wave(n[3], d) * (.15 + .55 * n[5]); i = int(t0 * SR); out[i:i + len(w)] += w[:len(out) - i]
        lights.append([round(t0, 3), n[0], n[8], n[9], 'RL'[n[4]], round(at(n[0], n[1] + n[2]) - a - t0, 3)])
    j = np.where(np.abs(out) > 2e-3)[0]; out = out[:min(j[-1] + 1, int(SR * (z - a + .35)))]; f = int(SR * .15); out[-f:] *= np.linspace(1, 0, f)
    return T.tail(T.level(out, .07), SR), lights
os.makedirs(OUT, exist_ok=True); meta = []
for c in S.CLIPS:
    out, tl, now = [], [], 0.0
    for who, what, kind in c['lines']:
        g = np.zeros(int(SR * T.GAPS[kind]), np.float32); out.append(g); now += len(g) / SR; it = dict(t0=round(now, 3), who=who, kind=kind)
        if who == 'M': w, n = music(*what); it.update(hands=what[0], bars=[what[1], what[2]], notes=[[round(x[0] + now, 3)] + x[1:] for x in n])
        else: it['text'] = what; w = T.level(T.trim(A.say(who, what), SR))
        out.append(np.asarray(w, np.float32)); now += len(w) / SR; it['t1'] = round(now, 3); tl.append(it)
    out.append(np.zeros(int(SR * .5), np.float32)); w = np.concatenate(out); w = w * min(1, .95 / float(np.abs(w).max())); sf.write(f'/tmp/{c["id"]}.wav', w, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'/tmp/{c["id"]}.wav', '-codec:a', 'libmp3lame', '-qscale:a', '3', f'{OUT}/{c["id"]}.mp3'], check=True)
    g = T.measure(w, SR, tl); meta.append(dict(id=c['id'], t=c['t'], goal=c['goal'], sec=round(len(w) / SR, 2), lines=tl, gaps=g))
    print(c['id'], meta[-1]['sec'], 's, gaps', min(x[3] for x in g), '-', max(x[3] for x in g))
    for l in tl: print('  ', l['t0'], l['t1'], l['who'], l.get('text') or (l['hands'], ' '.join(x[3] for x in l['notes'])))
json.dump(meta, open(f'{OUT}/clips.json', 'w'), indent=1, ensure_ascii=False)
