#!/usr/bin/env python3
"""Styles through time, Baroque 1 (The little signs: ornaments): the storybook audio with the Handbook's own tools
(_workspace/book-v3/audio.py: Kokoro bm_george 0.98 the Butler, bf_isabella 1.06 Clara, en-gb; FluidSynth FluidR3 grand;
render()'s chime and 0.55 s air between lines); phrase highlights by forced alignment (PocketSphinx), as
_workspace/piano-story-1214/build_audio.py (copied, not changed). Every fact: SOURCES.md.
Usage: build_audio.py <book-v3 dir> <out dir for mp3s> <out json>"""
import sys, os, re, json, numpy as np
BV3, OUT, JS = sys.argv[1:4]; sys.path.insert(0, BV3)
import audio as A
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'piano-story-1214')); import onevoice
onevoice.install(A)
SR = A.SR
# names the en-gb voice misreads (said only; the printed line keeps its spelling): Köthen read with 'th' as in 'the', Scheibe as 'shabe'
A.SAYAS += [(r'\bKöthen\b', 'Kerten'), (r'\bScheibe\b', 'Shyber'), (r'\bMagdalena\b', 'Magda layna')]
C = lambda p, r: {'p': p, 'r': r}
# Sounds on today's piano (FluidR3). Invention No. 1, bar 1, right hand (MUT): r16 C D E | F D E C | G8 C B C; a quaver = half a slot
PLAIN = 'R/4 C4/4 D4/4 E4/4 F4/4 D4/4 E4/4 C4/4 G4/2 C5/2 B4/2 C5*1.5'
TRILL = 'R/4 C4/4 D4/4 E4/4 F4/4 D4/4 E4/4 C4/4 G4/2 C5*0.625 B4/8 C5/8 B4/8 C5*1.5'   # the short trill on B: the C before it held on as its upper note (CPEB30), then B C B, then C
TR = 'D5/4 C5/4 D5/4 C5/4 D5/4 C5*1.5'   # Bach's Trillo on C (EXP)
MO = 'C5/4 B4/4 C5*1.5'                   # Mordant
TU = 'D5/4 C5/4 B4/4 C5*1.5'              # Cadence (a turn)
BAR5 = 'C5/8 B4/8 C5/2 D5/4 B4/4 A4/4 G4/4 F#4/4'   # bar 5: the dotted C with its mordent, then D, B A G F# (MUT)
TRC = 'C5/4 D5/4 C5/4 D5/4 C5*1.5'       # the same trill started on C (the task's comparison)
# 15 Dec (Director's note 13:17; her 13:16-13:17; claude/fun-rule-2026-12-15.md): the same facts (SOURCES.md), told so a
# child and an adult keep listening: Clara cheeky or literal, the Butler dry with the last word; the Scheibe story told with
# timing (who wrote the unsigned letter? Scheibe, in his own magazine: DIRST); 'true or not?' told playfully. New facts only
# with a source (SOURCES.md rows 15-16: C. P. E. Bach's book title; the thirteen signs of Bach's table). One voice per
# sentence: ../piano-story-1214/onevoice.py.
CLIPS = [
 ('Listen first', [
  ('B', 'Welcome to Styles through time, Clara. Season one: Baroque. Episode one: the little signs. Listen first.', C(1, 'lead')),
  ('B', 'Here is the first bar of Bach’s Invention number one in C, played plain.', C(1, 'listen')),
  ('piano', PLAIN, C(1, 'listen')),
  ('B', 'And now, as Bach marked it.', C(1, 'listen')),
  ('piano', TRILL, C(1, 'listen')),
  ('P', 'The second one has extra notes, on the B!', C(1, 'clara1')),
  ('B', 'Well spotted. Those extra notes are an ornament.', C(1, 'listen')),
  ('P', 'Extra notes, for free?', C(1, 'listen')),
  ('B', 'For free. Today you learn to read its sign.', C(1, 'listen'))]),
 ('Background', [
  ('B', 'Composers of Bach’s time marked ornaments with little signs, a kind of shorthand.', C(1, 'bg')),
  ('P', 'So each sign means a few quick notes?', C(1, 'bg')),
  ('B', 'Exactly: a few quick notes around the main note. In seventeen fifty-three, Bach’s son Carl Philipp Emanuel called ornaments indispensable. They connect the notes, bring them to life, and give them weight where needed.', C(1, 'bg')),
  ('P', 'Indispensable. Is that a long way of saying important?', C(1, 'bg')),
  ('B', 'A longer way, yes. The title of his book is longer still: Essay on the True Art of Playing Keyboard Instruments.', C(1, 'bg'))]),
 ('Composer: a book for Friedemann', [
  ('B', 'On the twenty-second of January, seventeen twenty, in Köthen, Bach began a little keyboard book for his eldest son, Wilhelm Friedemann. Friedemann was nine.', C(1, 'c1')),
  ('P', 'Nine! A book from his dad? What was in it?', C(1, 'c1')),
  ('B', 'A table: an explanation of various signs, suggesting how to play certain ornaments nicely. Each sign stands over a note, and the notes to play are written out below it.', C(1, 'c1')),
  ('B', 'Probably a few years later, early versions of his Inventions went into the same little book. It is now at Yale University.', C(1, 'c1')),
  ('P', 'So Friedemann had the answers right there in his book.', C(1, 'clara2')),
  ('B', 'He did. And so do we.', C(1, 'clara2'))]),
 ('Good to know: three signs', [
  ('B', 'Here are three signs from Bach’s table, each on the note C. First, the trill. It starts on the note above: D, C, D, C, D, C.', C(1, 'table')),
  ('piano', TR, C(1, 'table')),
  ('P', 'All that, from one little squiggle?', C(1, 'table')),
  ('B', 'A very hard-working squiggle. The mordent: the note, one step down, and back. C, B, C.', C(1, 'table')),
  ('piano', MO, C(1, 'table')),
  ('B', 'And the turn, which Bach calls a cadence: above, the note, below, the note. D, C, B, C.', C(1, 'table')),
  ('piano', TU, C(1, 'table')),
  ('P', 'Trill, mordent, turn. Three signs, done!', C(1, 'table')),
  ('B', 'Three, yes. Bach’s table has thirteen.', C(1, 'table')),
  ('B', 'Good to know. In seventeen fifty-three, Carl Philipp Emanuel Bach wrote that a trill always begins on the note above.', C(1, 'good')),
  ('P', 'So in Bach, I start a trill on the upper note?', C(1, 'good')),
  ('B', 'Yes. That is how we play it. He did say always.', C(1, 'good'))]),
 ('Worked examples: Invention number one', [
  ('B', 'A hunt, Clara: find the trill sign in bar one.', C(2, 'ex1')),
  ('P', 'Over the B!', C(2, 'ex1')),
  ('B', 'Now the Invention. In bar one, the right hand plays C, D, E, F, D, E, C, then G, C, B, C, with a short trill sign over the B.', C(2, 'ex1')),
  ('B', 'The C before it is already the note above, so hold it on into the trill: B, C, B, then on to C. Listen: plain, then with the trill.', C(2, 'ex1')),
  ('piano', PLAIN, C(2, 'ex1')),
  ('piano', TRILL, C(2, 'ex1')),
  ('P', 'It’s so quick! Blink and you miss it.', C(2, 'ex1')),
  ('B', 'Then do not blink. In bar five, a dotted C carries a mordent sign: C, B, C, quickly, then hold the C.', C(2, 'ex5')),
  ('piano', BAR5, C(2, 'ex5')),
  ('P', 'Quick, then hold.', C(2, 'ex5')),
  ('B', 'Exactly.', C(2, 'ex5'))]),
 ('Composer: Bach, told off', [
  ('B', 'Not everyone liked Bach’s way with ornaments.', C(2, 'c2')),
  ('P', 'Someone didn’t like Bach?', C(2, 'c2')),
  ('B', 'On the fourteenth of May, seventeen thirty-seven, an unsigned letter in a magazine complained about the most eminent of the music makers.', C(2, 'c2')),
  ('P', 'Who was that?', C(2, 'c2')),
  ('B', 'Bach.', C(2, 'c2')),
  ('P', 'And who wrote the letter?', C(2, 'c2')),
  ('B', 'The critic Johann Adolph Scheibe. In his own magazine.', C(2, 'c2')),
  ('P', 'He wrote a letter to his own magazine?', C(2, 'c2')),
  ('B', 'Without signing it. Yes.', C(2, 'c2')),
  ('B', 'One complaint: Bach wrote his ornaments out in full notes. This, with his thick counterpoint, hid the beauty of the music, Scheibe said.', C(2, 'c2')),
  ('P', 'So when the notes are written out, I just play them?', C(2, 'clara3')),
  ('B', 'Yes. And where Bach writes a sign, use his table.', C(2, 'c2b')),
  ('B', 'Now, true or not? Bach wrote the famous Minuet in G major.', C(2, 'tn')),
  ('P', 'True! Everyone knows that one.', C(2, 'tn')),
  ('B', 'Not true. Anna Magdalena Bach copied it into her notebook from a suite by Christian Petzold, a musician the Bach family knew well. For many years it was thought to be Bach’s.', C(2, 'tn')),
  ('P', 'Poor Petzold.', C(2, 'tn')),
  ('B', 'Lucky Petzold. Now you know his name.', C(2, 'tn'))]),
 ('Say it in your own words', [
  ('B', 'Your turn, Clara. Say it in your own words: why does a trill in Bach start on the upper note?', C(2, 'own')),
  ('P', 'Because Bach’s own table starts it there. And his son said always.', C(2, 'own')),
  ('B', 'He did say always. Well said. An examiner might ask: which ornaments are in your Baroque piece, and how do you play them? Name each sign, say where you found out how to play it, and play each one slowly, then in time.', C(2, 'viva')),
  ('B', 'Your little task for next time: play a trill on C, starting on D, slowly, then faster. Then start it on C, and listen to the difference.', C(2, 'try')),
  ('piano', TR, C(2, 'try')),
  ('piano', TRC, C(2, 'try')),
  ('P', 'I can hear it!', C(2, 'try')),
  ('B', 'Then my work here is done. Until next time, Clara.', C(2, 'try'))]),
]
# --- forced alignment (from _workspace/readalong-1212/align.py) ---
from pocketsphinx import Decoder
NUM = {}
EXTRA = {'köthen': 'K ER T AH N', 'friedemann': 'F R IY D AH M AA N', 'wilhelm': 'V IH L HH EH L M', 'scheibe': 'SH AY B AH', 'adolph': 'AE D AA L F', 'petzold': 'P EH T S OW L D', 'magdalena': 'M AE G D AH L EY N AH', 'mordent': 'M AO R D AH N T', 'yale': 'Y EY L', 'indispensable': 'IH N D IH S P EH N S AH B AH L', 'bach': 'B AA K', 'invention': 'IH N V EH N SH AH N', 'silbermann': 'S IH L B ER M AH N', 'potsdam': 'P AA T S D AE M', 'stein': 'S T AY N', 'augsburg': 'AO G Z B ER G', 'walter': 'W AO L T ER', 'salzburg': 'S AO L Z B ER G',
         'broadwood': 'B R AO D W UH D', 'liszt': 'L IH S T', 'pleyel': 'P L EY EH L', 'cadet': 'K AE D EY', 'debussy': 'D EH B Y UW S IY', 'préludes': 'P R EY L UW D Z', 'sordino': 'S AO R D IY N OW',
         'senza': 'S EH N T S AH', 'steinway': 'S T AY N W EY', 'sostenuto': 'S AA S T AH N UW T OW', 'legato': 'L EH G AA T OW', 'rubato': 'R UW B AA T OW', 'viennese': 'V IY AH N IY Z',
         'philipp': 'F IH L IH P', 'emanuel': 'IH M AE N Y UW EH L', 'budapest': 'B UW D AH P EH S T', "stein's": 'S T AY N Z', "pleyel's": 'P L EY EH L Z', "silbermann's": 'S IH L B ER M AH N Z', 'clara': 'K L AA R AH', 'cristofori': 'K R IH S T AH F AO R IY', 'clavichord': 'K L AE V AH K AO R D', 'harpsichord': 'HH AA R P S AH K AO R D',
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

os.makedirs(OUT, exist_ok=True); clips = []; report = []; WTS = []
ONLY = [int(x) - 1 for x in os.environ.get('ONLY', '').split(',') if x]   # re-record only these clips (1-based); the rest are read back
if ONLY: clips = json.load(open(JS)); WTS = json.load(open(JS.replace('.json', '-wordtimes.json')))
for i, (title, lines) in enumerate(CLIPS):
    if ONLY and i not in ONLY: continue
    tl = []; w = A.render(lines, tl, first=(i == 0))
    for it, ln in zip(tl, lines):
        if it['who'] in ('B', 'P'):
            ps = phrases(it['text']); al = align(w, it['t0'], it['t1'], it['text']); it['_wt'] = [[round(T, 2), c] for T, c in al] if al else None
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
                if A._dur(tok.rstrip('!_').split(':')[-1])[0] != 'R': it['notes'].append(round(tt, 2))
                tt += 1.45 if tok.startswith('[') else .62 * A._dur(tok.rstrip('!_').split(':')[-1])[1]
    fn = f'{i + 1:02d}-' + re.sub(r'[^a-z0-9]+', '-', title.lower().replace('’', '')).strip('-') + '.mp3'
    A.mp3(w, f'{OUT}/{fn}')
    wts = [it.pop('_wt', None) for it in tl]
    (WTS.__setitem__(i, wts) if ONLY else WTS.append(wts))
    (clips.__setitem__ if ONLY else (lambda i, c: clips.append(c)))(i, {'t': title, 'f': f'{fn}', 's': round(len(w) / SR), 'p': lines[0][2]['p'], 'l': tl})
    print(fn, round(len(w) / SR, 1), 's', len(tl), 'lines', flush=True)
json.dump(clips, open(JS, 'w'), indent=1, ensure_ascii=False)
json.dump(WTS, open(JS.replace('.json', '-wordtimes.json'), 'w'))   # [clip][line]: [[time, first character of the word], ...] (for the moments)
print('alignment notes:', report)
