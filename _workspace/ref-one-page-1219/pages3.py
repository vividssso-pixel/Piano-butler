#!/usr/bin/env python3
"""python3 pages3.py <repo root> <pdf dir>   (after build3.py and print.js; the pdf dir is print.js's output)
No item twice (her 19 Dec 17:11): copies the changed PDFs, cuts their pictures, brings the page texts in line (build-inventory.py, extras.json), writes the pages that
change and are still held, the hidden shelf cards, the viewer's titles, and turns instrument-ranges.html into a small redirect. An open page is never written."""
import sys, os, re, json, html, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(sys.argv[1]); P = R + '/printables/'; D = R + '/_workspace/printables-doors'; sys.path.insert(0, HERE)
from sheets import SHEETS
CHANGED = 'signs signs-loud-soft-touch how-to-play words-touch-mood scales-and-intervals related-keys-and-modes inversions form kinds-of-pieces styles-in-between instruments intervals chords kinds-of-chords'.split()
rd = lambda f: open(f, encoding='utf-8').read()
def wr(f, t): open(f, 'w', encoding='utf-8').write(t)
def one(s, a, b):
    if b in s and a not in s: return s
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
held = lambda f: 'noindex' in re.search(r'<meta name="robots" content="([^"]*)"', rd(f)).group(1)
for k in CHANGED: assert held(P + SHEETS[k]['page'] + '.html'), k + ' is open: not touched, stop'
for k in CHANGED:
    f = f'{os.path.abspath(sys.argv[2])}/{k}.pdf'; shutil.copyfile(f, f'{P}pdf/sheets/{k}.pdf')
    for dpi, q, out in ((110, 82, SHEETS[k]['page'] + '-page-1'), (73.3, 85, k)):
        subprocess.run(['pdftoppm', '-r', str(dpi), '-jpeg', '-jpegopt', f'quality={q}', '-singlefile', f, f'{P}img/sheets/{out}'], check=True, stderr=subprocess.DEVNULL)
# the words of the pages
b = rd(D + '/build-inventory.py')
for x, y in [("'Signs: staff, repeats, ornaments','Music signs and symbols: staff, repeats and ornaments','Music Signs and Symbols for Piano: Clefs, Repeats and Ornaments (Free Printable)'",
              "'Signs: bars, repeats, sharps and flats','Music signs and symbols: bars, repeats, sharps and flats','Music Signs and Symbols for Piano: Repeats, D.C., D.S., Sharps and Flats (Free Printable)'"),
 ('each one drawn with its name: clefs, octave signs, time signatures, bar lines and repeats, D.C. and D.S., sharps and flats, and ornaments.', 'each one drawn with its name: bar lines and repeats, D.C. and D.S., sharps and flats, and three short roads through a score with the bars in the order you play them.'),
 ('staccato, tenuto and accents, finger numbers, speed changes and pauses, and the pedal marks.', 'staccato, tenuto and accents, finger numbers, pauses, and the pedal marks.'),
 ('major, the three minors, chromatic, pentatonic and Lydian.', 'major, the three minors, chromatic, pentatonic and whole-tone.'),
 ('the cadential 6-4 and the diminished 7th, and every common figure', 'the cadential 6-4 and how V7 goes home, and every common figure'),
 ('and the seven modes with their steps.', 'and the seven modes with their steps, each drawn on the staff.'),
 ("Styles of Music History: Impressionism, Ragtime, Minimalism and More", "Styles of Music History: Impressionism, Jazz, Minimalism and More"),
 ('its sound in one line and a few of its composers.', 'its sound in one line and a few of its composers with their dates.'),
 ("'Instruments','Instruments of the orchestra','Instruments of the Orchestra: Families and Clefs (Free Printable)'", "'Instruments and their ranges','Instruments of the orchestra and their ranges','Instruments of the Orchestra: Clefs and Ranges, with Hertz (Free Printable)'"),
 ('The families of the orchestra, how each one makes its sound and which clef it reads, and the order of an orchestral score.', 'Every instrument and voice in the order of an orchestral score: how its family makes its sound, the clef it reads, and its lowest and highest note with the pitch in hertz.')]: b = one(b, x, y)
m = re.search(r"S\('instrument-ranges'.*?\n  \[\],'none found in GK or TW'\),\n", b, re.S)
if m and m.start() < b.index('withdrawn=['):
    b = b.replace(m.group(0), '', 1); b = one(b, 'withdrawn=[\n', 'withdrawn=[\n# 19 Dec 2026, her 17:11 "겹치는 거 없이": every instrument stood on two sheets; its range is on Instruments now, and the old address moves there.\n' + m.group(0))
wr(D + '/build-inventory.py', b)
X = json.loads(rd(D + '/extras.json'))
X['signs'].update(points=['The staff, the brace, bar lines and the multi-bar rest', 'Repeat signs, 1st and 2nd time bars, repeat the bar', 'Finding your way: D.C., D.S., Fine, segno and coda', 'Three short roads through a score, with the bars in the order you play them', 'Sharps, flats, naturals, double sharps and flats, and how long an accidental lasts'],
 qa=[['What does a natural sign do?', 'It cancels the sharp or flat.'], ['What does D.S. al Coda mean?', 'Go back to the segno; at To Coda, jump to the coda.'], ['How long does an accidental last?', 'To the end of its bar, on that line or space only.']])
X['signs-loud-soft-touch'].update(points=['Loud and soft, from ppp to fff, hairpins and sudden accents', 'Touch: slur, phrase mark, staccato, tenuto, accent, marcato, glissando', 'Finger numbers and hand marks', 'The metronome mark, the pause, the breath mark and the caesura', 'The three pedals and their marks'],
 qa=[['What is the difference between a staccato dot and a wedge?', 'A dot: let the key go early. A wedge: let go sooner still.'], ['What does a pause sign (fermata) mean?', 'Stay on the note, then go on.']])
X['scales-and-intervals']['points'][1] = 'Chromatic, pentatonic and whole-tone'; X['scales-and-intervals']['related'] = ['intervals', 'keys', 'related-keys-and-modes']
X['inversions']['points'][2] = 'The cadential 6-4, and V7 going home to I'
X['related-keys-and-modes']['points'][2] = 'The seven modes, each drawn as the white keys from one note'
X['kinds-of-pieces']['points'][1:3] = ['Prelude, overture, invention, toccata', 'Nocturne, étude, ballade, intermezzo, impromptu and more']
X['styles-in-between']['points'][1:4] = ['Impressionism and jazz', 'Expressionism, Neoclassicism and Minimalism', 'For each, its dates, its sound in one line and composers with their dates']
X['how-to-play']['points'][1] = 'Changing speed: accelerando, rallentando, a tempo'
X['instruments'].update(points=['Woodwind, brass, percussion, harp and keyboards, voices and strings, in score order', 'How each family makes its sound', 'The clef each one reads', 'The lowest and the highest note, with the pitch in hertz'],
 qa=[['How does a brass instrument make its sound?', 'You buzz your lips into it.'], ['What is the tuning note?', 'A4, 440 hertz.']], related=['chromatic-and-transposition', 'periods', 'staff-and-notes'])
old = rd(D + '/extras.json'); nl = '\n' if old.endswith('\n') else ''; ind = len(re.match(r'\{\n( *)', old).group(1)) if old.startswith('{\n') else None
wr(D + '/extras.json', json.dumps(X, ensure_ascii=False, indent=ind) + nl)
subprocess.run([sys.executable, 'build-inventory.py'], cwd=D, check=True)
INV = json.loads(rd(D + '/inventory.json')); new = {s['slug']: s for s in INV['singles']}
# the pages that change, and held pages that show one of them under "More single pages"
only = [k for k, v in new.items() if k in CHANGED or set(v.get('related', [])) & {'signs', 'instruments', 'instrument-ranges'}]
OTHERS = {'cadences-and-melody', 'non-chord-notes', 'chromatic-and-transposition'}     # another run's, 19 Dec 17:11
only = [k for k in only if k not in OTHERS and held(P + new[k]['page'] + '.html')]; print('pages written:', ' '.join(only))
subprocess.run([sys.executable, 'make-pages.py', R], cwd=D, check=True, env=dict(os.environ, ONLY=','.join(only)))
t = html.escape(new['instruments']['h1'])
wr(P + 'instrument-ranges.html', f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- moved 19 Dec 2026: no item on two sheets (her 17:11) -->
<meta name="viewport" content="width=device-width, initial-scale=1.0"><title>{t} | Piano Butler</title>
<link rel="canonical" href="https://thepianobutler.com/printables/instruments-of-the-orchestra.html"><meta http-equiv="refresh" content="0; url=instruments-of-the-orchestra.html"></head>
<body><p>This sheet has moved: <a href="instruments-of-the-orchestra.html">{t}</a>.</p></body></html>
''')
# the hidden shelf cards; an open card never changes
CARD = {'signs': 'Bars, repeats, road signs, sharps and flats: every sign drawn, with three roads through a score.', 'signs-loud-soft-touch': 'Dynamics, touch, pauses and the pedals: every sign drawn.',
 'inversions': 'Triads, V7, the cadential 6-4 and figured bass, every chord drawn.', 'styles-in-between': 'From plainchant to minimalism: the styles between the periods, with their composers.', 'instruments': 'Every instrument and voice: its clef, and its lowest and highest note.',
 'related-keys-and-modes': 'Relative, dominant and subdominant keys, and the seven modes, each one drawn.'}
s = rd(R + '/printables.html'); L = s.split('\n'); vis = lambda x: [l for l in x if 'class="sh"' in l and ' hidden data-held' not in l]; out = []
for l in L:
    m = re.search(r' hidden data-held href="[^"]*"><span class="pg"><img src="/printables/img/sheets/([a-z-]+)\.jpg"', l)
    if m and m.group(1) == 'instrument-ranges': continue
    if m and m.group(1) in CARD:
        k = m.group(1); l = re.sub(r'<b>.*?</b>', lambda _: f'<b>{html.escape(new[k]["card"])}</b>' if k in ('signs', 'instruments') else _.group(0), l, count=1); l = re.sub(r'<em>.*?</em>', lambda _: f'<em>{html.escape(CARD[k])}</em>', l, count=1)
    out.append(l)
assert vis(out) == vis(L); wr(R + '/printables.html', '\n'.join(out))
v = rd(P + 'view.html'); m = re.search(r'(/\*FILES-BEGIN\*/)(.*?)(/\*FILES-END\*/)', v, re.S); d = json.loads(m.group(2))
for k in CHANGED: d[f'sheets/{k}.pdf']['t'] = new[k]['h1']
wr(P + 'view.html', v[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + v[m.end(2):])
