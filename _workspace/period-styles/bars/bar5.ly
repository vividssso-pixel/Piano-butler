\version "2.24.0"
\paper { indent = 0 paper-width = 120\mm paper-height = 60\mm left-margin = 2\mm right-margin = 2\mm top-margin = 2\mm bottom-margin = 2\mm
  oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f ragged-right = ##f tagline = ##f }
#(set-global-staff-size 22)
co = { \once \override NoteHead.color = #(rgb-color 0.894 0.341 0.180) \once \override Script.color = #(rgb-color 0.894 0.341 0.180) }
lay = \layout { \context { \Score \override BarNumber.break-visibility = ##(#f #t #t) \override BarNumber.font-size = #2
  \override BarNumber.font-series = #'bold \override BarNumber.self-alignment-X = #LEFT \override BarNumber.padding = #1.2
  barNumberVisibility = #all-bar-numbers-visible }
  \context { \Staff \override StaffSymbol.thickness = #1.1 } }
\score { \new PianoStaff << \set Score.currentBarNumber = #5
  \new Staff { \clef treble \key c \major \bar "" \omit Staff.TimeSignature a'8[ d'] \co c''8.[\mordent d''16] b'16[ a' g' fis'] e'[ g' fis' a'] \bar "|" }
  \new Staff { \clef bass \key c \major \omit Staff.TimeSignature c'16[\repeatTie d e fis] g[ e fis d] g8[ b, c d] \bar "|" } >> \lay }