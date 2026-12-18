# Books 4 to 9: the twelve major keys spread over the series, two new keys a book, the rest of each book reviewing
# the keys before them (on the other staff, with ledger lines, on both staves). Book 4 opens with sharps, flats and naturals.
from books import BOOKS, T, B, G, hot, ode, twinkle, auclair, mary, nat

L = 'CDEFGAB'
def SH(n): return {k: '#' for k in 'FCGDAEB'[:n]}
def FL(n): return {k: 'b' for k in 'BEADGCF'[:n]}
def kp(key, lo, hi):   # the key's notes from lo to hi (lo, hi: letter + octave; a sign on them is ignored)
    lo, hi = lo[0] + lo[-1], hi[0] + hi[-1]
    return [p[0] + {'#': '#', 'b': 'b'}.get(key.get(p[0], ''), '') + p[-1] for p in nat(lo, hi)]
def nm(p): return '{' + p[0] + '}' + {'#': '♯', 'b': '♭'}.get(p[1] if len(p) == 3 else '', '')
def wk(w, cl, key, pool, title, remember, tune, hand, fingers=None, ftext=None, **kw):
    return dict(w=w, cl=cl, key=key, pool=pool, new=[], review=True, title=title, remember=remember, tune=tune, hand=hand,
                fingers=fingers, ftext=ftext, game='odd', **kw)
def deg(key, tonic, n=5):   # the first n notes of the major scale from tonic, in this key
    out = []; li = L.index(tonic[0]); octv = int(tonic[-1])
    for i in range(n):
        l_ = L[(li + i) % 7]; o_ = octv + (li + i) // 7
        out.append(l_ + {'#': '#', 'b': 'b'}.get(key.get(l_, ''), '') + str(o_))
    return out
TUNES = {'auclair': 'Au clair de la lune', 'hot': 'Hot Cross Buns', 'mary': 'Mary had a little lamb', 'ode': 'Ode to Joy'}
def both(w, keyname, key, tonic_hi, tonic_lo, lo, hi, tune, remember):
    """both staves: the tune high in the right hand, then low in the left (Mary: its first half high, its second half low)"""
    h = deg(key, tonic_hi); l = deg(key, tonic_lo)
    if tune == 'auclair': bars = auclair(h[0], h[1], h[2]) + auclair(l[0], l[1], l[2]); used = 3
    elif tune == 'hot': bars = hot(h[2], h[1], h[0]) + hot(l[2], l[1], l[0]); used = 3
    elif tune == 'mary': bars = mary(h[0], h[1], h[2], h[4])[:4] + mary(l[0], l[1], l[2], l[4])[4:]; used = 5
    else: bars = ode(*h) + ode(*l); used = 5
    rh = ', '.join(f'{nm(p)} = {i + 1}' for i, p in enumerate(h[:used]) if used == 5 or i < 3)
    lh = ', '.join(f'{nm(p)} = {5 - i}' for i, p in enumerate(l[:used]))
    title = f"{TUNES[tune]}, in {keyname.split()[0]}, high and low" + (' (Beethoven)' if tune == 'ode' else '')
    return wk(w, G, key, kp(key, lo, hi), f'Both staves in {keyname}', remember, (title, G, '4/4', bars),
              f'right hand from {nm(h[0])}, then the left hand from low {nm(l[0])}', ftext=f'right hand {rh}; left hand {lh}')
def tw_ft(do, re, mi, fa, so, la):
    return f'{nm(do)} = 1, {nm(so)} = 4, {nm(la)} = 5, then {nm(fa)} = 4, {nm(mi)} = 3, {nm(re)} = 2'

old4 = BOOKS[4]['weeks']; old5 = BOOKS[5]['weeks']; old6 = BOOKS[6]['weeks']
def renum(d, w): d = dict(d); d['w'] = w; return d

BOOKS[4] = dict(sub='Sharps and flats', blurb='The black keys on the page: sharps, flats and naturals, then the first two key signatures, G and F major.',
                cert='read and write sharps, flats and naturals, and the key signatures of G and F major', kb=('C2', 'B5'), weeks=[
    old4[0], old4[1], old4[2], old4[3], old4[4], old4[5], renum(old4[8], 7),
    wk(8, B, FL(1), kp(FL(1), 'E2', 'F3'), 'Bass clef in F major',
       'On the bass staff the flat of F major sits on the {B} line: the second line from the bottom.',
       ('Au clair de la lune, in F, low', B, '4/4', auclair('F2', 'G2', 'A2')), 'left hand, little finger on low {F}', fingers={'F2': 5, 'G2': 4, 'A2': 3}),
    both(9, 'G major', SH(1), 'G4', 'G2', 'F2', 'B4', 'hot',
         'The key signature is written on both staves, at the start of every line: every {F}, high or low, is {F}♯.'),
])
BOOKS[5] = dict(sub='D and B♭ major', blurb='Two new keys, D and B♭ major, and G and F again: on each staff, then on both.',
                cert='read and write in G, F, D and B♭ major on both staves', kb=('C2', 'B5'), weeks=[
    renum(old4[6], 1), renum(old4[7], 2),
    both(3, 'F major', FL(1), 'F4', 'F2', 'F2', 'C5', 'mary',
         'Both staves carry the flat: every {B}, high or low, is {B}♭.'),
    wk(4, B, SH(2), kp(SH(2), 'C3', 'D4'), 'Bass clef in D major',
       'On the bass staff D major\'s two sharps sit on the {F} line (the fourth line) and in the {C} space (the second space).',
       ('Au clair de la lune, in D, low', B, '4/4', auclair('D3', 'E3', 'F#3')), 'left hand, little finger on {D}', fingers={'D3': 5, 'E3': 4, 'F#3': 3}),
    wk(5, B, FL(2), kp(FL(2), 'A2', 'C4'), 'Bass clef in B♭ major',
       'On the bass staff B♭ major\'s two flats sit on the {B} line (the second line) and in the {E} space (the third space).',
       ('Mary had a little lamb, in B♭, low', B, '4/4', mary('Bb2', 'C3', 'D3', 'F3')), 'left hand, little finger on {B}♭', fingers={'Bb2': 5, 'C3': 4, 'D3': 3, 'F3': 1}),
    both(6, 'D major', SH(2), 'D5', 'D3', 'C3', 'A5', 'ode',
         'Every {F} and every {C} is sharp, on both staves, high or low.'),
    both(7, 'B♭ major', FL(2), 'Bb4', 'Bb2', 'A2', 'E5', 'auclair',
         'Every {B} and every {E} is flat, on both staves, high or low.'),
    wk(8, T, SH(1), kp(SH(1), 'D5', 'C6'), 'G major, up high',
       'Above the staff in G major: {G} just over the top line, {A} on the first ledger line, {B} above it. The {F} on the top line is still sharp.',
       ('Hot Cross Buns, in G, up high', T, '4/4', hot('B5', 'A5', 'G5')), 'right hand, thumb on high {G}', fingers={'G5': 1, 'A5': 2, 'B5': 3}),
    wk(9, B, SH(2), kp(SH(2), 'C3', 'D4'), 'D major, low and fast',
       'Read the key signature first, every time a new line starts: two sharps, {F}♯ and {C}♯.',
       ('Hot Cross Buns, in D, low', B, '4/4', hot('F#3', 'E3', 'D3')), 'left hand, thumb on {F}♯', fingers={'D3': 3, 'E3': 2, 'F#3': 1}),
])
BOOKS[6] = dict(sub='A and E♭ major', blurb='Three sharps and three flats: A and E♭ major. D and B♭ come back high and low, with ledger lines.',
                cert='read and write in A and E♭ major, and in every key before them', kb=('C2', 'E6'), weeks=[
    renum(old5[0], 1), renum(old5[1], 2), renum(old5[2], 3), renum(old5[3], 4),
    wk(5, T, SH(2), kp(SH(2), 'C5', 'B5'), 'D major, up high',
       'Above the staff the key signature still counts: the {F} on the top line and the {C} in the third space are sharp, and so is every {F} and {C} higher up.',
       ('Ode to Joy, in D, up high (Beethoven)', T, '4/4', ode('D5', 'E5', 'F#5', 'G5', 'A5')), 'right hand, thumb on high {D}', fingers={'D5': 1, 'E5': 2, 'F#5': 3, 'G5': 4, 'A5': 5}),
    wk(6, B, FL(2), kp(FL(2), 'A2', 'G3'), 'B♭ major, low',
       'B♭ major on the bass staff: every {B} and every {E} is flat, on every line and space.',
       ('Twinkle, Twinkle, in B♭, low', B, '4/4', twinkle('Bb2', 'C3', 'D3', 'Eb3', 'F3', 'G3')), 'left hand, little finger on {B}♭',
       ftext='left hand {B}♭ = 5, {C} = 4, {D} = 3, {E}♭ = 2, {F} = 1; for {G}, stretch the thumb up one key'),
    both(7, 'A major', SH(3), 'A4', 'A2', 'G2', 'E5', 'mary',
         'The key signature is written on both staves, at the start of every line. Every {F}, {C} and {G}, high or low, is sharp.'),
    both(8, 'E♭ major', FL(3), 'Eb4', 'Eb2', 'D2', 'B4', 'hot',
         'Every {B}, {E} and {A} is flat, on both staves, high or low.'),
    wk(9, B, SH(1), kp(SH(1), 'F2', 'F3'), 'G major, low',
       'Back to one sharp: in G major only the {F}s are sharp. Read the key signature before the first note.',
       ('Twinkle, Twinkle, in G, low', B, '4/4', twinkle('G2', 'A2', 'B2', 'C3', 'D3', 'E3')), 'left hand, little finger on {G}',
       ftext='left hand {G} = 5, {A} = 4, {B} = 3, {C} = 2, {D} = 1; for {E}, stretch the thumb up one key'),
])
BOOKS[7] = dict(sub='E and A♭ major', blurb='Four sharps and four flats: E and A♭ major. A and E♭ come back, and D on both staves.',
                cert='read and write in E and A♭ major, and in every key before them', kb=('C2', 'E6'), weeks=[
    renum(old5[4], 1), renum(old5[5], 2), renum(old5[6], 3), renum(old5[7], 4),
    wk(5, T, SH(3), kp(SH(3), 'E5', 'C6'), 'A major, up high',
       'High above the staff: {A} on the first ledger line, {B} above it, {C}♯ on the second ledger line. The key signature makes the {C} sharp up here too.',
       ('Au clair de la lune, in A, up high', T, '4/4', auclair('A5', 'B5', 'C#6')), 'right hand, thumb on high {A}', fingers={'A5': 1, 'B5': 2, 'C#6': 3}),
    wk(6, T, FL(3), kp(FL(3), 'D4', 'C5'), 'E♭ major again',
       'Three flats: {B}♭, {E}♭, {A}♭. The {E} on the bottom line and the {A} in the second space are both flat.',
       ('Ode to Joy, in E♭ (Beethoven)', T, '4/4', ode('Eb4', 'F4', 'G4', 'Ab4', 'Bb4')), 'right hand, thumb on {E}♭', fingers={'Eb4': 1, 'F4': 2, 'G4': 3, 'Ab4': 4, 'Bb4': 5}),
    both(7, 'E major', SH(4), 'E4', 'E2', 'D2', 'B4', 'mary',
         'Every {F}, {C}, {G} and {D} is sharp, on both staves, high or low.'),
    both(8, 'A♭ major', FL(4), 'Ab4', 'Ab2', 'G2', 'D5', 'auclair',
         'Every {B}, {E}, {A} and {D} is flat, on both staves, high or low.'),
    wk(9, G, SH(2), kp(SH(2), 'D3', 'B4'), 'D major, both hands',
       'Two sharps on both staves. The tune starts in the right hand and moves to the left hand in the middle.',
       ('Twinkle, Twinkle, in D: the middle in the left hand', G, '4/4', twinkle('D4', 'E4', 'F#4', 'G4', 'A4', 'B4') +
        [[('A3', 1), ('A3', 1), ('G3', 1), ('G3', 1)], [('F#3', 1), ('F#3', 1), ('E3', 2)], [('A3', 1), ('A3', 1), ('G3', 1), ('G3', 1)], [('F#3', 1), ('F#3', 1), ('E3', 2)]]),
       'right hand, then the left hand',
       ftext='right hand {D} = 1, {A} = 4, {B} = 5, {G} = 4, {F}♯ = 3, {E} = 2; left hand {A} = 1, {G} = 2, {F}♯ = 3, {E} = 4'),
])
BOOKS[8] = dict(sub='B and D♭ major', blurb='Five sharps and five flats: B and D♭ major. E and A♭ come back, high and low.',
                cert='read and write in B and D♭ major, and in every key before them', kb=('C2', 'E6'), weeks=[
    renum(old6[0], 1), renum(old6[1], 2), renum(old6[2], 3), renum(old6[3], 4),
    wk(5, B, SH(4), kp(SH(4), 'D3', 'C4'), 'E major, low',
       'E major on the bass staff: four sharps, on the {F} line, the {C} space, the {G} space and the {D} line.',
       ('Ode to Joy, in E, low (Beethoven)', B, '4/4', ode('E3', 'F#3', 'G#3', 'A3', 'B3')), 'left hand, little finger on {E}', fingers={'E3': 5, 'F#3': 4, 'G#3': 3, 'A3': 2, 'B3': 1}),
    wk(6, T, FL(4), kp(FL(4), 'F5', 'C6'), 'A♭ major, up high',
       'High above the staff in A♭ major: {A}♭ on the first ledger line, {B}♭ above it, {C} on the second ledger line.',
       ('Hot Cross Buns, in A♭, up high', T, '4/4', hot('C6', 'Bb5', 'Ab5')), 'right hand, thumb on high {A}♭', fingers={'Ab5': 1, 'Bb5': 2, 'C6': 3}),
    both(7, 'B major', SH(5), 'B4', 'B2', 'A2', 'F5', 'mary',
         'Five sharps on both staves: only {E} and {B} stay plain.'),
    both(8, 'D♭ major', FL(5), 'Db5', 'Db3', 'C3', 'Ab5', 'hot', 'Every {B}, {E}, {A}, {D} and {G} is flat, on both staves, high or low.'),
    wk(9, B, SH(3), kp(SH(3), 'G2', 'G3'), 'A major, low',
       'Three sharps on the bass staff: the {F} line, the {C} space, the {G} space.',
       ('Twinkle, Twinkle, in A, low', B, '4/4', twinkle('A2', 'B2', 'C#3', 'D3', 'E3', 'F#3')), 'left hand, little finger on {A}',
       ftext='left hand {A} = 5, {B} = 4, {C}♯ = 3, {D} = 2, {E} = 1; for {F}♯, stretch the thumb up one key'),
])
BOOKS[9] = dict(sub='All twelve keys', blurb='The last key, F♯ or G♭ major (the same keys, two spellings), then every key again: all twelve major keys.',
                cert='read and write in all twelve major keys', kb=('C2', 'E6'), weeks=[
    renum(old6[4], 1),
    dict(renum(old6[5], 2), tune=('Mary had a little lamb, in G\u266D', T, '4/4', mary('Gb4', 'Ab4', 'Bb4', 'Db5')), fingers={'Gb4': 1, 'Ab4': 2, 'Bb4': 3, 'Db5': 5}),
    renum(old6[6], 3),
    dict(renum(old6[7], 4), tune=('Au clair de la lune, in G\u266D, low', B, '4/4', auclair('Gb2', 'Ab2', 'Bb2')), fingers={'Gb2': 5, 'Ab2': 4, 'Bb2': 3}),
    both(5, 'F♯ major', SH(6), 'F#4', 'F#2', 'E2', 'C#5', 'ode',
         'Six sharps on both staves: only {B} stays plain.'),
    both(6, 'G♭ major', FL(6), 'Gb4', 'Gb2', 'F2', 'Db5', 'hot',
         'Six flats on both staves: only {F} stays plain. The same keys as F♯ major.'),
    wk(7, B, SH(5), kp(SH(5), 'A2', 'A3'), 'B major, low',
       'Five sharps on the bass staff: the {F} line, the {C} space, the {G} space, the {D} line, the {A} space.',
       ('Mary had a little lamb, in B, low', B, '4/4', mary('B2', 'C#3', 'D#3', 'F#3')), 'left hand, little finger on {B}', fingers={'B2': 5, 'C#3': 4, 'D#3': 3, 'F#3': 1}),
    wk(8, T, FL(5), kp(FL(5), 'C5', 'A5'), 'D♭ major, up high',
       'Five flats, up high: {A}♭ on the first ledger line is still flat.',
       ('Ode to Joy, in D♭, up high (Beethoven)', T, '4/4', ode('Db5', 'Eb5', 'F5', 'Gb5', 'Ab5')), 'right hand, thumb on high {D}♭', fingers={'Db5': 1, 'Eb5': 2, 'F5': 3, 'Gb5': 4, 'Ab5': 5}),
    wk(9, G, {}, nat('F2', 'G5'), 'C major: all twelve keys, one shape',
       'C major has no sharps and no flats. Every major key has the same shape of tones and semitones; its key signature tells you which black keys that shape needs.',
       ('Twinkle, Twinkle, in C: the middle in the left hand', G, '4/4', twinkle('C4', 'D4', 'E4', 'F4', 'G4', 'A4') +
        [[('G3', 1), ('G3', 1), ('F3', 1), ('F3', 1)], [('E3', 1), ('E3', 1), ('D3', 2)], [('G3', 1), ('G3', 1), ('F3', 1), ('F3', 1)], [('E3', 1), ('E3', 1), ('D3', 2)]]),
       'right hand, then the left hand', ftext='right hand {C} = 1, {G} = 4, {A} = 5, {F} = 4, {E} = 3, {D} = 2; left hand {G} = 1, {F} = 2, {E} = 3, {D} = 4'),
])
