#!/usr/bin/env python3
"""Clair de lune: the Listen-first clips (16 Dec 2026), on the model of model_audio.py (Mozart; not changed), with the
book's voices (_workspace/book-v3/audio.py: Kokoro bm_george 0.98 the Butler, bf_isabella 1.06 Clara, en-gb).
Rules: claude/fun-rule-2026-12-15.md (a hook, a guess, play it wrong then right), claude/decision-scene-goal-rule-
2026-12-16.md (ONE goal per clip, written first, every line on the path, end on the goal; the Butler does not call Clara
by name; natural turn gaps from the GAP table below, measured after the build), claude/decision-no-italian-voice-
2026-12-16.md (the speaker says every word; names and terms respelled: RESPELL, from _workspace/pronunciation-1216/
respell.py where it has them). Music inside the clips: the score data's notes.json with the site's piano samples
(audio/piano), the sustain pedal (pedal.json) and the rubato clock (tempo.json), the same sound as the page.
TIES (her 16 Dec 20:59, MODEL.md §7): a tied note is ONE note-on held for the whole tied length; a slur never
re-strikes; a repeated note without a tie is struck again. The notes.json read here already holds each tie chain as one
note (make_notes.py step 2b; checked by tools/tie_check.py), so render every entry once and never split or re-strike it.
ROLLS: a chord under a wavy line sounds bottom to top, 0.04 beats a note (debussy_page.py ROLL_STEP; no clip excerpt has one today).
Usage: debussy_audio.py <book-v3 dir> <site dir>   -> <site>/analysis/media/<slug>/model/*.mp3, clips.json, gaps.json"""
import sys, os, re, json, subprocess, numpy as np, soundfile as sf
BV3, SITE = sys.argv[1:3]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BV3); import audio as A
sys.path.insert(0, HERE); import model_debussy as M
bb = M.bb; SR = A.SR

# ---- pronunciation: the words the en-gb voice reads wrong, given as phonemes in the speaker's own voice ----
# Debussy deh-BUE-see (respell.py 'debussy'); Verlaine vair-LEN; Clair de lune klair-duh-LUEN; bergamasque ber-ga-MASK;
# arpeggio ar-PEJ-ee-oh (respell.py, the Director's choice 16 Dec).
RESPELL = [('Clair de lune', 'klˈɛː də lˈyːn'), ('Debussy', 'dəbjˈuːsi'), ('Verlaine', 'vɛːlˈɛn'), ('bergamasque', 'bɜːɡəmˈask'),
           ('arpeggios', 'ɑːpˈɛdʒiəʊz'), ('arpeggio', 'ɑːpˈɛdʒiəʊ')]
RX = re.compile(r'(?<![\w])(' + '|'.join(re.escape(t) for t, _ in RESPELL) + r')(?![\w])')
IPA = dict(RESPELL)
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
def trim(a, thr=.006):
    j = np.where(np.abs(a) > thr)[0]
    return a[max(0, j[0] - int(SR * .01)):j[-1] + int(SR * .04)] if len(j) else a
def say(who, text):
    text = A._fixA(text); text = A._sayas(text)
    v, sp = A.VOICE[who]
    a, _ = A.K.create(phon(text), voice=v, speed=sp, lang='en-gb', is_phonemes=True)
    return trim(np.asarray(a, dtype=np.float32))

# ---- natural turn timing (her 16:13; scene-goal rule 7): the silence put between two lines, by kind ----
GAP = {'same': .24,      # the same speaker's next line: a short breath
       'reply': .30,     # a quick reply or a laugh
       'answer': .50,    # an answer to a question
       'beat': 1.0,      # a thinking pause or a joke's beat (only where marked)
       'music_in': .55,  # lead-in before music
       'music_out': .70} # lead-out after music, before the next voice

# ---- the site's piano samples, with the pedal and the rubato clock ----
FILES = [(f'{n}{o}', (o + 1) * 12 + k) for o in (2, 3, 4, 5, 6) for n, k in (('C', 0), ('Ds', 3), ('Fs', 6), ('A', 9))] + [('C7', 96)]
_BUF = {}
def sample(name):
    if name not in _BUF:
        w = f'/tmp/pb-{name}.wav'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{SITE}/audio/piano/{name}.mp3', '-ac', '1', '-ar', str(SR), w], check=True)
        a, _ = sf.read(w); a = a.astype(np.float32)
        j = np.where(np.abs(a) > np.abs(a).max() * .05)[0]; a = a[max(0, j[0] - 40):]
        # the same tail extension as the page (debussy.js extend): crossfaded copies of 1.4-2.3 s, decaying at its own rate
        s0, z, L, xf = int(1.4 * SR), int(2.3 * SR), int(9 * SR), int(.25 * SR)
        if len(a) > z + 10:
            q = int(.2 * SR); k = float(np.sqrt(np.mean(a[z - q:z] ** 2) / max(1e-12, np.mean(a[s0:s0 + q] ** 2))))
            k = k if 0 < k < 1 else .6
            o = np.zeros(L, np.float32); o[:z] = a[:z]; seg = a[s0:z]; pos = z - xf; g = k
            while pos < L:
                n = min(len(seg), L - pos); w = np.minimum(1, np.arange(n) / xf); o[pos:pos + n] = o[pos:pos + n] * (1 - w) + seg[:n] * g * w
                pos += len(seg) - xf; g *= k
            a = o
        _BUF[name] = a
    return _BUF[name]
def note_wave(m, dur):
    name, base = min(FILES, key=lambda f: abs(f[1] - m)); a = sample(name)
    r = 2 ** ((m - base) / 12); n = int(SR * (dur + .3))
    idx = np.arange(n) * r; idx = idx[idx < len(a) - 1]
    y = np.interp(idx, np.arange(len(a)), a)
    env = np.ones(len(y)); k = int(SR * dur)
    if k < len(y): env[k:] = np.exp(-np.arange(len(y) - k) / (SR * .07))
    return (y * env).astype(np.float32)
NOTES = M.J('notes.json'); PED = M.PEDAL or []
def mk_clock(tm):
    pts = sorted(tm['map'])
    def sec(b):
        for (a, x), (c, y) in zip(pts, pts[1:]):
            if a <= b <= c: return x + (y - x) * (b - a) / (c - a)
        return pts[-1][1] + (b - pts[-1][0]) * 60 / tm['base_bpm'] if b > pts[-1][0] else pts[0][1] + (b - pts[0][0]) * 60 / tm['base_bpm']
    return sec
RUB = mk_clock(M.TEMPO); STE = mk_clock(M.STEADY or {'base_bpm': M.BASE, 'map': [[0, 0], [M.END, M.END * 60 / M.BASE]]})
def pedal_end(b):
    for s, e in PED:
        if s - 1e-6 <= b < e: return e
    return None
def square(ns, s, e):
    """'Play it wrong': every note of the excerpt moved onto its big beat and struck again on every big beat it is held
    over (no ties across a beat), nothing after the excerpt's end (review 16 Dec: really square)."""
    out = []
    for b, d, m, v, h in ns:
        if b >= e: continue
        q = float(int(b + 1e-6)); end = min(e, b + d)
        if end <= q + 1e-6: end = q + 1
        k = q
        while k < end - 1e-6:
            out.append([k, 1.0, m, v, h]); k += 1
    seen = set(); res = []
    for n in sorted(out):
        key = (n[0], n[2])
        if key not in seen: seen.add(key); res.append(n)
    return res
def bars(s, e, how=''):
    clock = STE if how == 'square' else RUB
    ns = [list(n) for n in NOTES if s <= n[0] < e]
    if how == 'square': ns = square(ns, s, e)
    t0 = clock(s); tot = clock(e) - t0
    pe = pedal_end(e - 1e-4); cap = max(e, pe) if pe is not None else e
    L = int(SR * (clock(cap) - t0 + 1.5)); out = np.zeros(L, np.float32)
    for b, d, m, v, h in ns:
        end = b + d
        if how != 'square':
            p = pedal_end(end - 1e-4)
            if p is not None and p > end: end = p
        nxt = min([x[0] for x in ns if x[2] == m and x[0] > b + 1e-6] or [1e9]); end = min(end, nxt, cap)
        if h == 1: v *= .78
        w = note_wave(m, max(.06, clock(end) - clock(b))) * (.15 + .55 * v); i = int((clock(b) - t0) * SR); out[i:i + len(w)] += w[:L - i]
    j = np.where(np.abs(out) > 1e-3)[0]; out = out[:j[-1] + int(SR * .2)] if len(j) else out
    fade = int(SR * .4); out[-fade:] *= np.linspace(1, 0, fade)
    return out * (.62 / max(1e-6, np.abs(out).max())), tot
def intro():
    """a soft opening on our own piano samples: a whole-tone run floating up, then a chord left ringing (as the book's)"""
    w = np.zeros(int(SR * 3.2), np.float32)
    for k, m in enumerate((60, 62, 64, 66, 68, 70, 72, 74)):
        x = (.10 + .015 * k) * note_wave(m, .5); i = int(SR * .13 * k); w[i:i + len(x)] += x[:len(w) - i]
    t0 = .13 * 8 + .1
    for k, m in enumerate((49, 56, 65, 73, 77)):
        x = .16 * note_wave(m, 1.9); i = int(SR * (t0 + .07 * k)); w[i:i + len(x)] += x[:len(w) - i]
    return w * (.5 / np.abs(w).max())

# ---- the clips: ONE goal each, written first; every line leads to it; the clip ends on it ----
# Facts: #D1 = the 1905 score (title, marks); the poem: sources-facts.md (part A).  Line = (who, text[, gap kind before])
CLIPS = [
 ('Moonlight', 'Clair de lune means moonlight: very soft music that seems to float.', [
  ('B', 'Listen. What do you see?'),
  ('bars', 0, bb(5)),                                                   # D1: bars 1-4, pp
  ('P', 'Something quiet. At night?', 'answer'),
  ('B', 'Very close. This piece is called Clair de lune.', 'answer'),
  ('B', 'That is French for moonlight.'),                               # D1: the title
  ('P', 'Moonlight! Soft and silvery.', 'reply'),
  ('B', 'Now listen how soft it gets near the end.'),
  ('bars', bb(51), bb(53)),                                            # D1: bars 51-52, ppp
  ('P', 'It hardly touches the ground.', 'reply'),
  ('B', 'Very soft, and floating. That is moonlight music.', 'answer')]),
 ('Why it floats', 'The tune starts just after the beat and is held over it, so it floats.', [
  ('B', 'Here is a riddle. Why does this tune seem to float?'),
  ('P', 'Magic?', 'answer'),
  ('B', 'Rhythm. First, the wrong way: every note on the beat.', 'reply'),
  ('bars', 0, bb(3), 'square', 'Played the wrong way: every note on the beat.'),
  ('P', 'That sounds like marching. Stomp, stomp.', 'reply'),
  ('B', 'Now as Debussy wrote it.', 'reply'),
  ('bars', 0, bb(3)),                                                   # D1: bars 1-2 as printed
  ('P', 'It floats! The first notes come in late.', 'reply'),
  ('B', 'Just after the beat. Then a tie holds the first notes over the next beat.', 'answer'),   # D1: rest, then tied notes
  ('P', 'So the beat hardly lands.', 'reply'),
  ('B', 'Exactly. The tune starts after the beat, and is held over it. That is why it floats.', 'answer')]),
 ('The shape', 'A calm tune, then flowing water, then the tune comes home over the water.', [
  ('B', 'Now the shape of the whole piece. Listen for three things.'),
  ('B', 'One. The calm, floating tune.'),
  ('bars', 0, bb(3)),                                                   # D1
  ('B', 'Two. In the middle, the left hand starts to flow, like water.'),
  ('bars', bb(27), bb(29)),                                             # D1: Un poco mosso, arpeggios
  ('P', 'Ripples!', 'reply'),
  ('B', 'Three. Guess what comes back near the end.', 'reply'),
  ('P', 'The floating tune?', 'beat'),
  ('B', 'Listen.', 'answer'),
  ('bars', bb(51), bb(53)),                                             # D1: a Tempo 1°, the tune over arpeggios
  ('P', 'Yes! And the water is still flowing underneath.', 'reply'),
  ('B', 'That is the shape. The tune comes home, floating over the water.', 'answer')]),
]

def mp3(w, path):
    tmp = path[:-4] + '.wav'; sf.write(tmp, w, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-codec:a', 'libmp3lame', '-qscale:a', '4', path], check=True); os.remove(tmp)
def silences(w, thr=.004, minlen=.12):
    """measured gaps: runs of near-silence (20 ms windows) longer than minlen, as (start, length) in seconds"""
    hop = int(SR * .02); e = np.array([np.sqrt(np.mean(w[i:i + hop] ** 2)) for i in range(0, len(w) - hop, hop)])
    q = e < thr; out = []; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if (j - i) * .02 >= minlen: out.append((round(i * .02, 2), round((j - i) * .02, 2)))
            i = j
        else: i += 1
    return out
if __name__ == '__main__':
    d = f'{SITE}/analysis/media/{M.SLUG}/model'; os.makedirs(d, exist_ok=True); meta = []; gaps = []
    for ci, (title, goal, lines) in enumerate(CLIPS):
        out = [np.zeros(int(SR * .3), np.float32)]; t = len(out[0]) / SR; tl = []; prev = None   # no invented intro (review 16 Dec): straight to the hook
        for line in lines:
            who = line[0]
            if who == 'bars':
                g = GAP['music_in'] if prev else 0
                w, tot = bars(*line[1:4]) if len(line) > 3 else bars(line[1], line[2])
                cap = line[4] if len(line) > 4 else ''
            else:
                kind = line[2] if len(line) > 2 else ('music_out' if prev == 'bars' else 'same' if prev == who else 'answer' if prev and tl and tl[-1].get('text', '').endswith('?') else 'reply')
                g = GAP[kind] if prev else 0
                w = say(who, line[1])
            # music keeps its own lead-in / lead-out: count the music's own quiet start / ring-out into the gap
            def qrun(x, rev=False):
                hop = int(SR * .02); n = 0; rng = range(len(x) - hop, 0, -hop) if rev else range(0, len(x) - hop, hop)
                for i in rng:
                    if np.sqrt(np.mean(x[i:i + hop] ** 2)) >= .004: break
                    n += hop
                return n / SR
            if who == 'bars' and prev: g = max(.12, GAP['music_in'] - qrun(w))
            elif prev == 'bars': g = max(.12, GAP['music_out'] - qrun(out[-1], True))
            if g: out.append(np.zeros(int(SR * g), np.float32)); t += g
            dur = len(w) / SR
            if who == 'bars': tl.append({'t0': round(t, 2), 't1': round(t + dur, 2), 'who': 'M', 's': line[1], 'e': line[2], 'how': line[3] if len(line) > 3 else '', 'cap': cap})
            else: tl.append({'t0': round(t, 2), 't1': round(t + dur, 2), 'who': who, 'text': line[1]})
            out.append(w); t += dur; prev = who
        out.append(np.zeros(int(SR * .5), np.float32))
        w = np.concatenate(out); pk = float(np.abs(w).max())
        if pk > .95: w = w * (.95 / pk)
        fn = f'{ci + 1:02d}-' + re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-') + '.mp3'
        mp3(w, f'{d}/{fn}'); meta.append({'t': title, 'goal': goal, 'f': fn, 's': round(len(w) / SR), 'l': tl})
        # measure the turn gaps actually in the audio: the quiet run (20 ms windows under -48 dB) around each boundary
        def quiet(i): return float(np.sqrt(np.mean(w[max(0, i):i + int(SR * .02)] ** 2))) < .004
        for a, b in zip(tl, tl[1:]):
            i = int(a['t1'] * SR); j = int(b['t0'] * SR)
            while i > int(a['t0'] * SR) and quiet(i - int(SR * .02)): i -= int(SR * .02)
            while j < int(b['t1'] * SR) and quiet(j): j += int(SR * .02)
            gaps.append({'clip': ci + 1, 'from': a.get('who'), 'to': b.get('who'), 'set_s': round(b['t0'] - a['t1'], 2), 'measured_s': round((j - i) / SR, 2),
                         'next': (b.get('text') or 'music')[:40]})
        print(fn, round(len(w) / SR, 1), 's', flush=True)
    json.dump(meta, open(f'{d}/clips.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(gaps, open(os.path.join(HERE, 'debussy', 'gaps-measured.json'), 'w'), indent=0)
