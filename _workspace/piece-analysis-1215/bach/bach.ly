\version "2.24.0"
% J. S. Bach, Fantasia in C minor, BWV 906 (the Fantasia only).
% Typed by Piano Butler (16 Dec 2026) from Johann Sebastian Bach's Werke, Bach-Gesellschaft edition, vol. 36
% (Breitkopf & Haertel, 1890), pp. 145-147 (Public Domain), bar by bar; system breaks as in that edition so the two
% can be laid side by side. Absolute pitches. Hand-crossing notes (LH printed on the upper staff) are written in the
% lh part with \toU ... \toD (staff change), so the engraving matches the print and notes.json keeps the hand.
\header { tagline = ##f }
\paper { indent = 0 paper-width = 210\mm paper-height = 297\mm ragged-last-bottom = ##t ragged-bottom = ##t system-system-spacing = #'((basic-distance . 34) (minimum-distance . 34) (padding . 14) (stretchability . 0)) }
global = { \key c \minor \time 4/4 }
toU = \change Staff = "u"
toD = \change Staff = "d"
% editorial accidental printed in brackets above an ornament (BGA prints e.g. "(#)" over a mordent)
ornAcc = #(define-event-function (acc) (string?) #{ ^\markup \tiny \concat { "(" \musicglyph #acc ")" } #})
% ornaments as printed in BGA (the MIDI file midi.ly redefines these for playback):
cad = -\downprall   % hooked trill sign (curve + zigzag), bars 1, 2, 17, 18, 34, 35, 37
trl = -\prallprall  % long zigzag over the quarter in bar 8
mor = -\mordent
pra = -\prall
tur = -\turn
#(set-global-staff-size 17)
\layout { \context { \Score \override TupletBracket.bracket-visibility = #'if-no-beam \override NonMusicalPaperColumn.line-break-permission = ##f } }
% T { ... } = sixteenth-note triplets, grouped by the quaver (BGA prints the "3" only on the first groups)
T = #(define-music-function (m) (ly:music?) #{ \tuplet 3/2 8 { $m } #})
sharpA = "accidentals.sharp"
natA = "accidentals.natural"
rh = { \global
  % 1-2
  \T { c'''16 g'' ees'' c'' g' ees' } c'8 <ees'' g'' c'''>8 <ees'' g'' c'''>8 <d'' b''>8 f''8.\cad e''32 f'' |
  \T { bes''16 g'' e'' c'' g' e' } c'8 <c'' g'' bes''>8 << { <g'' bes''>8 <f'' a''>8 } \\ { c''4 } >> c''8.\cad b'32 c'' | \break
  % 3-4
  \T { aes''16 f'' d'' b' f' d' } b8 <b' d'' f'' aes''>8 <b' d'' f'' aes''>8 <c'' ees''! g''>8 r4 |
  \T { r16 c'' d'' ees'' f'' g'' aes'' g'' f'' ees'' d'' c'' b' d'' c'' b' a' g' f' aes'! g' f' ees' d' } | \break
  % 5-6
  ees'8\mor c'8 \T { r16 d'' ees'' e'' f'' fis'' g''( f'') a'' ees''( d'') g'' c''( b') d'' aes'!( g') f'' } |
  e''16 des'' bes'! g'~ \T { g' c'' des'' d'' ees'' e'' f''( e'') g'' des''( c'') f'' bes'( a') c'' aes'!( g') ees''! } | \break
  % 7-8
  d''16 b' aes' f' \T { r16 f'' ees'' d'' c'' b' } b'16 c'' g' ees' \T { r16 ees'' d'' c'' b' c'' } |
  << { ees'4\trl\ornAcc \natA ~ ees'8. d'32 ees' <c' ees'>8 <b d'>8 r4 } \\ { r16 c' c' c' c' c' c' c' s2 } >> | \break
  % 9-10
  << { s8 <e'' g'' bes''>8 <e'' g'' bes''>8 s8 s8 <f'' aes''>8 <f'' aes''>8 s8 } \\
     { \T { r16 bes' g' des' bes' g' des' bes' g' des' bes' g' c' aes' f' c' aes' f' c' aes' f' c' aes' f' } } >> |
  << { s8 <d'' f'' aes''>8 <d'' f'' aes''>8 s8 s8 <ees'' g''>8 <ees'' g''>8 s8 } \\
     { \T { ces'16 aes' f' ces' aes' f' ces' aes' f' ces' aes' f' bes g' ees' bes g' ees' bes g' ees' bes g' ees' } } >> | \break
  % 11-12
  << { s8 c''8 d''8 s8 s8 ees''8 f''8 s8 } \\
     { \T { c'!16 d' ees' f' g' aes' b aes' g' f' ees' d' ees' f' g' aes' bes' c'' d' c'' bes' aes' g' f' } } >> |
  << { s2 s8 ees''8 ees''8 s8 } \\
     { \T { g'16 ees'' d'' c'' bes' aes' g' bes' ees'' f' aes' d'' ees'' bes' g' c'' aes' ees' bes' g' ees' aes' f' d' } } >> | \break
  % 13-14   (bar 13: RH notes aes, g, bes printed on the lower staff, beamed with the RH)
  << { s8 ees''8 ees''8 s8 s2 } \\
     { \T { g'16 ees' bes aes' ees' c' g' ees' bes f' d' \toD aes g bes \toU ees' c' ees' aes' } ees'8( d'16.\pra) ees'32 } >> |
  ees'8 ees''8~ \T { ees''16 bes' a' aes' g' fis' } g'8 d''8~ \T { d''16 ees'' e'' f'' fis'' g'' } | \break
  % 15-16
  bes'4\pra~ \T { bes'16 a' g' fis' g' e' f' d' f' a' c'' ees''! a'' ees'' d'' c'' bes' a' } |
  \T { bes'16 d'' g'' ees'' d'' c'' bes' a' g' a' g' fis' } g'16 d' b g r4 \bar ":|.|:" | \break
  % 17-18
  \T { g''16 d'' bes' g' d' bes } g8 <d'' g'' bes''>8 <d'' g'' bes''>8 <d'' fis'' a''>8 d''8.\cad cis''32 d'' |
  \T { c'''16 a'' fis'' d'' a' fis' } d'8 <d'' fis'' a'' c'''>8 <d'' g'' c'''>8 <d'' g'' b''>8 d''8.\cad cis''32 d'' | \break
  % 19-20
  \T { f''!16 d'' b' aes' f'! d' } b8 f''8~ \T { f''16 g'' ees'' c'' g' ees' } c'8 ees''8~ |
  \T { ees''16 c'' a' ges' ees' c' } a8 ees''8~ \T { ees''16 f'' d'' bes' f' d' } bes8 d''8~ | \break
  % 21-22
  \T { d''16 g' aes' a' bes' b' } c''32 b' c''8.~ \T { c''16 d'' c'' b' bes' a' } bes'8 g''8~ |
  \T { g''16 c'' des'' d'' ees'' e'' } f''32 e'' f''8.~ \T { f''16 g'' f'' e'' ees'' d'' } ees''8 c'''8~ | \break
  % 23-24
  \T { c'''16 f'' ges'' g'' aes'' a'' } bes''32 a'' bes''8.~ \T { bes''16 c''' bes'' a'' aes'' g'' } aes''4~ |
  \T { aes''16 f'' e'' f'' g'' aes'' bes'' ges'' f'' ges'' aes'' bes'' e'' bes'' g'' e'' c'' b' } c''8 r8 | \break
  % 25-26
  <a' c'' ees''!>8 s8 s8 <a' c'' ees''>8 <bes' des''>8 s8 s8 <aes'! bes' des''>8 |
  <g'! bes' des''>8 s8 s8 <g' bes' des''>8 s2 | \break
  % 27-28
  << { s8 f'8 g'8 s8 s8 aes'8 bes'8 s8 } \\ { s2 s8 \T { des'16 ees' f' g f' ees' des' c' bes } } >> |
  << { s8 \T { des''16 c'' bes' } ees''8 s8 s8 \T { r16 g' aes' ees'' g' aes' ees'' g' aes' } } \\
     { \T { c'16 aes' g' f' ees' des' c' ees' aes' bes des' g' c' ees' aes' } c''8 s4 } >> | \break
  % 29-30
  f''8 \T { r16 g' aes' f'' g' aes' f'' g' aes' } f''8 \T { r16 g' aes' f'' g' aes' f'' g' aes' } |
  f''8 \T { r16 g' aes' f'' g' aes' f'' g' aes' } f''8 \T { r16 g' aes' f'' g' aes' f'' g' aes' } | \break
  % 31-32
  ees''8 \T { bes'16 aes' g' } f'16 aes' c'' f'' d''8 \T { aes'16 g' f' } ees'16 g' bes' ees'' |
  \T { c''16 r f' bes' r e' aes' r d'! g' r c' fis' r c'' f' r c' f' r c'' f' r d' } | \break
  % 33-34
  \T { ees'!16 g' aes'! a' bes' b' c'' d'' ees'' e'' f'' fis'' g'' d'' b' g' d' b } g8 r8 |
  \T { c'''16 g'' ees'' c'' g' ees' } c'8 <ees'' g'' c'''>8 <ees'' g'' c'''>8 <d'' b''>8 f''8.\cad e''32 f'' | \break
  % 35-36
  \T { bes''16 g'' e'' c'' g' e' } c'8 <c'' g'' bes''>8 << { <g'' bes''>8 <f'' a''>8 } \\ { c''4 } >> c''8.\cad b'32 c'' |
  \T { aes''!16 f'' d'' b' f' d' b d' f' aes' b' d'' f'' d'' b' g' d' b } g8 g''8 | \break
  % 37-38
  c''8.\mor\ornAcc \natA \tur\ornAcc \natA d''16 <b' d''>8.\cad c''16 \T { c''16( b') d'' aes'( g') bes' f'( e') g' des'( c') bes'! } |
  \T { bes'16( a') c'' ges'( f') a' ees'!( d') f' ces'( bes) aes' aes'( g') bes' fes'( ees') g' des'( c'!) ees' bes( a) fis' } | \break
  % 39-40
  fis'8 g'8~ \T { g'16 a' b' c'' d'' ees'' f'! ees'' d'' f'' ees'' d'' ees'' d'' c'' d'' c'' b' } |
  \T { c''16 d'' ees'' f' ees'' d'' ees' d'' c'' d' c'' b' } c''16 g' ees' c' r4 \bar ":|." }

lh = { \global \clef bass
  % 1-2
  c,8 c8 \T { r16 g f ees d c } g8\mor\ornAcc \sharpA g,8 r4 |
  e,8 e8 \T { r16 g f e d c } f8\mor\ornAcc \natA f,8 r4 |
  % 3-4
  d,8 d8 \T { r16 f ees! d c b, ees g, a, b, c d ees c d ees f g } |
  aes!8 g f fis g8\mor\ornAcc \sharpA g,8 r4 |
  % 5-6
  \T { c,16 ees, g, c ees g } c'8 c8 c8\pra b,8 r4 |
  \T { c,16 e, g, c e g } bes8 bes,8 bes,8\pra a,8 r4 |
  % 7-8
  \T { aes,16 b, d f aes b } d'8 aes,8 \T { g,16 c ees g b c' } ees'8 g,8 |
  fis,16 fis fis fis fis fis fis fis g8~ \T { g16 g fis g d b, g, d f } |
  % 9-10   (no rests printed between the bass quavers)
  e8 s8 s8 e8 f8 s8 s8 ees8 |
  d8 s8 s8 d8 ees8 s8 s8 ees8 |
  % 11-12
  aes,8 s8 s8 bes,8 c8 s8 s8 d8 |
  ees8 aes bes bes, ees8 s8 s8 ees8 |
  % 13-14
  ees8 s8 s8 ees8 ees8 aes bes bes, |
  \T { ees16 f g a bes b } c'8 ees8 \T { d16 e fis g aes a } bes8 d8 |
  % 15-16
  \T { cis16 d e fis g gis } a8 c8 \T { c!16 c' a fis d a, } fis,8 d,8 |
  g,8 c d d, g,8~ \T { g,16 b, d } g8 r8 |
  % 17-18
  g,8 g8 \T { r16 d c bes, a, g, } d8 d,8 r4 |
  fis,8 fis8 \T { r16 a g fis e d } g8 g,8 r4 |
  % 19-20
  b8 r8 \T { g,16 b, d g b d' } c'8 c8~ \T { c16 ees g c' ees' g' } |
  a8 r8 \T { f,16 a, c f a c' } bes8 bes,8~ \T { bes,16 d f bes d' f' } |
  % 21-22
  ees'8 ees8~ \T { ees16 d ees e f fis } g32 fis g8.~ \T { g16 aes g fis f e } |
  aes8 aes,8~ \T { aes,16 g, aes, a, bes, b, } c32 b, c8.~ \T { c16 des c b, bes, a, } |
  % 23-24
  des8 des'!8~ \T { des'16 c' des' d' ees' e' } f'32 e' f'8.~ \T { f'16 f e f g aes } |
  \T { bes16 aes g aes bes c' } des'8 bes8 c'8 c8~ \T { c16 e g bes a g } |
  % 25-26
  << { \T { ges16 ees'! c' ges ees' c' ges ees' c' ges ees' c' f des' bes f des' bes f des' bes f des' bes } } \\
     { s8 a,8 a,8 s8 s8 bes,8 bes,8 s8 } >> |
  << { \T { fes16 des' bes fes des' bes fes des' bes fes des' bes ees c' aes ees c' aes ees c' aes ees c' aes } } \\
     { s8 g,!8 g,8 s8 s8 aes,8 aes,8 c8 } >> |
  % 27-28
  << { \T { f!16 g aes bes c' des' ees des' c' bes aes g aes bes c' } s8 s4 } \\ { des8 s8 s8 ees8 f8 s8 s8 g8 } >> |
  aes8 s8 s8 ees8 aes,8 s8 \clef treble c'8 c''8 |
  % 29-30
  des'8 \T { f'16 aes' c'' } des'8 c''8 d'8 \T { f'16 aes' b' } d'8 b'8 |
  c'8 \T { f'16 aes' c'' } c'8 c''8 b8 \T { f'16 aes' d'' } b8 d''8 |
  % 31-32
  c'8 \T { ees'16 g' c'' } aes''8 \T { ees'16 d' c' } bes8 \T { d'16 f' bes' } g''8 \T { des'16 c' bes } |
  \T { aes16 aes' r aes g' r aes f' r aes ees'! r a ees' r a ees' r a ees' r a c' r } \clef bass |
  % 33-34
  \T { g16 c' b c' des' d' ees' c' b bes a aes } g8 r8 \T { r16 aes, g, f, ees, d, } |
  c,8 c8 \T { r16 g f ees d c } g8\mor\ornAcc \sharpA g,8 r4 |
  % 35-36
  e,8 e8 \T { r16 g f e d c } f8\mor\ornAcc \natA f,8 r4 |
  d,8 d8 r8 c8 b,8 d8 \T { f16 g, a, b, c d } |
  % 37-38   (beats 2-4: two voices; the upper voice's g at beat 2 shares its head with the lower g, encoded once)
  \T { ees16 c bes, aes, g, f, } << { \voiceTwo g,8 g8~ g8 f8 g8 e8 } \new Voice { \voiceOne r4 aes8 d'8 bes!8 g8 } >> \oneVoice |
  f8 <ees! c'>8 <f aes!>8 <d f>8 ees8 <des bes>8 <ees g>8 <c~ ees>8 |
  % 39-40
  << { \voiceTwo \T { c16 b, a, b, c d } } \new Voice { \voiceOne d!4 } >> \oneVoice \T { ees16 c d ees f g aes! c' bes! aes g f g f ees f ees d } |
  \T { ees16 d c aes g f } g8 g,8 c,8~ \T { c,16 ees, g, } c8 r8 \bar ":|." }

% --- score ---
\score { \new PianoStaff << \new Staff = "u" \rh \new Staff = "d" \lh >> \layout { } }
