# GD "How to read this book" voice-over (her yes, 4 Dec). Voices and text fixes from audio.py; intro jingle cut from W's clip.
import sys, json, subprocess, re, numpy as np, soundfile as sf
sys.path.insert(0, '.'); import audio as A
SR = 24000
def load(p):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
intro = load('/mnt/user-data/uploads/Piano Butler/books/read/audio/W/01-welcome.mp3')[:int(SR * 3.4)]
R = {'intro': [0.073, 0.140, 0.832, 0.071], 'rem': [0.073, 0.263, 0.417, 0.109], 'rule': [0.510, 0.263, 0.418, 0.109],
     'trap': [0.073, 0.387, 0.417, 0.098], 'extra': [0.511, 0.385, 0.417, 0.101], 'rl': [0.073, 0.498, 0.417, 0.143],
     'wb': [0.511, 0.498, 0.417, 0.143], 'end': [0.073, 0.651, 0.830, 0.041]}
# each line: who, [(sentence, mark-region or None), ...]
LINES = [
 ('B', [("Before we begin, Miss Clara, a quick tour of the book.", None)]),
 ('P', [("A tour? Of a book? ", None), ("Do I need a ticket?", None)]),
 ('B', [("No ticket required. ", None), ("Every chapter starts with one page that holds all its facts. ", 'intro'),
        ("Near the top is the box marked Remember: the one line to keep. ", 'rem'), ("Read it first, and again at the end.", 'rem')]),
 ('B', [("Beside it, the Rule says how it works, in one or two sentences. ", 'rule'),
        ("Below, the Trap is the mistake most people make, and how to avoid it.", 'trap')]),
 ('P', [("And the grey dotted box?", 'extra')]),
 ('B', [("Going further. ", 'extra'), ("Skip it for now if you like; it will still be here later.", 'extra')]),
 ('B', [("The examples, tunes and games are here, in Read and listen. ", 'rl'),
        ("I ask the question, you pause and try, then you hear the answer and why. ", 'rl'),
        ("The writing is in the Workbook.", 'wb')]),
 ('P', [("And if I get stuck?", None)]),
 ('B', [("Then try Common piano mistakes, on page one hundred and thirty-six. ", 'end'),
        ("Use the book in any order: start with the chapter your piece needs.", 'end')]),
]
out = [intro]; t = 3.4; L = []
for who, sents in LINES:
    text = ''.join(s for s, _ in sents); ln = {'t0': round(t, 2), 'who': who, 'text': text.strip(), 'cue': {'p': 17, 'r': 'page'}}
    sp = []; mk = []; pos = 0; seg = []
    for s, reg in sents:
        a = A.say(who, s.strip()); a = np.asarray(a, np.float32)
        j = np.where(np.abs(a) > 0.008)[0]; a = a[max(0, j[0] - 240):j[-1] + 2400]   # trim to the voice, keep a short breath after
        sp.append([round(t, 2), pos, min(pos + len(s), len(ln['text']))])
        if reg:
            if mk and mk[-1]['r'][0] == R[reg]: mk[-1]['e'] = round(t + len(a) / SR, 2)
            else: mk.append({'k': 'hi', 't': round(t, 2), 'e': round(t + len(a) / SR, 2), 'p': 17, 'r': [R[reg]]})
        seg.append(a); t += len(a) / SR; pos += len(s)
    gap = np.zeros(int(SR * .55), np.float32); seg.append(gap); t += .55
    ln['t1'] = round(t, 2); ln['sp'] = sp
    if mk: ln['mk'] = mk
    out += seg; L.append(ln)
w = np.concatenate(out)
sf.write('gd.wav', w, SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'gd.wav', '-codec:a', 'libmp3lame', '-qscale:a', '4', 'c01-how-to-read-this-book.mp3'], check=True)
d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'c01-how-to-read-this-book.mp3'], capture_output=True, text=True).stdout)
clip = {'t': 'How to read this book', 'f': 'audio/GD/c01-how-to-read-this-book.mp3?v=1204', 's': round(d), 'p': 17, 'l': L}
json.dump(clip, open('gd-clip.json', 'w'), indent=1); print('duration', d, 'lines', len(L))
for l in L: print(l['t0'], l['t1'], l['who'], l['text'][:60])
