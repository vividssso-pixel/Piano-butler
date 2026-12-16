# For every line of Read & listen that carries a foreign music word or a composer/place name: which voice path said it,
# proved by re-synthesising with the same Kokoro model and matching the recording (MFCC + DTW), and the phonemes said.
import json, re, sys, numpy as np, librosa
sys.path.insert(0, '.')
from voicecheck import K, SR, load, trim, dist
IT = json.load(open('itwords.json'))
ITRX = re.compile(r'⟨([^⟩]+)⟩|\b(' + '|'.join(sorted((re.escape(w) for w in IT), key=len, reverse=True)) + r')\b', re.I)
ONE = [('non legato', 'nˈon leɡˈaːto'), ('legato', 'leɡˈaːto'), ('pianoforte', 'pjˌanofˈɔɾte'), ('senza sordino', 'sˈɛntsa soɾdˈiːno'),
       ('sostenuto', 'sostenˈuːto'), ('rubato', 'ɾubˈaːto'), ('una corda', 'ˈuːna kˈɔɾda'), ('trillo', 'tɾˈillo')]
ONERX = re.compile(r'\b(' + '|'.join(re.escape(t) for t, _ in ONE) + r')\b', re.I); ONEIPA = dict(ONE)
VOICE = {'B': ('bm_george', .98), 'P': ('bf_isabella', 1.06), 'Q': ('bf_lily', .86), 'K': ('bm_lewis', .88), 'D': ('bm_daniel', .9), 'G': ('bf_emma', 1.04), 'S': ('bm_fable', 1.0)}
tok = K.tokenizer
def en(text, who):
    v, sp = VOICE[who]; a, _ = K.create(text, voice=v, speed=sp, lang='en-gb'); return trim(np.asarray(a, np.float32))
def onev(text, who):
    segs = []; pos = 0
    for m in ONERX.finditer(text): segs += [(False, text[pos:m.start()]), (True, m.group(1))]; pos = m.end()
    segs.append((False, text[pos:])); out = []
    for t, s in segs:
        if t: out.append(ONEIPA[s.lower()]); continue
        if s.strip(): out.append(tok.phonemize(s, 'en-gb').strip())
    v, sp = VOICE[who]; a, _ = K.create(' '.join(out), voice=v, speed=sp, lang='en-gb', is_phonemes=True); return trim(np.asarray(a, np.float32))
def ital(term, who):
    v = 'im_nicola' if who in ('B', 'K', 'D', 'S') else 'if_sara'
    a, _ = K.create(term, voice=v, speed=.95, lang='it'); return trim(np.asarray(a, np.float32))
def islands(seg, thr=.01, gap=.30):
    hop = int(SR * .01); e = np.array([np.abs(seg[i:i + hop]).max() for i in range(0, len(seg) - hop, hop)]); on = e > thr
    out = []; i = 0; n = len(on)
    while i < n:
        if not on[i]: i += 1; continue
        k = i
        while True:
            while k < n and on[k]: k += 1
            g = k
            while g < n and not on[g]: g += 1
            if g < n and (g - k) * .01 < gap: k = g; continue
            break
        out.append((i * hop, k * hop)); i = g
    return out
occ = json.load(open('occ.json')); cache = {}; res = []
audio = {}
lines = {}
for o in occ:
    if o['kind'] == 'music' and o['term'].lower() == 'piano': continue
    lines.setdefault((o['f'], o['t0']), o)
print(len(lines), 'lines', flush=True)
for n, ((f, t0), o) in enumerate(sorted(lines.items())):
    if f not in audio: audio[f] = load('a/books/read/' + f)
    seg = trim(audio[f][int(o['t0'] * SR):int(o['t1'] * SR)]); who = o['who']; text = o['text'].replace('⟨', '').replace('⟩', '')
    r = dict(f=f, t0=o['t0'], t1=o['t1'], who=who, ch=o['ch'], chap=o['chap'], clipt=o['clipt'], text=o['text'])
    # 1) Italian-voice words (audio.py IT_WORDS): find each among the line's islands
    its = [m.group(1) or m.group(2) for m in ITRX.finditer(o['text'])]
    isl = [seg[a:b] for a, b in islands(seg)]
    r['it'] = []
    for w in its:
        x = ital(w, who); d = min((dist(s, x) for s in isl if .4 < len(s) / max(1, len(x)) < 2.5), default=9)
        r['it'].append((w, round(float(d), 3)))
    # 2) the whole line: plain en-gb, and onevoice
    r['d_en'] = round(float(dist(seg, en(text, who))), 3)
    r['d_one'] = round(float(dist(seg, onev(text, who))), 3) if ONERX.search(text) else None
    res.append(r)
    if n % 10 == 0: print(n, r['ch'], r['it'], r['d_en'], r['d_one'], flush=True)
json.dump(res, open('voicepath.json', 'w'), ensure_ascii=False, indent=0)
print('done')
