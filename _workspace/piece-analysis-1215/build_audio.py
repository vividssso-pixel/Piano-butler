#!/usr/bin/env python3
"""Piece analysis (15 Dec 2026): storybook audio and example sounds, with the book's own voices
(_workspace/book-v3/audio.py: Kokoro bm_george 0.98 the Butler, bf_isabella 1.06 Clara, en-gb; the opening chime;
0.55 s of air between lines). One voice per sentence (as _workspace/piano-story-1214/onevoice.py, extended here with
the Italian and French words these pieces need; onevoice.py itself is not changed). The music examples are rendered
from engrave.py's MIDI with FluidSynth and the FluidR3 grand (the book's piano).
Usage: build_audio.py <book-v3 dir> <engrave out dir> <site analysis/ dir>   -> analysis/media/<slug>/*.mp3 + clips.json"""
import sys, os, re, json, subprocess, numpy as np, soundfile as sf
BV3, EXD, SITE = sys.argv[1:4]
sys.path.insert(0, BV3); import audio as A
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from scripts import CLIPS
SR = A.SR
TERMS = [('Fantasia per il Cembalo', 'fantazˈiːa pˈeɾ il tʃˈembalo'), ('sempre legatissimo', 'sˈɛmpɾe leɡatˈissimo'),
         ('sempre legato', 'sˈɛmpɾe leɡˈaːto'), ('legatissimo', 'leɡatˈissimo'), ('legato', 'leɡˈaːto'), ('agitato', 'adʒitˈaːto'),
         ('dolce', 'dˈoltʃe'), ('lento', 'lˈɛnto'), ('fermata', 'feɾmˈaːta'), ('Forte', 'fˈɔɾte'), ('Allegro', 'alːˈeɡɾo'),
         ('Nouvelle Étude', 'nuvˈɛl ˈeɪtjuːd'), ('Fétis', 'fˈeɪtiːs'), ('Moscheles', 'mˈɒʃələs')]
RX = re.compile(r'(?<![\w])(' + '|'.join(re.escape(t) for t, _ in TERMS) + r')(?![\w])')
IPA = {t: p for t, p in TERMS}
def phon(text):
    segs = []; pos = 0
    for m in RX.finditer(text): segs.append((False, text[pos:m.start()])); segs.append((True, m.group(1))); pos = m.end()
    segs.append((False, text[pos:])); out = []
    for is_term, seg in segs:
        if is_term: out.append(IPA[seg]); continue
        if not seg.strip(): continue
        ph = A._phfix(seg, A.K.tokenizer.phonemize(seg, 'en-gb')).strip(); lead = seg.lstrip()[0]
        if lead in ',.;:!?' and out: out[-1] += lead; ph = ph[1:].strip() if ph[:1] == lead else ph
        if ph: out.append(ph)
    return ' '.join(out)
def say(who, text):
    text = A._fixA(text); text = re.sub(r'\b([B-G])s\b', r"\1's", text); text = A._sayas(text)
    v, sp = A.VOICE[who]
    a, _ = A.K.create(phon(text), voice=v, speed=sp, lang='en-gb', is_phonemes=True)
    return np.asarray(a, dtype=np.float32)
def example(k):
    w = f'/tmp/pa-{k}.wav'
    subprocess.run(['fluidsynth', '-ni', '-g', '0.9', '-r', str(SR), '-F', w, '/usr/share/sounds/sf2/FluidR3_GM.sf2', f'{EXD}/{k}.midi'], check=True, capture_output=True)
    a, sr = sf.read(w); a = a.mean(1) if a.ndim > 1 else a
    j = np.where(np.abs(a) > .002)[0]; a = a[max(0, j[0] - 240):j[-1] + int(SR * .6)]
    a = a * (.8 / np.abs(a).max()); fade = np.linspace(1, 0, int(SR * .3)); a[-len(fade):] *= fade
    return a.astype(np.float32)
def mp3(w, path):
    tmp = path[:-4] + '.wav'; sf.write(tmp, w, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-codec:a', 'libmp3lame', '-qscale:a', '4', path], check=True); os.remove(tmp)
ONLY = os.environ.get('ONLY')
for slug, clips in CLIPS.items():
    if ONLY and slug != ONLY: continue
    d = f'{SITE}/media/{slug}'; os.makedirs(d, exist_ok=True); meta = []; exs = set()
    for i, (title, lines) in enumerate(clips):
        out = [A._sfx('intro') if i == 0 else np.zeros(int(SR * .2), np.float32)]; t = len(out[0]) / SR; tl = []
        for who, val in lines:
            if who == 'ex': seg = [example(val), np.zeros(int(SR * .5), np.float32)]; exs.add(val)
            else: seg = [say(who, val), np.zeros(int(SR * .55), np.float32)]
            dur = sum(len(x) for x in seg) / SR
            tl.append({'t0': round(t, 2), 't1': round(t + dur, 2), 'who': who, ('ex' if who == 'ex' else 'text'): val})
            out += seg; t += dur
        w = np.concatenate(out); pk = float(np.abs(w).max())
        if pk > .95: w = w * (.95 / pk)
        fn = f'{i + 1:02d}-' + re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-') + '.mp3'
        mp3(w, f'{d}/{fn}'); meta.append({'t': title, 'f': fn, 's': round(len(w) / SR), 'l': tl})
        print(slug, fn, round(len(w) / SR, 1), 's', flush=True)
    for k in sorted(exs): mp3(example(k), f'{d}/{k}.mp3')
    json.dump(meta, open(f'{d}/clips.json', 'w'), indent=1, ensure_ascii=False)
