#!/usr/bin/env python3
"""Styles through time, Baroque 1 (15 Dec 2026, Director's note 23:08): Invention No. 1 in C, BWV 772, bars 1 and 5,
engraved by us with LilyPond. Notes read from the Bach-Gesellschaft edition (BGA vol. 3, Leipzig: Breitkopf und Härtel,
1853, p. 1; IMSLP #00747, read in her Chrome 15 Dec 2026) and checked against the Mutopia Project's encoding of that
edition (bach-invention-01.ly, voices one and two, bars 1 and 5): every pitch, rhythm and sign the same.
Bar 1: right hand r16 c' d' e' f' d' e' c' g'8 c'' b'(short trill) c''; left hand r2 r16 c d e f d e c.
Bar 5: right hand a'8 d' c''8.(mordent) d''16 b' a' g' fis' e' g' fis' a'; left hand c'16 (tied from bar 4) d e fis g e fis d g8 b, c d.
The ornament sign and the note it stands on in coral (the rest navy); the bar number shown.
Usage: bars.py <out dir>   -> bar1.svg, bar5.svg"""
import os, re, subprocess, sys
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HEAD = r'''\version "2.24.0"
\paper { indent = 0 paper-width = 120\mm paper-height = 60\mm left-margin = 2\mm right-margin = 2\mm top-margin = 2\mm bottom-margin = 2\mm
  oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f ragged-right = ##f tagline = ##f }
#(set-global-staff-size 22)
co = { \once \override NoteHead.color = #(rgb-color 0.894 0.341 0.180) \once \override Script.color = #(rgb-color 0.894 0.341 0.180) }
lay = \layout { \context { \Score \override BarNumber.break-visibility = ##(#f #t #t) \override BarNumber.font-size = #2
  \override BarNumber.font-series = #'bold \override BarNumber.self-alignment-X = #LEFT \override BarNumber.padding = #1.2
  barNumberVisibility = #all-bar-numbers-visible }
  \context { \Staff \override StaffSymbol.thickness = #1.1 } }
'''
BARS = {
 'bar1': (1, r'''\time 4/4 r16 c'16[ d' e'] f'[ d' e' c'] g'8[ c'' \co b'\prall c''] \bar "|"''',
              r'''\time 4/4 r2 r16 c16[ d e] f[ d e c] \bar "|"'''),
 'bar5': (5, r'''\omit Staff.TimeSignature a'8[ d'] \co c''8.[\mordent d''16] b'16[ a' g' fis'] e'[ g' fis' a'] \bar "|"''',
              r'''\omit Staff.TimeSignature c'16[\repeatTie d e fis] g[ e fis d] g8[ b, c d] \bar "|"'''),
}
for k, (n, rh, lh) in BARS.items():
    ly = HEAD + r'''\score { \new PianoStaff << \set Score.currentBarNumber = #%d
  \new Staff { \clef treble \key c \major \bar "" %s }
  \new Staff { \clef bass \key c \major %s } >> \lay }''' % (n, rh, lh)
    f = f'{OUT}/{k}.ly'; open(f, 'w').write(ly)
    r = subprocess.run(['lilypond', '-dbackend=svg', '-dcrop', '-dno-point-and-click', '-o', f'{OUT}/{k}', f], capture_output=True, text=True)
    if r.returncode: print(r.stderr); sys.exit(1)
    s = open(f'{OUT}/{k}.cropped.svg').read()
    s = re.sub(r'<g color="rgb\(89\.4000%, 34\.1000%, 18\.0000%\)">.*?</g>\s*</g>', lambda m: m.group(0).replace('currentColor', '#e4572e'), s, flags=re.S)
    assert s.count('#e4572e') >= 2, 'coral sign and note'
    s = re.sub(r'(fill|stroke)="(black|#000000|currentColor)"', r'\1="#26296b"', s)
    s = s.replace('<svg ', '<svg fill="#26296b" ', 1)
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]   # room on the left for the brace
    s = s.replace(re.search(r'viewBox="[^"]+"', s).group(0), 'viewBox="%.4f %.4f %.4f %.4f"' % (vb[0] - 1.2, vb[1], vb[2] + 1.2, vb[3]), 1)
    open(f'{OUT}/{k}.svg', 'w').write(s); os.remove(f'{OUT}/{k}.cropped.svg')
    if os.path.exists(f'{OUT}/{k}.svg'): print(k, 'ok', len(s))
