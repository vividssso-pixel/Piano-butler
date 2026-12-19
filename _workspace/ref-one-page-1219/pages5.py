#!/usr/bin/env python3
"""python3 pages5.py <repo root> <pdf dir>   (after build5.py, print.js and head5.py)
The reference shelf batch (Director's note 19 Dec 17:34): every HELD sheet's PDF and pictures (each header has its number), the texts of the pages whose sheet changed,
two old sheets as one, small redirects at the old addresses, the hidden shelf cards and the viewer's titles. An open page, its PDF and its pictures are never written:
the three open sheets and the order of the shelf are in the kit _workspace/ref-shelf-1219/."""
import sys, os, re, json, html, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(sys.argv[1]); P = R + '/printables/'; D = R + '/_workspace/printables-doors'; sys.path.insert(0, HERE)
from sheets import SHEETS, ORDER
OPEN = {'staff-and-notes', 'rhythm', 'time-signatures'}; CN = 'cadences-and-non-chord-notes'; CC = 'chromatic-chords'
rd = lambda f: open(f, encoding='utf-8').read()
def wr(f, t): open(f, 'w', encoding='utf-8').write(t)
def one(s, a, b):
    if b in s and a not in s: return s
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
held = lambda f: 'noindex' in re.search(r'<meta name="robots" content="([^"]*)"', rd(f)).group(1) if 'name="robots"' in rd(f) else False
HELD = [k for k in ORDER if k not in OPEN]; assert len(ORDER) == 24 and len(HELD) == 21
for k in HELD:
    f = P + SHEETS[k]['page'] + '.html'; assert not os.path.exists(f) and k in (CN, CC) or held(f), k + ' is open: not touched, stop'
for k in HELD:
    f = f'{os.path.abspath(sys.argv[2])}/{k}.pdf'; shutil.copyfile(f, f'{P}pdf/sheets/{k}.pdf')
    for dpi, q, out in ((110, 82, SHEETS[k]['page'] + '-page-1'), (73.3, 85, k)):
        subprocess.run(['pdftoppm', '-r', str(dpi), '-jpeg', '-jpegopt', f'quality={q}', '-singlefile', f, f'{P}img/sheets/{out}'], check=True, stderr=subprocess.DEVNULL)
# the words of the pages
b = rd(D + '/build-inventory.py'); old = {}
for k in ('cadences-and-melody', 'non-chord-notes', 'chromatic-and-transposition'):
    m = re.search(r"S\('%s'.*?\n  \[\],'none found in GK or TW'\),\n" % k, b, re.S)
    if m and m.start() < b.index('withdrawn=['): old[k] = m.group(0)
if old:
    assert len(old) == 3
    b = b.replace(old['cadences-and-melody'], """S('cadences-and-non-chord-notes','cadences-and-non-chord-notes',None,'Cadences and non-chord notes','Cadences and non-chord notes','Cadences and Non-Chord Notes: Perfect, Plagal, Phrygian, Passing Notes, Suspensions (Free Printable)',
  'Seven cadences with their chords and their other names, and nine kinds of note that do not belong to the chord, each one drawn on the staff.',
  [],'none found in GK or TW'),
""").replace(old['non-chord-notes'], '').replace(old['chromatic-and-transposition'], """S('chromatic-chords','chromatic-chords',None,'Chromatic chords','Chromatic chords','Chromatic Chords: Secondary Dominants, Borrowed Chords, Neapolitan and Augmented 6ths (Free Printable)',
  'Twelve chords with a note from outside the key, each one drawn in C major with the chord it leads to.',
  [],'none found in GK or TW'),
""")
    b = one(b, 'withdrawn=[\n', "withdrawn=[\n# 19 Dec 2026, the shelf batch (17:34): two sheets became one; the tune words went to Form; transposing a tune went to Related keys, transposing instruments to Instruments.\n# The old addresses move on; the old PDFs and pictures stay on disk.\n" + ''.join(old.values()))
for x, y in [("'Related keys and modes','Related keys, modulation and the modes','Related Keys, Modulation and the Seven Modes (Free Printable)'", "'Related keys and transposition','Related keys, modulation and transposition','Related Keys, Modulation, Transposing and the Seven Modes (Free Printable)'"),
 ("S('related-keys-and-modes','related-keys-and-modes',[8]", "S('related-keys-and-modes','related-keys-and-modes',None"),
 ('how to spot a piece moving to a new key, and the seven modes with their steps, each drawn on the staff.', 'how to spot a piece moving to a new key, how to move a tune to another key, and the seven modes with their steps.'),
 ('The inversions of a triad and of the dominant 7th, the cadential 6-4 and how V7 goes home, and every common figure of figured bass, each chord drawn on the staff.', 'The inversions of a triad and of V7, what an inversion is for, how V7 goes home, and every common figure of figured bass, each drawn on the staff.'),
 ('How a piece is built: eighteen forms, each in one line with its plan drawn in blocks, sonata form in detail, and the names for the parts of a piece.', 'How a piece is built: eighteen forms drawn in blocks, sonata form in detail, the words for a tune, and the names for the parts of a piece.'),
 ('seven textures, each with a two-bar example on the staff.', 'seven textures, each with a short example on the staff.'),
 ('Every instrument and voice in the order of an orchestral score: how its family makes its sound, the clef it reads, and its lowest and highest note with the pitch in hertz.', 'Every instrument and voice in score order: how it makes its sound, the clef it reads, its range in notes and in hertz, and how the transposing instruments sound.')]: b = one(b, x, y)
wr(D + '/build-inventory.py', b)
X = json.loads(rd(D + '/extras.json'))
X[CN] = dict(points=['Perfect, plagal, imperfect and interrupted cadences, with their other names', 'The Phrygian cadence, the Picardy third and the cadential 6-4', 'Passing notes, auxiliary notes and changing notes', 'Appoggiatura, suspension, anticipation and échappée', 'The pedal point'],
 qa=[['What are the four main cadences?', 'Perfect (V to I), a full stop. Plagal (IV to I), the “Amen”. Imperfect (ending on V), a comma. Interrupted (V to vi), the surprise.'], ['What is a Picardy third?', 'A piece in a minor key ends on the major chord: its 3rd is raised.'], ['What is a suspension?', 'A note held over from the chord before, which then falls by step.']],
 tip='Mark the end of each phrase in your piece and name its cadence. Then circle one note that is not in its chord.', related=['chords', 'form', CC])
X[CC] = dict(points=['Secondary dominants: V of V, V of ii and V of vi', 'The diminished 7th, in the key and leading to V', 'Chords borrowed from the tonic minor: iv, flat VI and flat VII', 'The Neapolitan 6th and the Italian, French and German 6ths'],
 qa=[['What is a secondary dominant?', 'The dominant of another degree, borrowed for a moment. V of V in C major is D, F sharp, A, and it leads to G.'], ['What is the Neapolitan 6th?', 'A major chord on the flat 2nd, in first inversion. It leads to V.']],
 tip='Play each chord with the one it leads to, and listen to the coral note move.', related=['chords', 'related-keys-and-modes', CN])
X['inversions']['points'][2] = 'What an inversion is for, and V7 going home to I'
X['texture']['points'] = [p.replace('Polyphonic, imitation and canon', 'Polyphonic, and a canon whose left hand plays the whole tune again') for p in X['texture']['points']]
p = X['form']['points']; w = 'Words for a tune: phrase, motif, sequence, contour and high point'
if w not in p: p.insert(4, w)
X['form']['qa'] = [q for q in X['form']['qa'] if q[0] != 'What is a sequence?'] + [['What is a sequence?', 'The same shape again, starting higher or lower.']]
p = X['related-keys-and-modes']['points']; w = 'Transposing a tune in three steps, drawn: up a major 2nd'
if w not in p: p.insert(2, w)
p = X['instruments']['points']; w = 'Transposing instruments: what is written, and what you hear'
if w not in p: p.append(w)
X['instruments']['qa'] = [q for q in X['instruments']['qa'] if 'B flat' not in q[0]] + [['How does a B flat clarinet or trumpet sound?', 'A major 2nd lower than written.']]
for q in X['keys']['qa']:     # the sheet's own words now
    if 'order of sharps' in q[0]: q[1] = 'F C G D A E B, always in this order. A semitone above the last sharp is the major key.'
    if 'order of flats' in q[0]: q[1] = 'B E A D G C F. From two flats on, the second-last flat names the major key. One flat is F major.'
live = [k for k in ORDER]; M = {'cadences-and-melody': CN, 'non-chord-notes': CN, 'chromatic-and-transposition': CC}
for k in live + ['scale-fingering-chart']:
    for f in ('related', 'goes'):
        if X[k].get(f): X[k][f] = [v for v in dict.fromkeys(M.get(r, r) for r in X[k][f]) if v != k]
X['instruments']['related'] = ['related-keys-and-modes', 'periods', 'staff-and-notes']
for k, extra in (('chords', 'inversions'), ('kinds-of-chords', 'chords'), ('inversions', 'chords')):     # three pictures again
    if len(X[k]['related']) < 3:
        X[k]['related'] += [v for v in (extra, CC) if v not in X[k]['related'] + X[k].get('goes', [])][:3 - len(X[k]['related'])]
src = rd(D + '/extras.json'); nl = '\n' if src.endswith('\n') else ''; ind = len(re.match(r'\{\n( *)', src).group(1)) if src.startswith('{\n') else None
wr(D + '/extras.json', json.dumps(X, ensure_ascii=False, indent=ind) + nl)
subprocess.run([sys.executable, 'build-inventory.py'], cwd=D, check=True)
new = {s['slug']: s for s in json.loads(rd(D + '/inventory.json'))['singles']}; assert set(new) == set(ORDER) | {'scale-fingering-chart'}
subprocess.run([sys.executable, 'make-pages.py', R], cwd=D, check=True, env=dict(os.environ, ONLY=','.join(HELD)))
for a, t in (('cadences-and-melody', CN), ('non-chord-notes', CN), ('chromatic-chords-and-transposition', CC)):
    assert held(P + a + '.html'); n = html.escape(new[t]['h1'])
    wr(P + a + '.html', f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- moved 19 Dec 2026: the reference shelf batch -->
<meta name="viewport" content="width=device-width, initial-scale=1.0"><title>{n} | Piano Butler</title>
<link rel="canonical" href="https://thepianobutler.com/printables/{t}.html"><meta http-equiv="refresh" content="0; url={t}.html"></head>
<body><p>This sheet has moved: <a href="{t}.html">{n}</a>.</p></body></html>
''')
# the hidden shelf cards; an open card never changes
CARD = {'cadences-and-melody': (CN, 'Seven cadences and nine kinds of non-chord note, each one drawn.'), 'chromatic-and-transposition': (CC, 'Twelve chords from outside the key, each with the chord it leads to.'),
 'related-keys-and-modes': ('related-keys-and-modes', 'The closest keys, moving a tune to another key, and the seven modes.'), 'inversions': ('inversions', 'Triads, V7 and figured bass, every chord drawn.'),
 'form': ('form', 'Eighteen forms with their plans drawn, and the words for a tune.'), 'texture': ('texture', 'Seven textures, each with a short example.'),
 'instruments': ('instruments', 'Every instrument and voice: its clef, its range, and how it sounds.')}
L = rd(R + '/printables.html').split('\n'); vis = lambda x: [l for l in x if ' hidden data-held' not in l]; out = []
for l in L:
    m = re.search(r' hidden data-held href="/printables/([a-z-]+)\.html[^"]*"><span class="pg"><img src="/printables/img/sheets/([a-z-]+)\.jpg"', l)
    if m and m.group(2) == 'non-chord-notes': continue
    if m and m.group(2) in CARD:
        k, t = CARD[m.group(2)]; l = l.replace(f'/printables/{m.group(1)}.html', f'/printables/{SHEETS[k]["page"]}.html').replace(f'/sheets/{m.group(2)}.jpg', f'/sheets/{k}.jpg')
        l = re.sub(r'<b>.*?</b>', lambda _: f'<b>{html.escape(new[k]["card"])}</b>', l, count=1); l = re.sub(r'<em>.*?</em>', lambda _: f'<em>{html.escape(t)}</em>', l, count=1)
    out.append(l)
assert vis(out) == vis(L) and len(out) in (len(L), len(L) - 1); wr(R + '/printables.html', '\n'.join(out))
v = rd(P + 'view.html'); m = re.search(r'(/\*FILES-BEGIN\*/)(.*?)(/\*FILES-END\*/)', v, re.S); d = json.loads(m.group(2))
for a, t in (('cadences-and-melody', CN), ('chromatic-and-transposition', CC)): d.setdefault(f'sheets/{t}.pdf', dict(d[f'sheets/{a}.pdf'], i='sheet-' + t))
for k in HELD: d[f'sheets/{k}.pdf']['t'] = new[k]['h1']
wr(P + 'view.html', v[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + v[m.end(2):])
