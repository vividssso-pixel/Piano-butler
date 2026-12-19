\version "2.24.0"
#(set-global-staff-size 20)
\paper { indent = 0 line-width = 62\mm ragged-right = ##f print-page-number = ##f
  oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f
  system-system-spacing = #'((basic-distance . 29) (minimum-distance . 29) (padding . 6) (stretchability . 0)) }
\header { tagline = ##f }

\score {
  \new Staff {
    \numericTimeSignature \clef treble \time 4/4 \key c \major
    \set Timing.beamExceptions = #'()
    \set Timing.baseMoment = #(ly:make-moment 1/4)
    \set Timing.beatStructure = 1,1,1,1
    \set fingeringOrientations = #'(up)
    \override Staff.TimeSignature.space-alist.first-note = #'(fixed-space . 3.6)
    \override Fingering.font-size = #-2
    \override Staff.BarLine.extra-spacing-width = #'(-1.3 . 0)
    << { \tweak output-attributes #'((id . "n0") (class . "nh")) e'4-3 \tweak output-attributes #'((id . "n1") (class . "nh")) d'4-2 \tweak output-attributes #'((id . "n2") (class . "nh")) c'2-1 | \break \tweak output-attributes #'((id . "n3") (class . "nh")) e'4-3 \tweak output-attributes #'((id . "n4") (class . "nh")) d'4-2 \tweak output-attributes #'((id . "n5") (class . "nh")) c'2-1 | \break \tweak output-attributes #'((id . "n6") (class . "nh")) c'8-1 \tweak output-attributes #'((id . "n7") (class . "nh")) c'8-1 \tweak output-attributes #'((id . "n8") (class . "nh")) c'8-1 \tweak output-attributes #'((id . "n9") (class . "nh")) c'8-1 \tweak output-attributes #'((id . "n10") (class . "nh")) d'8-2 \tweak output-attributes #'((id . "n11") (class . "nh")) d'8-2 \tweak output-attributes #'((id . "n12") (class . "nh")) d'8-2 \tweak output-attributes #'((id . "n13") (class . "nh")) d'8-2 | \break \tweak output-attributes #'((id . "n14") (class . "nh")) e'4-3 \tweak output-attributes #'((id . "n15") (class . "nh")) d'4-2 \tweak output-attributes #'((id . "n16") (class . "nh")) c'2-1 } { \repeat unfold 16 s4 } >> \bar "|."
  }
  \addlyrics { \override LyricText.font-size = #0 \override LyricSpace.minimum-distance = #1.4 \override LyricHyphen.minimum-distance = #1.2 Hot cross buns! Hot cross buns! One a pen -- ny, two a pen -- ny, hot cross buns! }
  \layout { \context { \Lyrics \override VerticalAxisGroup.nonstaff-relatedstaff-spacing.padding = #2.2 \override VerticalAxisGroup.nonstaff-unrelatedstaff-spacing.padding = #3.5 } \context { \Score \remove "Bar_number_engraver" \override SpacingSpanner.base-shortest-duration = #(ly:make-moment 1/16) } }
}
