#!/usr/bin/env python3
"""Drawn examples of her review batch (19 Dec 17:26-17:34) -> engraved5.json. Same machinery and checks as engrave4.py (chord names, parallel 5ths and octaves)."""
import json, os
from concurrent.futures import ThreadPoolExecutor
import engrave4 as E
from engrave4 import prog, mk, midi, name, CO, LY
from engrave import run, HERE
E.EX.clear(); EX = E.EX
# ---- cadences: the less common ones
prog('c-phr', [("a c' a' e''", 'i', 'a c e'), ("f d' a' d''", 'ivb', 'd f a'), ("e b gis' e''", 'V', 'e gis b')], 'last')
prog('c-pic', [("d d' f' a'", 'iv', 'd f a'), ("e b e' gis'", 'V', 'e gis b'), ("a, cis' e' a'", 'I', 'a cis e')], 'last')
prog('c-cad', [("g, c' e' g'", 'Ic', 'c e g'), ("g, b d' g'", 'V', 'g b d'), ("c c' e' g'", 'I', 'c e g')], 'last')
# ---- inversions: what a first inversion is for (the cadential 6-4 moved to the cadences)
prog('smooth', [("c c' g' e''", 'I', 'c e g'), ("b, d' g' d''", 'Vb', 'g b d'), ("c c' g' e''", 'I', 'c e g')], '')       # no coral: on Inversions coral means the root
# ---- chromatic chords: the notes from outside C major in coral; each goes home
prog('y-vii', [("a, e' a' cis''", 'V/ii', 'a cis e'), ("d f' a' d''", 'ii', 'd f a')], 'cis')
prog('y-vvi', [("e b e' gis'", 'V/vi', 'e gis b'), ("a, c' e' a'", 'vi', 'a c e')], 'gis')
prog('y-dimv', [("fis c' ees' a'", 'vii°7/V', 'fis a c ees'), ("g b d' g'", 'V', 'g b d')], 'fis ees')
prog('y-bvi', [("aes, c' ees' aes'", '♭VI', 'aes c ees'), ("c c' e'! g'", 'I', 'c e g')], 'aes ees')
prog('y-bvii', [("bes, d' f' bes'", '♭VII', 'bes d f'), ("c c' e' g'", 'I', 'c e g')], 'bes')
# ---- a tune and the same tune a major 2nd higher, and an octave lower
C = "c'' e'' g'' fis'' g'' e'' c''".split(); D = "d'' fis'' a'' gis'' a'' fis'' d''".split(); L = "c e g fis g e c".split()
assert all(midi(b) - midi(a) == 2 and (ord(b[0]) - ord(a[0])) % 7 == 1 for a, b in zip(C, D)) and all(midi(a) - midi(b) == 24 for a, b in zip(C, L))
def tune(ns, key, clef, coral, nm):
    a = [(CO if name(x) == coral else '') + x for x in ns]
    return (r'\new Staff \with { instrumentName = \markup \override #%s "%s" } { \clef %s \numericTimeSignature \time 4/4 \key %s \major %s4 %s %s %s | %s %s %s2 \bar "|." }' % ("'(font-name . \"InterKitExtraBold,0\")", nm, clef, key, *a))
grp = lambda staves, ind: r'\score { \new StaffGroup \with { \override SystemStartBracket.stencil = ##f } << %s >> \layout { indent = %s\cm } }' % (' '.join(staves), ind)
EX['t-tune'] = grp([tune(C, 'c', 'treble', 'fis', 'in C major'), tune(D, 'd', 'treble', 'gis', 'in D major')], 3.7)
# ---- one written line, and what two instruments give you: concert pitch
W = "c'' d'' e'' c''".split(); B = "bes' c'' d'' bes'".split(); F = "f' g' a' f'".split()
assert all(midi(a) - midi(b) == 2 for a, b in zip(W, B)) and all(midi(a) - midi(b) == 7 for a, b in zip(W, F))
def out(ns, nm, coral): 
    c = r'\override NoteHead.color = \coral \override Stem.color = \coral \override Accidental.color = \coral ' if coral else ''
    return r'\new Staff \with { instrumentName = \markup \override #%s "%s" } { \clef treble \numericTimeSignature \time 4/4 %s %s4 %s %s %s \bar "|." }' % ("'(font-name . \"InterKitExtraBold,0\")", nm, c, *ns)
EX['t-inst'] = grp([out(W, 'Written', 0), out(B, 'Clarinet in B♭ sounds', 1), out(F, 'Horn in F sounds', 1)], 7.2)
# ---- imitation: the left hand plays the WHOLE phrase a bar later
RH = "c''4 d'' e'' c'' | g'' f'' e''2"; LH = "c4 d e c | g f e2"
assert [midi(x.rstrip('0123456789')) - 24 for x in RH.replace('|', '').split()] == [midi(x.rstrip('0123456789')) for x in LH.replace('|', '').split()]
def br(s, t): n = s.split(); return ' '.join([n[0] + r'-\tweak HorizontalBracketText.text %s \startGroup' % mk(t, 1)] + n[1:-1] + [n[-1] + r'\stopGroup'])
X = r'\override Staff.HorizontalBracket.color = \coral \override Staff.HorizontalBracket.thickness = #1.6 '
EX['tx-imit'] = (r'\score { \new PianoStaff << \new Staff \with { \consists "Horizontal_bracket_engraver" } { \clef treble \numericTimeSignature \time 4/4 ' + X + r'\override Staff.HorizontalBracket.direction = #UP ' + br(RH, 'the tune') + r' | R1 \bar "|." }'
   r' \new Staff \with { \consists "Horizontal_bracket_engraver" } { \clef bass \numericTimeSignature \time 4/4 ' + X + 'R1 | ' + br(LH, 'the same tune, copied') + r' \bar "|." } >> }')
if __name__ == '__main__':
    with ThreadPoolExecutor(6) as ex: o = dict(ex.map(run, EX.items()))
    json.dump(o, open(os.path.join(HERE, 'engraved5.json'), 'w')); print(len(o), 'examples', {k: (round(v['w']), round(v['h'])) for k, v in o.items()})
