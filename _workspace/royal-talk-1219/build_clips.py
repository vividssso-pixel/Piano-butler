#!/usr/bin/env python3
"""Für Elise, two royal conversations: a SAMPLE for her ear (claude/decision-humour-tone-2026-12-19.md; her 19 Dec 09:29-09:34).
Voices: the book's own (book-v3/audio.py: Q Queen, K King, B Butler). Turns: characters-1218/turns.py.
Music: piece-analysis-1215/elise/notes.json (checked against the 1867 and 1888 scores) with the site's piano samples, 126 quavers a minute, as the page.
Usage: build_clips.py <dir with audio.py and turns.py> <elise/notes.json> <audio/piano> <out dir>
Lines: (who, text, gap kind) or ('M', (hands, start, end), gap kind); start and end = (bar, quaver), the end is not played; hands R, L or RL."""
import sys, json, os, subprocess, numpy as np, soundfile as sf
LIB, NJ, PIANO, OUT = sys.argv[1:5]; sys.path.insert(0, LIB)
import audio as A, turns as T
SR = A.SR; NOTES = json.load(open(NJ)); SPQ = 60 / 126
CLIPS = [
 dict(id='1-whose-tune', t='Whose tune is it?', goal='Two hands make one tune: the left hand starts it, the right hand finishes it (bars 2-4).', lines=[
  ('Q', 'Everybody loves my tune.', 'open'),
  ('M', ('R', (0, 0), (2, 1)), 'music'),                  # pickup, bar 1, first note of bar 2
  ('K', 'And where was I?', 'music'),
  ('Q', 'Resting, dear.', 'answer'),                       # the left hand has only rests in the pickup and bar 1
  ('K', 'Resting!', 'quick'),
  ('B', 'Left hand now, sir. Three notes.', 'answer'),
  ('M', ('L', (2, 0), (2, 1.5)), 'music'),                # A E A, going up
  ('K', 'Magnificent.', 'music'),
  ('Q', 'And I finish it for you.', 'answer'),
  ('M', ('R', (2, 1.5), (3, 1)), 'music'),                # C E A, B
  ('K', 'Finish it? I started it!', 'quick'),
  ('B', 'Together, please.', 'answer'),
  ('M', ('RL', (2, 0), (4, 1)), 'music'),
  ('Q', 'It sounds like one hand.', 'music'),
  ('K', 'Mine.', 'answer'),
  ('Q', 'Mine.', 'quick'),
  ('B', 'Both. Two hands, one tune.', 'answer'),
  ('K', 'Mostly mine.', 'last')]),
 dict(id='2-one-note', t='The King’s one note', goal='In bars 60-63 the chords change above one low A that stays the same.', lines=[
  ('K', 'Quiet, please. This is my big moment.', 'open'),
  ('M', ('L', (59, 0), (60, 0)), 'music'),                # six low As
  ('Q', 'That was one note.', 'beat'),
  ('K', 'I played it six times.', 'answer'),
  ('Q', 'And in the next bar?', 'answer'),
  ('M', ('L', (60, 0), (61, 0)), 'music'),                # six more
  ('Q', 'Is he stuck?', 'beat'),
  ('B', 'No, Madam. Play your chords on top.', 'answer'),
  ('M', ('RL', (60, 0), (64, 0)), 'music'),               # C♯ E G B♭ · D minor · G♯ D F · A minor over the low A
  ('Q', 'Oh! I moved, and he did not.', 'music'),
  ('B', 'That is a pedal point, Madam: the chords change above one low note that stays.', 'answer'),
  ('K', 'Someone has to hold the house up.', 'last')]),
]
FILES = [(f'{n}{o}', (o + 1) * 12 + k) for o in (2, 3, 4, 5, 6) for n, k in (('C', 0), ('Ds', 3), ('Fs', 6), ('A', 9))] + [('C7', 96)]
BUF = {}
def sample(name):                                          # as piece-analysis-1215/model_audio.py
    if name not in BUF:
        w = f'/tmp/pb-{name}.wav'; subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{PIANO}/{name}.mp3', '-ac', '1', '-ar', str(SR), w], check=True)
        a = sf.read(w)[0].astype(np.float32); j = np.where(np.abs(a) > np.abs(a).max() * .05)[0]; BUF[name] = a[max(0, j[0] - 40):]
    return BUF[name]
def note_wave(m, dur):
    name, base = min(FILES, key=lambda f: abs(f[1] - m)); a = sample(name); r = 2 ** ((m - base) / 12)
    idx = np.arange(int(SR * (dur + .3))) * r; idx = idx[idx < len(a) - 1]; y = np.interp(idx, np.arange(len(a)), a)
    k = int(SR * dur); env = np.ones(len(y)); env[k:] = np.exp(-np.arange(max(0, len(y) - k)) / (SR * .07)); return y * env
def music(hands, s, e):                                    # every bar used here has 3 quavers; the pickup is bar 0, one quaver long
    at = lambda b, q: q if b == 0 else 1 + (b - 1) * 3 + q
    a, z = at(*s), at(*e); ev = [n for n in NOTES if a <= at(n[0], n[1]) < z and 'RL'[n[4]] in hands and n[0] < 104]
    out = np.zeros(int(SR * ((z - a) * SPQ + 1.4)), np.float32); lights = []
    for n in ev:
        t = (at(n[0], n[1]) - a) * SPQ; d = min(n[6], z - at(n[0], n[1]) + .6) * SPQ      # a ringing note ends soon after the excerpt
        w = note_wave(n[3], d) * (.15 + .55 * n[5]); i = int(t * SR); out[i:i + len(w)] += w[:len(out) - i]
        lights.append([round(t, 3), n[0], n[8], n[9], 'RL'[n[4]]])
    j = np.where(np.abs(out) > 2e-3)[0]; out = out[:min(j[-1] + 1, int(SR * ((z - a) * SPQ + .35)))]; f = int(SR * .15); out[-f:] *= np.linspace(1, 0, f)
    return T.tail(T.level(out, .07), SR), lights
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); meta = []
    for c in CLIPS:
        out = []; tl = []
        def add(x):
            T0[0] += len(x) / SR; out.append(np.asarray(x, np.float32))
        T0 = [0.0]
        for who, what, kind in c['lines']:
            add(np.zeros(int(SR * T.GAPS[kind]))); it = dict(t0=round(T0[0], 3), who=who, kind=kind)
            if who == 'M':
                w, n = music(*what); it.update(hands=what[0], bars=[what[1], what[2]], notes=[[round(x[0] + T0[0], 3)] + x[1:] for x in n]); add(w)
            else: it['text'] = what; add(T.level(T.trim(A.say(who, what), SR)))
            it['t1'] = round(T0[0], 3); tl.append(it)
        add(np.zeros(int(SR * .5))); w = np.concatenate(out); pk = float(np.abs(w).max()); w = w * min(1, .95 / pk)
        sf.write(f'/tmp/{c["id"]}.wav', w, SR)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'/tmp/{c["id"]}.wav', '-codec:a', 'libmp3lame', '-qscale:a', '3', f'{OUT}/{c["id"]}.mp3'], check=True)
        g = T.measure(w, SR, tl); meta.append(dict(id=c['id'], t=c['t'], goal=c['goal'], sec=round(len(w) / SR, 2), lines=tl, gaps=g))
        print(c['id'], meta[-1]['sec'], 's'); print('  gaps', [(a + b, k, s) for a, b, k, s in g])
        for l in tl: print('  ', l['t0'], l['t1'], l['who'], l.get('text') or (l['hands'], [x[3] for x in l['notes']]))
    json.dump(meta, open(f'{OUT}/clips.json', 'w'), indent=1, ensure_ascii=False)
