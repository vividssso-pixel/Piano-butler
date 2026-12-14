#!/usr/bin/env python3
"""The piano's story (F8): Read & listen audio, in the storybook style, with the book's own tools
(_workspace/book-v3/audio.py: Kokoro bm_george 0.98 for the Butler, bf_isabella 1.06 for Clara, en-gb; FluidSynth
FluidR3 grand for the piano, its GM harpsichord, program 6, for the harpsichord; render() for timing, the 0.55 s air
between lines and the opening chime). Captions' phrase highlights ('sp') from a forced alignment (PocketSphinx), as
_workspace/readalong-1212 did: the first phrase from the line's start, each later one 0.08 s before its first word.
Usage: build_audio.py <book-v3 dir> <out dir for mp3s> <out json>"""
import sys, os, re, json, subprocess, numpy as np, soundfile as sf
BV3, OUT, JS = sys.argv[1:4]; sys.path.insert(0, BV3)
import audio as A
SR = A.SR
_HS = None
def hpsi(spec):   # 'H C4 E4 G4 C5': one note every 0.62 s on the GM harpsichord, 0.5 s each, as tone() plays the piano
    global _HS
    import fluidsynth
    if _HS is None:
        _HS = fluidsynth.Synth(samplerate=float(SR)); sid = _HS.sfload('/usr/share/sounds/sf2/FluidR3_GM.sf2'); _HS.program_select(0, sid, 0, 6)
    ns = spec.split()[1:]; L = int(SR * (.62 * len(ns) + 1.2)); out = np.zeros(L)
    for k, n in enumerate(ns):
        m = int(round(69 + 12 * np.log2(A.freq(n) / 440)))
        _HS.get_samples(int(SR * .05)); _HS.noteon(0, m, 96); x = _HS.get_samples(int(SR * .5)); _HS.noteoff(0, m); y = _HS.get_samples(int(SR * .6))
        w = np.concatenate([x, y]).astype(np.float32).reshape(-1, 2).mean(1) / 4500.0; i = int(SR * .62 * k); out[i:i + len(w)] += w[:L - i]
    return out
_piano = A.piano
def piano(spec): return hpsi(spec) if spec.startswith('H ') else _piano(spec)
A.piano = piano

C = lambda p, r: {'p': p, 'r': r}
CLIPS = [
 ("The piano’s story", [
  ('B', 'The harpsichord, the clavichord and the piano all have keys and strings, Clara. What differs is how a key sets its string sounding.', C(148, 'lead')),
  ('P', 'Does that change the sound?', C(148, 'lead')),
  ('B', 'Listen. The harpsichord plucks: a little quill catches the string, rather like a finger plucking a guitar.', C(148, 'r-h')),
  ('piano', 'H C4 E4 G4 C5', C(148, 'r-h')),
  ('B', 'Press gently or press hard: the pluck sounds much the same.', C(148, 'r-h')),
  ('B', 'The clavichord pushes. A small brass tangent presses up against the string and stays there for as long as you hold the key. It is so quiet that you lean in to hear it.', C(148, 'r-c')),
  ('B', 'And the piano strikes. A hammer hits the string and falls straight back, so the string rings on. Press gently: soft. Press hard: loud.', C(148, 'r-p')),
  ('piano', 'pp:G4 ff:G4', C(148, 'r-p')),
  ('P', 'So piano means soft, and forte means loud?', C(148, 'clara')),
  ('B', 'Exactly. Remember: the harpsichord plucks, the clavichord pushes, the piano strikes.', C(148, 'remember'))]),
 ('The first piano', [
  ('B', 'The first piano was made in Florence, around seventeen hundred, by Bartolomeo Cristofori. He looked after the harpsichords at the Medici court.', C(148, 'name')),
  ('B', 'In seventeen eleven a writer called it a harpsichord with soft and loud. Pianoforte, for short. And today, simply piano.', C(148, 'name')),
  ('P', 'So Mozart played on Cristofori’s piano!', C(148, 'name')),
  ('B', 'Not quite. Cristofori’s pianos are older. Three of them survive, from seventeen twenty, seventeen twenty-two and seventeen twenty-six. Mozart’s own piano was made in Vienna by Anton Walter, about sixty years later.', C(148, 'name'))]),
 ('Example: pluck, push or strike?', [
  ('B', 'Which instrument keeps touching the string for as long as you hold the key? Pause.', C(148, 'table')),
  ('pause', 4.0, C(148, 'table')),
  ('P', 'The clavichord. Its tangent stays on the string.', C(148, 'table')),
  ('B', 'Splendid.', C(148, 'table'))]),
 ('How the piano grew', [
  ('B', 'Then the piano grew, Clara. By Mozart’s time, most pianos had five octaves: sixty-one keys. Mozart played that keyboard all his life.', C(149, 'keys')),
  ('B', 'By about eighteen fifty there were eighty-five keys, and by the eighteen eighties, eighty-eight, as today.', C(149, 'keys')),
  ('P', 'Twenty-seven more keys! Where did they all go?', C(149, 'keys')),
  ('B', 'To both ends: lower in the bass, and higher in the treble.', C(149, 'keys')),
  ('B', 'The dampers changed too. On early pianos a hand stop lifted them. Then, from about seventeen sixty-five in Germany, a lever you pressed with your knee. After eighteen ten, pedals for the feet took over.', C(149, 'grew')),
  ('B', 'Here are three short notes without the pedal. As each key comes up, its damper stops the string.', C(149, 'grew')),
  ('piano', 'C4! E4! G4!', C(149, 'grew')),
  ('B', 'And now the same three notes with the pedal down. The dampers stay off, and the strings ring on together.', C(149, 'grew')),
  ('piano', 'Ped C4! E4! G4! R R *', C(149, 'grew')),
  ('B', 'Inside, the piano grew stronger. Henri Pape patented felt hammers in eighteen twenty-six, and in eighteen forty-three Chickering made a one-piece iron frame for the grand.', C(149, 'grew')),
  ('B', 'And in eighteen twenty-one Erard patented the double escapement. It helps you repeat the same note quickly, and pianos still use it today, in a modified form.', C(149, 'grew')),
  ('piano', 'G4/2 G4/2 G4/2 G4/2 G4/2 G4/2 G4/2 G4/2', C(149, 'grew'))]),
 ('Why it matters', [
  ('B', 'Why does all this matter when you play? Music was written for the piano of its day.', C(149, 'why')),
  ('B', 'Mozart’s piano had sixty-one keys, a light touch, and knee levers instead of pedals.', C(149, 'why')),
  ('P', 'So on a big modern piano, I keep Mozart light?', C(149, 'why')),
  ('B', 'Light and clear, with only a little pedal, just as the Musical periods page says.', C(149, 'why')),
  ('B', 'And one trap: the harpsichord is not an early piano. It plucks; the piano strikes.', C(149, 'trap'))]),
 ('Try it', [
  ('B', 'Your little task for next time: play one note very softly, then very loudly. Then press the right pedal down, play the note again, and listen to it ring after you let the key go. A harpsichord could not do the first part. Until next time, Clara.', C(149, 'body'))]),
]

# --- forced alignment (from _workspace/readalong-1212/align.py) ---
from pocketsphinx import Decoder
NUM = {}
EXTRA = {'clara': 'K L AA R AH', 'cristofori': 'K R IH S T AH F AO R IY', 'clavichord': 'K L AE V AH K AO R D', 'harpsichord': 'HH AA R P S AH K AO R D',
         'harpsichords': 'HH AA R P S AH K AO R D Z', 'pianoforte': 'P IY AE N OW F AO R T EY', 'erard': 'EH R AA R D', 'pape': 'P AE P',
         'chickering': 'CH IH K ER IH NG', 'medici': 'M EH D IH CH IY', 'escapement': 'IH S K EY P M AH N T', 'forte': 'F AO R T EY', "cristofori's": 'K R IH S T AH F AO R IY Z'}
L2P = {'a': 'AE', 'b': 'B', 'c': 'K', 'd': 'D', 'e': 'EH', 'f': 'F', 'g': 'G', 'h': 'HH', 'i': 'IH', 'j': 'JH', 'k': 'K', 'l': 'L', 'm': 'M', 'n': 'N', 'o': 'AA', 'p': 'P', 'q': 'K', 'r': 'R', 's': 'S', 't': 'T', 'u': 'AH', 'v': 'V', 'w': 'W', 'x': 'K S', 'y': 'Y', 'z': 'Z'}
def guess(w): return ' '.join(L2P.get(ch, 'AH') for ch in w if ch.isalpha()) or 'AH'
def tokens(text):
    out = []
    for m in re.finditer(r"[A-Za-z0-9’'-]+", text):
        w = m.group(0).replace('’', "'").lower().strip("'-")
        for p in [p for p in w.split('-') if p]: out.append((p, m.start()))
    return out
dec = None
def align(wav, t0, t1, text):
    global dec
    seg = wav[int(SR * max(0, t0 - .15)):int(SR * (t1 + .25))]
    pcm = (np.interp(np.arange(0, len(seg), SR / 16000), np.arange(len(seg)), seg) * 32767 * .9).clip(-32768, 32767).astype('<i2').tobytes()
    toks = tokens(text)
    if dec is None: dec = Decoder(samprate=16000, lm=None, bestpath=False)
    for w, _ in toks:
        if dec.lookup_word(w) is None: dec.add_word(w, EXTRA.get(w) or guess(w), True)
    try:
        dec.set_align_text(' '.join(w for w, _ in toks)); dec.start_utt(); dec.process_raw(pcm, full_utt=True); dec.end_utt()
        ws = [(s.word, max(0, t0 - .15) + s.start_frame / 100) for s in dec.seg() if s.word not in ('<s>', '</s>', '<sil>', '[NOISE]')]
    except Exception: return None
    return [(t, a) for (_, t), (_, a) in zip(ws, toks)] if len(ws) == len(toks) else None
def phrases(text):
    cuts = sorted(set([0] + [m.end() for m in re.finditer(r'[.!?:](?:’|")?\s+', text)] + [len(text)]))
    return [(a, b) for a, b in zip(cuts, cuts[1:]) if text[a:b].strip()]

os.makedirs(OUT, exist_ok=True); clips = []; report = []
for i, (title, lines) in enumerate(CLIPS):
    tl = []; w = A.render(lines, tl, first=(i == 0))
    for it, ln in zip(tl, lines):
        if it['who'] == 'piano' and lines[lines.index(ln)][1].startswith('H '):
            n = len(ln[1].split()) - 1; it['notes'] = [round(it['t0'] + .62 * k, 2) for k in range(n)]
        if it['who'] in ('B', 'P'):
            ps = phrases(it['text']); al = align(w, it['t0'], it['t1'], it['text'])
            if al is None or len(ps) < 2: it['sp'] = [[it['t0'], 0, len(it['text'])]] if len(ps) < 2 else None; report.append((title, it['text'][:50], 'one phrase' if len(ps) < 2 else 'NOT ALIGNED'))
            else:
                sp = []
                for n, (a, b) in enumerate(ps):
                    t = it['t0'] if n == 0 else max(it['t0'], round(next(T for T, c in al if c >= a) - .08, 2)); sp.append([t, a, b])
                sp[-1][2] = len(it['text']); it['sp'] = sp
            if it.get('sp') is None: it.pop('sp', None)
    pk = float(np.abs(w).max())
    if pk > .95: w = w * (.95 / pk)   # a TTS peak touched 1.03 in clip 1: the whole clip a little quieter, nothing clipped
    for it, ln in zip(tl, lines):   # note times: only the sounding notes (render counts 'Ped', 'R' and '*' as slots too)
        if it['who'] == 'piano' and not ln[1].startswith('H '):
            tt = it['t0']; it['notes'] = []
            for tok in re.findall(r'\[[^\]]+\]|\S+', ln[1]):
                if tok in ('Ped', '*', '^'): continue
                if tok.split('*')[0] != 'R': it['notes'].append(round(tt, 2))
                tt += 1.45 if tok.startswith('[') else .62 * A._dur(tok.rstrip('!_').split(':')[-1])[1]
    fn = f'{i + 1:02d}-' + re.sub(r'[^a-z0-9]+', '-', title.lower().replace('’', '')).strip('-') + '.mp3'
    A.mp3(w, f'{OUT}/{fn}')
    clips.append({'t': title, 'f': f'audio/F8/{fn}', 's': round(len(w) / SR), 'p': lines[0][2]['p'], 'l': tl})
    print(fn, round(len(w) / SR, 1), 's', len(tl), 'lines', flush=True)
json.dump(clips, open(JS, 'w'), indent=1, ensure_ascii=False)
print('alignment notes:', report)
