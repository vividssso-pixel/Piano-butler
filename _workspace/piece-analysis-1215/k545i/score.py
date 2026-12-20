"""Mozart, Sonata in C, K. 545, first movement: every note in one table -> the engraving (LilyPond), the sound (notes.json) and the lights.
Typed from Mozarts Werke, Serie 20 No. 15 (Breitkopf & Haertel 1878, pp. 174-176, plate W.A.M. 545; Bayerische Staatsbibliothek, bsb11363278, scans 184-186),
then compared by machine with two encodings made by others and by eye with Schlesinger's print of about 1845 (README).
The slurs and dots are those of 1878. Its p, f, cresc. and decresc. are NOT here: the first prints have no loudness at all (Baerenreiter and Henle prefaces).
Unit: the crotchet. Tokens: pitch or <chord> + duration (sticky); r rest, R empty bar; ( ) slur, also over bar lines; ~ tie; ' at the end = staccato as \\';
T trill; ag:a+b the two small notes after the trill; clefT / clefB."""
M = "c'8 g' e' g'"; U1 = "c'16 d' c' d'"
S = {
 1: ("c''2( e''4) g''", "clefT c'8( g' e' g' c' g' e' g'"), 2: ("b'4.( c''16 d'' c''4) r", "d'8 g' f' g' c' g' e' g'"),
 3: ("a''2( g''4) c'''", "c'8 a' f' a' c' g' e' g'"), 4: ("g''4( f''8T e''16 f'' e''4) r", "b8 g' d' g' c' g' e' g'"),
 5: ("a'8( b'16 c'' d'' e'' f'' g'' a'' g'' f'' e'' d'' c'' b' a'", "f'4) r r clefB <f c'>"), 6: ("g'8 a'16 b' c'' d'' e'' f'' g'' f'' e'' d'' c'' b' a' g'", "<e c'>4 r r <e c'>"),
 7: ("f'8 g'16 a' b' c'' d'' e'' f'' e'' d'' c'' b' a' g' f'", "<d c'>4 r r <d b>"), 8: ("e'8 f'16 g' a' b' c'' d'' e'' d'' c'' b' a' g' f' e'", "<c c'>4 r r <c e>"),
 9: ("d'8 e'16 f' g' a' b' cis'' d'' a' b' cis'' d'' e'' f'' g''", "<f a>1"), 10: ("a''16 b'' c'''! b'' a'' g'' f'' e'' f'' g'' a'' g'' f'' e'' d'' c''", "f4. g8 a4. fis8"),
 11: ("b'8)` g''` e''` c''` d''` g''` e''` c''`", "g,16 b, d g g, c e g g, b, d g g, c e g"), 12: ("d''4` <b' d'' g''>` g'` r", "g,4` g` g,` r"),
 13: ("R", "cis'16 d' cis' d' cis' d' cis' d' c'! d' c' d' c' d' c' d'"), 14: ("d'''8( b'') g''4.( a''16 b'' a''8) g''`", "b16 d' b d' b d' b d' b d' b d' b d' b d'"),
 15: ("g''8.T( fis''16) fis''4 r2", "c'16 d' b d' a d' b d' c' d' b d' c' d' a d'"),
 18: ("d'''4 r16 d'''( b'' g'' e''4) r16 e''( g'' e''", "clefT r16 b( d' g' b'4) r16 c'( e' g' c''4)"), 19: ("c'''4) r16 c'''( a'' fis'' d''4) r16 d''( fis'' d''", "r16 a( c' fis' a'4) r16 b( d' fis' b'4)"),
 20: ("b''4) r16 b''( g'' e'' c''4) r16 c''( e'' c''", "r16 g( b e' g'4) r16 a( c' e' a'4)"), 21: ("a''4) r16 a''( fis'' d'' b'4) r16 g''( d'' b'", "r16 fis( a d' fis'4) r16 g( b d' g'4)"),
 22: ("a'2) b'16( c''8.) dis''16( e''8.)", ' '.join(["<c' e'>8"] * 8)), 23: ("gis''16( a''8.)~ a''8 b''32( a'' gis'' a'' c'''8 a'') c'''( a'')", ' '.join(["<c' e'>8"] * 8)),
 24: ("b''8( g''!) d'''2( c'''16 b'' a'' g'')", "d'16( b' g' b' " + "d' b' g' b' " * 3), 25: ("a''1T( ag:g''+a''", "d'16 c'' fis' c'' " * 4),
 26: ("g''4) g''16( d'' g'' b'' d''' b'' g'' b'' c''' a'' fis'' a''", "<g' b'>4) r r <d' a' c''>("), 27: ("g''4) g'16( d' g' b' d'' b' g' b' c'' a' fis' a'", "<g' b'>4) r r clefB <d a c'>("),
 28: ("g'4)` <d'' b''>` <b' g''>` r", "<g b>4) <g, g>` <g, g>` r"),
 29: ("g'4 g''16( d'' g'' bes'' d''' bes'' g'' bes'' c''' a'' fis'' a''", "<g, g>4 r r clefT <d' a' c''>("), 30: ("g''4) g'16( d' g' bes' d'' bes' g' bes' c'' a' fis' a'", "<g' bes'>4) r r clefB <d a c'>"),
 31: ("g'4) r r16 g''( bes'' a'' g'' f''! e'' d''", "r16 g,( a, bes, c d e fis g4) r"), 32: ("cis''4) r r16 cis'''( e''' d''' cis''' bes'' a'' g''", "r16 a,( b,! cis d e fis gis a4) r"),
 33: ("f''!4) d''16( a' d'' f'' a'' f'' d'' f'' g'' e'' cis'' e''", "<d, d>4 r r clefT <a e' g'>("), 34: ("d''4) d'16( a d' f' a' f' d' f' g' e' cis' e')", "<d' f'>4) r r clefB <a, e g>("),
 35: ("r16 d'( e' f' g' a' b' cis'' d''4) r", "<d f>4) r r16 d'( f' e' d' c'! b a"), 36: ("r16 b'( c''! d'' e'' fis'' gis'' a'' b''4) r", "gis4) r r16 gis( b a gis f! e d"),
 37: ("r16 a''( e''' d''' c''' b'' a'' g''! f''!4) r", "c4) r clefT r16 d'( a' g' f' e' d' c'"), 38: ("r16 g''( d''' c''' b'' a'' g'' f'' e''4) r", "b4) r r16 c'( g' f' e' d' c' b"),
 39: ("r16 f''( c''' b'' a'' g'' f'' e'' d''4) r", "a4) r clefB r16 b( f' e' d' c' b a"), 40: ("r16 e''( b'' a'' gis'' f''! e'' d'' c''4) r", "gis4) r r16 a( c' b a g! f e"),
 41: ("r16 bes'( d'' c'' bes' a' g' f' e' f' g' a' bes' c'' d'' e'')", "d2) <c g bes>"),
 42: ("f''2( a''4) c'''", "clefT f'8( c'' a' c'' f' c'' a' c''"), 43: ("e''4.( f''16 g'' f''4) r", "g'8 c'' bes' c'' f' c'' a' c''"), 44: ("d'''2( c'''4) f'''", "f'8 d'' bes' d'' f' c'' a' c''"),
 45: ("c'''4( bes''8T a''16 bes'' a''4) r", "e'8 c'' g' c'' f' c'' a' c''"), 46: ("d''8( e''16 f'' g'' a'' bes'' c''' d''' c''' bes'' a'' g'' f'' e'' d''", "bes'4) r r clefB <bes f'>"),
 47: ("c''8 d''16 e'' f'' g'' a'' bes'' c''' bes'' a'' g'' f'' e'' d'' c''", "<a f'>4 r r <a f'>"), 48: ("bes'8 c''16 d'' e'' f'' g'' a'' bes'' a'' g'' f'' e'' d'' c'' bes'", "<g f'>4 r r <g e'>"),
 49: ("a'8 bes'16 c'' d'' e'' f'' g'' a'' g'' f'' e'' d'' c'' bes' a'", "<f f'>4 r r2"),
 50: ("a''4) r r <c'' a''>", "f8( g16 a bes c' d' e' f' e' d' c' bes a g f"), 51: ("<c'' g''>4 r r <c'' g''>", "e8 f16 g a b! c' d' e' d' c' b a g f e"),
 52: ("<c'' f''>4 r r <b'! f''>", "d8 e16 f g a b c' d' c' b a g f e d"), 53: ("<c'' e''>4 r r <c'' e''>", "c8 d16 e f g a b c' b a g f e d c)"),
 54: ("d''16( d' e' f' g' a' b' cis'' d'' a' b' cis'' d'' e'' f'' g''", "<f a>1"), 58: ("R", "clefT fis'16 g' fis' g' fis' g' fis' g' f'! g' f' g' f' g' f' g'"),
 59: ("g''8( e'') c''4.( d''16 e'' d''8) c''`", "e'16 g' " * 8), 60: ("c''8.T( b'16) b'4 r2", "f'16 g' e' g' d' g' e' g' f' g' e' g' f' g' d' g'"),
 63: ("g''4 r16 g''( e'' c'' a'4) r16 a'( c'' a'", "clefB r16 e( g c' e'4) r16 f( a c' f'4)"), 64: ("f''4) r16 f''( d'' b' g'4) r16 g''( b'' g''", "r16 d( f b d'4) r16 e( g b e'4)"),
 65: ("e'''4) r16 e'''( c''' a'' f''4) r16 f''( a'' f''", "clefT r16 c'( e' a' c''4) r16 d'( f' a' d''4)"), 66: ("d'''4) r16 d'''( b'' g'' e''4) r16 c'''( g'' e''", "r16 b( d' g' b'4) r16 c'( e' g' c''4)"),
 67: ("d''2) cis''16( d''8.) cis''16( d''8.)", "r8 " + ' '.join(["<f' a'>8"] * 7)), 68: ("a''2 gis''16( a''8.) gis''16( a''8.)", "clefB r8 " + ' '.join(["<fis c' ees'>8"] * 7)),
 69: ("g''!8( a''16 b'' c''' d''' e''' d''' c''' b'' a'' g'' f'' e'' d'' c''", "g16( e'! c' e' " + "g e' c' e' " * 3), 70: ("d''1T ag:c''+d''", "g16 f' b f' " * 4),
 71: ("c''4) c''16( g' c'' e'' g'' e'' c'' e'' f'' d'' b' d''", "<c' e'>4) r r <g d' f'>("), 72: ("c''4) c'16( g c' e' g' e' c' e' f' d' b d'", "<c' e'>4)` r r <g, d f>("),
 73: ("c'4) <e'' g'' c'''>` c''` r", "<c e>4)` <c c'>` <c, c>` r")}
for a, b in {16: 14, 17: 15, 55: 10, 56: 11, 57: 12, 61: 59, 62: 60}.items(): S[a] = S[b]
S[56] = (S[11][0], "g,16( b, d g g, c e g g, b, d g g, c e g"); S[57] = (S[12][0], "g,4)` g` g,` r")      # 1878 has a slur here in the left hand, none in bar 11
ORDER = list(range(1, 74)); BL = {b: 4 for b in ORDER}; LABEL = {b: str(b) for b in ORDER}
REP_END = {28, 73}; REP_START = {29}                       # both halves are repeated
# the cadence lands on beat 1 of bars 26 and 71: the bar is cut after it, and the closing figure starts the next piece (MODEL.md 9b)
CUT = {26: 1, 71: 1}; TAIL = {b: b + 200 for b in CUT}; BASE = {t: b for b, t in TAIL.items()}
SORDER = [y for b in ORDER for y in ([b, TAIL[b]] if b in TAIL else [b])]
SBL = {b: CUT.get(b, 4) for b in ORDER} | {t: 3 for t in BASE}; SLABEL = LABEL | {t: '' for t in BASE}
H1, H2 = SORDER[:SORDER.index(29)], SORDER[SORDER.index(29):]; SHEARD = H1 * 2 + H2 * 2
