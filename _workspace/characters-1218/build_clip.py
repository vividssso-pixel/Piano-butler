#!/usr/bin/env python3
"""Mr Bach visits, rewritten (claude/decision-scene-goal-rule-2026-12-16.md, her 16 Dec 14:59-16:13).
GOAL of the scene: Bach wanted the keyboard to sing.
Same voices as before: Butler bm_george 0.98, Clara bf_isabella 1.06, Mr Bach am_onyx 0.92; turn timing from turns.py.
Mr Bach says ONLY his own written words (SOURCES.md J1, J2). Usage: build_clip.py <dir with audio.py> <out mp3> <out json>"""
import sys, json, re, numpy as np
LIB, MP3, JS = sys.argv[1:4]; sys.path.insert(0, LIB)
import audio as A, fluidsynth, turns as T
SR = A.SR; A.VOICE['J'] = ('am_onyx', 0.92)
LINES = [
 ('knock', None, None),
 ('P', 'Someone’s at the door!', 'open'),
 ('B', 'It is Mr Bach, with his book of little pieces for learning the keyboard.', 'quick'),
 ('J', 'Johann Sebastian Bach.', 'answer'),
 ('P', 'What did you want your pieces to teach us?', 'answer'),
 ('J', 'Above all, to arrive at a singing style of playing.', 'answer'),
 ('P', 'Singing? On a keyboard?', 'quick'),
 ('B', 'Yes. He wrote that on the first page, in seventeen twenty-three. He wanted the keys to sing, like a voice. Listen.', 'answer'),
 ('piano', 'tune', 'music'),
 ('P', 'It does sing!', 'music'),
 ('P', 'How do you do it?', 'answer'),
 ('B', 'Hold each note until the next one begins. First, I shall let go too soon.', 'answer'),
 ('piano', 'short', 'music'),
 ('P', 'That singer has hiccups!', 'quick'),
 ('B', 'Now I hold each note.', 'answer'),
 ('piano', 'held', 'music'),
 ('P', 'No more hiccups!', 'quick'),
 ('B', 'And each hand sings. The right hand starts the tune. Then the left hand sings it too, lower down.', 'answer'),
 ('piano', 'both', 'music'),
 ('P', 'Two singers!', 'quick'),
 ('B', 'Singing is what Mr Bach wanted from the keyboard. Make it sing.', 'answer'),
]
# Invention No. 1, bar 1 to the first beat of bar 2 (Bach-Gesellschaft vol. 3, 1853; _workspace/period-styles/bars/bar1.ly)
m = lambda n: (int(n[-1]) + 1) * 12 + A.NOTES[n[0]]
def seq(s, t=0.0):   # (start, length, midi) in semiquavers
    out = []
    for tok in s.split():
        n, d = tok.split(':'); d = float(d)
        if n != 'R': out.append((t, d, m(n)))
        t += d
    return out
RH = seq('R:1 C4:1 D4:1 E4:1 F4:1 D4:1 E4:1 C4:1 G4:2 C5:2 B4:2 C5:2 D5:3')
LH = seq('R:9 C3:1 D3:1 E3:1 F3:1 D3:1 E3:1 C3:1 G3:3')
FIVE = seq('C4:1 D4:1 E4:1 F4:1 D4:1 E4:1 C4:1 G4:3')
MUS = {'tune': (RH, [], .205, 1.0), 'short': (FIVE, [], .34, .30), 'held': (FIVE, [], .34, 1.0), 'both': (RH, LH, .215, 1.0)}
def music(key):
    r, l, u, hold = MUS[key]; fs = fluidsynth.Synth(samplerate=float(SR), gain=.6)
    fs.program_select(0, fs.sfload('/usr/share/sounds/sf2/FluidR3_GM.sf2'), 0, 0)
    lead = min(x[0] for x in r); ev = []; notes = []
    for hand, vs in (('r', r), ('l', l)):
        for s, d, p in vs:
            t0 = (s - lead) * u; t1 = t0 + d * u * hold + (.02 if hold == 1 else 0)
            ev += [(t0, 1, p), (t1, 0, p)]; notes.append([round(t0, 3), round(t1, 3), p, hand])
    ev.sort(key=lambda e: (e[0], e[1])); out = []; t = 0
    for at, on, p in ev:
        k = int(at * SR) - t
        if k > 0: out.append(fs.get_samples(k)); t += k
        fs.noteon(0, p, 84) if on else fs.noteoff(0, p)
    out.append(fs.get_samples(int(SR * .5)))
    w = np.concatenate(out).astype(np.float32).reshape(-1, 2).mean(1) / 32768
    f = int(SR * .12); w[-f:] *= np.linspace(1, 0, f)
    return T.level(w, .075), sorted(notes)
def knock():
    n = int(SR * .12); t = np.arange(n) / SR
    k = (np.sin(2*np.pi*180*t)*np.exp(-t*60) + .5*np.sin(2*np.pi*410*t)*np.exp(-t*90) + .25*np.random.RandomState(3).randn(n)*np.exp(-t*140))
    k[:20] *= np.linspace(0, 1, 20); k *= .5; w = np.zeros(int(SR * .70))
    for s in (.05, .30, .55): i = int(SR * s); w[i:i + n] += k[:len(w) - i]
    return w.astype(np.float32)
out = []; tl = []; t = 0.0
def add(x):
    global t
    out.append(np.asarray(x, dtype=np.float32)); t += len(x) / SR
for who, text, kind in LINES:
    if kind: add(np.zeros(int(SR * T.GAPS[kind])))
    it = {'t0': round(t, 3), 'who': who, 'kind': kind or ''}
    if who == 'knock': add(knock())
    elif who == 'piano': w, n = music(text); it['mus'] = text; it['notes'] = [[round(a + t, 3), round(b + t, 3), p, h] for a, b, p, h in n]; add(w)
    else: it['text'] = text; add(T.level(T.trim(A.say(who, text), SR)))
    it['t1'] = round(t, 3); tl.append(it)
add(np.zeros(int(SR * .6)))
w = np.concatenate(out); A.mp3(w, MP3)
g = T.measure(w, SR, tl)
import soundfile as sf; sf.write(JS[:-5] + '.wav', w, SR)
json.dump({'goal': 'Bach wanted the keyboard to sing.', 'sec': round(len(w) / SR, 2), 'lines': tl, 'gaps': g}, open(JS, 'w'), indent=1, ensure_ascii=False)
print(round(len(w) / SR, 2), 's'); [print(*x) for x in g]
for l in tl:
    if 'text' in l: print(l['who'], l['t0'], round(len(l['text'].split()) / (l['t1'] - l['t0']), 2), 'w/s', l['text'], A.K.tokenizer.phonemize(l['text'], 'en-gb') if l['who']=='J' or 'Bach' in l['text'] else '')
