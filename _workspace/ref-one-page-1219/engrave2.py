#!/usr/bin/env python3
"""Second part (Director queue item 7 i-p): key signatures, intervals, scale patterns, chords, textures -> engraved2.json. As engrave.py.
Labels under notes need two fonts named InterKitExtraBold / InterKitMedium installed (Inter 800 / 500 from @fontsource, renamed); see README."""
import json, os
from concurrent.futures import ThreadPoolExecutor
from engrave import run, HERE
import engrave
EX = {}
NT = r'\accidentalStyle forget \override Staff.Accidental.color = \coral \omit Staff.TimeSignature \omit Stem \omit Flag '
def st(m, clef='treble', extra=''): return r'\score { \new Staff { \clef %s %s \cadenzaOn %s %s \bar "" } }' % (clef, NT, extra, m)
CO = r'\once \override NoteHead.color = \coral '
LY = r'\override LyricText.font-name = "InterKitExtraBold" \override LyricText.font-size = #-2.5 '
def lab(m, words, clef='treble', extra=''):
    return (r'\score { << \new Staff { \clef %s %s \override Score.SpacingSpanner.common-shortest-duration = #(ly:make-moment 1/1) %s \new Voice = "v" { \cadenzaOn %s } \bar "" } \new Lyrics \lyricsto "v" { %s %s } >> }'
            % (clef, NT, extra, m, LY, ' '.join('"%s"' % w for w in words)))
# ---- keys
KEYS = {'c': 0, 'g': 1, 'd': 2, 'a': 3, 'e': 4, 'b': 5, 'fis': 6, 'cis': 7, 'f': -1, 'bes': -2, 'ees': -3, 'aes': -4, 'des': -5, 'ges': -6, 'ces': -7}
for k in KEYS: EX['key-' + k] = r'\score { \new Staff { \clef treble \omit Staff.TimeSignature \override Staff.KeySignature.color = \coral \key %s \major s16 \bar "" } }' % k
# ---- intervals from middle C: (number, quality) -> (note, semitones); the semitones are checked against the pitch itself
PC = dict(c=0, d=2, e=4, f=5, g=7, a=9, b=11); ACC = {'eses': -2, 'es': -1, '': 0, 'is': 1}
def semis(n):                                   # LilyPond (Dutch) pitch, ' = octave of middle C
    o = n.count("'") - 1; b = n.rstrip("'"); return PC[b[0]] + ACC[b[1:]] + 12 * o
IV = {(1, 'perfect'): ("c'", 0), (1, 'augmented'): ("cis'", 1),
 (2, 'diminished'): ("deses'", 0), (2, 'minor'): ("des'", 1), (2, 'major'): ("d'", 2), (2, 'augmented'): ("dis'", 3),
 (3, 'diminished'): ("eeses'", 2), (3, 'minor'): ("ees'", 3), (3, 'major'): ("e'", 4), (3, 'augmented'): ("eis'", 5),
 (4, 'diminished'): ("fes'", 4), (4, 'perfect'): ("f'", 5), (4, 'augmented'): ("fis'", 6),
 (5, 'diminished'): ("ges'", 6), (5, 'perfect'): ("g'", 7), (5, 'augmented'): ("gis'", 8),
 (6, 'diminished'): ("aeses'", 7), (6, 'minor'): ("aes'", 8), (6, 'major'): ("a'", 9), (6, 'augmented'): ("ais'", 10),
 (7, 'diminished'): ("beses'", 9), (7, 'minor'): ("bes'", 10), (7, 'major'): ("b'", 11), (7, 'augmented'): ("bis'", 12),
 (8, 'diminished'): ("ces''", 11), (8, 'perfect'): ("c''", 12), (8, 'augmented'): ("cis''", 13)}
for (n, q), (p, s) in IV.items():
    assert semis(p) == s and 'cdefgab'.index(p[0]) + (7 if n == 8 else 0) == n - 1, (n, q)
    EX[f'iv-{n}-{q}'] = st(f"c'1 {p}1", extra=r"\override Score.SpacingSpanner.common-shortest-duration = #(ly:make-moment 2/1)")
# ---- scale patterns from C (pentatonic on the black keys)
PAT = {'pent': ("ges' aes' bes' des'' ees'' ges''", [2, 2, 3, 2, 3]), 'major': ("c' d' e' f' g' a' b' c''", [2, 2, 1, 2, 2, 2, 1]), 'natural': ("c' d' ees' f' g' aes' bes' c''", [2, 1, 2, 2, 1, 2, 2]),
 'harmonic': ("c' d' ees' f' g' aes' b' c''", [2, 1, 2, 2, 1, 3, 1]), 'melodic': ("c' d' ees' f' g' a' b' c''", [2, 1, 2, 2, 2, 2, 1]),
 'chromatic': ("c' cis' d' dis' e' f' fis' g' gis' a' ais' b' c''", [1] * 12), 'lydian': ("c' d' e' fis' g' a' b' c''", [2, 2, 2, 1, 2, 2, 1])}
ACC.update({'s': -1})
for k, (ns, steps) in PAT.items():
    v = [semis(x) for x in ns.split()]; assert [b - a for a, b in zip(v, v[1:])] == steps, k
    up = {'harmonic': ("b'",), 'melodic': ("a'", "b'")}.get(k, ())                      # the raised notes, coral
    EX['sc-' + k] = st(' '.join((CO if x in up else '') + x + '4' for x in ns.split()), extra=r'\override Score.SpacingSpanner.common-shortest-duration = #(ly:make-moment 1/2) \override Staff.Accidental.color = \coral')
# ---- chords
def tri(*n): return '<' + ' '.join(n) + '>1'
MAJ = ["c' e' g'", "d' f' a'", "e' g' b'", "f' a' c''", "g' b' d''", "a' c'' e''", "b' d'' f''"]
MIN = ["a e' c'", "b d' f'", "c' e' gis'", "d' f' a'", "e' gis' b'", "f' a' c''", "gis' b' d''"]
PR = r'\override NoteHead.color = \coral '; NO = r'\revert NoteHead.color '
EX['deg-major'] = lab(' '.join((PR if i in (0, 3, 4) else NO) + tri(c) for i, c in enumerate(MAJ)), ['I', 'ii', 'iii', 'IV', 'V', 'vi', 'vii°'])
EX['deg-minor'] = lab(' '.join((PR if i in (0, 3, 4) else NO) + tri(c) for i, c in enumerate(MIN)), ['i', 'ii°', 'III+', 'iv', 'V', 'VI', 'vii°'])
R = r'\tweak color \coral '
EX['inv'] = lab(f"<{R}c' e' g'>1 <e' g' {R}c''>1 <g' {R}c'' e''>1", ['Ia', 'Ib', 'Ic'])
EX['cad64'] = (r'\score { << \new PianoStaff << \new Staff { \clef treble ' + NT + r' \override Score.SpacingSpanner.common-shortest-duration = #(ly:make-moment 1/1) \new Voice = "v" { \cadenzaOn '
  + f"<g' {R}c'' e''>1 <{R}g' b' d''>1 <e' g' {R}c''>1" + r' } \bar "" } \new Staff { \clef bass ' + NT + r' \cadenzaOn ' + f"<g>1 <{R}g>1 <{R}c>1" + r' \bar "" } >> \new Lyrics \lyricsto "v" { ' + LY + '"Ic" "V" "I" } >> }')
EX['v7'] = lab(f"<{R}g' b' d'' f''>1 <b' d'' f'' {R}g''>1 <d'' f'' {R}g'' b''>1 <f'' {R}g'' b'' d'''>1", ['V7a', 'V7b', 'V7c', 'V7d'])
EX['dim7'] = lab(f"<{R}b' d'' f'' aes''>1 <{R}c'' e'' g''>1", ['vii°7', 'I'])
for k, c in {'53': f'{R}g, b, d', '6': f'b, d {R}g', '64': f'd {R}g b', '7': f'{R}g, b, d f', '65': f'b, d f {R}g', '43': f"d f {R}g b", '42': f"f {R}g b d'", 'acc': f'{R}d '+r'\tweak Accidental.color #(rgb-color 0.149 0.161 0.42) fis a'}.items(): EX['fb-' + k] = st(tri(c), 'bass')
SY = {'maj': "c' e' g'", 'min': "c' ees' g'", 'dim': "c' ees' ges'", 'aug': "c' e' gis'", '7': "c' e' g' bes'", 'maj7': "c' e' g' b'", 'm7': "c' ees' g' bes'", 'hd7': "c' ees' ges' bes'", 'd7': "c' ees' ges' beses'", '6': "c' e' g' a'", 'm6': "c' ees' g' a'"}
for k, c in SY.items(): EX['sy-' + k] = st(tri(c))
# ---- textures: two bars each, our own small examples
def gr(rh, lh, time='4/4', one=False):
    up = r'\new Staff { \clef treble \numericTimeSignature \time %s %s \bar "|." }' % (time, rh)
    if one: return r'\score { %s }' % up
    return r'\score { \new PianoStaff << %s \new Staff { \clef bass \numericTimeSignature \time %s %s \bar "|." } >> }' % (up, time, lh)
EX['tx-mono'] = gr("c''4 d'' e'' g' | a' b' c''2", '', one=True)
EX['tx-homo'] = gr("e''4 d'' c'' d'' | e'' e'' e''2", "<c e g>2. <g, b, d>4 | <c e g>1")
EX['tx-chordal'] = gr("<e' c''>4 <f' c''> <d' b'> <e' c''> | <f' c''> <d' b'> <e' c''>2", "<c g>4 <f, a> <g, g> <c g> | <f, a> <g, g> <c g>2")
EX['tx-alberti'] = gr("e''2 g'' | f''4 d'' c''2", "c8 g e g c g e g | b, g d g c g e g")
EX['tx-poly'] = gr("c''8 b' a' g' c''4 d'' | e''4 d'' c''2", "c4 f8 e a4 g8 f | c e g4 c2")
EX['tx-imit'] = gr("c''4 d'' e'' c'' | g'' f'' e''2", "R1 | c4 d e c")
EX['tx-hetero'] = (r"\score { \new StaffGroup << \new Staff { \clef treble \numericTimeSignature \time 4/4 c''8 d'' c'' e'' d'' c'' b' d'' | c''16 d'' e'' d'' c''4 g'2 " + r'\bar "|." }'
                   r" \new Staff { \clef treble \numericTimeSignature \time 4/4 c''2 d''4 b' | c''2 g' " + r'\bar "|." } >> }')
if __name__ == '__main__':
    with ThreadPoolExecutor(6) as ex: out = dict(ex.map(run, EX.items()))
    json.dump(out, open(os.path.join(HERE, 'engraved2.json'), 'w')); print(len(out), 'examples')
