\version "2.11.62"
violinone =  \relative c'' {
   fis1 ~                                                     | % 1
   fis8 b16 g \acciaccatura {fis8} e16 d cis d cis4
   \acciaccatura {b8} a4                                      | % 2
   a'2 ~ a16 fis c(  b) e( dis) a'(  g)                       | % 3
   g2~ g16 e b( a) d( cis) g'( fis)                           | % 4
   fis4. gis16( a) d,8[ d32 e fis16] ~ fis e e(  d)           | % 5
   cis16[ b b32 cis d16] ~ d8 cis16 b a2                      | % 6
   cis16[ b b32 cis d16] ~ d8 cis16 b a2                      | % 7
   cis4 ~  cis16[ d32 cis b cis a16] a'4. c,8                 | % 8
   b b' ~ b16 a g fis g4 ~  g32[ fis ( e  d) cis!16 b]        | % 9
   ais b cis8 ~ cis16 d e8 ~ e16 fis g8 ~ g fis               | % 10
   e16 d cis b  cis[ ( d32  e) d8] b2                         | % 11
   d4~ d16 fis e d b'4~ b8 a16 gis                            | % 12
   \acciaccatura{fis8} e16 a a,8 b8. ( cis32  d) cis8. b16 a4 | % 13
   d4. fis16(  e) e4. g16(  fis)                              | % 14
   fis4. a16(  g) g2                                          | % 15
   a,4 ~ a16 cis e g g e fis8 ~ fis ~ fis16 g32 a             | % 16
   d,4 ~ d16 fis a c b4. d,8                                  | % 17
   cis!16 e g4 b,8 a e'16 fis32 g ~ g16 fis8 e16              | % 18
   d32[ cis b8 cis16] d8( cis16)^\trill d d2\fermata          | % 19
}
continuo =  \relative c {
   d8 d' cis cis, b b' a a,                                   | % 1
   g g' gis gis, a a' g g,                                    | % 2
   fis fis' e e, dis dis' b b'                                | % 3
   e,, e' d! d,! cis cis' a a'                                | % 4
   d, d' cis cis, b b' gis e                                  | % 5
   a d, e e, a16( b cis d e g! fis  e)                        | % 6
   a8 d, e e, a2                                              | % 7
   a8 a' g g, fis fis' e e,                                   | % 8
   dis dis' fis b, e e' d! d,                                 | % 9
   cis cis' b b, ais b cis ais                                | % 10
   b g' e fis b, b' a! a,!                                    | % 11
   gis gis' fis fis, e e' d d,                                | % 12
   cis cis' d e a, a' g! g,!                                  | % 13
   fis fis' g g, gis gis' a a,                                | % 14
   ais ais' b b, e e' d! d,!                                  | % 15
   cis cis' a cis d d, c c'                                   | % 16
   b b, a a' g g, fis fis'                                    | % 17
   e e, d d' cis a d g                                        | % 18
   a g a a, d,2\fermata                                       | % 19
}
\score {
  \new PianoStaff <<
    \new Staff = "up" { \clef treble \key d \major \time 4/4 \violinone }
    \new Staff = "down" { \clef bass \key d \major \time 4/4 \continuo }
  >>
  \layout { }
}
