\include "articulate.ly"
\version "2.24.0"
% Mozart, Sonata in C K. 545, III. Rondo (Allegretto).
% Typed by Piano Butler (nightly run, 16 Dec 2026) from Mozarts Werke, Serie 20 (Breitkopf & Haertel, 1878), pp. 180-181,
% IMSLP #56442 (Public Domain), bar by bar; system breaks as in that edition so the two can be laid side by side.
\header { tagline = ##f }
\paper { indent = 0 paper-width = 210\mm paper-height = 297\mm ragged-last-bottom = ##t ragged-bottom = ##t system-system-spacing = #'((basic-distance . 34) (minimum-distance . 34) (padding . 14) (stretchability . 0)) }
global = { \key c \major \time 2/4 }
rh = { \global \partial 4
  % 0-4
  <e'' g''>8-.\mf <e'' g''>-. | <c'' e''>-. r <d'' f''>-. <d'' f''>-. | <b' d''>-. r c''16(\p d'' e'' c'' | a' b' c'' cis'' d'' e'' f'' d'' | c'' b' a' g') <e'' g''>8-.\f <e'' g''>-. | \break
  % 5-9
  <c'' e''>-. r <f'' a''>-. <f'' a''>-. | <b' d''>-. r a''16( g'' f'' e'' | cis'' d'' e'' f'' a' c'' b' d'' | c''8-.) r \bar ":|." e''16(\mf fis'' g'' g'') | a''( g'' fis'' e'') d''-. d''-. d''-. d''-. | \break
  % 10-14
  e''( d'' c'' b') e'''( d''' c''' b'' | gis'' a'' b'' c''') e''( fis'' g'' a'' | g''\> fis'' e'' d'')\! <b'' d'''>8-.\p <b'' d'''>-. | <g'' b''>-. r <a'' c'''>-. <a'' c'''>-. | <fis'' a''>-. r g''16( a'' b'' g'' | \break
  % 15-20a
  dis''( e'' g'' e'' d'' b' c'' a' | g'8) r g'16( a' b' c'' | d''8-.) r b'16( c'' d'' e'' | f''8-.) r d''16( e'' f'' g'' | a''8-. aes''-. g''-. fis''-. | f''8-. r \bar "" \break
  % 20b-26
  <e'' g''>8-.\mf <e'' g''>-. | <c'' e''>-. r <d'' f''>-. <d'' f''>-. | <b' d''>-. r c''16(\p d'' e'' c'' | a' b' c'' cis'' d'' e'' f'' d'' | c'' b' a' g') <e'' g''>8-.\f <e'' g''>-. | <c'' e''>-. r <f'' a''>-. <f'' a''>-. | <b' d''>-. r a''16( g'' f'' e'' | \break
  % 27-32
  cis'' d'' e'' f'' a' c'' b' d'' | c''8-.) r r4\p | e''16( dis'' f'' e'') r4 | e''16( dis'' f'' e'') <e'' c'''>8-. <e'' c'''>-. | <c'' a''>-. r <d'' b''>-. <d'' b''>-. | <b' gis''>-. r a''16(\mf e'' c'' a' | \break
  % 33-37
  c''( bes') bes'-. bes'-. d''( cis'') cis''-. cis''-. | e''( d'') f''( e'') g''( f'') f''( e'') | e''( dis'') c'''4\sf( dis''8) | e''8 r b''16(\f gis'' e'' d'' | c'' e'' a'' gis'' a'' e'' c'' a' | \break
  % 38-42
  gis' b' e'' gis'' b'' gis'' e'' d'' | c'' e'' a'' gis'' a'' e'' c'' a' | e'8) r <c'' e''>8-.\p <c'' e''>-. | <a' c''>-. r <b' d''>-. <b' d''>-. | <gis' b'>-. r r4 | \break
  % 43-47
  e'16( dis' f' e') r4 | e'''16(\sfp dis''' f''' e''' d''' cis''' e''' d''' | d'''( c''') c'''( b'') b''( a'') a''( g'') | g''\<( f'') f''( e'') e''( d'') d''( c'')\! | bes'\>( f'' d'' bes')\! a'8(\p gis') | \break
  % 48-52
  a'8 r gis'16( d'' b' gis' | a'8) r gis'16( d'' b' gis' | a'8) r gis'16( d'' b' gis' | a'(\cresc e'' c'' a' b' f'' d'' b')\! | r4\fermata <e'' g''>8-.^\markup{\italic "poco" \dynamic "f"} <e'' g''>-. | \break
  % 53-58
  <c'' e''>-. r <d'' f''>-. <d'' f''>-. | <b' d''>-. r c''16(\p d'' e'' c'' | a' b' c'' cis'' d'' e'' f'' d'' | c'' b' a' g') <e'' g''>8-.\f <e'' g''>-. | <c'' e''>-. r <f'' a''>-. <f'' a''>-. | <b' d''>-. r a''16( g'' f'' e'' | \break
  % 59-63
  cis'' d'' e'' f'' a' c'' b' d'' | c''8-.) r b'16( f'' d'' b' | a'' g'' f'' e'' d'' f'' d'' b' | a'' g'' f'' e'' d''' c''' b'' a'' | a''( g'') f''-. e''-. e''( d'') c''-. b'-. | \break
  % 64-68
  d''8( c'') b'16( f'' d'' b' | a'' g'' f'' e'' d'' f'' d'' b' | a'' g'' f'' e'' d''' c''' b'' a'' | a''( g'') f''-. e''-. e''( d'') c''-. b'-. | c''(\f e'' g' c'' e' g' c' e' | \break
  % 69-73
  g' c'') <c'' e''>-. <e'' g''>-. <e'' g''>( <d'' f''>) <c'' e''>-. <b' d''>-. | c''( e'' g' c'' e' g' c' e' | g' c'') <c'' e''>-. <e'' g''>-. <e'' g''>( <d'' f''>) <c'' e''>-. <b' d''>-. | c''8-. <e'' g'' c'''>-. <e' c''>-. <e' c''>-. | <e' c''>4 r4 \bar "|." }
lh = { \global \clef bass \partial 4
  r4 | <a c'>8-. <a c'>-. <f a>-. r | <g b>-. <g b>-. <e g>-. r | f4.( d8 | g) r r4 |
  <a c'>8-. <a c'>-. <d f>-. r | <g b>-. <g b>-. <c e>-. r | <f a>4. <g f'>8 | <c' e'>-.[ c-.] \clef treble c'16_\markup{\italic legato}( g' e' g' | b g' d' g') \clef bass fis( d' a d') |
  g( d' b d' b, g d g) | c( a e a cis a e a) | d8 r r4 \clef treble | <e' g'>8-. <e' g'>-. <c' e'>-. r | <d' fis'>-. <d' fis'>-. <b d'>-. r \clef bass |
  << { g4.( fis8) } \\ { c4( d) } >> | g8-.[ g,-.] r4 | <g b>8-.[ g,-.] r4 | <g b>8-.[ g,-.] r4 | R2 | r4
  r4 | <a c'>8-. <a c'>-. <f a>-. r | <g b>-. <g b>-. <e g>-. r | f4.( d8 | g) r r4 | <a c'>8-. <a c'>-. <d f>-. r | <g b>-. <g b>-. <c e>-. r |
  <f a>4. <g f'>8 | <c' e'>-.[ c-.] <c' e'>-. <c' e'>-. | <a c'>-. r <b d'>-. <b d'>-. | <gis b>-. r r4 | e'16( dis' f' e') r4 | e'16( dis' f' e') \clef treble <c' e'>4 |
  <d' f'>4 <e' g'> | << { f'2 } \\ { f'8 cis' d' e' } >> | <f' a'>8 r <f' a'> r \clef bass | e16( e' gis e' b e' gis e' | e e' a e' c' e' a e') |
  e( e' gis e' b e' gis e' | e e' a e' c' e' a e' | e8) r r4 | e'16( dis' f' e') r4 | e'16( dis' f' e') <e c'>8-. <e c'>-. |
  <c a>8-. r <d b>-. <d b>-. | <b, gis>8-. r <gis b>4 | <a c'>8 <b d'> \clef treble <c' e'>[ cis'] | << { a'2 } \\ { d'8 e' f' e' } >> | <d' f'>4 \clef bass << { c'8( b) } \\ { e4 } >> |
  a16( c' e' c' e b d' b | a c' e' c' e b d' b | a c' e' c' e b d' b | a\cresc c' e' c' g d' f' d'\!) | r4\fermata r4 |
  <a c'>8-. <a c'>-. <f a>-. r | <g b>-. <g b>-. <e g>-. r | f4.( d8 | g) r r4 | <a c'>8-. <a c'>-. <d f>-. r | <g b>-. <g b>-. <c e>-. r |
  <f a>4. <g f'>8 | <c' e'>-.[ c-.] f16_\markup{\italic legato}( b g b | e c' g c' f b g b | e c' g c' f d' a d' | g e' c' e' g f' d' f') |
  \clef treble c'16( g' e' g') \clef bass f( b g b | e c' g c' f b g b | e c' g c' f d' a d' | g e' c' e' g f' d' f' | c'( e' g c' e g c e |
  g8) r g,8 r | c'16( e' g c' e g c e | g8) r g,8 r | <c, c>8-. <e, e>-. <g, g>-. <e, e>-. | <c, c>4 r4 }

\score { \articulate \new PianoStaff << \new Staff = "u" \rh \new Staff = "d" \lh >> \midi { \tempo 4 = 100 } }
