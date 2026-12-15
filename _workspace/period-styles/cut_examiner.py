#!/usr/bin/env python3
"""Baroque 1 (Director's note 15 Dec 23:08; her "시험관이 이렇게 물어볼거야 이건 빼줘"): the examiner lines come out of the
recordings, A clip 7 and B clip 10, without re-voicing anything: the sentence(s) from "An examiner might ask" to the end of
that line are cut out of the mp3 at their word times (the pause before the cut is kept, so the rhythm stays), the line keeps
its first sentence(s), and every later line, phrase, note and word time moves up by the length cut. The questions themselves
are kept in viva-questions.md. Runs once: it stops if the text is already gone.
Usage: cut_examiner.py <learn/styles/baroque-1 dir>"""
import json, os, subprocess, sys, tempfile
import numpy as np
D = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); SR = 24000
def dec(p):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()
def enc(a, p):
    t = tempfile.mktemp(suffix='.wav'); import wave
    with wave.open(t, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', t, '-codec:a', 'libmp3lame', '-qscale:a', '4', p], check=True); os.remove(t)
def env(a, hop=240):   # RMS per 10 ms
    n = len(a) // hop; return np.sqrt((a[:n * hop].reshape(n, hop) ** 2).mean(1))
JOBS = [('clips.json', 'clips-wordtimes.json', '', 6, 'He did say always. Well said. An examiner'),
        ('clips-b.json', 'clips-b-wordtimes.json', 'b/', 9, 'He did say always. An examiner')]
for cj, wj, sub, ci, start in JOBS:
    clips = json.load(open(os.path.join(HERE, cj), encoding='utf-8')); wt = json.load(open(os.path.join(HERE, wj), encoding='utf-8'))
    c = clips[ci]; li = [k for k, l in enumerate(c['l']) if (l.get('text') or '').startswith(start)]
    if not li: print(cj, 'already cut'); continue
    li = li[0]; L = c['l'][li]; cut_i = L['text'].index('An examiner'); k = [i for i, s in enumerate(L['sp']) if s[1] == cut_i][0]
    t_cut = L['sp'][k][0]; nxt = c['l'][li + 1]; t_next = nxt['t0']
    a = dec(os.path.join(D, sub + c['f'])); e = env(a); thr = max(e.max() * 0.02, 1e-3)
    f_cut = int(t_cut * 100); f_next = int(t_next * 100)
    # end of the kept speech: the last loud frame before the cut phrase; onset of the next line: the first loud frame from its t0 - 0.3 s
    end = max(i for i in range(max(0, f_cut - 120), f_cut + 8) if e[i] > thr) + 1
    on_c = min(i for i in range(f_cut - 8, f_cut + 60) if e[i] > thr and i >= end + 5)
    on_n = min(i for i in range(f_next - 30, f_next + 60) if e[i] > thr)
    gap = on_c - end   # the pause the voice made before "An examiner": kept, half on each side of the join
    s0 = (end + gap // 2) * 240; s1 = (on_n - (gap - gap // 2)) * 240
    delta = round((s1 - s0) / SR, 3); b = np.concatenate([a[:s0], a[s1:]])
    # a 10 ms crossfade at the join, so there is no click
    n = 240; j = s0
    if j > n and len(b) > j + n: b[j - n:j] = a[s0 - n:s0] * np.linspace(1, 0, n) + a[s1 - n:s1] * np.linspace(0, 1, n)
    print(cj, 'clip', ci + 1, 'cut', round(s0 / SR, 2), '->', round(s1 / SR, 2), 'removed', delta, 's; pause kept', gap * .01, 's')
    enc(b, os.path.join(D, sub + c['f']))
    # the data: the line keeps its first sentence(s); later times move up
    L['text'] = L['text'][:cut_i].rstrip(); L['sp'] = L['sp'][:k]; L['t1'] = round(s0 / SR, 2)
    if L.get('cue', {}).get('r') == 'viva': L['cue'] = dict(L['cue'], r='own')
    wl = wt[ci][li]; wt[ci][li] = [w for w in wl if w[1] < cut_i]
    sh = lambda v: round(v - delta, 2)
    for m in range(li + 1, len(c['l'])):
        l = c['l'][m]; l['t0'] = sh(l['t0']); l['t1'] = sh(l['t1'])
        if l.get('sp'): l['sp'] = [[sh(s[0]), s[1], s[2]] for s in l['sp']]
        if l.get('notes'): l['notes'] = [sh(v) for v in l['notes']]
        if wt[ci][m]: wt[ci][m] = [[sh(w[0]), w[1]] for w in wt[ci][m]]
    c['s'] = round(len(b) / SR)
    json.dump(clips, open(os.path.join(HERE, cj), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(wt, open(os.path.join(HERE, wj), 'w', encoding='utf-8'), ensure_ascii=False)
