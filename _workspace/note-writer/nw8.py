# The Piano Butler Note Writer, rebuilt: Book 8 "F♯, C♯, G♯, F, B♭ and E♭ minor; the melodic minor" (from nw7.py: the last six minor keys, the double sharp, the melodic minor; Book 3 header follows) (21 Dec 2026; plan: claude/plan-note-writer-2026-12-19.md,
# DECIDED 21:14: Book 3 = sharps, flats, naturals; tone and semitone; C, G, F major; no ledger lines beyond Book 2's; letters only).
# Built on nw1.py (Book 1, unchanged) like nw2.py: new here are signs in the reading lines (shown as a printed page shows them:
# a sign lasts to the bar line, the key signature makes its sharps or flats), ties, the dotted crotchet and quaver,
# "Tone or semitone?", and a ring on every sign or on every note the key signature changes. Simple and practical (her 22:30).
# python3 nw3.py  ->  nw3-letters.html, nw3-letters-answers.json, nw3-letters-lines.json
import sys, json, os, math, random, inspect
sys.argv = [sys.argv[0], '--names', 'letters', '--book', '8']
import nw1 as M
import gen, book
from gen import N, C, MUTE, PALE, S, W, HW, dnum, name, BOTTOM, ypos, staff_lines, clef, head, ledger_svg, box, svg, room, act
from book import T, B, G, sact, rows_for, grand_frame, staff_of, rest_svg, mini_staff

BOOKNO = 8
L7 = 'CDEFGAB'
def nat(lo, hi):
    a, b = dnum(lo), dnum(hi); return [L7[d % 7] + str(d // 7) for d in range(a, b + 1)]
def inkey(ns, key):   # the white notes as the key signature makes them
    return [(q[0] + key[q[0]] + q[-1]) if q[0] in key else q for q in ns]
RH2 = [1, 2, 4, 'r', 3, 'qq', 'r2']                 # Books 1-2
GM, FM = {'F': '#'}, {'B': 'b'}
DPOS = ['D4', 'E4', 'F#4', 'G4', 'A4']; FPOS = ['F4', 'G4', 'A4', 'Bb4', 'C5']
TRE = nat('A3', 'C6'); BAS = nat('C2', 'E4'); ALL = nat('C2', 'C6')
RH3 = RH2 + ['tie', 'dq']                     # Books 1-3
GM, FM = {'F': '#'}, {'B': 'b'}
RH4 = RH3 + ['q_r', 'r_q', 'r4']               # Books 1-4
RH5 = RH4 + ['ssss', 'q3', 'dc', 'cq', 'dm']     # Book 5: semiquavers in fours, 6/8
RH6D = RH5 + ['dqs']                            # the dotted quaver and semiquaver from week 3
RH6T = RH6D + ['trip']                          # triplets from week 6
EM = {'F': '#', 'C': '#', 'G': '#', 'D': '#'}; BM = {'F': '#', 'C': '#', 'G': '#', 'D': '#', 'A': '#'}
AbM = {'B': 'b', 'E': 'b', 'A': 'b', 'D': 'b'}; DbM = {'B': 'b', 'E': 'b', 'A': 'b', 'D': 'b', 'G': 'b'}
FsM = {'F': '#', 'C': '#', 'G': '#', 'D': '#', 'A': '#', 'E': '#'}
FsmK = {'F': '#', 'C': '#', 'G': '#'}; FmK = {'B': 'b', 'E': 'b', 'A': 'b', 'D': 'b'}; CsmK = {'F': '#', 'C': '#', 'G': '#', 'D': '#'}
BbmK = {'B': 'b', 'E': 'b', 'A': 'b', 'D': 'b', 'G': 'b'}; GsmK = {'F': '#', 'C': '#', 'G': '#', 'D': '#', 'A': '#'}; EbmK = {'B': 'b', 'E': 'b', 'A': 'b', 'D': 'b', 'G': 'b', 'C': 'b'}
AmK = {}; GmK = {'B': 'b', 'E': 'b'}; EmK = {'F': '#'}; DmK = {'B': 'b'}
RH8 = RH6T                                      # Book 8: every rhythm met so far, in 4/4, 3/4, 2/4 and 6/8
def KW(cl, key, tonic, sev=None, mel=None, **kw):   # a minor key; sev = the harmonic minor's raised 7th; mel = the melodic minor's 6th and 7th letters
    pool = [p for p in inkey(TRE if cl == T else BAS, key) if p[:2] not in ('E#', 'Cb', 'B#', 'Fb')]
    return dict(cl=cl, key=key, tonic=tonic, sev=sev, mel=mel, pool=pool, ring='key', ivmax=8, **kw)
WEEKS = [
    dict(w=1, **KW(T, FsmK, 'F', 'E#', new=['E#4'], onerow=True, title='F\u266f minor: three sharps', rh=RH8, ts=['4/4', '3/4', '6/8'],
         pos=[('R', ['E#4', 'F#4', 'G#4', 'A4', 'B4']), ('R', ['C#5', 'D5', 'E#5', 'F#5', 'G#5']), ('R', ['E#5', 'F#5', 'G#5', 'A5', 'B5'])],
         remember='F\u266f minor has the same key signature as A major: {F}\u266f, {C}\u266f and {G}\u266f. Its home note is {F}\u266f. The harmonic minor raises the 7th: {E} becomes {E}\u266f.',
         read='{E}\u266f is played on the white key {F}.')),
    dict(w=2, **KW(B, FmK, 'F', 'En', new=['En2', 'En3'], title='F minor: four flats', rh=RH8, ts=['2/4', '4/4', '3/4'],
         pos=[('L', ['En2', 'F2', 'G2', 'Ab2', 'Bb2']), ('L', ['C3', 'Db3', 'En3', 'F3', 'G3']), ('L', ['En3', 'F3', 'G3', 'Ab3', 'Bb3'])],
         remember='F minor has the same key signature as A\u266d major: {B}\u266d, {E}\u266d, {A}\u266d and {D}\u266d. Its home note is {F}. The harmonic minor raises the 7th: {E}\u266d becomes {E}\u266e.',
         read='A natural sign takes the flat away: {E}\u266e is a white key.')),
    dict(w=3, **KW(T, CsmK, 'C', 'B#', new=['B#4'], onerow=True, title='C\u266f minor: four sharps', rh=RH8, ts=['4/4', '6/8', '2/4'],
         pos=[('R', ['B#4', 'C#5', 'D#5', 'E5', 'F#5']), ('R', ['G#4', 'A4', 'B#4', 'C#5', 'D#5']), ('R', ['B#4', 'C#5', 'D#5', 'E5', 'F#5'])],
         remember='C\u266f minor has the same key signature as E major: {F}\u266f, {C}\u266f, {G}\u266f and {D}\u266f. Its home note is {C}\u266f. The harmonic minor raises the 7th: {B} becomes {B}\u266f.',
         read='{B}\u266f is played on the white key {C}.')),
    dict(w=4, **KW(B, BbmK, 'B', 'An', new=['An2', 'An3'], title='B\u266d minor: five flats', rh=RH8, ts=['3/4', '4/4', '2/4'],
         pos=[('L', ['An2', 'Bb2', 'C3', 'Db3', 'Eb3']), ('L', ['F3', 'Gb3', 'An3', 'Bb3', 'C4']), ('L', ['F2', 'Gb2', 'An2', 'Bb2', 'C3'])],
         remember='B\u266d minor has the same key signature as D\u266d major: {B}\u266d, {E}\u266d, {A}\u266d, {D}\u266d and {G}\u266d. Its home note is {B}\u266d. The harmonic minor raises the 7th: {A}\u266d becomes {A}\u266e.',
         read='B\u266d minor sounds the same as A\u266f minor (seven sharps).')),
    dict(w=5, **KW(T, GsmK, 'G', 'Fx', new=['Fx4'], onerow=True, title='G\u266f minor: five sharps', rh=RH8, ts=['4/4', '3/4', '6/8'],
         pos=[('R', ['Fx4', 'G#4', 'A#4', 'B4', 'C#5']), ('R', ['D#5', 'E5', 'Fx5', 'G#5', 'A#5']), ('R', ['D#4', 'E4', 'Fx4', 'G#4', 'A#4'])],
         remember='G\u266f minor has the same key signature as B major: {F}\u266f, {C}\u266f, {G}\u266f, {D}\u266f and {A}\u266f. Its home note is {G}\u266f. The harmonic minor raises the 7th: {F}\u266f becomes {F}\U0001D12A, a double sharp.',
         read='A double sharp raises a note two semitones: {F}\U0001D12A is played on the white key {G}.')),
    dict(w=6, **KW(B, EbmK, 'E', 'Dn', new=['Dn3'], onerow=True, title='E\u266d minor: six flats', rh=RH8, ts=['2/4', '4/4', '6/8'],
         pos=[('L', ['Dn3', 'Eb3', 'F3', 'Gb3', 'Ab3']), ('L', ['Bb2', 'Cb3', 'Dn3', 'Eb3', 'F3']), ('L', ['Bb3', 'Cb4', 'Dn4', 'Eb4', 'F4'])],
         remember='E\u266d minor has the same key signature as G\u266d major: six flats, {B}\u266d {E}\u266d {A}\u266d {D}\u266d {G}\u266d {C}\u266d. Its home note is {E}\u266d. The harmonic minor raises the 7th: {D}\u266d becomes {D}\u266e.',
         read='E\u266d minor sounds the same as D\u266f minor (six sharps).')),
    dict(w=7, **KW(T, AmK, 'A', mel='FG', new=[], title='The melodic minor: A minor', rh=RH8, ts=['4/4', '3/4', '2/4'],
         pos=[('R', ['E4', 'F4', 'G4', 'A4', 'B4']), ('R', ['F4', 'G4', 'A4', 'B4', 'C5']), ('R', ['E5', 'F5', 'G5', 'A5', 'B5'])],
         remember='The melodic minor raises the 6th and 7th going up: {F}\u266f {G}\u266f {A}. Coming down it follows the key signature: {A} {G} {F}.',
         read='An {F} or {G} that steps up to the next note gets a sharp; one that steps down has none.')),
    dict(w=8, **KW(B, GmK, 'G', mel='EF', new=[], title='The melodic minor: G minor', rh=RH8, ts=['3/4', '4/4', '6/8'],
         pos=[('L', ['D3', 'Eb3', 'F3', 'G3', 'A3']), ('L', ['C3', 'D3', 'Eb3', 'F3', 'G3']), ('L', ['D2', 'Eb2', 'F2', 'G2', 'A2'])],
         remember='G minor, melodic: going up {E}\u266e {F}\u266f {G}; coming down {G} {F} {E}\u266d, as the key signature has them.',
         read='Find the home note {G} before you start.')),
    dict(w=9, **KW(T, EmK, 'E', mel='CD', new=[], review=True, title='The melodic minor: E minor', rh=RH8, ts=['4/4', '2/4', '6/8'],
         pos=[('R', ['B4', 'C5', 'D5', 'E5', 'F#5']), ('R', ['C5', 'D5', 'E5', 'F#5', 'G5']), ('R', ['B3', 'C4', 'D4', 'E4', 'F#4'])],
         remember='E minor, melodic: going up {C}\u266f {D}\u266f {E}; coming down {E} {D} {C}.', read='A line in E minor ends on {E}, its home note.')),
    dict(w=10, **KW(B, DmK, 'D', mel='BC', new=[], review=True, title='The melodic minor: D minor', rh=RH8, ts=['3/4', '4/4', '2/4'],
         pos=[('L', ['A2', 'Bb2', 'C3', 'D3', 'E3']), ('L', ['Bb2', 'C3', 'D3', 'E3', 'F3']), ('L', ['A3', 'Bb3', 'C4', 'D4', 'E4'])],
         remember='D minor, melodic: going up {B}\u266e {C}\u266f {D}; coming down {D} {C} {B}\u266d.', read='Find the home note {D} before you start.')),
    dict(w=11, **KW(T, FsmK, 'F', 'E#', new=[], review=True, holiday=True, title='Review week 1', rh=RH8, ts=['4/4', '6/8'],
         pos=[('R', ['E#4', 'F#4', 'G#4', 'A4', 'B4']), ('R', ['C#5', 'D5', 'E#5', 'F#5', 'G#5'])],
         remember='F\u266f minor: three sharps, and {E}\u266f.', read='')),
    dict(w=12, **KW(B, BbmK, 'B', 'An', new=[], review=True, holiday=True, title='Review week 2', rh=RH8, ts=['3/4', '2/4'],
         pos=[('L', ['F3', 'Gb3', 'An3', 'Bb3', 'C4']), ('L', ['F2', 'Gb2', 'An2', 'Bb2', 'C3'])],
         remember='B\u266d minor: five flats, and {A}\u266e.', read='')),
]
gen.ACC_SHIFT = 4.0
_set_key0 = book.set_key
def _set_key8(wk):   # Book 8: a clear gap between the key signature and the first cell of a row
    _set_key0(wk); gen.CLW += 3.0
book.set_key = _set_key8
for wk in WEEKS:
    wk['pool'] = [q for q in wk['pool'] if not (gen.sign(q) == '' and q[0] + 'n' + q[-1] in wk['pool'])]
    wk.setdefault('sep', True)   # Book 7: thin lines between the notes of a row, so a raised 7th's sign never carries to the next note
    wk.setdefault('game', 'odd'); wk.setdefault('review', not wk['new']); wk.setdefault('fingers', None); wk.setdefault('hand', '')
    wk.setdefault('iv', 'num'); wk.setdefault('ivmax', 5); wk.setdefault('links', '')
META = dict(sub='F\u266f, C\u266f, G\u266f, F, B\u266d, E\u266d minor and the melodic minor', kb=('C2', 'C6'))
M.WEEKS = WEEKS; book.WEEKS = WEEKS; M.META = META; book.META = META; M.ALL = ALL
M.BOOKNO = BOOKNO; book.BOOK = BOOKNO
M.RH = RH = 'The Piano Butler · Note Writer · Book 8'; book.RH = RH
FITF = 'nw8-letters-fit.json'
M.FIT = FIT = json.load(open(FITF)) if os.path.exists(FITF) else {}
book.FIT = FIT
NUM = {1: '2nd', 2: '3rd', 3: '4th', 4: '5th', 5: '6th', 6: '7th', 7: 'octave'}

def midi(p):
    return 12 * int(p[-1]) + {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}[p[0]] + {'#': 1, 'b': -1, 'x': 2}.get(gen.sign(p), 0)
def real(p): return p.replace('n', '') if gen.sign(p) == 'n' else p
def signs(bars, key):
    """The sign a printed page shows before each note: a sign lasts to the bar line, on its own line or space."""
    out = []; tied = False
    for bar in bars:
        st = {}
        for el in bar:
            p = el[0]
            if p == 'r': continue
            k = p[0] + p[-1]; alt = gen.sign(p); cur = st.get(k, key.get(p[0], ''))
            out.append('' if (alt == cur or tied) else (alt or 'n'))
            if not tied: st[k] = alt   # a note tied over the bar line keeps its sign without a new one; a later note on that line in the bar shows it again
            tied = len(el) > 2
    return out

# ---------- reading lines ----------
def blen(ts): a, b = ts.split('/'); return int(a) * 4 / int(b)   # a bar's length in crotchets (6/8: 3)
NCOUNT = {'qq': 2, 'dq': 2, 'ssss': 4, 'q3': 3, 'cq': 2, 'dqs': 2, 'trip': 3, 'r': 0, 'r2': 0, 'r4': 0}
def bar_shapes(ts, vals, last=False):
    if ts == '6/8':   # two groups of three quavers: three quavers, a dotted crotchet, or a crotchet and a quaver; a dotted minim fills the bar
        H = ['q3', 'dc', 'cq']; sh = [[a, b] for a in H for b in H] + [['dm']]
        ok = [s for s in sh if all(v in vals for v in s)]
        if last: ok = [s for s in ok if s[-1] in ('dc', 'dm')]
        return ok
    beats = int(ts.split('/')[0])
    sh = {4: [[1, 1, 1, 1], [1, 1, 2], [2, 1, 1], [1, 2, 1], [2, 2], [4], [1, 1, 1, 'r'], [1, 'r', 1, 1], [2, 1, 'r'], [1, 1, 'r', 1],
              [3, 1], [1, 3], [1, 'qq', 1, 1], ['qq', 1, 2], [1, 1, 'qq', 1], ['qq', 'qq', 2], [2, 'qq', 1], [2, 'r2'], ['qq', 1, 1, 1], [1, 1, 'r2'], ['r2', 2],
              ['dq', 2], [2, 'dq'], ['dq', 1, 1], [1, 1, 'dq'], ['dq', 'dq'],
              [1, 'q_r', 1, 1], ['q_r', 1, 2], [1, 1, 'r_q', 1], [2, 'r_q', 1], [2, 1, 'q_r'], ['r4'],
              ['ssss', 1, 2], [1, 'ssss', 2], [2, 'ssss', 1], [1, 1, 'ssss', 1], ['ssss', 1, 1, 1], [1, 'ssss', 'qq', 1], ['qq', 'ssss', 2],
              ['dqs', 1, 2], [1, 'dqs', 2], [2, 'dqs', 1], [1, 1, 'dqs', 1], ['dqs', 'dqs', 2], ['trip', 1, 2], [1, 'trip', 2], [2, 'trip', 1], [1, 1, 'trip', 1], ['trip', 'trip', 2]],
          3: [[1, 1, 1], [2, 1], [1, 2], [1, 1, 'r'], [2, 'r'], [1, 'r', 1], [3], ['qq', 1, 1], [1, 'qq', 1], [2, 'qq'], ['qq', 2], [1, 'r2'], ['dq', 1], [1, 'dq'],
              [1, 'q_r', 1], ['r_q', 1, 1], [2, 'q_r'], ['r4'], ['ssss', 2], [1, 'ssss', 1], ['ssss', 1, 1], ['qq', 'ssss', 1],
              ['dqs', 2], [1, 'dqs', 1], ['dqs', 1, 1], ['trip', 2], [1, 'trip', 1], ['trip', 1, 1]],
          2: [[1, 1], [2], ['qq', 1], [1, 'qq'], ['qq', 'qq'], [1, 'r'], ['dq'], ['r4'], ['q_r', 1], [1, 'r_q'],
              ['ssss', 1], [1, 'ssss'], ['dqs', 1], [1, 'dqs'], ['dqs', 'qq'], ['trip', 1], [1, 'trip']]}[beats]   # Book 7: 2/4
    if beats == 3: sh = [s for s in sh if s != [1, 'r2']]
    ok = [s for s in sh if all(v in vals for v in s)]
    if last: ok = [s for s in ok if s[-1] in (2, 3, 4) and not any(v in s for v in ('r', 'r2', 'r4', 'q_r', 'r_q'))]
    return ok
def line_pool(wk, i):
    p = wk['pos'][i % len(wk['pos'])]
    return p, sorted(set(p[1] + (p[2] if p[0] == 'LR' else [])), key=lambda q: (dnum(q), midi(q)))
CNAME = {'C3': 'bass C', 'C4': 'middle C', 'C5': 'treble C'}
def pos_text(p):
    def one(hand, ns):
        ds = sorted(set(dnum(q) for q in ns)); lo = min(ns, key=dnum)
        grp = ['/'.join(name(q) for q in ns if dnum(q) == d) for d in ds]
        fs = '1 2 3 4 5' if hand == 'R' else '5 4 3 2 1'
        lo_ = CNAME.get(lo, name(lo))
        return (f'right hand, thumb on {lo_}' if hand == 'R' else f'left hand, little finger on {lo_}') + f' ({" ".join(grp)} = {fs})'
    if p[0] == 'LR': return one('L', p[1]) + '; ' + one('R', p[2])
    return one(p[0], p[1])
def staff_in(p, hp):   # on the grand staff: the staff of the hand that plays the note
    if hp and hp[0] == 'LR':
        if p in hp[1] and p not in hp[2]: return B
        if p in hp[2] and p not in hp[1]: return T
    return staff_of(p)
def make_line(wk, rng, nbars, ts, prev_lines, i):
    global MEL; MEL = wk.get('mel')
    p, pool = line_pool(wk, i)
    key = wk.get('key', {})
    ds = sorted(set(dnum(q) for q in pool))
    if p[0] == 'LR': homes = [q for q in pool if dnum(q) in (ds[0], ds[-1])]
    elif key or wk.get('sev') or wk.get('mel'): homes = [q for q in pool if q[0] == wk['tonic']]   # a line in a key ends on its home note
    else: homes = [q for q in pool if dnum(q) in (ds[0], ds[len(ds) // 2], ds[-1])]
    beats = blen(ts); vals = set(wk['rh']); mx = wk['ivmax'] - 1
    for _ in range(60000):
        shapes = [rng.choice(bar_shapes(ts, vals)) for _ in range(nbars - 1)] + [rng.choice(bar_shapes(ts, vals, last=True))]
        if sum(s.count('r') + s.count('r2') + s.count('r4') for s in shapes) > 1: continue
        if sum(s.count('q_r') + s.count('r_q') for s in shapes) > 2: continue
        if 'r4' in shapes[0] or 'r4' in shapes[-1]: continue
        if 'q1' in wk.get('rnew', []) and not any(v in s for s in shapes for v in ('q_r', 'r_q')): continue
        if 'qq' in vals and sum(s.count('qq') for s in shapes) == 0 and rng.random() < .6: continue
        if 'dq' in vals and sum(s.count('dq') for s in shapes) == 0 and rng.random() < .6: continue
        if any(not any(v in s for s in shapes) for v in wk.get('rnew', []) if v not in ('tie', 'q1', '68') and ts != '6/8'): continue
        if 'ssss' in vals and ts != '6/8' and not any('ssss' in s for s in shapes) and rng.random() < .5: continue
        if ts == '6/8' and not 1 <= sum(s.count('q3') for s in shapes) <= 3: continue   # room on the line: not every group three quavers
        if sum(s.count('ssss') for s in shapes) > 1: continue
        if any('trip' in s for s in shapes) and any(v in s for s in shapes for v in ('ssss', 'dqs', 'qq', 'dq', 'cq', 'q_r', 'r_q', 'q1')): continue   # a triplet line has no straight quavers, so one count fits every bar   # one kind of subdivision a line, so one count
        if any(v in vals for v in ('dqs', 'trip')) and ts != '6/8' and not any(v in s for s in shapes for v in ('dqs', 'trip', 'ssss')) and rng.random() < .6: continue
        if sum(len(s) + 3 * s.count('ssss') + 2 * s.count('q3') + s.count('qq') + s.count('dq') + s.count('cq') + s.count('q_r') + s.count('r_q') + s.count('dqs') + 2 * s.count('trip') for s in shapes) > (10 if len(key) >= 4 else 11 if len(key) >= 3 else 12 if len(key) >= 2 else 13): continue   # Book 8: fewer notes, roomier bars   # room: at most 13 notes and rests on a line (12 with five or six signs)
        if shapes[0][0] in ('r', 'r2', 'r4', 'r_q'): continue
        tie_at = None   # a tie over one bar line: the last note of a bar held into the first note of the next
        if 'tie' in vals:
            cands = [b for b in range(nbars - 1) if shapes[b][-1] in (1, 2, 3) and shapes[b + 1][0] in (1, 2)]
            if cands and ('tie' in wk.get('rnew', []) or rng.random() < .5): tie_at = rng.choice(cands)
            elif 'tie' in wk.get('rnew', []): continue
        seq_ = []   # the notes in order: index of the first note of each bar
        firsts, n = [], 0
        for s in shapes:
            firsts.append(n)
            n += sum(NCOUNT.get(v, 1) for v in s)
        tie_idx = firsts[tie_at + 1] if tie_at is not None else None
        ps = [rng.choice(pool)]; ok = True
        for k in range(1, n):
            if k == tie_idx: ps.append(ps[-1]); continue
            cur = dnum(ps[-1]); opts = []
            for d, wt in ((1, 4), (-1, 4), (2, 3), (-2, 3), (3, 2.2), (-3, 2.2), (4, 1.6), (-4, 1.6), (0, 1.2)):
                if abs(d) > mx: continue
                m_ = [q for q in pool if dnum(q) == cur + d]
                if d == 0:
                    if len(ps) >= 2 and ps[-2] == ps[-1]: continue
                    m_ = [q for q in m_ if q != ps[-1]] if wk.get('chrom') else [ps[-1]]
                if not m_: continue
                for q in m_: opts += [q] * int(wt * 10 / len(m_))
            if not opts: ok = False; break
            ps.append(rng.choice(opts))
        if not ok or ps[-1] not in homes: continue
        if wk.get('mel'):
            ps = melodic(ps, wk, rng)
            if ps is None: continue
        mv = [dnum(b) - dnum(a) for a, b in zip(ps, ps[1:])]
        if sum(1 for m in mv if abs(m) == 1) < 3 or sum(1 for m in mv if abs(m) >= 2) < 2: continue
        if wk['cl'] == G and not (any(staff_in(q, p) == B for q in ps) and any(staff_in(q, p) == T for q in ps)): continue
        nw_ = [q for q in wk['new'] if q in pool]
        if nw_ and not any(q in ps for q in nw_): continue
        if wk.get('sev') and not any(q[:-1] == wk['sev'] for q in ps): continue   # Book 7: every line has the raised 7th
        if M.known_match(ps): continue
        if any(ps == q['notes'] for q in prev_lines): continue
        it = iter(ps); bars = []; bad = False; k = 0
        for bi, s in enumerate(shapes):
            bar = []
            for v in s:
                if v == 'r': bar.append(['r', 1])
                elif v == 'r2': bar.append(['r', 2])
                elif v == 'r4': bar.append(['r', beats])   # a whole-bar rest: the semibreve rest, in any time
                elif v == 'q_r': bar += [[next(it), .5], ['r', .5]]
                elif v == 'r_q': bar += [['r', .5], [next(it), .5]]
                elif v in ('qq', 'dq'):
                    a_, b_ = next(it), next(it)
                    if abs(dnum(a_) - dnum(b_)) > 2: bad = True   # a quaver pair or a dotted pair moves a 3rd at most
                    if wk['cl'] == G and staff_in(a_, p) != staff_in(b_, p): bad = True
                    bar += [[a_, .5], [b_, .5]] if v == 'qq' else [[a_, 1.5], [b_, .5]]
                elif v == 'ssss':   # four semiquavers in one beat move by step
                    g_ = [next(it) for _ in range(4)]
                    if any(abs(dnum(a_) - dnum(b_)) > 1 for a_, b_ in zip(g_, g_[1:])): bad = True
                    bar += [[q, .25] for q in g_]
                elif v == 'q3':   # three quavers in one 6/8 group move a 3rd at most
                    g_ = [next(it) for _ in range(3)]
                    if any(abs(dnum(a_) - dnum(b_)) > 2 for a_, b_ in zip(g_, g_[1:])): bad = True
                    bar += [[q, .5] for q in g_]
                elif v == 'cq': bar += [[next(it), 1], [next(it), .5]]
                elif v == 'dqs': bar += [[next(it), .75], [next(it), .25]]   # a dotted quaver and a semiquaver: one beat
                elif v == 'trip':   # a triplet: three quavers in one beat, moving a 3rd at most
                    g_ = [next(it) for _ in range(3)]
                    if any(abs(dnum(a_) - dnum(b_)) > 2 for a_, b_ in zip(g_, g_[1:])): bad = True
                    bar += [[q, 1 / 3] for q in g_]
                elif v == 'dc': bar.append([next(it), 1.5])
                elif v == 'dm': bar.append([next(it), 3])
                else: bar.append([next(it), v])
            bars.append(bar)
        if bad: continue
        if tie_at is not None: bars[tie_at][-1].append(1)
        if sum(changed(bars, key)) < 2: continue   # at least two notes the key signature changes
        return bars, p
    raise SystemExit(f'no line for week {wk["w"]} line {i + 1}')
def melodic(ps, wk, rng):   # Book 8: the melodic minor. A 6th or 7th that goes up by step is raised; one that comes down by step follows the key signature; any other move: no line
    key = wk['key']; out = []
    for k, q in enumerate(ps):
        if q[0] in wk['mel']:
            nx = next((r for r in ps[k + 1:] if r != q), None)
            if nx is None: return None
            dd = dnum(nx) - dnum(q)
            if dd == 1: q = q[0] + {'': '#', '#': 'x', 'b': 'n'}[key.get(q[0], '')] + q[-1]
            elif dd != -1: return None
        out.append(q)
    up = lambda q: q[0] in wk['mel'] and q[1:-1] != {'': '', '#': '#', 'b': 'b'}[key.get(q[0], '')]
    for a, b in zip(out, out[1:]):
        if up(b) and dnum(a) - dnum(b) == 1 and a[0] in wk['mel']: return None   # a raised note is never reached by a step down (no G, F♯, G♯ turn)
    for a, b in zip(out, out[1:]):
        if a[0] == wk['mel'][0] and b[0] == wk['mel'][1] and up(a) != up(b): return None   # a raised 6th goes on to a raised 7th
    if not any(up(q) for q in out): return None
    if not any(q[0] in wk['mel'] and not up(q) for q in out) and rng.random() < .7: return None   # most lines also come down
    return out

MEL = None   # Book 8: in a melodic minor week, "Find them first" colours every 6th and 7th
def changed(bars, key):   # per note: does a sign change it? (a sharp or flat from the key signature or the bar, or a natural shown)
    ns = [el[0] for bar in bars for el in bar if el[0] != 'r']
    if MEL: return [q[0] in MEL for q in ns]
    return [('#' in q[1:] or 'b' in q[1:] or 'n' in q[1:-1] or 'x' in q[1:-1]) or sg == 'n' for q, sg in zip(ns, signs(bars, key))]   # Book 7: every B natural in C minor, not only the first in a bar
def ring_count(wk, bars):   # her 21 Dec: find and colour the notes the key signature changes, before reading
    global MEL; MEL = wk.get('mel')
    return sum(changed(bars, wk.get('key', {})))

def flagged(bar, j, unit=1.0):   # a single quaver (its own flag): no neighbour in its beat (6/8: its group of three) to beam to
    if bar[j][1] != .5 or bar[j][0] == 'r': return False
    pos = [sum(e[1] for e in bar[:k]) for k in range(len(bar))]; g = int(pos[j] / unit + 1e-9)
    nb = lambda k: 0 <= k < len(bar) and bar[k][0] != 'r' and bar[k][1] < 1 and int(pos[k] / unit + 1e-9) == g
    return not nb(j - 1) and not nb(j + 1)
def rline(bars, ts, mode, wk, tsig=True, final=True, bh=10.0, done=False, hpos=None):
    global MEL; MEL = wk.get('mel')
    """A reading line as in nw2.rline, plus the signs a printed page shows, a key signature, ties and the dotted crotchet with its quaver."""
    rx = 1.18 * S / 2; key = wk.get('key', {}); UNIT = 1.5 if ts == '6/8' else 1.0
    allp = [el[0] for bar in bars for el in bar if el[0] != 'r']
    shown = iter(signs(bars, key))
    if mode == G:
        ds_ = [dnum(p) for p in allp]; ga = max(7.4, (max(ds_) - 38) * S / 2 + S / 2 + 1.5); gb = max(3.0, (18 - min(ds_)) * S / 2 + S / 2 + 3.5)
        top = ga + 2; o, btop = grand_frame(top)
        by = btop + 4 * S + gb + 1.5
    else:
        a, b = room(mode, allp); top = max(a, 4.0) + 2; btop = None
        low = [el for bar in bars for el in bar if el[0] != 'r' and dnum(el[0]) < gen.BOTTOM[mode] - 1]   # Book 7: a sign or a tie under a low note needs room above the boxes
        b += (3.0 if any(gen.sign(el[0]) for el in low) else 0) + (1.5 if any(len(el) > 2 for el in low) else 0)
        o = staff_lines(0, W, top) + clef(mode, 1.5, top)
        by = top + 4 * S + b + 1
    tx = gen.CLW + (9.5 if mode == G else 5.5 if mode == B else 3.0) + (2.0 if key else 0)
    if tsig:
        t1, t2 = ts.split('/')
        for tt in ([top] + ([btop] if btop else [])):
            for dg, mid_ in ((t1, tt + S), (t2, tt + 3 * S)):   # each digit fills two spaces (Playfair digits are 0.72 em)
                o += f'<text x="{tx + 2.6}" y="{mid_ + 0.98 * S}" text-anchor="middle" font-family="PF" font-weight="700" font-size="{2.75 * S}" style="font-variant-numeric:lining-nums" fill="{N}">{dg}</text>'
    x0 = tx + (8.5 if tsig else 0)
    _sg = signs(bars, key); _it = iter(_sg); nsg = [sum(1 for el in b_ if el[0] != 'r' and next(_it)) for b_ in bars]
    _w1 = lambda b_, j: 1.0 + 0.35 * min(b_[j][1], 4) ** 0.75 + (0.7 if b_[j][1] in (1.5, 3, .75) else 0.4 if b_[j][1] in (.25, 1 / 3) else 0) + (0.7 if flagged(b_, j, UNIT) else 0) + (0.6 if b_[j][0] != 'r' and mode != G and gen.ledgers(b_[j][0], mode) else 0)
    bws = [0.5 + 0.8 * max(sum(_w1(b_, j) for j in range(len(b_))), 3.0) + 1.2 * k_ for b_, k_ in zip(bars, nsg)]; BW = [(W - x0) * v / sum(bws) for v in bws]   # a bar with signs gets their room   # a bar's width follows what is in it
    ylo = top; yhi = (btop if btop else top) + 4 * S
    cur_st = T; geo = []; boxes = []; ylow = [0]; tops = [0]; rings = []
    allh = []
    for bi, bar in enumerate(bars):
        bx = x0 + sum(BW[:bi]); bw = BW[bi]
        bsym = [None if el[0] == 'r' else next(shown) for el in bar]   # the signs this bar shows; a note with a sign gets room for it
        wts = [1.0 + 0.35 * min(el[1], 4) ** 0.75 + (0.7 if el[1] in (1.5, 3, .75) else 0.4 if el[1] in (.25, 1 / 3) else 0) + (0.7 if flagged(bar, j, UNIT) else 0) + (1.3 if bsym[j] else 0) + (0.6 if el[0] != 'r' and mode != G and gen.ledgers(el[0], mode) else 0) for j, el in enumerate(bar)]; tw = sum(wts); acc = 0.0; pos = 0.0; hd = []   # even spacing; room for dots and flags
        for j, el in enumerate(bar):
            p, d = el[0], el[1]
            ex = 1.3 if bsym[j] else 0
            x = bx + 2.0 + (bw - 4.0) * (acc + ex + (wts[j] - ex) * (0.22 if flagged(bar, j, UNIT) else 0.3 if d in (1.5, 3, .75) else 0.42)) / tw; acc += wts[j]
            if p == 'r':
                st = cur_st if mode == G else mode; tt = top if (mode != G or st == T) else btop
                if len(bar) == 1:   # a whole bar of silence: the semibreve rest hangs from the fourth line, in the middle of the bar
                    o += f'<rect x="{bx + bw / 2 - 2.2}" y="{tt + S}" width="4.4" height="{S * 0.55}" fill="{N}"/>'
                else: o += rest_svg(x, tt, d)
                geo.append(None); pos += d; continue
            st = staff_in(p, hpos) if mode == G else mode
            if mode == G: cur_st = st
            stop = top if (mode != G or st == T) else btop
            y = ypos(p, st, stop); up = dnum(p) < BOTTOM[st] + 4
            sym = bsym[j]
            o += ledger_svg(p, st, x, stop, half=rx + 0.9, acc=False)
            if sym: o += f'<text x="{x - rx - (7.0 if sym == 'x' else 5.5)}" y="{y + 2.3}" font-family="NM" font-size="{4 * S}" fill="{N}">{gen.GLY[sym]}</text>'; tops.append(top - (y - 4.5))
            o += head(x, y, 'half' if 2 <= d < 4 else ('whole' if d >= 4 else 'filled'))
            if d in (3, 1.5, .75):
                dy = y if (dnum(p) - BOTTOM[st]) % 2 else y - S / 2
                o += f'<circle cx="{x + rx + 1.6}" cy="{dy}" r="0.6" fill="{N}"/>'
            h_ = dict(x=x, y=y, d=d, up=up, pos=pos, p=p, st=st, stop=stop, tie=len(el) > 2, sym=sym)
            hd.append(h_); allh.append(h_)
            slot = (bw - 4.0) * wts[j] / tw
            boxes.append((x, min(bh, slot - 1.6), name(p) if done and not any(geo) else ''))
            geo.append((x, y, st, stop, p)); pos += d
        k = 0
        while k < len(hd):
            h1 = hd[k]; g = [h1]   # a beam group: quavers and semiquavers in one beat (6/8: one group of three), no rest between
            if h1['d'] < 1:
                while k + len(g) < len(hd):
                    hn = hd[k + len(g)]; hp_ = g[-1]
                    if (hn['d'] < 1 and abs(hn['pos'] - hp_['pos'] - hp_['d']) < 1e-6 and hn['st'] == h1['st']
                            and int(hn['pos'] / UNIT + 1e-6) == int(h1['pos'] / UNIT + 1e-6)): g.append(hn)
                    else: break
            if len(g) >= 2:
                up = sum(dnum(h['p']) for h in g) / len(g) < BOTTOM[h1['st']] + 4; ym = h1['stop'] + 2 * S
                semi = any(h['d'] == .25 for h in g); ex_ = 0.85 * S if semi else 0
                if up: e = min(min(h['y'] for h in g) - 3.0 * S - ex_, ym)
                else: e = max(max(h['y'] for h in g) + 3.0 * S + ex_, ym)
                xs = [h['x'] + rx - .25 if up else h['x'] - rx + .25 for h in g]
                ylow.append(e + S * 0.5)
                for h, sx_ in zip(g, xs): o += f'<line x1="{sx_}" x2="{sx_}" y1="{h["y"]}" y2="{e}" stroke="{N}" stroke-width="0.32"/>'
                o += f'<line x1="{xs[0] - 0.16}" x2="{xs[-1] + 0.16}" y1="{e}" y2="{e}" stroke="{N}" stroke-width="{S * 0.5}"/>'
                e2 = e + (0.85 * S if up else -0.85 * S)
                for m in range(len(g) - 1):   # the second beam joins neighbouring semiquavers
                    if g[m]['d'] == .25 and g[m + 1]['d'] == .25:
                        o += f'<line x1="{xs[m] - 0.16}" x2="{xs[m + 1] + 0.16}" y1="{e2}" y2="{e2}" stroke="{N}" stroke-width="{S * 0.5}"/>'
                for m in range(1, len(g)):   # a semiquaver after a dotted quaver: a short second beam pointing back
                    if g[m]['d'] == .25 and g[m - 1]['d'] != .25 and (m + 1 >= len(g) or g[m + 1]['d'] != .25):
                        o += f'<line x1="{xs[m] - 0.4 * (xs[m] - xs[m - 1])}" x2="{xs[m] + 0.16}" y1="{e2}" y2="{e2}" stroke="{N}" stroke-width="{S * 0.5}"/>'
                if len(g) == 3 and all(abs(h['d'] - 1 / 3) < 1e-6 for h in g):   # the triplet's 3, on the beam side
                    ty = e - 1.6 if up else e + 4.6
                    o += f'<text x="{(xs[0] + xs[-1]) / 2}" y="{ty}" text-anchor="middle" font-family="PF" font-style="italic" font-weight="700" font-size="4.2" fill="{N}">3</text>'
                    (tops.append(top - (ty - 4.5)) if up else ylow.append(ty + 1))
                k += len(g); continue
            if h1['d'] < 4:
                sx = h1['x'] + rx - .25 if h1['up'] else h1['x'] - rx + .25; ym = h1['stop'] + 2 * S
                L_ = (3.5 if h1['up'] else 4.2) if h1['d'] == .5 else 3.0   # a flag needs a longer stem; a down flag a little more, to clear the head
                e = min(h1['y'] - L_ * S, ym) if h1['up'] else max(h1['y'] + L_ * S, ym)
                ylow.append(e)
                o += f'<line x1="{sx}" x2="{sx}" y1="{h1["y"]}" y2="{e}" stroke="{N}" stroke-width="0.32"/>'
                if h1['d'] == .5:   # a single quaver: its flag
                    o += (f'<path transform="translate({sx - .15},{e})" d="M0,0 L0.35,0 C0.4,2.2 2.8,3.4 4.0,5.4 C5.4,7.7 5.0,10.8 3.0,13.8 C2.9,14.0 2.6,13.9 2.7,13.7 C4.2,11.0 4.1,8.8 2.9,7.4 C2.0,6.4 0.8,5.8 0,4.6 Z" fill="{N}"/>' if h1['up'] else
                          f'<path transform="translate({sx - .15},{e}) scale(1.1,-1.25)" d="M0,0 L0.35,0 C0.6,2.6 2.4,3.8 3.4,5.4 C4.4,7.0 4.5,9.2 4.0,11.4 C3.95,11.6 3.7,11.6 3.72,11.4 C4.0,9.4 3.7,8.0 2.8,7.0 C1.9,6.0 0.7,5.4 0,4.2 Z" fill="{N}"/>')   # a classic engraved flag
            k += 1
        last = bi == len(bars) - 1 and final
        xb = bx + bw - (2.0 if last else 0)
        o += f'<line x1="{xb}" x2="{xb}" y1="{ylo}" y2="{yhi}" stroke="{N}" stroke-width="0.32"/>'
        if last: o += f'<line x1="{W - 0.6}" x2="{W - 0.6}" y1="{ylo}" y2="{yhi}" stroke="{N}" stroke-width="1.2"/>'
    for a_, b_ in zip(allh, allh[1:]):   # ties: a curve from note to note, away from the stems
        if a_['tie']:
            sg_ = 1 if a_['up'] else -1; yy = a_['y'] + 3.3 * sg_; bend = 2.6 * sg_   # clear of the heads, away from the stems
            x1_, x2_ = a_['x'] + 0.8, b_['x'] - 0.8; mx_ = (x1_ + x2_) / 2
            o += f'<path d="M{x1_},{yy} Q{mx_},{yy + bend} {x2_},{yy} Q{mx_},{yy + bend * 0.62} {x1_},{yy} Z" fill="{N}"/>'   # an engraved tie: thin ends, thick middle
    by = max(by, max(ylow) + 2.0); h = by + bh + 1.5
    xs_ = [b_[0] for b_ in boxes]   # a box never runs into its neighbour: at most the gap to the nearest head, less 1.4 mm
    for k_, (x, bw_, t) in enumerate(boxes):
        gap = min([abs(x - xs_[m]) for m in (k_ - 1, k_ + 1) if 0 <= m < len(xs_)] + [99])
        o += box(x, by, h=bh, w=min(bw_, gap - 1.4), txt=t, hand=True)
    if done:   # the first note a sign changes is coloured in, as the example
        for h_, c_ in zip(allh, changed(bars, key)):
            if c_:
                o = f'<ellipse cx="{h_["x"]}" cy="{h_["y"]}" rx="5.6" ry="4.4" fill="{C}" fill-opacity="0.4"/>' + o   # under the note, like a highlighter
                break
    return svg(W, h, o), h

def read_play(wk, rng, ans, key, kick, nlines_default=3, title=''):
    w = wk['w']; mode = wk['cl']; nl = rows_for(key, 2 if mode == G else nlines_default, 1)
    prev = [q for v in M.LINES.values() for q in v]
    out = []; body = ''
    ks = wk.get('key', {})
    what = 'note on or beyond a ledger line'
    for i in range(nl):
        ts = wk['ts'][i % len(wk['ts'])]
        bars, p = make_line(wk, rng, 4, ts, prev + out, i)
        ns = [el[0] for bar in bars for el in bar if el[0] != 'r']
        nr_ = ring_count(wk, bars)
        out.append(dict(ts=ts, bars=bars, notes=ns, skips=nr_, pos=[p[0]] + [list(x) for x in p[1:]]))
        fig = rline(bars, ts, mode, wk, done=(i == 0), bh=8.5, hpos=p)[0]
        beats = int(ts.split('/')[0]); half = any(el[1] in (.5, 1.5) for bar in bars for el in bar); semi = any(el[1] == .25 for bar in bars for el in bar)
        trip = any(abs(el[1] - 1 / 3) < 1e-6 for bar in bars for el in bar)
        if ts == '6/8': cnt = '1 + a 2 + a'
        elif trip: cnt = ' '.join(f'{k} + a' for k in range(1, beats + 1))
        elif semi: cnt = ' '.join(f'{k} e + a' for k in range(1, beats + 1))
        else: cnt = (' + '.join(str(k) for k in range(1, beats + 1)) + ' +') if half else ' '.join(str(k) for k in range(1, beats + 1))
        hp = f' <b>Hands:</b> {pos_text(p)}.'
        ll = [name(k + '4') for k in list(ks) + ([wk['sev'][0]] if wk['sev'] and wk['sev'][0] not in ks else [])]; lets = ll[0] if len(ll) == 1 else (', '.join(ll[:-1]) + ' and ' + ll[-1]) if ll else ''   # Book 7: the raised 7th too
        why = 'the key signature or a sign in the bar changes them' if ks else 'a sign in the bar changes it'
        if wk.get('mel'): ll = [name(c + '4') for c in wk['mel']]; lets = ' and '.join(ll); why = 'one that steps up to the next note is raised, one that steps down follows the key signature'
        how = (f'<b>1. Find them first.</b> Colour in every {lets}, high or low: {why}. There {"is" if nr_ == 1 else "are"} {nr_}. '
               f'<b>2.</b> Clap the rhythm and count {cnt} in every bar. <b>3.</b> Write the names in the boxes. <b>4.</b> Play it slowly, eyes on the page. The first name and colour are done.' if i == 0 else
               f'Colour in every {lets} (there {"is" if nr_ == 1 else "are"} {nr_}), clap and count {cnt}, write the names, play.') + hp
        body += '<div class="grow"></div>' if i else ''
        body += act(i + 1, f'Line {i + 1} · {ts} time', how, fig, 2 if i == 0 else 3)
    M.LINES[w] = M.LINES.get(w, []) + out; ans['lines'] = [dict(ts=o_['ts'], notes=o_['notes'], skips=o_['skips']) for o_ in out]
    return body

# ---------- How far? ----------
def pair_pool(wk, st):   # notes without a sign of their own (the key signature's are fine): an interval drawn needs no sign
    return [p for p in wk['pool'] if not gen.shown_acc(p) and (wk['cl'] != G or (st == T and dnum(p) >= 28) or (st == B and dnum(p) <= 28))]
def boxes_page(wk, pairs, label, title, how, answers):
    cols = 2 if len(gen.KEYSIG) >= 1 else 3; cw = (W - 4 * (cols - 1)) / cols   # Book 5: two and three sharps or flats need wider boxes
    geo = [room(st, [p, q]) for st, p, q in pairs]
    A_ = max(max(a for a, b in geo), 9.0) + (2.5 if any(gen.shown_acc(x) for _, p, q in pairs for x in (p, q)) else 0); B_ = max(max(b for a, b in geo), 6.0); bh = A_ + 4 * S + B_ + 13; o = ''
    kx = book.KX()
    for i, (st, p, q) in enumerate(pairs):
        x0 = (i % cols) * (cw + 4); y0 = (i // cols) * (bh + 4); top = y0 + A_
        o += f'<rect x="{x0}" y="{y0}" width="{cw}" height="{bh}" rx="2" fill="#fff" stroke="{PALE}" stroke-width="0.4"/>'
        o += f'<text x="{x0 + 2.5}" y="{y0 + 4.5}" font-family="AH" font-weight="700" font-size="3.6" fill="{C}">{i + 1}</text>'
        o += mini_staff(x0, cw, top, st)
        for x, nn in ((x0 + 27 + kx + (6.2 if gen.shown_acc(p) else 0), p), (max(x0 + cw - 12, x0 + 27 + kx + 16), q)): o += ledger_svg(nn, st, x, top) + head(x, ypos(nn, st, top))
        o += box(x0 + cw / 2, y0 + bh - 11.5, w=24, h=9.5, txt=(answers[0] if i == 0 else ''), hand=True)
    rows = (len(pairs) + cols - 1) // cols
    return act(label, title, how, svg(W, rows * (bh + 4) - 3, o), 2)
def pairs_page_act(wk, rng, ans, n, label=1):
    if wk.get('tsem'): return tsem_act(wk, rng, ans, label)
    mx = wk['ivmax'] - 1; pairs = []; gs = []
    NP = 4 if len(gen.KEYSIG) >= 1 else 6
    gaps = [mx] + rng.sample(list(range(1, mx)), NP - 1); rng.shuffle(gaps)   # the widest once, the others varied
    dirs = ([1, -1] * 3)[:NP]; rng.shuffle(dirs)
    for i, (g, s) in enumerate(zip(gaps, dirs)):
        st = wk['cl'] if wk['cl'] != G else (T if i % 2 == 0 else B)
        pp = pair_pool(wk, st); c = [p for p in pp if any(dnum(q) - dnum(p) == g * s for q in pp)]
        p = rng.choice(c); q = next(q for q in pp if dnum(q) - dnum(p) == g * s); pairs.append((st, p, q)); gs.append(NUM[g])
    ans.setdefault('ivs', []).append(gs)
    return boxes_page(wk, pairs, label, 'Which interval?', 'Count the first note as 1, then every line and space, ledger lines too, up or down to the second note. Write ' + ', '.join(NUM[g] for g in range(1, mx)) + f' or {NUM[mx]}. The first is done.', gs)
def tsem_act(wk, rng, ans, label=1):
    """Two notes a step apart in each box: write T (tone) or S (semitone). Signs and the key signature count."""
    pairs = []; res = []; want = ['T', 'S', 'T', 'S', 'S', 'T']; rng.shuffle(want)
    sts = [wk['cl']] * 6 if wk['cl'] != G else [T, B] * 3
    for st, kind in zip(sts, want):
        pp = [p for p in wk['pool'] if gen.sign(p) != 'n' and (wk['cl'] != G or (st == T and dnum(p) >= 28) or (st == B and dnum(p) <= 28))]
        c = [(p, q) for p in pp for q in pp if abs(dnum(q) - dnum(p)) == 1 and abs(midi(q) - midi(p)) == (2 if kind == 'T' else 1)
             and not any(x[1:] == (p, q) for x in pairs)]
        p, q = rng.choice(c); pairs.append((st, p, q)); res.append(kind)
    ans.setdefault('tsem', []).append(res)
    how = ('Two notes next to each other. Find them on the keyboard: one key in between is a tone, write T; the very next key is a semitone, write S.' +
           (' Remember the key signature.' if gen.KEYSIG else '') + ' The first is done.')
    return boxes_page(wk, pairs, label, 'Tone or semitone?', how, res)
def draw_second(wk, rng, ans, rows=2, label=2):
    mx = wk['ivmax'] - 1
    rows = 1   # Book 4: wide intervals with ledger lines; two rows do not fit
    st_rows = ([wk['cl']] * rows) if wk['cl'] != G else [T, B][:rows]
    figs = ''; res_all = []
    for r, st in enumerate(st_rows):
        pool = pair_pool(wk, st); items = []; NI = 5 if len(gen.KEYSIG) >= 5 else 6   # five or six signs: five bars, room for both notes
        kinds = [(g, s) for g in range(1, mx + 1) for s in (1, -1)] * 2; rng.shuffle(kinds)
        for g, s in kinds:
            cands = [p for p in pool if any(dnum(q) - dnum(p) == g * s for q in pool) and not (items and items[-1][0] == p)]
            if not cands: continue
            p = rng.choice(cands); items.append((p, g, s))
            if len(items) == NI: break
        res = [next(q for q in pool if dnum(q) - dnum(p) == g * s) for p, g, s in items]; res_all.append(res)
        aa, bb = room(st, [p for p, g, s in items] + res); top = aa; x0 = max(gen.CLW, 4.5 + gen.ks_end()); step = (W - x0) / NI;   # six signs: bar 1 starts after them, not under them
        h = aa + 4 * S + bb + 8.5
        o = staff_lines(0, W, top) + clef(st, 1.5, top)
        for i, (p, g, s) in enumerate(items):
            xl = x0 + step * i; xa = xl + step * .28; xb = xl + step * .7   # wide key signatures leave narrow bars: notes further apart
            o += f'<line x1="{xl + step - .2}" x2="{xl + step - .2}" y1="{top}" y2="{top + 4 * S}" stroke="{N}" stroke-width="0.3"/>'
            o += ledger_svg(p, st, xa, top) + head(xa, ypos(p, st, top))
            if r == i == 0: o += ledger_svg(res[0], st, xb, top, col=C) + head(xb, ypos(res[0], st, top), col=C)
            o += f'<text x="{xl + step / 2}" y="{top + 4 * S + bb + 6}" text-anchor="middle" font-family="AH" font-weight="700" font-size="{3.7 if len(gen.KEYSIG) >= 2 else 4.4}" fill="{N}">{NUM[g]} {"up" if s > 0 else "down"}</text>'
        figs += svg(W, h, o)
    ans['second'] = res_all
    how = 'Read the interval under the bar. Count the first note as 1 and draw the second note.' + (' The key signature does the rest.' if gen.KEYSIG else '') + ' The first is done.'
    if wk['cl'] == G: how += ' Top row: treble staff. Bottom row: bass staff.'
    return sact(label, 'Draw the second note', how, figs, 2)

def KH(): return (' The key signature counts: ' + ', '.join(f'every {name(k + "4")} is {name(k + v + "4")}' for k, v in gen.KEYSIG.items()) + '.') if gen.KEYSIG else ''
_filler = book.filler
def filler(wk, rng, ans, label, say=False):   # one row of names on the fuller staff; in a key it starts with a note the key signature changes
    if say:
        h = _filler(wk, rng, ans, label, say); ans['fill'].pop()
        if not ans['fill']: del ans['fill']
        return h
    pool = wk['pool']; tr = [p for p in pool if dnum(p) >= 28]; bs = [p for p in pool if dnum(p) <= 28]
    st = T if len(tr) >= len(bs) else B; pp = tr if st == T else bs
    r = M.seq(pp, 10, rng, first=next((q for q in pp if q[0] in gen.KEYSIG), None)); ans.setdefault('fill', []).append(r)
    return sact(label, 'Name them on one staff', 'Write the name of each note.' + KH() + ' The first is done.', M.note_row(st, r, 'name', True, pad_pitches=pp)[0], 1)
book.filler = filler; M.filler = filler
M.read_play = read_play; M.pairs_page_act = pairs_page_act; M.draw_second = draw_second

# Write them: a note off the staff gets an arrow under its name (up or down) and its number of ledger lines,
# so every name has one place (the reviewer's blocker; Books 1-3 had no notes this far out).
gen.CUE = True
def cue_svg(p, clef_, xc, y):
    n = len(gen.ledgers(p, clef_)); d = dnum(p); b0 = gen.BOTTOM[clef_]
    if not (d > b0 + 8 or d < b0): return ''
    up = d > b0 + 8; x = xc - (2.4 if n else 0); y0, y1 = y + 0.3, y + 3.5
    if up: ar = f'<path d="M{x},{y1} V{y0 + 0.4} M{x - 1.1},{y0 + 1.5} L{x},{y0 + 0.2} L{x + 1.1},{y0 + 1.5}" stroke="{C}" stroke-width="0.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    else: ar = f'<path d="M{x},{y0} V{y1 - 0.4} M{x - 1.1},{y1 - 1.5} L{x},{y1 - 0.2} L{x + 1.1},{y1 - 1.5}" stroke="{C}" stroke-width="0.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return ar + (f'<text x="{x + 1.8}" y="{y1}" font-family="AH" font-weight="700" font-size="3.8" fill="{C}">{n}</text>' if n else '')
gen.cue_svg = cue_svg
def cue_txt(p, clef_):
    n = len(gen.ledgers(p, clef_)); d = dnum(p); b0 = gen.BOTTOM[clef_]
    if not (d > b0 + 8 or d < b0): return ''
    return f'<span style="color:#e4572e;font-size:7pt;letter-spacing:0">{"\u2191" if d > b0 + 8 else "\u2193"}{n or ""}</span>'
M.cue_txt = cue_txt

def patch(fn, reps):
    src = inspect.getsource(fn)
    for a, b in reps:
        assert src.count(a) >= 1, (fn.__name__, a[:50]); src = src.replace(a, b)
    exec(src, M.__dict__)
P4T = "{6: '2nds to 6ths', 7: '2nds to 7ths', 8: '2nds to octaves'}[wk['ivmax']]"
M.KH = KH
patch(M.week_pages, [
    ("per = 10", "per = 8 if gen.SEP else 10"),   # a signed note and its sign stay inside their cell
    ("'Write the name of each note in the box under it. The first is done.'", "'Write the name of each note in the box under it.' + KH() + ' The first is done.'"),
    ("'Write the name of each note. The first is done.'", "'Write the name of each note.' + KH() + ' The first is done.'"),
    ("rr = [seq(pp, 10, rng) for _ in range(2)]", "rr = [seq(pp, 10, rng, first=next((q for q in pp if q[0] in gen.KEYSIG), None)) for _ in range(2)]"),
    ("for i, p in enumerate(new))", "for i, p in enumerate(new * (2 if len(new) == 1 and not wk.get('onerow') else 1)))"),
    ("    if wk.get('ivnew'):\n        body = f'<div class=\"card\" style=\"margin:1mm 0 1mm;font-size:10.5pt\"><b style=\"color:{C}\">New words this week.</b> A step is a 2nd. A skip is a 3rd. Count the first note as 1: {name(\"F3\")} {name(\"G3\")} is 1 2, a 2nd; {name(\"F3\")} {name(\"G3\")} {name(\"A3\")} is 1 2 3, so {name(\"F3\")} up to {name(\"A3\")} is a 3rd.</div>' + body\n",
     "    if wk.get('ivcard'):\n        body = f'<div class=\"card\" style=\"margin:1mm 0 1mm;font-size:10.5pt\"><b style=\"color:{C}\">Good to know.</b> {fill(wk[\"ivcard\"])}</div>' + body\n"),
    ("    ttl = 'Steps and skips' if wk['iv'] == 'ss' else '2nds and 3rds'", "    ttl = " + P4T),
    ("        page(key, rhR, kick('How far?'), '2nds and 3rds', None, body)", "        page(key, rhR, kick('How far?'), " + P4T + ", None, body)"),
    ("    rem = {1: 'A crotchet lasts one beat; a minim lasts two.', 2: 'A semibreve lasts four beats: a whole bar of 4/4.', 3: 'A crotchet rest is one beat of silence: count it, do not play it.',\n           8: 'In 3/4 time each bar has three beats: count 1 2 3.'}.get(w, 'You have not heard this line before, so let the notes tell you.')",
     "    rem = fill(wk.get('read') or 'You have not heard this line before, so let the notes tell you.')"),
    ("mt = 'Meet the notes again' if not grand or w > 7 else 'Meet the grand staff'", "mt = 'Meet the notes again'"),
    ("    write_how = ('Draw a note above each name. A small clef in the box tells you which staff.' if grand else 'Draw a note on the staff above each name.')",
     "    write_how = 'Draw a note on the staff above each name. An arrow under a name: draw it above (\u2191) or below (\u2193) the staff, with as many ledger lines as the number says. No arrow: on the staff.' + (' The key signature makes the sharp or flat for you: draw just the note.' if gen.KEYSIG else '')"),
])
patch(M.cover, [("Book 1 · {fill(META[\"sub\"])}", "Book 8 · {fill(META[\"sub\"])}")])
patch(M.howto, [
    ("In a review week, find the keys and name a row.", "From week 7 there are no new notes: find the keys and name a row."),
    ("three light pages each and no new notes.", "three light pages each (name and write, how far?, read and play) and no new notes."),
    ("('Page 4', 'How far? Steps and skips, later called 2nds and 3rds: circle them, then draw the second note.')", "('Page 4', 'How far? Intervals up to the octave; draw the second note.')"),
    ("Clap it, find the skips, name it, play it.", "Colour in the notes the key signature or a sign changes (weeks 7 to 10: every 6th and 7th), clap it, name it, play it in the hand position shown."),
])
patch(M.certificate, [
    ("Book 1 done", "Book 8 done"),
    ("can read and write every note from {name(\"F3\")} below middle {name(\"C4\")} to {name(\"G4\")} above it, on both staves, '\n            f'tell a 2nd from a 3rd, and read a new line in crotchets, minims and semibreves.",
     "can read and write notes in F\u266f, C\u266f, G\u266f, F, B\u266d and E\u266d minor, '\n            f'and read the melodic minor."),
    ("'The end of Book 1'", "'The end of Book 8'"),
])
patch(M.answers, [
    ("            nm = ' '.join(lab(p, GR[0], (st[i][j] if st and i < len(st) and j < len(st[i]) else None)) for j, p in enumerate(r))",
     "            nm = ' '.join(lab(p, GR[0], (st[i][j] if st and i < len(st) and j < len(st[i]) else None)) + (cue_txt(p, st[i][j]) if (lbl.startswith('Write') and st) else '') for j, p in enumerate(r))"),
    ("        if 'stepskip' in a:\n", "        if 'ivs' in a:\n            for ss in a['ivs']: t += f'<p style=\"margin:.6mm 0;font-size:9pt\"><b>Which interval?</b> &nbsp; ' + ' · '.join(f\"{i + 1} {k}\" for i, k in enumerate(ss)) + '</p>'\n"
     "        if 'tsem' in a:\n            for ss in a['tsem']: t += f'<p style=\"margin:.6mm 0;font-size:9pt\"><b>Tone or semitone?</b> &nbsp; ' + ' · '.join(f\"{i + 1} {k}\" for i, k in enumerate(ss)) + '</p>'\n        if 'stepskip' in a:\n"),
    ("({\"skips\" if wk[\"iv\"] == \"ss\" else \"3rds\"}: {l_[\"skips\"]})", "(coloured: {l_[\"skips\"]})"),
])
patch(M.build, [("Note Writer Book 1 |", "Note Writer Book 8 |")])
if __name__ == '__main__':
    print('pages', M.build())
