#!/usr/bin/env python3
"""Piece analysis (15 Dec 2026): the music examples, engraved by us with LilyPond from public-domain sources
(Bach: Bach-Gesellschaft Ausgabe Bd. 36, 1890; Mozart: Mozarts Werke Serie 20, Breitkopf & Härtel 1878;
Chopin: Oeuvres complètes, Bote & Bock [1880], checked note for note; the Chopin snippet's notes follow the
Mutopia Project's CC0 transcription of that same Bote & Bock edition). Each example -> <out>/<id>.svg (navy) and
<id>.mid; build_audio.py turns the MIDI into sound. Usage: engrave.py <out dir>"""
import os, re, subprocess, sys
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
import lilypond
LP = lilypond.executable()
HEAD = r'''\version "2.24.0"
\paper { indent = 0 paper-width = 180\mm paper-height = 60\mm left-margin = 2\mm right-margin = 2\mm
  top-margin = 2\mm bottom-margin = 2\mm oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f
  ragged-right = ##f tagline = ##f }
#(set-global-staff-size 20)
'''
EX = {
# Bach, Fantasia BWV 906: the first beat and a half of bars 1, 2 and 3 (right hand), BGA 36 p. 145
'bach-ex1': (r'''
\score { \new Staff \with { \remove "Time_signature_engraver" } { \clef treble \key c \minor \time 3/8
  \omit Score.BarNumber \tupletDown
  \tuplet 3/2 { aes''16[^\markup { \small \italic "bar 1" } g'' ees''] } \tuplet 3/2 { c''[ g' ees'] } c'8 \bar "||"
  \tuplet 3/2 { bes''16[^\markup { \small \italic "bar 2" } g'' e''] } \tuplet 3/2 { c''[ g' e'] } c'8 \bar "||"
  \tuplet 3/2 { aes''16[^\markup { \small \italic "bar 3" } f'' d''] } \tuplet 3/2 { b'[ f' d'] } b8 \bar "||" }
  \layout { \context { \Score \override SpacingSpanner.base-shortest-duration = #(ly:make-moment 1/24) } }
  \midi { \tempo 8 = 120 } }''', 'Bars 1, 2 and 3, the right hand’s first beat and a half: the same falling shape on a new chord each time.'),
# Mozart, Sonata K. 545, Rondo: upbeat and bars 1-4, AMA Serie 20 (1878) p. 180
'mozart-ex1': (r'''
\score { \new PianoStaff <<
  \new Staff { \clef treble \key c \major \time 2/4 \partial 4
    <e'' g''>8-.\mf <e'' g''>-. | <c'' e''>-. r <d'' f''>-. <d'' f''>-. | <b' d''>-. r c''16(\p d'' e'' c'' |
    a' b' c'' cis'' d'' e'' f'' d'' | c'' b' a' g') <e'' g''>8-.\f <e'' g''>-. \bar "" }
  \new Staff { \clef bass \key c \major \time 2/4 \partial 4
    r4 | <a c'>8-. <a c'>-. <f a>-. r | <g b>-. <g b>-. <e g>-. r | f4.( d8 | g8) r r4 } >>
  \layout { } \midi { \tempo 4 = 100 } }''', 'The upbeat and bars 1-4: the rondo’s tune, A.'),
# Chopin, Nouvelle étude No. 1: bars 1-5, Bote & Bock [1880] p. 128
'chopin-ex1': (r'''
\score { \new PianoStaff <<
  \new Staff { \clef treble \key f \minor \time 2/2 \tempo "Andantino."
    \tuplet 3/2 { r4 b(\p c' } \tuplet 3/2 { des' bes f' } | \tuplet 3/2 { e' b c' } \tuplet 3/2 { des' bes f' } |
    \tuplet 3/2 { e' b c' } \tuplet 3/2 { des' c' d' } | \tuplet 3/2 { f' e' f' } \tuplet 3/2 { aes' g' aes' } | f'4) r r2 }
  \new Staff { \clef bass \key f \minor \time 2/2
    R1 | R1 | R1 | R1 | f,8\p\sustainOn c f aes c' aes f c } >>
  \layout { } \midi { \tempo 2 = 46 } }''', 'Bars 1-5: four bars of the right hand alone; the left hand starts in bar 5.'),
'chopin-ex2': (r'''
\score { \new PianoStaff <<
  \new Staff { \clef treble \key f \minor \time 2/2 \omit Score.BarNumber
    \tuplet 3/2 { r4^\markup { \small \italic "bar 9" } c'( aes' } \tuplet 3/2 { g' f' b' } | }
  \new Staff { \clef bass \key f \minor \time 2/2 f,8\sustainOn c f aes c' aes f c\sustainOff } >>
  \layout { } \midi { \tempo 2 = 40 } }''', 'Bar 9, hands together: three notes against four in each half of the bar.'),
}
for k, (body, cap) in EX.items():
    f = f'{OUT}/{k}.ly'; open(f, 'w').write(HEAD + body)
    r = subprocess.run([LP, '-dbackend=svg', '-dcrop', '-o', f'{OUT}/{k}', f], capture_output=True, text=True)
    if r.returncode: print(r.stderr); sys.exit(1)
    svg = f'{OUT}/{k}.cropped.svg' if os.path.exists(f'{OUT}/{k}.cropped.svg') else f'{OUT}/{k}.svg'
    s = open(svg).read()
    s = re.sub(r'(fill|stroke)="(black|#000000|currentColor)"', r'\1="#26296b"', s)
    s = s.replace('<svg ', '<svg fill="#26296b" ', 1)
    open(f'{OUT}/{k}.svg', 'w').write(s)
    for x in os.listdir(OUT):
        if x.startswith(k + '.') and x.endswith(('.cropped.svg',)) : os.remove(f'{OUT}/{x}')
    print(k, 'ok', os.path.exists(f'{OUT}/{k}.midi') or os.path.exists(f'{OUT}/{k}.mid'))
open(f'{OUT}/captions.txt', 'w').write('\n'.join(f'{k}\t{c}' for k, (b, c) in EX.items()))
