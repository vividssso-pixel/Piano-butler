#!/usr/bin/env python3
"""Characters design (Director's note 15 Dec 16:57; claude/fun-rule-2026-12-15.md): ONE short clip, "Mr Bach visits".
Same voices as the series (_workspace/book-v3/audio.py: the Butler bm_george 0.98, Clara bf_isabella 1.06, en-gb;
FluidR3 grand; 0.55 s air between lines; one voice per sentence via ../piano-story-1214/onevoice.py).
Mr Bach is a new voice, 'J' (Kokoro am_onyx 0.92, en-gb phonemes), added here only; audio.py is not changed.
Mr Bach says ONLY his own written words, translated from his German (SOURCES.md, rows J1-J2).
Every other fact: SOURCES.md. Usage: build_clip.py <dir with audio.py and onevoice.py> <out mp3> <out json>"""
import sys, os, json, numpy as np
LIB, MP3, JS = sys.argv[1:4]; sys.path.insert(0, LIB)
import audio as A, onevoice
onevoice.install(A)
SR = A.SR
A.VOICE['J'] = ('am_onyx', 0.92)
A.SAYAS += [(r'\bKöthen\b', 'Kerten')]   # as Baroque 1 says it
import re   # Kapellmeister in the speaker's own voice, German stress on the second syllable
onevoice.TERMS.append(('Kapellmeister', 'kapˈɛlmaɪstə')); onevoice.IPA['kapellmeister'] = 'kapˈɛlmaɪstə'
onevoice.RX = re.compile(r'\b(' + '|'.join(re.escape(t) for t, _ in onevoice.TERMS) + r')\b', re.I)

def knock():   # a door knock: three soft knocks on wood (sound effect, fun rule 10), before any voice
    n = int(SR * .12); t = np.arange(n) / SR
    k = (np.sin(2 * np.pi * 180 * t) * np.exp(-t * 60) + .5 * np.sin(2 * np.pi * 410 * t) * np.exp(-t * 90)
         + .25 * np.random.RandomState(3).randn(n) * np.exp(-t * 140))
    k[:20] *= np.linspace(0, 1, 20); k *= .55
    w = np.zeros(int(SR * 1.0))
    for s in (.05, .30, .55):
        i = int(SR * s); w[i:i + n] += k
    return w.astype(np.float32)

# Invention No. 1, bar 1, right hand, as Baroque 1 plays it (MUT): the "singing" tune Bach's title page speaks of
PLAIN = 'R/4 C4/4 D4/4 E4/4 F4/4 D4/4 E4/4 C4/4 G4/2 C5/2 B4/2 C5*1.5'
LINES = [
 ('P', 'Someone’s at the door!'),
 ('B', 'Mr Johann Sebastian Bach. House rule, Clara: a guest says only words he really wrote.'),
 ('P', 'In German?'),
 ('B', 'In English, today.'),
 ('J', 'Johann Sebastian Bach. Kapellmeister to the Prince of Anhalt-Köthen.'),
 ('P', 'That’s his job title, not hello!'),
 ('B', 'It is how he signed his Inventions, in seventeen twenty-three.'),
 ('J', 'An honest guide, by which lovers of the keyboard are shown a clear way, above all, to arrive at a singing style of playing.'),
 ('B', 'Listen.'),
 ('piano', PLAIN),
 ('P', 'It does sing!'),
 ('P', 'Mr Bach, what’s your favourite ice cream?'),
 ('pause', 2.0),
 ('B', 'He never wrote that down, Clara. Ask his son next time. He wrote a whole book.'),
 ('P', 'About ice cream?'),
 ('B', 'About trills.'),
]
tl = []
body = A.render(LINES, tl)
kn = knock(); off = len(kn) / SR
w = np.concatenate([kn, body])
for it in tl: it['t0'] = round(it['t0'] + off, 2); it['t1'] = round(it['t1'] + off, 2)
def tick():   # a clock ticking through the silence after the ice-cream question (the reviewer's note: so the silence reads as a joke)
    n = int(SR * .035); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2300 * t) * np.exp(-t * 160) * .18).astype(np.float32)
for it in tl:
    if it['who'] == 'pause':
        for k in range(4):
            i = int(SR * (it['t0'] + .25 + .45 * k)); x = tick() * (1 if k % 2 == 0 else .7); w[i:i + len(x)] += x
        it['text'] = '(silence; a clock ticks)'
tl.insert(0, {'t0': 0.0, 't1': round(off, 2), 'who': 'knock'})
pk = float(np.abs(w).max())
if pk > .95: w = w * (.95 / pk)
A.mp3(w, MP3)
json.dump({'sec': round(len(w) / SR, 1), 'lines': tl}, open(JS, 'w'), indent=1, ensure_ascii=False)
print(MP3, round(len(w) / SR, 1), 's')
