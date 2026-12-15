#!/usr/bin/env python3
"""THE MODEL piece analysis, Mozart K. 545 Rondo (nightly run 16 Dec 2026): the storybook audio, re-recorded in plain
words under the fun rule (claude/fun-rule-2026-12-15.md) with the book's own voices (_workspace/book-v3/audio.py:
Kokoro bm_george 0.98 the Butler, bf_isabella 1.06 Clara, en-gb). The music inside the clips is OUR encoding of the 1878
score (rondo/notes.json, typed from Mozarts Werke Serie 20, pp. 180-181, checked bar by bar), played with the site's own
piano samples (audio/piano), the same sound as the page's Listen buttons.
Usage: model_audio.py <book-v3 dir> <site dir>   -> <site>/analysis/media/<slug>/model/*.mp3 + clips.json
Script lines: ('B'|'P', text) · ('bars', s, e[, how]) plays score beats s-e ('smooth' = every note joined, 'loudleft' =
left hand too loud: the 'play it wrong' demos) · ('pause', seconds). Every fact has its SOURCES.md row in a comment."""
import sys, os, re, json, subprocess, numpy as np, soundfile as sf
BV3, SITE = sys.argv[1:3]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BV3); import audio as A
sys.path.insert(0, HERE); import model_mozart as M
bb = M.bb
SR = A.SR
TERMS = [('fermata', 'feɾmˈaːta'), ('Allegretto', 'alːeɡɾˈetto'), ('poco forte', 'pˈɔko fˈɔɾte'), ('coda', 'kˈoːda'), ('rondo', 'ɹˈɒndəʊ')]
RX = re.compile(r'(?<![\w])(' + '|'.join(re.escape(t) for t, _ in TERMS) + r')(?![\w])')
IPA = dict(TERMS)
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
    text = A._fixA(text); text = A._sayas(text)
    v, sp = A.VOICE[who]
    a, _ = A.K.create(phon(text), voice=v, speed=sp, lang='en-gb', is_phonemes=True)
    return np.asarray(a, dtype=np.float32)

# ---- the site's piano samples ----
FILES = [(f'{n}{o}', (o + 1) * 12 + k) for o in (2, 3, 4, 5, 6) for n, k in (('C', 0), ('Ds', 3), ('Fs', 6), ('A', 9))] + [('C7', 96)]
_BUF = {}
def sample(name):
    if name not in _BUF:
        w = f'/tmp/pb-{name}.wav'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{SITE}/audio/piano/{name}.mp3', '-ac', '1', '-ar', str(SR), w], check=True)
        a, _ = sf.read(w); a = a.astype(np.float32)
        j = np.where(np.abs(a) > np.abs(a).max() * .05)[0]; _BUF[name] = a[max(0, j[0] - 40):]
    return _BUF[name]
def note_wave(m, dur):
    name, base = min(FILES, key=lambda f: abs(f[1] - m)); a = sample(name)
    r = 2 ** ((m - base) / 12); n = int(SR * (dur + .3))
    idx = np.arange(n) * r; idx = idx[idx < len(a) - 1]
    y = np.interp(idx, np.arange(len(a)), a)
    env = np.ones(len(y)); k = int(SR * dur)
    if k < len(y): env[k:] = np.exp(-np.arange(len(y) - k) / (SR * .07))
    return (y * env).astype(np.float32)
NOTES = json.load(open(os.path.join(HERE, 'rondo', 'notes.json')))   # [beat, dur, midi, vel 0-1, hand 0 R / 1 L]
def bars(s, e, how=''):
    spb = 60 / M.TEMPO; ev = [n for n in NOTES if s <= n[0] < e]
    L = int(SR * ((e - s) * spb + 1.2)); out = np.zeros(L, np.float32)
    for b, d, m, v, h in ev:
        if how == 'smooth': d = max(d, next((x[0] for x in NOTES if x[4] == h and x[0] > b), b + d) - b)   # every note held to the next
        if how == 'loudleft': v = min(1, v * (2.2 if h == 1 else .8))
        if h == 1 and how != 'loudleft': v *= .78                                                      # the left hand below the tune
        w = note_wave(m, d * spb) * (.15 + .55 * v); i = int((b - s) * spb * SR); out[i:i + len(w)] += w[:L - i]
    j = np.where(np.abs(out) > 1e-3)[0]; out = out[:j[-1] + int(SR * .3)] if len(j) else out
    return out * (.75 / max(1e-6, np.abs(out).max()))

CLIPS = [
 ('Listen first', [
  ('B', 'Clara. Here is a tune that keeps running home. Listen.'),
  ('bars', 0, bb(8, 2)),                                                    # M6, M8: the tune, upbeat to bar 8
  ('P', 'Oh, that is so tidy!'),
  ('B', 'Very tidy. Four bars ask a question.'),
  ('bars', 0, bb(4, 2)),                                                    # M8: bars 1-4
  ('B', 'And four bars answer it.'),
  ('bars', bb(4, 2), bb(8, 2)),                                             # M8: bars 5-8
  ('P', 'The first one stops in the air. The second one lands!'),
  ('B', 'Exactly. Landing on the home note sounds finished.'),
  ('P', 'Who wrote it?'),
  ('B', 'Mozart. In June seventeen eighty-eight, he wrote it into his own list of works.'),   # M1
  ('B', 'He called it a little keyboard sonata for beginners.'),                              # M1
  ('P', 'For beginners! Then it is for me.'),
  ('B', 'On the very same day, he wrote a whole symphony into that list.'),                   # M1
  ('P', 'A symphony and a beginners’ piece, on one day? When did he sleep?'),
  ('B', 'His list does not say.')]),                                                          # M2 (the list gives dates only)
 ('The plan', [
  ('B', 'This piece is a rondo. A rondo has one tune that keeps coming home.'),               # M6
  ('B', 'Let us play a game. Every time the tune comes home, say: home!'),
  ('P', 'Ready.'),
  ('B', 'First, Mozart goes visiting. Here is G major. Bright and busy.'),
  ('bars', bb(8, 2), bb(10, 2)),                                            # M6: B in G major from bar 8
  ('P', 'Not home. That is somewhere else.'),
  ('B', 'Correct. Now listen.'),
  ('bars', bb(20, 2), bb(22, 2)),                                           # M6: A again from the upbeat in bar 20
  ('P', 'Home!'),
  ('B', 'Well done. Next visit: A minor. More serious.'),
  ('bars', bb(28, 2), bb(30, 2)),                                           # M6: C in A minor, the turning figure
  ('P', 'Hmm. Not home. And a bit grumpy.'),
  ('B', 'Then, near the end, everything stops.'),
  ('bars', bb(51), bb(52)),                                                 # M6: bar 51, then the pause
  ('pause', 1.6),
  ('P', 'Is it broken?'),
  ('B', 'No. That is a pause sign. A fermata. We wait. Guess what comes next.'),              # M6: fermata in bar 52
  ('P', 'Three, two, one ...'),
  ('bars', bb(52, 2), bb(54, 2)),                                           # M6: A, poco f, from bar 52
  ('P', 'Home!'),
  ('B', 'Home. Then a short ending: the coda.')]),                                            # M6: coda bar 60-73
 ('At the piano', [
  ('B', 'Now, at the piano. Listen to this. Something is wrong.'),
  ('bars', 0, bb(2), 'smooth'),                                             # 'play it wrong': every note held
  ('P', 'It is all sticky!'),
  ('B', 'Yes. The dots mean short and light. Again, the right way.'),                         # M7: staccato dots in AMA
  ('bars', 0, bb(2)),
  ('P', 'Bouncy! Much better.'),
  ('B', 'Now listen to the left hand.'),
  ('bars', bb(4, 2), bb(6, 2), 'loudleft'),                                 # 'play it wrong': left hand too loud
  ('P', 'The left hand is shouting!'),
  ('B', 'It should be quieter than the tune. Like this.'),
  ('bars', bb(4, 2), bb(6, 2)),
  ('P', 'Now I can hear the tune.'),
  ('B', 'True or not? Mozart wrote this sonata for one of his pupils.'),
  ('P', 'True! For beginners means a pupil.'),
  ('B', 'Not known. His list says for beginners. It does not say for whom.'),                 # M3
  ('P', 'So the honest answer is: nobody knows.'),
  ('B', 'The honest answer. The best kind.')]),
]

def mp3(w, path):
    tmp = path[:-4] + '.wav'; sf.write(tmp, w, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-codec:a', 'libmp3lame', '-qscale:a', '4', path], check=True); os.remove(tmp)
if __name__ == '__main__':
    d = f'{SITE}/analysis/media/{M.SLUG}/model'; os.makedirs(d, exist_ok=True); meta = []
    for i, (title, lines) in enumerate(CLIPS):
        out = [A._sfx('intro') if i == 0 else np.zeros(int(SR * .2), np.float32)]; t = len(out[0]) / SR; tl = []
        for line in lines:
            who = line[0]
            if who == 'bars': seg = [bars(*line[1:]), np.zeros(int(SR * .45), np.float32)]
            elif who == 'pause': seg = [np.zeros(int(SR * line[1]), np.float32)]
            else: seg = [say(who, line[1]), np.zeros(int(SR * .5), np.float32)]
            dur = sum(len(x) for x in seg) / SR
            if who == 'bars': tl.append({'t0': round(t, 2), 't1': round(t + dur, 2), 'who': 'M', 's': line[1], 'e': line[2], 'how': line[3] if len(line) > 3 else ''})
            elif who != 'pause': tl.append({'t0': round(t, 2), 't1': round(t + dur, 2), 'who': who, 'text': line[1]})
            out += seg; t += dur
        w = np.concatenate(out); pk = float(np.abs(w).max())
        if pk > .95: w = w * (.95 / pk)
        fn = f'{i + 1:02d}-' + re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-') + '.mp3'
        mp3(w, f'{d}/{fn}'); meta.append({'t': title, 'f': fn, 's': round(len(w) / SR), 'l': tl})
        print(fn, round(len(w) / SR, 1), 's', flush=True)
    json.dump(meta, open(f'{d}/clips.json', 'w'), indent=1, ensure_ascii=False)
