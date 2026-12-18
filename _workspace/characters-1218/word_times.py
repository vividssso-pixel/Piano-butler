"""Word times of every spoken line, from the finished sound (PocketSphinx forced alignment). Usage: word_times.py <clip wav> <clip json>"""
import sys, json, re, numpy as np, soundfile as sf
from pocketsphinx import Decoder, Config
w, sr = sf.read(sys.argv[1]); J = json.load(open(sys.argv[2]))
c = Config(samprate=16000, loglevel='FATAL'); D = Decoder(c)
ADD = {'johann': 'Y OW HH AA N', 'sebastian': 'S AH B AE S CH AH N', 'bach': 'B AA K', 'hiccups': 'HH IH K AH P S'}
for k, v in ADD.items():
    if D.lookup_word(k) is None: D.add_word(k, v, True)
for l in J['lines']:
    if 'text' not in l: continue
    a = w[int(l['t0'] * sr): int(l['t1'] * sr)]; n = int(len(a) * 16000 / sr); a = np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a)
    a = np.concatenate([np.zeros(1600), a, np.zeros(1600)])
    ws = re.findall(r"[a-z']+", l['text'].lower().replace('’', "'").replace('-', ' '))
    D.set_align_text(' '.join(ws)); D.start_utt(); D.process_raw((a * 32000).astype(np.int16).tobytes(), full_utt=True); D.end_utt()
    got = [(s.word, s.start_frame) for s in D.seg() if not s.word.startswith('<') and s.word != '(NULL)']
    got = [(re.sub(r'\(\d\)', '', x), f) for x, f in got]
    assert [x for x, _ in got] == ws, (ws, got)
    l['words'] = [[x, round(l['t0'] + f / 100 - .1, 2)] for x, f in got]
json.dump(J, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
for l in J['lines']:
    if 'words' in l: print(l['who'], l['words'])
    if 'notes' in l: print(l['mus'], l['t0'], l['t1'], len(l['notes']))
