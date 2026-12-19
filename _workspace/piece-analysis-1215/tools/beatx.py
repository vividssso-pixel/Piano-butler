"""x of beat 2 in every bar of the Mozart scan (for strips cut at a phrase's first and last note, Director's note 16 Dec 15:03).
Noteheads from tools/heads.py grouped into columns, matched in order to the bar's distinct onsets in rondo/notes.json.
Writes rondo/beatx.json {bar: [system index, x of the first column on beat 2, x of the last column before it, how]}."""
import sys, json, os, numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(HERE); sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/tools')
import heads
from scores import MOZART
N = json.load(open('rondo/notes.json'))
def bb(b, beat=1): return 0 if b == 0 else 1 + 2 * (b - 1) + (beat - 1)
out = {}
for b in range(1, 74):
    syss = [i for i, s in enumerate(MOZART['systems']) if b in s['bars']]
    if len(syss) != 1: out[b] = [None, None, None, 'split over two systems']; continue
    si = syss[0]
    r = [x for x in heads.analyse(b) if x[0] in 'RL']
    xs = sorted({x[1] for x in r})
    cols = []
    for x in xs:
        if cols and x - cols[-1][-1] <= 7: cols[-1].append(x)
        else: cols.append([x])
    cx = [int(np.mean(c)) for c in cols]
    on = sorted({round(n[0], 3) for n in N if bb(b) <= n[0] < bb(b) + 2})
    k1 = sum(1 for o in on if o < bb(b, 2) - 1e-6)
    if len(cx) == len(on) and 0 < k1 < len(on):
        out[b] = [si, cx[k1], cx[k1 - 1], 'heads = onsets']
    else:   # more columns than onsets (accidentals, a split chord): the gap nearest the bar's middle after the clefs
        sy = MOZART['systems'][si]; j = sy['bars'].index(b); x0, x1 = sy['xs'][j] + (60 if j == 0 else 0), sy['xs'][j + 1]
        mid = (x0 + x1) / 2
        gaps = [((cx[i - 1] + cx[i]) / 2, i) for i in range(1, len(cx))]
        if b == 52: out[b] = [si, cx[0], x0, 'rest on beat 1: cut before the upbeat']; continue
        if not gaps: out[b] = [si, None, None, 'no heads']; continue
        g, i = min(gaps, key=lambda t: abs(t[0] - mid))
        out[b] = [si, cx[i], cx[i - 1], f'{len(cx)} columns, {len(on)} onsets: gap nearest the middle (check by eye)']
# Checked by eye on the contact sheet (every bar with its cut line): bar 5's clefs read as three heads, so the gap rule
# fell after the chord pair; its beat 2 starts at the pair (heads 184, 216 | 248, 282).
# Bar 29: the right hand's four semiquavers end at 565, the left hand's beat-2 chords start at 585.
# Bar 64: beat 2 starts with the left hand's bass clef (page x 269-287), which must open the next phrase: cut at 265.
# Bars 15, 27, 69 (19 Dec 2026, seen on the beat-box contact sheet): the gap rule fell one semiquaver late; beat 2 starts at 280, 260, 288.
OVERRIDE = {5: (248, 216), 15: (280, 250, 263), 27: (260, 240, 248), 29: (585, 565), 64: (302, 259, 265), 69: (288, 263, 276)}
for b, v in OVERRIDE.items(): out[b] = [out[b][0], v[0], v[1], 'set by eye on the contact sheet'] + ([v[2]] if len(v) > 2 else [])
json.dump(out, open('rondo/beatx.json', 'w'), indent=0)
ok = sum(1 for v in out.values() if v[1]); print(ok, 'of 73 matched'); print({b: v[3] for b, v in out.items() if not v[1]})
