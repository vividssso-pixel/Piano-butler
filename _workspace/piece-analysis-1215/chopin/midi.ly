\include "articulate.ly"
\version "2.24.0"
% F. Chopin, Trois Nouvelles Etudes, No. 1 in F minor (Andantino).
% Typed by Piano Butler (16 Dec 2026) from the Bote & Bock edition [c. 1880], pp. 128-129 (Public Domain),
% bar by bar; system breaks as in that edition so the two can be laid side by side.
\header { tagline = ##f }
\paper { indent = 0 paper-width = 210\mm paper-height = 297\mm ragged-last-bottom = ##t ragged-bottom = ##t system-system-spacing = #'((basic-distance . 34) (minimum-distance . 34) (padding . 14) (stretchability . 0)) }
global = { \key f \minor \time 2/2 }
rf = #(make-dynamic-script "rf")
piuf = #(make-dynamic-script (markup #:normal-text #:italic "più" #:dynamic "f"))
piuCresc = #(make-music 'CrescendoEvent 'span-direction START 'span-type 'text 'span-text "più cresc.")
rh = { \global \tempo "Andantino." \tupletSpan 2 \omit TupletBracket
  % 1-5
  \tuplet 3/2 { r4 b\p\(( c' des' bes f' } | \tuplet 3/2 { e') b( c' des' bes f' } | \tuplet 3/2 { e'\<) b( c' des') c'( d' } | \tuplet 3/2 { f'\!) e'( f' aes'\> g' aes' } | f'4\p\)) _\markup{\italic "sempre legato"} r4 r2 | \break
  % 6-10
  R1 | R1 | R1 | \tuplet 3/2 { r4 c'( aes' g' f' b' } | \tuplet 3/2 { c''\< des'' b' c'' c' bes') } | \break
  % 11-15
  \omit TupletNumber
  \tuplet 3/2 { a'\!( aes' g' f' f'' b' } | \tuplet 3/2 { c''\> ees'' des'' c'' f' g' } | \tuplet 3/2 { aes'\!)^\markup{\italic "sempre legatissimo"} e'( f' aes'\cresc b' c'' } | \tuplet 3/2 { des'' d'' f'' ees'' aes' bes' } | \tuplet 3/2 { c'') g'( aes' b' c'' ees'' } | \break
  % 16-19
  \tuplet 3/2 { e'' f'' fis'' g'' d'' f'' } | \tuplet 3/2 { e'') b'( c'' des'' bes' f'' } | \tuplet 3/2 { e'') b'( c'' des'' bes' f'' } | \tuplet 3/2 { e'') b'\dim\(( c'' des'') c''( d'' } | \break
  % 20-24
  \tuplet 3/2 { f''\)) e''( f'' aes'' g'' aes'' } | f''4\p) r4 r2 | \tuplet 3/2 { ees''!4( f'' ees'' f'' ees'' f'' } | \tuplet 3/2 { des'' ees'' des'' ees'' des'' ees'' } | \tuplet 3/2 { c''\< des'' c'' des'' c'' des'' } | \break
  % 25-29
  \tuplet 3/2 { b'\!) fis'\cresc( g' aes' f' c'' } | \tuplet 3/2 { b'\!) fis'\>( g' aes' f' c'' } | \tuplet 3/2 { b'\!) fis'( g'\dim aes' g' a' } | \tuplet 3/2 { c'' b' c'' ees'' d'' ees'' } | c''4\p) r4 r2 | \break
  % 30-34
  \tuplet 3/2 { bes'!4( c'' bes' c'' bes' c'' } | \tuplet 3/2 { aes'\cresc bes' aes' bes' aes' bes' } | \tuplet 3/2 { ges' aes' ges' aes' ges' aes' } | \tuplet 3/2 { f'\!) f''(_\markup{\italic dolce} ees'' des'' aes' bes' } | \tuplet 3/2 { ces''\< bes'' aes'' ges'' ees'' ges'' } | \break
  % 35-39
  \tuplet 3/2 { aes'\! ges'' f'' ees''\dim ces'' ees'' } | \tuplet 3/2 { f'\! ees'' des'' ces''\> aes' ces'' } | \tuplet 3/2 { bes\!) f'\cresc( e' ees' d' f' } | \tuplet 3/2 { bes ces''-> bes' a' aes' f''-> } | \tuplet 3/2 { ees'' d'' ces'''-> bes'' a'' aes'') } | \break
  % 40-44
  \tuplet 3/2 { f''( des'' ces'' bes' des' ces' } | \tuplet 3/2 { bes\f)_\markup{\italic agitato} d'( ees' f' ges' a' } | \tuplet 3/2 { bes' ces'' a' bes' des' ces' } | \tuplet 3/2 { bes d' f' ees' ees'' a' } | \tuplet 3/2 { bes' des'' ces'' bes' ees' f' } | \break
  % 45-49
  \tuplet 3/2 { ges'\piuCresc) d'( ees' ges' bes' b' } | \tuplet 3/2 { c'' des'' b' c'' ees' des' } | \tuplet 3/2 { c' e' ges' f' f'' b' } | \tuplet 3/2 { c'' ees'' des'' c'' g'! bes' } | \tuplet 3/2 { a'\rf) e'( f' ges' ees' bes' } | \break
  % 50-54
  \tuplet 3/2 { a') e'( f' ges' ees' c'' } | \tuplet 3/2 { b'\piuf) fis'\<( g' aes'! f' c'' } | \tuplet 3/2 { b') fis'( g' aes' f' aes'' } | \tuplet 3/2 { g''\> f'' e'' f'' ees'' des'' } | \tuplet 3/2 { ees'' des'' c'' bes' aes' ges') } | \break
  % 55-59
  \tuplet 3/2 { f'\!( e'\dim b' des'' c'' d'' } | \tuplet 3/2 { f'' e'' f'' aes'' g'' aes'' } | f''1\p) | \tuplet 3/2 { ees''!4\pp( f'' ees'' f'' ees'' f'' } | \tuplet 3/2 { des'' ees''\< des'' ees'' des'' ees'') } | \break
  % 60-67
  \tuplet 3/2 { ces''\!( des''\< ces'' des'' ces'' des'' } | \tuplet 3/2 { bes'\> ces'' bes' ces'' bes' ces'' } |
  \override TextSpanner.bound-details.left.text = \markup{\italic "rit."} \tuplet 3/2 { bes'\dim\startTextSpan c'' bes' c'' bes' f' } | \tuplet 3/2 { g' aes' g' aes' g' bes } | des'2 <g c' e'>2) | <aes c' f'>2\! r2\stopTextSpan \clef bass |
  <f aes>2(\pp^\markup{\italic lento} <f aes>2 | <f aes>1)\fermata \bar "|." }
lh = { \global \clef bass
  R1 | R1 | R1 | R1 |
  f,8\sustainOn c f aes c' aes f c |
  f, c f aes c' aes f c | f, c f aes c' aes f c | f, c f aes c' aes f c | f, c f aes c' aes f c\sustainOff | e,\sustainOn c g bes c' bes g c\sustainOff |
  f,\sustainOn c f aes c' aes f c\sustainOff | e,\sustainOn c g bes c' bes g c\sustainOff | f,\sustainOn c f aes c' aes f c\sustainOff | g,\sustainOn ees bes des' ees' des' bes ees\sustainOff | aes,\sustainOn ees aes c' ees' c' aes ees\sustainOff |
  b,\sustainOn f g d' f' d' aes g\sustainOff | c\sustainOn g bes c' e' c' bes g\sustainOff | c\sustainOn g bes c' e' c' bes g\sustainOff | c\sustainOn g bes c' e' c' bes g\sustainOff |
  c\sustainOn g bes c' e' c' bes g\sustainOff | f,\sustainOn c f aes f' c' aes f\sustainOff | f,\sustainOn c f aes ees' c' aes f\sustainOff | f,\sustainOn des f aes des' aes f des\sustainOff | f,\sustainOn des f aes c' aes f des\sustainOff |
  g,\sustainOn d f g b g f d\sustainOff | g,\sustainOn d f g b g f d\sustainOff | g,\sustainOn d f g b g f d\sustainOff | g,\sustainOn d f g b g f d\sustainOff | c,\sustainOn g, c ees c' g ees c\sustainOff |
  c,\sustainOn g, c ees g ees c g,\sustainOff | c,\sustainOn aes, c ees aes ees c aes,\sustainOff | c,\sustainOn aes, c ees aes ees c aes,\sustainOff | des,\sustainOn aes, des f aes f des aes,\sustainOff | des,\sustainOn aes, des f aes f des aes,\sustainOff |
  des,\sustainOn aes, des f aes f des aes,\sustainOff | des,\sustainOn aes, des f aes f des aes,\sustainOff | d,\sustainOn aes, bes, f aes f bes, aes,\sustainOff | d,\sustainOn bes, f aes bes aes f bes,\sustainOff | bes,,\sustainOn bes, f aes bes aes f bes,\sustainOff |
  d,\sustainOn bes, f aes bes aes f bes,\sustainOff | ees,\sustainOn bes, ees ges bes ges ees bes,\sustainOff | d,\sustainOn bes, f aes bes aes f bes,\sustainOff | ees,\sustainOn bes, ees ges bes ges ees bes,\sustainOff | d,\sustainOn bes, f aes bes aes f bes,\sustainOff |
  ees,\sustainOn bes, ees ges bes ges ees bes,\sustainOff | e,\sustainOn c g! bes c' bes g c\sustainOff | f,\sustainOn c f aes c' aes f c\sustainOff | e,\sustainOn c g! bes c' bes g c\sustainOff | f,\sustainOn c ees! a c' a ees c\sustainOff |
  f,\sustainOn c ees a c' a ees c\sustainOff | f,\sustainOn d g b d' b g d\sustainOff | f,\sustainOn d f g b g f d\sustainOff | f,\sustainOn des f bes des' bes f des\sustainOff | f,\sustainOn des f bes des' bes f des\sustainOff |
  f,\sustainOn c g! bes c' bes g c\sustainOff | f,\sustainOn c g bes c' bes g c\sustainOff | f,\sustainOn c f aes c' aes f c\sustainOff | f,\sustainOn c f aes c' aes f c\sustainOff | f,\sustainOn des f aes des' aes f des\sustainOff |
  f,\sustainOn des f aes des' aes f des\sustainOff | ges,\sustainOn des ges bes des' bes ges des\sustainOff | g,!\sustainOn c e bes r2 | r1\sustainOff | r2 <c, c>2 | <f,, f,>2 r2 | <f, c>2( <f, c>2 | <f, c>1)_\fermata }
% MIDI: tempo for "Andantino." in alla breve taken as minim = 60 (crotchet = 120): an assumption, the edition prints no number.
#(define (pbVolume s) (cond ((equal? s "rf") 0.86) ((not (string? s)) 0.90) (else (default-dynamic-absolute-volume s))))
\score { \articulate \new PianoStaff << \new Staff = "u" \rh \new Staff = "d" \lh >>
  \midi { \tempo 2 = 60
    \context { \Score dynamicAbsoluteVolumeFunction = #pbVolume }
    \context { \Voice \remove "Dynamic_performer" }
    \context { \Score \consists "Dynamic_performer" } } }
