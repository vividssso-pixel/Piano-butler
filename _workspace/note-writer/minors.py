# Books 10 to 15: the twelve minor keys, two a book, at the pace of the major keys. Each minor key uses the key signature
# of its relative major; the tunes are the familiar ones in the minor ("darker"); the raised 7th of the harmonic minor
# appears in the drills as an accidental where it is a black key or a natural sign.
from books import BOOKS, T, B, G, hot, ode, twinkle, auclair, mary, nat
from keys import SH, FL, kp, nm, wk, deg, L

# minor key: (tonic, relative major, signature, raised 7th or None)
MINOR = {
    'A': ('A', 'C', {}, 'G#'), 'E': ('E', 'G', SH(1), 'D#'), 'D': ('D', 'F', FL(1), 'C#'), 'B': ('B', 'D', SH(2), 'A#'),
    'G': ('G', 'B♭', FL(2), 'F#'), 'F#': ('F#', 'A', SH(3), None), 'C': ('C', 'E♭', FL(3), 'Bn'), 'C#': ('C#', 'E', SH(4), None),
    'F': ('F', 'A♭', FL(4), 'En'), 'G#': ('G#', 'B', SH(5), None), 'Bb': ('Bb', 'D♭', FL(5), 'An'), 'Eb': ('Eb', 'G♭', FL(6), 'Dn'),
}
def kname(t): return t[0] + {'#': '♯', 'b': '♭'}.get(t[1:2], '')
def sigtext(key):
    if not key: return 'no sharps or flats'
    sg = '♯' if '#' in key.values() else '♭'
    return ', '.join('{' + k + '}' + sg for k in key)
def octave_for(t, staff):   # tonic octave: treble round middle C to B4; bass G2 to F3
    return ('4' if t[0] in 'CDEFGAB' else '4') if staff == T else ('3' if t[0] in 'CDEF' else '2')
def pool(key, tonic, lo_steps, hi_steps, r7):
    li = L.index(tonic[0]); o = int(tonic[-1]); d0 = o * 7 + li - lo_steps; d1 = o * 7 + li + hi_steps
    lo = L[d0 % 7] + str(d0 // 7); hi = L[d1 % 7] + str(d1 // 7)
    p = kp(key, lo, hi)
    if r7:   # the raised 7th, in every octave of the range
        p = list(p) + [r7 + q[-1] for q in p if q[0] == r7[0]]
    return p
TUNES = ['twinkle', 'ode', 'hot', 'mary', 'auclair']
def tune_for(kind, key, tonic, staff, where=''):
    d = deg(key, tonic, 6)
    nmk = kname(tonic[:-1])
    t = {'twinkle': ('Twinkle, Twinkle', twinkle(*d)), 'ode': ('Ode to Joy', ode(*d[:5])), 'hot': ('Hot Cross Buns', hot(d[2], d[1], d[0])),
         'mary': ('Mary had a little lamb', mary(d[0], d[1], d[2], d[4])), 'auclair': ('Au clair de la lune', auclair(d[0], d[1], d[2]))}[kind]
    title = f'{t[0]}, darker, in {nmk} minor' + (f', {where}' if where else '') + (' (Beethoven)' if kind == 'ode' else '')
    return (title, staff, '4/4', t[1]), d
def fingers(d, staff, kind):
    used = {'twinkle': 6, 'ode': 5, 'hot': 3, 'mary': 5, 'auclair': 3}[kind]
    if kind == 'twinkle':
        if staff == T: return None, f'{nm(d[0])} = 1, {nm(d[4])} = 4, {nm(d[5])} = 5, then {nm(d[3])} = 4, {nm(d[2])} = 3, {nm(d[1])} = 2'
        return None, f'left hand {nm(d[0])} = 5, {nm(d[1])} = 4, {nm(d[2])} = 3, {nm(d[3])} = 2, {nm(d[4])} = 1; for {nm(d[5])}, stretch the thumb up one key'
    notes = [d[i] for i in ((0, 1, 2) if used == 3 else (0, 1, 2, 4) if kind == 'mary' else range(5))]
    if staff == T: return {p: [0, 1, 2, 3, 4].index(d.index(p)) + 1 for p in notes}, None
    return {p: 5 - d.index(p) for p in notes}, None
def both_minor(w, t, key, r7, kind, remember):
    hi_t = t + '4'; lo_t = t + ('3' if t[0] in 'CDEF' else '2')
    d_hi = deg(key, hi_t, 5); d_lo = deg(key, lo_t, 5)
    if kind == 'auclair': bars = auclair(*d_hi[:3]) + auclair(*d_lo[:3]); used = 3
    elif kind == 'hot': bars = hot(d_hi[2], d_hi[1], d_hi[0]) + hot(d_lo[2], d_lo[1], d_lo[0]); used = 3
    elif kind == 'mary': bars = mary(d_hi[0], d_hi[1], d_hi[2], d_hi[4])[:4] + mary(d_lo[0], d_lo[1], d_lo[2], d_lo[4])[4:]; used = 5
    else: bars = ode(*d_hi) + ode(*d_lo); used = 5
    rh = ', '.join(f'{nm(p)} = {i + 1}' for i, p in enumerate(d_hi[:used]))
    lh = ', '.join(f'{nm(p)} = {5 - i}' for i, p in enumerate(d_lo[:used]))
    names = {'auclair': 'Au clair de la lune', 'hot': 'Hot Cross Buns', 'mary': 'Mary had a little lamb', 'ode': 'Ode to Joy'}
    li = L.index(t[0]); dlo = int(lo_t[-1]) * 7 + li; dhi = 4 * 7 + li + 4
    p = pool(key, lo_t, 1, dhi - dlo + 1, r7)
    return wk(w, G, key, p, f'Both staves in {kname(t)} minor', remember,
              (f'{names[kind]}, darker, in {kname(t)} minor, high and low' + (' (Beethoven)' if kind == 'ode' else ''), G, '4/4', bars),
              f'right hand from {nm(d_hi[0])}, then the left hand from low {nm(d_lo[0])}', ftext=f'right hand {rh}; left hand {lh}', sep=bool(r7))
def single(w, t, key, r7, staff, kind, title, remember, where=''):
    o = octave_for(t, staff); tonic = t + o
    tn, d = tune_for(kind, key, tonic, staff, where)
    fg, ft = fingers(d, staff, kind)
    p = pool(key, tonic, 2 if staff == T else 1, 6 if staff == T else 7, r7)
    hand = (f'right hand, thumb on {nm(tonic)}' if staff == T else f'left hand, little finger on {nm(tonic)}')
    return wk(w, staff, key, p, title, remember, tn, hand, fingers=fg, ftext=ft, sep=bool(r7))
def r7text(r7, t):
    if not r7: return ''
    s = {'#': '♯', 'n': '♮'}[r7[1]]
    return f' In the harmonic minor its seventh note is raised: {{{r7[0]}}}{s}.'
def major_of(rel, key, staff, w, t):   # the relative major, for comparison
    rl = rel.replace('♭', 'b').replace('♯', '#')
    o = '4' if staff == T else ('3' if rl[0] in 'CDEF' else '2'); tonic = rl + o
    d = deg(key, tonic, 6)
    kind = 'auclair'
    tn = ((f'Hot Cross Buns, in {rel} major', staff, '4/4', hot(d[2], d[1], d[0])) if staff == T else (f'Au clair de la lune, in {rel} major', staff, '4/4', auclair(d[0], d[1], d[2])))
    fg = {d[0]: 1, d[1]: 2, d[2]: 3} if staff == T else {d[0]: 5, d[1]: 4, d[2]: 3}
    p = pool(key, tonic, 2 if staff == T else 1, 6 if staff == T else 7, None)
    hand = f'right hand, thumb on {nm(tonic)}' if staff == T else f'left hand, little finger on {nm(tonic)}'
    return wk(w, staff, key, p, f'{rel} major and {kname(t)} minor: one key signature',
              f'{rel} major and {kname(t)} minor share a key signature ({sigtext(key)}). The same notes, a different home note: {nm(tonic)} here, {{{t[0]}}}' + {'#': '♯', 'b': '♭'}.get(t[1:2], '') + ' in the minor.',
              tn, hand, fingers=fg)

PLAN = [(10, 'A', 'E'), (11, 'D', 'B'), (12, 'G', 'F#'), (13, 'C', 'C#'), (14, 'F', 'G#'), (15, 'Bb', 'Eb')]
done = []
for n, k1, k2 in PLAN:
    t1, r1, s1, x1 = MINOR[k1]; t2, r2, s2, x2 = MINOR[k2]
    a, b_ = kname(t1), kname(t2)
    rot = TUNES[(n - 10):] + TUNES[:(n - 10)]
    weeks = [
        single(1, t1, s1, x1, T, rot[0], f'{a} minor', f'{a} minor has the same key signature as {r1} major: {sigtext(s1)}. Its home note is {{{t1[0]}}}' + {'#': '♯', 'b': '♭'}.get(t1[1:2], '') + '.' + r7text(x1, t1)),
        single(2, t2, s2, x2, T, rot[1], f'{b_} minor', f'{b_} minor has the same key signature as {r2} major: {sigtext(s2)}. Its home note is {{{t2[0]}}}' + {'#': '♯', 'b': '♭'}.get(t2[1:2], '') + '.' + r7text(x2, t2)),
        single(3, t1, s1, x1, B, rot[2], f'Bass clef in {a} minor', f'On the bass staff {a} minor has the same key signature: {sigtext(s1)}.' + r7text(x1, t1), 'low'),
        single(4, t2, s2, x2, B, rot[3], f'Bass clef in {b_} minor', f'On the bass staff {b_} minor has the same key signature: {sigtext(s2)}.' + r7text(x2, t2), 'low'),
        major_of(r1, s1, T, 5, t1),
        major_of(r2, s2, B, 6, t2),
        both_minor(7, t1, s1, x1, ['hot', 'mary', 'ode', 'auclair'][n % 4], f'The key signature is on both staves. In {a} minor the raised seventh is written each time, as an accidental.' if x1 else 'The key signature is on both staves, at the start of every line.'),
        both_minor(8, t2, s2, x2, ['mary', 'ode', 'auclair', 'hot'][n % 4], f'The key signature is on both staves. In {b_} minor the raised seventh is written each time, as an accidental.' if x2 else 'The key signature is on both staves, at the start of every line.'),
    ]
    prev = done[-1] if done else (t1, s1, x1)
    pt, ps, px = prev
    weeks.append(single(9, pt, ps, px, B, rot[4], f'{kname(pt)} minor again', f'{kname(pt)} minor: {sigtext(ps)}, home note {{{pt[0]}}}' + {'#': '♯', 'b': '♭'}.get(pt[1:2], '') + '.' + r7text(px, pt), 'again'))
    done += [(t1, s1, x1), (t2, s2, x2)]
    BOOKS[n] = dict(sub=f'{a} and {b_} minor', blurb=f'Two minor keys, {a} and {b_} minor: the key signature of their relative majors, the familiar tunes a little darker, and the raised seventh of the harmonic minor.',
                    cert=f'read and write in {a} and {b_} minor, and in every key before them', kb=('C2', 'B5'), weeks=weeks)
