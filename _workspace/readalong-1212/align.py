#!/usr/bin/env python3
"""Read-along sweep, S1-S6 (her 12 Dec 13:30-13:32, idea queue item 3). Read only.
For every spoken line of the Read & listen chapters S1-S6: force-align its words to the recording
(PocketSphinx 5, en-us model) and compare with the caption's phrase highlight ('sp': [start s, char a, char b]).
Writes align.json: per line, the aligned word starts and the problems found."""
import json, re, subprocess, sys, numpy as np
from pocketsphinx import Decoder, get_model_path
import os
ROOT = sys.argv[1]  # folder holding books/read
KEYS = sys.argv[2].split(',') if len(sys.argv) > 2 else ['S1', 'S2', 'S3', 'S4', 'S5', 'S6']
src = open(f'{ROOT}/books/read/index.html', encoding='utf-8').read()
i = src.index('const CH = ') + len('const CH = ')
CH, _ = json.JSONDecoder().raw_decode(src[i:])
MP = get_model_path()
DICT = {}
for ln in open(f'{MP}/en-us/cmudict-en-us.dict'):
    w = ln.split()[0]
    DICT.setdefault(re.sub(r'\(\d+\)$', '', w), True)
NUM = {'1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine', '10': 'ten', '12': 'twelve'}
ORD = {'1st': 'first', '2nd': 'second', '3rd': 'third', '4th': 'fourth', '5th': 'fifth', '6th': 'sixth', '7th': 'seventh', '8th': 'eighth'}
# hand phones for words the dictionary lacks
EXTRA = {'clara': 'K L AA R AH', 'greensleeves': 'G R IY N S L IY V Z', 'elise': 'EH L IY Z', 'fur': 'F ER',
         'semitone': 'S EH M IY T OW N', 'semitones': 'S EH M IY T OW N Z', 'minuet': 'M IH N Y UW EH T',
         'acciaccatura': 'AH CH AE K AH T UH R AH', 'butler': 'B AH T L ER'}

def tokens(text):
    """(spoken word, char start) for the text, in order."""
    out = []
    for m in re.finditer(r"[A-Za-z0-9’'♯♭-]+", text):
        w, a = m.group(0), m.start()
        w = w.replace('’', "'").lower().strip("'-")
        if not w: continue
        parts = []
        mm = re.fullmatch(r"([a-g])([♯♭])", w)
        if mm: parts = [mm.group(1), 'sharp' if mm.group(2) == '♯' else 'flat']
        elif w in NUM: parts = [NUM[w]]
        elif w in ORD: parts = [ORD[w]]
        else: parts = [p for p in re.split(r'-', w) if p]
        for p in parts: out.append((p, a))
    return out

dec = None
ADDED = []
def align(mp3, t0, t1, text):
    global dec
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(max(0, t0 - 0.15)), '-to', str(t1 + 0.25), '-i', mp3,
                          '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    toks = tokens(text)
    if dec is None:
        dec = Decoder(samprate=16000, lm=None, bestpath=False)
    words = []
    for w, a in toks:
        if dec.lookup_word(w) is None:
            ph = EXTRA.get(w) or guess(w)
            dec.add_word(w, ph, True); ADDED.append((w, ph))
        words.append(w)
    try:
        dec.set_align_text(' '.join(words))
        dec.start_utt(); dec.process_raw(pcm, full_utt=True); dec.end_utt()
        segs = [(s.word, s.start_frame, s.end_frame) for s in dec.seg()]
    except Exception as e:
        return None, toks
    ws = [(re.sub(r'\(\d+\)$', '', w), max(0, t0 - 0.15) + s / 100) for w, s, e in segs if w not in ('<s>', '</s>', '<sil>', '[NOISE]')]
    if len(ws) != len(words): return None, toks
    return ws, toks

L2P = {'a': 'AE', 'b': 'B', 'c': 'K', 'd': 'D', 'e': 'EH', 'f': 'F', 'g': 'G', 'h': 'HH', 'i': 'IH', 'j': 'JH', 'k': 'K', 'l': 'L', 'm': 'M',
       'n': 'N', 'o': 'AA', 'p': 'P', 'q': 'K', 'r': 'R', 's': 'S', 't': 'T', 'u': 'AH', 'v': 'V', 'w': 'W', 'x': 'K S', 'y': 'Y', 'z': 'Z'}
def guess(w):
    return ' '.join(L2P.get(ch, 'AH') for ch in w if ch.isalpha()) or 'AH'

out = []
for c in CH:
    if c['k'] not in KEYS: continue
    for ci, k in enumerate(c['clips']):
        mp3 = f"{ROOT}/books/read/{k['f'].split('?')[0]}"
        for li, ln in enumerate(k['l']):
            text = ln.get('text')
            if not text or ln.get('who') in ('pause', 'piano'): continue
            ws, toks = align(mp3, ln['t0'], ln['t1'], text)
            rec = {'ch': c['k'], 'clip': ci, 'clipt': k['t'], 'line': li, 'who': ln.get('who'), 't0': ln['t0'], 't1': ln['t1'], 'text': text,
                   'sp': ln.get('sp'), 'hits': bool(ln.get('hits')), 'mk': [[m['k'], m['t']] for m in ln.get('mk', [])],
                   'aligned': ws is not None, 'words': [[w, round(t, 2), a] for (w, t), (_, a) in zip(ws, toks)] if ws else None}
            out.append(rec)
            print(c['k'], ci, li, 'OK' if ws else 'NOT ALIGNED', text[:60], flush=True)
print('added words:', ADDED)
json.dump(out, open('align.json', 'w'), indent=0, ensure_ascii=False)
