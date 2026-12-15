#!/usr/bin/env python3
"""The piano's story (F8): Read & listen audio, in the storybook style, with the book's own tools
(_workspace/book-v3/audio.py: Kokoro bm_george 0.98 for the Butler, bf_isabella 1.06 for Clara, en-gb; FluidSynth
FluidR3 grand for the piano, its GM harpsichord, program 6, for the harpsichord; render() for timing, the 0.55 s air
between lines and the opening chime). Captions' phrase highlights ('sp') from a forced alignment (PocketSphinx), as
_workspace/readalong-1212 did: the first phrase from the line's start, each later one 0.08 s before its first word.
Usage: build_audio.py <book-v3 dir> <out dir for mp3s> <out json>"""
import sys, os, re, json, subprocess, numpy as np, soundfile as sf
BV3, OUT, JS = sys.argv[1:4]; sys.path.insert(0, BV3)
import audio as A, onevoice
onevoice.install(A)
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
# Five episodes (Director's note 14 Dec 14:39): the instrument with a sound, ONE good-to-know, ONE composer story.
# Every fact: SOURCES.md (1.1 ... 5.7). Sounds: sketches on the book's FluidR3 piano / GM harpsichord, not old instruments.
DET = 'C4/2 R/2 D4/2 R/2 E4/2 R/2 F4/2 R/2 G4/2 R/2 F4/2 R/2 E4/2 R/2 D4/2 R/2 C4'   # each note held for about half its value
LEG = 'C4_ D4_ E4_ F4_ G4_ F4_ E4_ D4_ C4'
# 15 Dec (Director's note 13:17; her 13:16 "유머는 어딨어??", 13:17 "전체적으로 유머, 재미가 있어야해 교육적이지만 계속 듣고싶게";
# claude/fun-rule-2026-12-15.md): the same facts (SOURCES.md, unchanged), told so a child and an adult keep listening: Clara answers
# back, cheeky or literal; the Butler, dry and polite, has the last word; a hook in the first seconds of every clip; sound jokes
# (the harpsichord played gently and hard sounds the same; the fast repeated note "stuck"); 'true or not?' told playfully.
# Jokes add no facts. One voice per sentence: onevoice.py (terms in the speaker's own voice).
HPS = 'H C4 E4 G4 C5'
LIGHT = 'p:C5/2 p:E5/2 p:G5/2 p:E5/2 p:C5/2 p:E5/2 p:G5/2 p:E5/2 p:D5/2 p:F5/2 p:G5/2 p:F5/2 p:C5'
CLIPS = [
 ('Episode 1: Pluck, push, strike', [
  ('B', 'Here is the piano’s story, Clara, in five short episodes. Episode one: pluck, push, strike.', C(148, 'lead')),
  ('B', 'First, a quiz. Is this a piano?', C(148, 'picture')),
  ('piano', HPS, C(148, 'picture')),
  ('P', 'Obviously.', C(148, 'picture')),
  ('B', 'Not quite, Clara. That was a harpsichord. Before the piano there were the harpsichord and the clavichord. All three have keys and strings. What differs is how a key makes its string sound.', C(148, 'e1')),
  ('B', 'The harpsichord plucks. A little quill catches the string. Gently, now.', C(148, 'picture')),
  ('piano', HPS, C(148, 'picture')),
  ('B', 'And now, as hard as I dare.', C(148, 'picture')),
  ('piano', HPS, C(148, 'picture')),
  ('P', 'That sounded exactly the same!', C(148, 'picture')),
  ('B', 'It did. Press gently or press hard: the pluck sounds much the same.', C(148, 'picture')),
  ('B', 'The clavichord pushes. A small brass tangent presses up against the string and stays there while you hold the key.', C(148, 'picture')),
  ('P', 'And what does that sound like?', C(148, 'picture')),
  ('B', 'It is very quiet. So quiet that I shall let you imagine it.', C(148, 'picture')),
  ('B', 'And the piano strikes. A hammer hits the string and falls straight back. Press gently: soft. Press hard: loud.', C(148, 'picture')),
  ('piano', 'pp:G4 ff:G4', C(148, 'picture')),
  ('P', 'Now that one I can hear.', C(148, 'picture')),
  ('B', 'Bartolomeo Cristofori made the first piano in Florence, about seventeen hundred. In seventeen eleven a writer called it a harpsichord with soft and loud. Pianoforte.', C(148, 'e1')),
  ('P', 'So the name says what it can do?', C(148, 'clara1')),
  ('B', 'Exactly. It does what it says on the lid.', C(148, 'clara1'))]),
 ('Good to know: Baroque touch', [
  ('B', 'Good to know. A harpsichord player cannot make one note louder than the next. So players shaped the music in other ways: with note lengths, with timing, and with ornaments.', C(148, 'good1')),
  ('P', 'So they cheated?', C(148, 'good1')),
  ('B', 'They were clever, Clara. There is a difference.', C(148, 'good1')),
  ('B', 'In seventeen fifty-three, Bach’s son Carl Philipp Emanuel wrote that ordinary notes, neither detached nor slurred, are held for half their value.', C(148, 'good1')),
  ('P', 'Half? And the other half is silence?', C(148, 'good1')),
  ('B', 'Silence, beautifully timed.', C(148, 'good1')),
  ('P', 'So on the piano, I play Bach detached?', C(148, 'good1')),
  ('B', 'Usually, yes. On today’s piano, Baroque music is mostly played detached, non legato, and legato is kept for chosen places. Listen: the same notes detached, then legato.', C(148, 'good1')),
  ('piano', DET, C(148, 'good1')),
  ('piano', LEG, C(148, 'good1')),
  ('P', 'I can hear the gaps in the first one.', C(148, 'good1')),
  ('B', 'Good ears. The gaps are on purpose.', C(148, 'good1'))]),
 ('Composer: Bach', [
  ('B', 'In the seventeen thirties, Johann Sebastian Bach tried Gottfried Silbermann’s first pianos. The high notes were weak, he found, and the keys were hard to play.', C(148, 'c1')),
  ('P', 'Bach gave the new piano a bad review?', C(148, 'c1')),
  ('B', 'An honest one. Silbermann improved them. In seventeen forty-seven, Bach visited King Frederick the Great in Potsdam, and played one of the king’s Silbermann pianos.', C(148, 'c1')),
  ('P', 'What did he play?', C(148, 'c1')),
  ('B', 'The king gave him a theme, and Bach made up music on it there and then. Later he worked that theme into The Musical Offering.', C(148, 'c1')),
  ('P', 'Made it up on the spot, in front of a king? I get nervous playing for my teacher.', C(148, 'c1')),
  ('B', 'Then keep practising, Clara. Kings are rare; teachers are kinder.', C(148, 'c1'))]),
 ('Episode 2: The light Viennese piano', [
  ('B', 'Episode two: the light Viennese piano. Listen first.', C(149, 'e2')),
  ('piano', LIGHT, C(149, 't2')),
  ('B', 'Later in the seventeen hundreds, Johann Andreas Stein in Augsburg and Anton Walter in Vienna built light, quick and clear pianos. The hammer sits on the key itself.', C(149, 'e2')),
  ('B', 'They had sixty-one keys, five octaves, and a light touch. A lever you pressed with your knee lifted the dampers. There were no pedals yet.', C(149, 't2')),
  ('P', 'With your knee? So you played the piano with your knees?', C(149, 't2')),
  ('B', 'Only the dampers, Clara. The fingers did the rest.', C(149, 't2')),
  ('B', 'Now, true or not? Mozart played on Cristofori’s piano.', C(149, 't2')),
  ('P', 'True! Mozart played everything.', C(149, 't2')),
  ('B', 'Not true. Cristofori’s pianos are older: three survive, from seventeen twenty, seventeen twenty-two and seventeen twenty-six. Mozart’s own piano was a Walter, bought about seventeen eighty-three. You can still see it in the Mozart Museum in Salzburg.', C(149, 't2')),
  ('P', 'So on a big modern piano, I keep Mozart light?', C(149, 'clara2')),
  ('B', 'Yes. Good to know: Mozart wrote for this light, clear piano. On today’s piano, keep Mozart light and clear, with only a little pedal.', C(149, 'good2')),
  ('P', 'Light and clear. Got it.', C(149, 'good2')),
  ('B', 'And no knees.', C(149, 'good2'))]),
 ('Composer: Mozart', [
  ('B', 'In October seventeen seventy-seven, Mozart visited Stein in Augsburg and tried his pianos.', C(149, 'c2')),
  ('P', 'Did he like them?', C(149, 'c2')),
  ('B', 'Very much. He wrote to his father about them.', C(149, 'c2')),
  ('B', 'He wrote that Stein’s pianos damped very well. And thanks to their escapement, which lets the hammer fall straight back, a note never jangled after it was struck.', C(149, 'c2')),
  ('P', 'Jangled?', C(149, 'c2')),
  ('B', 'Rattled on, after it should have stopped. Stein’s notes behaved.', C(149, 'c2')),
  ('P', 'Did he play them in a concert?', C(149, 'c2')),
  ('B', 'He did. On the twenty-second of October he played his concerto for three keyboards on Stein’s pianos, with Stein himself as one of the players.', C(149, 'c2')),
  ('P', 'The piano maker joined in?', C(149, 'c2')),
  ('B', 'On his own pianos, Clara. He built them, after all.', C(149, 'c2'))]),
 ('Episode 3: The piano grows', [
  ('B', 'Episode three: the piano grows.', C(150, 'e3')),
  ('B', 'In Beethoven’s lifetime the keyboard grew at both ends. Mozart had sixty-one keys. After eighteen hundred and three there were grands with sixty-eight, and Beethoven’s Broadwood had seventy-three.', C(150, 'keys')),
  ('P', 'Did they just keep adding keys?', C(150, 'keys')),
  ('B', 'At both ends. Here is the top note of Mozart’s keyboard, then the top note of Beethoven’s Broadwood.', C(150, 'keys')),
  ('piano', 'F6*2 C7*2', C(150, 'keys')),
  ('P', 'The second one is showing off.', C(150, 'keys')),
  ('B', 'Growing, Clara. As the title says.', C(150, 'keys')),
  ('B', 'English pianos were heavier and louder too. From the seventeen nineties, composers began to write the pedal into the music. And after eighteen ten, pedals for the feet replaced the knee levers.', C(150, 'e3')),
  ('P', 'Goodbye, knees! So the music grew with the piano?', C(150, 'clara3')),
  ('B', 'Yes. Music was written for the piano of its day. Here are three short notes without the pedal, then with it.', C(150, 'e3')),
  ('piano', 'C4! E4! G4!', C(150, 'e3')),
  ('piano', 'Ped C4! E4! G4! R R *', C(150, 'e3')),
  ('B', 'Good to know: Beethoven was one of the first to mark the pedal in his music, nearly eight hundred times.', C(150, 'good3')),
  ('P', 'Eight hundred! Who counted?', C(150, 'good3')),
  ('B', 'Someone very patient. Where he writes the pedal sign, use it. In the Moonlight sonata, the words senza sordino ask for the right pedal.', C(150, 'good3'))]),
 ('Composer: Beethoven', [
  ('B', 'In eighteen seventeen, Thomas Broadwood of London met Beethoven in Vienna.', C(150, 'c3')),
  ('B', 'Back home, he sent him a new grand piano with six octaves, as a gift. A Latin inscription on it says so.', C(150, 'c3')),
  ('P', 'A grand piano as a present? I usually get socks.', C(150, 'c3')),
  ('B', 'Socks are easier to wrap.', C(150, 'c3')),
  ('P', 'Where is it now?', C(150, 'c3')),
  ('B', 'In the Hungarian National Museum in Budapest. It reached Beethoven in eighteen eighteen, and later Liszt owned it.', C(150, 'c3')),
  ('P', 'Beethoven’s piano, then Liszt’s. Some piano!', C(150, 'c3')),
  ('B', 'And now a museum’s. A very good career, for a piano.', C(150, 'c3'))]),
 ('Episode 4: The singing piano', [
  ('B', 'Episode four: the singing piano.', C(151, 'e4')),
  ('B', 'Inside, the piano grew stronger. In eighteen twenty-one Erard patented the double escapement. It helps you repeat the same note quickly.', C(151, 't4')),
  ('piano', 'G4/2 G4/2 G4/2 G4/2 G4/2 G4/2 G4/2 G4/2', C(151, 't4')),
  ('P', 'Is it stuck?', C(151, 't4')),
  ('B', 'No, Clara. That is the whole point.', C(151, 't4')),
  ('B', 'In eighteen twenty-six Henri Pape patented felt hammers. In eighteen forty-three Chickering made a one-piece iron frame for the grand. And by about eighteen fifty there were eighty-five keys.', C(151, 't4')),
  ('B', 'In Paris, Erard and Pleyel built the pianos Chopin knew.', C(151, 'e4')),
  ('P', 'Which one did Chopin like?', C(151, 'clara4')),
  ('B', 'He played both, and preferred the more intimate sound of the Pleyel.', C(151, 'c4')),
  ('B', 'Good to know: Romantic music on today’s piano wants a singing legato tune, rich pedal, and rubato. Listen: a singing legato tune, with the pedal.', C(151, 'good4')),
  ('piano', 'Ped E5*2 D5 C5 ^ D5*2 G4*2 ^ E5 F5 E5 D5 ^ C5*3 R *', C(151, 'good4')),
  ('P', 'Now that one sings.', C(151, 'good4')),
  ('B', 'It does. The pedal helps.', C(151, 'good4'))]),
 ('Composer: Chopin', [
  ('B', 'On the twenty-sixth of February, eighteen thirty-two, Chopin gave his first concert in Paris, in the rooms of the piano maker Pleyel, in the rue Cadet.', C(151, 'c4')),
  ('P', 'His first Paris concert, in a piano shop?', C(151, 'c4')),
  ('B', 'In Pleyel’s rooms, Clara. Pianos all round, and Chopin at one of them.', C(151, 'c4'))]),
 ('Episode 5: Colours of sound', [
  ('B', 'Episode five: colours of sound.', C(152, 'e5')),
  ('B', 'By the eighteen eighties, pianos had eighty-eight keys, as today. Steinway crossed the bass strings in eighteen fifty-nine, and in eighteen seventy-four patented the middle pedal, the sostenuto.', C(152, 'e5')),
  ('P', 'Three pedals! What does the left one do?', C(152, 'clara5')),
  ('B', 'On a grand, the left pedal makes the treble hammers strike two strings instead of three. The sound is softer, and different.', C(152, 'pedals')),
  ('P', 'And the right one makes everything ring. That one I know.', C(152, 'pedals')),
  ('B', 'Then let us hear it. Good to know: the pedals change the sound, not only its length. With the right pedal down, soft notes ring on together.', C(152, 'good5')),
  ('piano', 'Ped C4 G4 D5 A5 E6 R R R *', C(152, 'good5')),
  ('P', 'It’s still ringing!', C(152, 'good5')),
  ('B', 'As it should.', C(152, 'good5')),
  ('B', 'On today’s piano, pedal Debussy as he marks it, and listen.', C(152, 'good5'))]),
 ('Composer: Debussy', [
  ('B', 'Claude Debussy finished his first book of twelve Préludes in nineteen ten, and a second book in nineteen thirteen. Twenty-four, as in Chopin’s Préludes.', C(152, 'c5')),
  ('B', 'And he put each title at the end of the piece, not at the top.', C(152, 'c5')),
  ('P', 'At the end? So I hear the music first, and read its name after?', C(152, 'c5')),
  ('B', 'Exactly. No peeking.', C(152, 'c5')),
  ('B', 'And one trap to finish: the harpsichord is not an early piano. It plucks; the piano strikes.', C(152, 'trap')),
  ('P', 'Pluck, push, strike. I remember!', C(152, 'trap')),
  ('B', 'Splendid. You were listening all along.', C(152, 'trap'))]),
 ('Try it', [
  ('B', 'Your little task for next time: play five notes going up, first detached, as in Bach, then legato, as in Chopin. Listen to how different they sound.', C(152, 'body')),
  ('P', 'Detached, then legato. And no knees.', C(152, 'body')),
  ('B', 'No knees. Until next time, Clara.', C(152, 'body'))]),
]

# --- forced alignment (from _workspace/readalong-1212/align.py) ---
from pocketsphinx import Decoder
NUM = {}
EXTRA = {'silbermann': 'S IH L B ER M AH N', 'potsdam': 'P AA T S D AE M', 'stein': 'S T AY N', 'augsburg': 'AO G Z B ER G', 'walter': 'W AO L T ER', 'salzburg': 'S AO L Z B ER G',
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
        if it['who'] == 'piano' and lines[lines.index(ln)][1].startswith('H '):
            n = len(ln[1].split()) - 1; it['notes'] = [round(it['t0'] + .62 * k, 2) for k in range(n)]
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
    (clips.__setitem__ if ONLY else (lambda i, c: clips.append(c)))(i, {'t': title, 'f': f'audio/F8/{fn}', 's': round(len(w) / SR), 'p': lines[0][2]['p'], 'l': tl})
    print(fn, round(len(w) / SR, 1), 's', len(tl), 'lines', flush=True)
json.dump(clips, open(JS, 'w'), indent=1, ensure_ascii=False)
json.dump(WTS, open(JS.replace('.json', '-wordtimes.json'), 'w'))   # [clip][line]: [[time, first character of the word], ...] (for the moments)
print('alignment notes:', report)
