#!/usr/bin/env python3
"""Drawn examples for Cadences and melody, Non-chord notes, Chromatic chords and transposition -> engraved4.json (her 19 Dec 17:10).
As engrave.py; all our own music. Every chord is checked here against its name, and every pair of chords for parallel 5ths and octaves.
Needs the two label fonts of engrave2.py (README)."""
import json, os, re
from concurrent.futures import ThreadPoolExecutor
from engrave import run, HERE
PC = dict(c=0, d=2, e=4, f=5, g=7, a=9, b=11); EX = {}
FN = r"""\override #'(font-name . "InterKitExtraBold,0") \fontsize #-2 """
def mk(t, col=''): return r'\markup { %s %s "%s" }' % (FN, (r'\with-color \coral' if col else ''), t)
LY = r'\override LyricText.font-name = "InterKitExtraBold" \override LyricText.font-size = #-1.5 '
def midi(n):
    n = n.rstrip('!'); m = re.fullmatch(r"([a-g])(isis|is|eses|es|s)?([,']*)", n); acc = {'is': 1, 'es': -1, 's': -1, None: 0}[m[2]]
    return 48 + PC[m[1]] + acc + 12 * (m[3].count("'") - m[3].count(','))
def name(n): return re.sub(r"[,'!]", '', n)
# ------------------------------------------------ chords on a grand staff: (bass, tenor, alto, soprano), label, chord members
def prog(key, chords, coral, gap='1/2'):
    for a, b in zip(chords, chords[1:]):
        A, B = [midi(x) for x in a[0].split()], [midi(x) for x in b[0].split()]
        for i in range(4):
            for j in range(i + 1, 4):
                p, q = (A[j] - A[i]) % 12, (B[j] - B[i]) % 12
                assert not (p == q and p in (0, 7) and A[i] != B[i]), (key, 'parallel', a, b, i, j)
    tr = ba = ''; lb = []
    for k, (v, lab, mem) in enumerate(chords):
        n = v.split(); assert {name(x) for x in n} == set(mem.split()), (key, v, mem); assert [midi(x) for x in n] == sorted(midi(x) for x in n), (key, v)
        c = lambda x: (r'\tweak color \coral \tweak Accidental.color \coral ' if (coral == 'last' and k == len(chords) - 1) or (coral != 'last' and name(x) in coral.split()) else '') + x
        tr += '<' + ' '.join(c(x) for x in n[1:]) + '>1 '; ba += '<' + c(n[0]) + '>1 '; lb.append('"%s"' % lab)
    S = r'\omit Staff.TimeSignature \omit Stem \accidentalStyle forget \override Score.SpacingSpanner.common-shortest-duration = #(ly:make-moment %s) ' % gap
    EX[key] = (r'\score { << \new PianoStaff \with { \override StaffGrouper.staff-staff-spacing = #%s } << \new Staff { \clef treble %s \new Voice = "v" { \cadenzaOn %s \cadenzaOff } \bar "|." } \new Staff { \clef bass %s \cadenzaOn %s \cadenzaOff \bar "|." } >> \new Lyrics \lyricsto "v" { %s %s } >> }'
               % ("'((basic-distance . 8) (minimum-distance . 7) (padding . 0.6))", S, tr, S, ba, LY, ' '.join(lb)))
prog('c-perf', [("f f' a' c''", 'IV', 'f a c'), ("g d' g' b'", 'V', 'g b d'), ("c e' g' c''", 'I', 'c e g')], 'last')
prog('c-plag', [("c e' g' c''", 'I', 'c e g'), ("f f' a' c''", 'IV', 'f a c'), ("c e' g' c''", 'I', 'c e g')], 'last')
prog('c-impf', [("c e' g' c''", 'I', 'c e g'), ("f f' a' c''", 'IV', 'f a c'), ("g d' g' b'", 'V', 'g b d')], 'last')
prog('c-intr', [("f f' a' c''", 'IV', 'f a c'), ("g d' g' b'", 'V', 'g b d'), ("a c' e' c''", 'vi', 'a c e')], 'last')
prog('a-perf', [("d d' f' a'", 'iv', 'd f a'), ("e b e' gis'", 'V', 'e gis b'), ("a, c' e' a'", 'i', 'a c e')], 'last')
prog('a-plag', [("a, c' e' a'", 'i', 'a c e'), ("d d' f' a'", 'iv', 'd f a'), ("a, c' e' a'", 'i', 'a c e')], 'last')
prog('a-impf', [("a, c' e' a'", 'i', 'a c e'), ("d d' f' a'", 'iv', 'd f a'), ("e b e' gis'", 'V', 'e gis b')], 'last')
prog('a-intr', [("d d' f' a'", 'iv', 'd f a'), ("e b e' gis'", 'V', 'e gis b'), ("f a c' a'", 'VI', 'f a c')], 'last')
# chromatic chords: the notes from outside C major in coral
prog('x-vv', [("d fis' a' d''", 'V/V', 'd fis a'), ("g, g' b' d''", 'V', 'g b d')], 'fis')
prog('x-dim', [("b, f' aes' d''", 'vii°7', 'b d f aes'), ("c e' g' c''", 'I', 'c e g')], 'aes')
prog('x-nea', [("f f' aes' des''", 'N6', 'f aes des'), ("g d'! g' b'", 'V', 'g b d')], 'aes des')
prog('x-it', [("aes, c' fis' c''", 'It6', 'aes c fis'), ("g, d' g' b'", 'V', 'g b d')], 'aes fis')
prog('x-fr', [("aes, c' d' fis'", 'Fr6', 'aes c d fis'), ("g, b d' g'", 'V', 'g b d')], 'aes fis')
prog('x-ger', [("aes, c' ees' fis'", 'Ger6', 'aes c ees fis'), ("g, c' e'! g'", 'Ic', 'c e g'), ("g, b d' g'", 'V', 'g b d')], 'aes ees fis', '1/4')
prog('x-iv', [("f f' aes' c''", 'iv', 'f aes c'), ("c e' g' c''", 'I', 'c e g')], 'aes')
# ------------------------------------------------ one line: melody words
def line(m, extra='', words='', end=r'\bar "|."'):
    v = r'\new Staff { \clef treble \numericTimeSignature \time 4/4 %s \new Voice = "v" { %s } %s }' % (extra, m, end)
    return r'\score { << %s %s >> }' % (v, (r'\new Lyrics \with { \override VerticalAxisGroup.nonstaff-relatedstaff-spacing.padding = #0.8 } \lyricsto "v" { %s %s }' % (LY, words)) if words else '')
T0 = r'\textLengthOff \override TextScript.staff-padding = #1 '
T = r'\textLengthOff \override TextScript.Y-offset = #3.4 '
BR = r'\override Staff.HorizontalBracket.color = \coral \override Staff.HorizontalBracket.thickness = #1.6 \override Staff.HorizontalBracket.Y-offset = #-4.4 \override Score.SpacingSpanner.common-shortest-duration = #(ly:make-moment 1/16) '
CO = r'\once \override Beam.color = \coral \once \override NoteHead.color = \coral \once \override Stem.color = \coral '
def br(t): return r'-\tweak HorizontalBracketText.text %s \startGroup ' % mk(t, 1)
EX['m-qa'] = line(r"""c''4\(^""" + mk('question') + r""" d'' e'' c'' | a' b' """ + CO + r"""d''2\) | c''4\(^""" + mk('answer') + r""" d'' e'' c'' | a' b' """ + CO + r"""c''2\)""", T0)
EX['m-seq'] = (r'\score { \new Staff \with { \consists "Horizontal_bracket_engraver" } { \clef treble \numericTimeSignature \time 4/4 ' + BR +
  f"c''8{br('motif')} d'' e''4\\stopGroup c''8{br('repetition')} d'' e''4\\stopGroup | d''8{br('sequence')} e'' f''4\\stopGroup e''8{br('sequence')} f'' g''4\\stopGroup" + r' \bar "|." } }')
EX['m-contour'] = line(r"""c'4\( e' g' a' | b' c'' """ + CO + r"""e''^""" + mk('high point', 1) + r""" d'' | c'' a' g' e' | d' b c'2\)""", T0)
EX['m-leap'] = (r'\score { \new Staff \with { \consists "Horizontal_bracket_engraver" } { \clef treble \numericTimeSignature \time 4/4 ' + BR +
  f"e'4 f' g'{br('leap')} e''\\stopGroup | d''{br('steps back')} c'' b' a'\\stopGroup" + r' \bar "|." } }')
EX['m-write'] = line(CO + r"""e'4^""" + mk('C') + r""" g' c''2 | a'4^""" + mk('F') + r""" f' c''2 | b'4^""" + mk('G') + r""" g' d''2 | """ + CO + r"""c''1^""" + mk('C'), T)
EX['m-words'] = line(r"""g'4 a' c'' a' | g' e' c'2""", words=r'\override LyricHyphen.minimum-distance = #1.2 \override LyricHyphen.color = \navy \override LyricSpace.minimum-distance = #1 "Soft" -- "ly" "falls" "the" "eve" -- "ning" "rain"')
# ------------------------------------------------ non-chord notes: a tune over its chord; the non-chord notes coral
def two(key, rh, lh, chords, coral, words='', gap='1/4'):
    """rh: 'note:quavers ...' with | for bars; chords: the chord under each bar or half bar as (start, members). Every tune note is checked."""
    t = 0; out = ''; ci = iter(coral.split()); out_notes = []
    for tok in rh.split():
        if tok == '|': out += '| '; continue
        n, d = tok.split(':'); tie = d.endswith('~'); d = int(d.rstrip('~')); mem = [m for s, m in chords if s <= t][-1].split()
        inside = name(n) in mem; out_notes.append((name(n), inside))
        out += ('' if inside else CO) + n + {1: '8', 2: '4', 4: '2', 6: '2.', 8: '1'}[d] + ('~ ' if tie else ' '); t += d
    assert [n for n, i in out_notes if not i] == coral.split(), (key, out_notes)
    EX[key] = (r'\score { << \new PianoStaff \with { \override StaffGrouper.staff-staff-spacing = #%s } << \new Staff { \clef treble \numericTimeSignature \time 4/4 %s \new Voice = "v" { %s } \bar "|." } \new Staff { \clef bass \numericTimeSignature \time 4/4 %s \bar "|." } >> %s >> }'
       % ("'((basic-distance . 8) (minimum-distance . 7) (padding . 0.6))", r'\override Score.SpacingSpanner.common-shortest-duration = #(ly:make-moment %s)' % gap, out, lh, (r'\new Lyrics \lyricsto "v" { \set ignoreMelismata = ##t \override LyricSpace.minimum-distance = #2.2 %s %s }' % (LY, words)) if words else ''))
C = [(0, 'c e g')]
two('n-pass', "c'':2 d'':2 e'':4", "<c e g>1", C, 'd')
two('n-aux', "e'':2 f'':2 e'':4", "<c e g>1", C, 'f')
two('n-apass', "c'':2 e'':2 d'':2 c'':2", "<c e g>1", C, 'd')
two('n-susp', "a':4 f'':4~ | f'':4 e'':4", "<f a c'>1 <c g c'>1", [(0, 'f a c'), (8, 'c e g')], 'f', '"" "prepare" "hold (4)" "resolve (3)"', '1/8')
two('n-app', "c'':4 f'':2 e'':2", "<c e g>1", C, 'f')
two('n-ech', "e'':2 f'':2 c'':4", "<c e g>1", C, 'f')
two('n-ant', "d'':4 b':2 c'':2 | c'':8", "<g b d'>1 <e g c'>1", [(0, 'g b d'), (8, 'c e g')], 'c')
two('n-chg', "c'':2 d'':1 b':1 c'':4", "<c e g>1", C, 'd b')
# pedal point: the bass G lasts under C, F, G and C
EX['n-ped'] = (r"""\score { \new PianoStaff \with { \override StaffGrouper.staff-staff-spacing = #'((basic-distance . 8) (minimum-distance . 7) (padding . 0.6)) } << \new Staff { \clef treble \numericTimeSignature \time 4/4 <e' g' c''>2 <f' a' c''> | <f' b' d''> <e' g' c''> \bar "|" }
  \new Staff { \clef bass \numericTimeSignature \time 4/4 \override NoteHead.color = \coral \override Tie.color = \coral g,1~ g, \bar "|" } >> }""")
# ------------------------------------------------ transposition: written a tone higher than it sounds (clarinet in B flat)
W, H = "d'' fis'' a'' gis'' a'' fis'' d''".split(), "c'' e'' g'' fis'' g'' e'' c''".split()
assert all(midi(a) - midi(b) == 2 and (ord(a[0]) - ord(b[0])) % 7 == 1 for a, b in zip(W, H))
tn = lambda n, s: (CO if n[:3] == s else '') + n
def tl(ns, key, s, nm):
    a = [tn(x, s) for x in ns]
    return (r'\new Staff \with { instrumentName = \markup \override #%s "%s" } { \clef treble \numericTimeSignature \time 4/4 \key %s \major %s4 %s %s %s | %s %s %s2 \bar "|." }'
            % ("'(font-name . \"InterKitExtraBold,0\")", nm, key, *a))
EX['t-clar'] = r'\score { \new StaffGroup \with { \override SystemStartBracket.stencil = ##f } << %s %s >> \layout { indent = 2.9\cm } }' % (tl(W, 'd', 'gis', 'Written'), tl(H, 'c', 'fis', 'Heard'))
if __name__ == '__main__':
    with ThreadPoolExecutor(6) as ex: out = dict(ex.map(run, EX.items()))
    json.dump(out, open(os.path.join(HERE, 'engraved4.json'), 'w')); print(len(out), 'examples', {k: (round(v['w']), round(v['h'])) for k, v in out.items()})
