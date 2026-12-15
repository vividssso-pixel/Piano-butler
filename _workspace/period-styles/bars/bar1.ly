\version "2.24.0"
\paper { indent = 0 paper-width = 120\mm paper-height = 60\mm left-margin = 2\mm right-margin = 2\mm top-margin = 2\mm bottom-margin = 2\mm
  oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f ragged-right = ##f tagline = ##f }
#(set-global-staff-size 22)
co = { \once \override NoteHead.color = #(rgb-color 0.894 0.341 0.180) \once \override Script.color = #(rgb-color 0.894 0.341 0.180) }
lay = \layout { \context { \Score \override BarNumber.break-visibility = ##(#f #t #t) \override BarNumber.font-size = #2
  \override BarNumber.font-series = #'bold \override BarNumber.self-alignment-X = #LEFT \override BarNumber.padding = #1.2
  barNumberVisibility = #all-bar-numbers-visible }
  \context { \Staff \override StaffSymbol.thickness = #1.1 } }
\score { \new PianoStaff << \set Score.currentBarNumber = #1
  \new Staff { \clef treble \key c \major \bar "" \time 4/4 r16 c'16[ d' e'] f'[ d' e' c'] g'8[ c'' \co b'\prall c''] \bar "|" }
  \new Staff { \clef bass \key c \major \time 4/4 r2 r16 c16[ d e] f[ d e c] \bar "|" } >> \lay }