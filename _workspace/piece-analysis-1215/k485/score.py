"""Mozart, Rondo in D, K. 485: every note in one table -> the engraving (LilyPond), the sound (notes.json) and the lights.
Typed from her own modern copy (pp. 81-87; pitches, rhythms, ornaments), then compared with Mozart's own manuscript (The Morgan Library & Museum, Heineman MS 154): README.
Its fingering and its small italic loudness signs are the editor's and are NOT here.
Unit: the crotchet. Tokens: pitch or <chord> + duration (sticky); r rest, s nothing printed, R empty bar; ( ) slur, also over bar lines; ~ tie;
` wedge, ^ dot, T trill, & turn, n turn with a natural above, P short trill (all after the duration); g:a+b small notes before a note (semiquavers), q:a one small quaver, jS:a a small note slurred to the main note;
ag:a+b the small notes after the trill; 3{ ... } triplet; ' | ' a second voice; clefT / clefB."""
N = lambda p: p.replace('!', '')      # a natural is shown once in the bar
def L8(a, b, n=4): return f"{a}8 {b} " + f"{N(a)} {N(b)} " * (n - 1)
def two(a, b, c): return L8(a, b) + f"| {c}4 {N(c)} {N(c)} {N(c)}"
LD, LE = two("fis'", "a'", "d'"), two("g'", "a'", "e'")
def tune(a, b, c, d, e, n=''): return f"{a}2 g:{b} {c}4 g:{d} {e}"
T1 = tune("a''", "g''", "fis''", "e''", "d''"); T2 = "g''4.( e''8) cis''4 r"; T3 = tune("g''", "fis''", "e''", "d''", "cis''"); T4 = "a''4.( fis''8) d''4 r"
def turnfig(b, c, a, c2): return f"{b}8` g:{c} {b}16( {a} {b}8) {c2}`"
T5 = turnfig("b''", "cis'''", "a''", "cis'''") + " d'''4 r8 a''"; L5 = "g'8 b' g' a' fis' a' fis' a' | d'4 d' d' d'"
T7 = "a''8( gis'' g''! e'') g''( eis'' fis'' d'')"; L7 = "r4 <cis' e' a'> r <d' fis' a'>"
T8 = "fis''16( e''! d'' cis'' b' a' gis' a' b' cis'' d'' e'' f''! fis'' g''! gis'')"; L8b = "<a cis'>4 r r2"
def knock(p): return f"<{p}>8 <{N(p)}> r <{N(p)}> <{N(p)}> <{N(p)}> r <{N(p)}>"
def rep(t, n): return ' '.join([t] * n)
def sing(a, b, c, n): return f"{a}16 {b} {c} {N(b)} " + f"{N(a)} {N(b)} {N(c)} {N(b)} " * (n - 1)
LAE = "cis'8 a a' a gis' a g'! a"; LDS = "fis8 d d' d cis'! d c'! d"
CT, CC = "d,8( d fis, d a, d fis, d)", "d,8( a, e, a, g, a, e, a,)"
S = {
 1: (T1, "clefT " + LD), 2: (T2, LE), 3: (T3, LE), 4: (T4, LD), 5: (T5, L5), 6: (T5, L5), 7: (T7, L7), 8: (T8, L8b),
 9: (tune("a''", "g''!", "fis''", "e''", "d''"), LD), 10: (T2, LE), 11: (T3, LE), 12: (T4, LD), 13: (T5, L5),
 14: (turnfig("b''", "cis'''", "a''", "cis'''") + " d'''8 a''( g'' fis'')", "g'8 b' g' a' fis'4 r | d'4 d' d' s"),
 15: ("fis''8( e'' g'' b'') d''4 fis''8 e'' | s2 s4 cis''4", "r4 e' fis' g' | s4 g a2"),
 16: ("d''4 r8 a' d''( cis'' b' a')", "<d' fis'>4 clefB d r d"),
 17: (knock("g' a'"), "cis4( d e cis)"), 18: ("b'8 a' r a' d''( cis'' b' a') | fis'4 s2.", "d4 d, r d"),
 19: (knock("g' a'"), "cis4( d e cis)"), 20: ("b'8 a' r a' b' cis'' d'' e'' | fis'4 s2.", "d4 d, r2"),
 21: (tune("fis''", "e''", "d''", "cis''", "b'"), "d8 b fis b d b fis b"), 22: ("g''4.( ais'8) b'4 r", "e8 cis' g cis' d b fis b"),
 23: (tune("e''", "d''", "cis''", "b'", "a'!"), "cis8 a e a cis a e a"), 24: ("f''!4.( gis'8) a'4 r", "d8 b f! b cis a e a"),
 25: ("e''4.( dis''8) a''4 r", "clefT r4 <b fis'! a'> <b dis' fis'> <b dis' fis'>"), 26: ("gis''4.( b''8) d''!4 r8 b'", "clefB r4 <e b d'!> <e gis b> <e gis b>"),
 27: ("d''8( c''!) r c'' d''( c'' b' a')", "e8 a c'! a e a c' a"), 28: ("gis'8( e'') e'' e'' f''!( e'' dis'' d''!)", "e8 b d' b e gis b gis"),
 29: ("d''8( c''!) r c''& d''( c'' b' a')", "e8 a c'! a e a c' a"), 32: ("e''4 r8 b'n c''!4 r8 a'", "e8 gis b gis e a c'! a"),
 34: ("e''8 e' e' e' e' f'! fis' g'!", "<e gis>4 r r2"), 35: ("gis'8 a' ais' b' c''! cis'' d'' dis''", "R"),
 36: (tune("e''", "d''!", "cis''", "b'", "a'!"), "clefT " + two("cis'!", "e'", "a")), 37: ("d''4.( b'8) gis'4 r", two("d'", "e'", "b")),
 38: (tune("d'''", "cis'''", "b''", "a''", "gis''"), two("d'", "e'", "b")), 39: ("e'''4.( cis'''8) ais''4 r", two("e'", "g'!", "cis'")),
 40: (turnfig("b''", "cis'''", "ais''", "cis'''") + " d'''4.( gis''8)", "<d' fis'>4 r r <d' f'!>"),
 41: (turnfig("a''", "b''", "gis''", "b''") + " c'''!4.( dis''8)", "<c'! e'>4 r r clefB <fis a>"), 42: ("e''8( a'') r cis''! e''( d''! b' gis')", "e8( a cis'! a) e( b d' b)"),
 43: (sing("a'", "e''", "cis''", 4), tune("e'", "d'", "cis'", "b", "a")), 44: (sing("b'", "e''", "d''", 4), "d'4.( b8) gis4 r"),
 47: ("cis''16 a' b' cis'' d'' e'' fis'' gis'' a'' b'' cis''' d''' e'''8 r", "a4 r r r8 <cis, cis>"), 48: ("r16 d' e' fis' g'! a' b' cis'' d'' e'' fis'' g''! a''8 r", "<d, d>4 r r r8 <d, d>"),
 49: ("r8 dis'^ fis'^ a'^ c''!^ dis''^ fis''^ a''^", "<dis, dis>4 r r2"), 50: ("c'''!8^ a''^ fis''^ dis''^ c''!^ a'^ fis'^ dis'^", "r4 r8 dis'^ c'!^ a^ fis^ dis^"),
 51: ("e'8 fis'16 gis' a' b' cis''! d''! e'' fis'' gis'' a'' b'' cis'''! d'''! e'''", "<e, e>4 r r2"), 52: ("g:a'+b'+cis'' b'1T ag:a'+b'", "e8 d' gis d' e d' gis d'"),
 53: ("a'4 r r8 a''^ b''^ cis'''^", "clefT " + LAE), 54: ("d'''2( cis'''8 b'' a'' gis'')", "fis'8 a f'! a e' a d' a"),
 55: ("e'''4.( cis'''8) a''^ a''^ b''^ cis'''^", LAE), 56: ("e'''8( d'''4 e'''16 d''' cis'''8 b'' a'' gis'')", "fis'8 a f'! a e' a d' a"),
 57: ("e'''4(~ e'''16 cis''' e''' cis''' a''8) a'^ b'^ cis''^", LAE), 58: ("d''8.( e''32 fis'' e''8) d''^ cis''^ b'^ a'^ gis'^", "<a fis'>4 r r clefB <a b d'>"),
 59: ("gis'2( a'4) r", "<b d'>2( cis'4) r | a2~ a4 s"),
 60: (tune("e'", "d'", "cis'", "b", "a"), "<e, e>2 g:d cis4 g:b, a,"), 61: ("d'4.( b8) gis4 r", "d4.( b,8) gis,4 r"),
 62: ("e''4.( cis''8) g'!4 r", "<a cis'>2~ <a cis'>4 r"), 63: ("cis'''4.( ais''8) e''4 r", "<ais cis' fis'>2~ <ais cis' fis'>4 r"),
 64: (tune("fis'", "e'", "d'", "cis'", "b"), "<fis, fis>2 g:e d4 g:cis b,"), 65: ("e'4.( cis'8) ais4 r", "e4.( cis8) ais,4 r"),
 66: ("fis''4.( d''8) b'4 r", "<b d'>2~ <b d'>4 r"), 67: ("jS:c''! c'''!4.( a''!8) fis''4 r", "<a! c'! d'>2~ <a c' d'>4 r"),
 68: ("r8 d''16( e'' fis''8) fis''16( g'' a''8) fis''16( g'' a''8) a''16( b''", "R"), 69: ("c'''!8) e'''16( d''' c'''8) c'''16( b'' a''8) c'''16( b'' a''8) a''16( g''", "R"),
 70: ("fis''8) a'' gis'' g''! fis'' f''! e'' ees''", "R"),
 71: (tune("d''", "c''!", "b'", "a'", "g'"), two("b", "d'", "g")), 72: ("c''!4.( a'8) fis'4 r", two("c'!", "d'", "a")),
 73: (tune("c'''!", "b''", "a''", "g''", "fis''"), two("c'!", "d'", "a")), 74: ("d'''4.( b''8) g''4 r", two("b", "d'", "g")),
 75: (turnfig("e''", "fis''", "d''", "fis''") + " g''4 r8 d''", "c'!8 e' c' d' b d' b d' | g4 g g g"), 76: (turnfig("e''", "fis''", "d''", "fis''") + " g''8 d''( c''! b')", "c'!8 e' c' d' b4 r | g4 g g s"),
 77: ("b'8( a' c''! e'') g'4( b'8 a') | s2 s4 fis'4", "r4 a b c'! | s4 c! d2"), 78: ("g'4 r8 d' g'( fis' e' d')", "<g b>4 g, r g,"),
 79: (knock("c'! d'"), "fis,4( g, a, fis,)"), 80: ("e'8 d' r d' g'( fis' e' dis') | b4 s2.", "g,4 g, r a,"),
 81: (knock("d'! e'"), "gis,4( a, b, gis,)"), 82: ("fis'8 e' r e' a'( g'! fis' eis') | cis'!4 s2.", "a,4 a, r b,"),
 83: (knock("e'! fis'"), "ais,4( b, cis ais,)"), 84: ("g'8 fis' r fis' a'!( g' b' g') | d'4 s2.", "b,4 b, r <b d'>"),
 85: ("eis'8( fis' a' fis') dis'( e'! g' e')", "r4 <a! cis'> r <g b>"), 86: ("cis'8( d'!) r d'' g''16 a'' g'' fis'' g'' a'' b'' g''", "r4 <fis a> b8 d' g' d'"),
 87: ("fis''16 g'' fis'' eis'' fis'' g'' a'' fis'' e''! fis'' e'' dis'' e'' fis'' g'' e''", "a8 cis' fis' cis' g b e' b"),
 88: ("d''!16 e'' d'' cis'' d'' a' b' cis'' d'' e'' fis'' g'' a'' b'' cis''' d'''", "a2. d'4 | fis1"), 89: ("cis'''16 b'' d''' cis''' b'' a'' g'' fis'' a'' g'' b'' a'' g'' fis'' e'' d''", "d'1 | g4. a8 b4. gis8"),
 90: ("cis''4 r8 a'16( b' cis''8) cis''16( d'' e''8) e''16( fis''", "a4 a, r2"), 91: ("g''4) r8 b''16( a'' g''8) g''16( fis'' e''8) e''16( d''", "clefT r4 <a cis' e' g'> r2"),
 92: ("cis''4) r8 e''16( d'' cis''4) r8 e''16( d''", "r8 <bes e' g'> <a e' g'>4 r8 <bes e' g'> <a e' g'>4"), 93: ("cis''8)( g'' e'' cis''' g'' e''' d''' cis''')", "R"),
 94: ("b''8( a'' gis'' a'' gis'' a'' b'' a'')", "<a cis' e' g'>1"),
 101: ("a''8( gis'' g''! e'' g'' eis'' fis'' d'')", L7), 102: ("fis''16 e''! d'' cis'' b' a' gis' a' b' cis'' d'' e'' f''! fis'' g''! gis''", L8b), 127: (sing("d''", "a''", "fis''", 4), tune("a'", "g'", "fis'", "e'", "d'")), 103: (tune("a''", "g''!", "f''!", "e''", "d''"), two("f'!", "a'", "d'")), 104: (T2, LE), 105: (tune("g''", "f''!", "e''", "d''", "cis''"), LE),
 106: ("a''4.( f''!8) d'' f''^ g''^ a''^", "f'!8 a' f' a' f'4 r | d'4 d' d' s"), 107: ("bes''4.( g''8) e''4 r", "r2 bes'4.( g'8) | s2 des'2"),
 108: ("bes''4.( g''8) e''4 r8 g''", "e'4 r bes'4.( g'8) | c'!4 s des'2"), 109: ("bes''8( g'') bes'' bes'' bes''( g'') bes'' bes''", "<c'! e'>4 clefB <des des'> <c! c'!> <des des'>"),
 110: ("bes''2~ 3{ bes''8 b''! c'''! } 3{ cis''' d''' cis''' }", "<c! c'!>2 r2"), 111: ("3{ c'''!8 b'' bes'' } 3{ a'' aes'' g'' } 3{ ges'' f''! e'' } 3{ ees'' d'' des'' }", "R"),
 112: (tune("c''!", "bes'", "a'", "g'!", "f'!"), two("a!", "c'!", "f!")), 113: ("bes'4.( g'8) e'4 r", two("bes", "c'!", "g")),
 114: ("jS:c''! c'''!2 g:bes'' a''4 g:g'' f''!", two("a", "c'!", "f!")), 115: ("bes''4.( g''8) e''4 r8 e''", two("bes", "cis'!", "g")),
 116: ("a''8( f''! d'') d'' g''( e'' c''!) c''", "f!8( a d' a e g c'! g)"), 117: ("f''!8( d'' bes') bes' e''( c''! a') a'", "d8( f! bes f c! e a e)"),
 118: ("a'8( gis') r gis' e''( d'') r d''", "r4 <bes, d> r <bes, gis>"), 119: ("a''8( gis'') r gis'' f'''! d''' f''' d'''", "clefT r4 <bes d'> r <bes gis'>"),
 120: ("3{ cis'''8 e''' cis''' } 3{ bes'' a'' g''! } 3{ f''! a'' g'' } 3{ f'' e'' d'' }", "a'4 cis' d' f'! | r4 a2.~"), 121: ("3{ cis''8 e'' cis'' } 3{ bes' a' g' } 3{ f'! a' g' } 3{ f' e' d' }", "e'4 clefB cis d f! | a4 a,2.~"),
 122: ("3{ cis'8 e' cis' } s4 s2", "e4 3{ bes8 a g } 3{ f! a g } 3{ f e d } | a,4 s s2"), 123: ("R", "3{ cis8 a, b,! } 3{ c! cis d } 3{ dis e f! } 3{ fis g gis }"),
 124: ("R", "3{ a8 bes b! } clefT 3{ c'! cis' d'! } 3{ dis' e' f'! } 3{ fis' g'! gis' }"),
 125: (sing("d''", "a''", "fis''!", 4), tune("a'", "g'", "fis'", "e'", "d'")), 126: (sing("e''", "a''", "g''", 4), "g'4.( e'8) cis'4 r"),
 128: (sing("e''", "ais''", "g''", 4), "g'4.( e'8) cis'4 r"), 129: (sing("d''", "b''", "fis''", 4), "fis'4.( d'8) b4 r"), 130: (sing("dis''", "c'''!", "fis''", 4), "a4.( c'!8) fis'4 r"),
 131: (sing("e''", "b''", "g''", 2) + sing("dis''", "c'''!", "fis''", 2), "g8.( b16) e'4 a8.( c'!16) fis'4"), 133: ("b''16 cis'''! d''' cis''' b'' a'' g'' fis'' e'' fis'' g'' fis'' e'' d'' cis'' b'", "<g b e'>1"),
 134: ("a'8 b'16 cis'' d'' e'' fis'' g'' a'' g'' fis'' g'' a'' b'' cis''' d'''", "<a d' fis'>4 r r2"), 135: ("g:d''+e''+fis'' e''1T ag:d''+e''", "a8 g' cis' g' a g' cis' g'"),
 136: ("d''4 r d''8.( bes'16) d''8.( bes'16)", "<bes f'!>4 r r2"), 137: ("ees''4 r ees''8.( c''!16) ees''8.( c''16)", "<bes c'! a'>4 r r2"),
 138: (tune("f''!", "ees''", "d''", "c''!", "bes'"), two("d'", "f'!", "bes")), 139: ("ees''4.( c''!8) a'4 r", two("ees'", "f'!", "c'!")),
 142: ("d''8.( bes'16 f''!8) f''` d''8.( bes'16 f''8) f''`", "<bes d' f'!>4 r clefB <bes, bes>2"), 143: ("d''8.( a'16 f''!8) f''` d''8.( gis'16 f''8) f''`", "<a, a>2 <gis, gis>"),
 144: ("r16 a b! cis'! d' e' fis'! g'! a' d' e' fis' g' a' b' cis''!", "<a,, a,>4 r r2"), 145: ("d''16 a' b' cis'' d'' e'' fis'' g'' a'' d'' e'' fis'' g'' a'' b'' cis'''", "R"),
 146: ("d'''8( cis''') b''P( a'') g''P( fis'') e''P( d'')", "clefT " + sing("a", "fis'", "d'", 4)), 147: ("e''1T ag:d''+e''", sing("a", "g'", "cis'", 4)),
 148: ("d''4 r r8 d''^ e''^ fis''^", "clefB r8 d d' d cis' d c'! d"), 149: ("g''2( fis''8 e'' d'' cis'')", "b8 d bes d a d g d"), 150: ("a''4.( fis''8) d'' d''^ e''^ fis''^", LDS),
 151: ("a''8( g''4 a''16 g'' fis''8 e'' d'' cis'')", "b!8 d bes d a d g d"), 152: ("a''4(~ a''16 fis'' a'' fis'') d''8 d''^ e''^ fis''^", LDS),
 153: (turnfig("g''", "a''", "fis''", "gis''") + ' ' + turnfig("a''", "b''", "gis''", "ais''"), "<d b>2 <d fis>"),
 154: ("3{ b''8( cis''' d''' } 3{ cis''' b'' a''! } 3{ g''! a'' g'' } 3{ fis'' e'' d'') }", "<d g>4 r r2"), 155: ("q:d'' cis''4 cis''8. cis''16 cis''4 cis''", "<a e' g'>1"),
 156: ("d''4 r r2", CT), 157: ("R", "d,8( cis e, cis g, cis e, cis)"), 158: (tune("a'", "g'", "fis'", "e'", "d'"), CT), 159: ("q:d' cis'4 cis'8. cis'16 cis'4 cis'", CC),
 160: ("d'4 r r2", CT), 161: (tune("g'", "fis'", "e'", "d'", "cis'"), CC), 162: ("g:a' a''2 g:g'' fis''4 g:e'' d''", CT), 163: ("q:d'' cis''4 cis''8. cis''16 cis''4 cis''", CC),
 164: ("d''2 d''8 cis'' b' cis'' | s2 g'2", "d,8( a, fis, a, a,, a, e, a,)"), 165: ("d''2 d''8 cis'' b' cis'' | fis'2 g'", "d,8( a, fis, a, a,, a, e, a,)"),
 166: ("<fis' d''>4 r <fis' d''> r", "d,4 r <d, d> r"), 167: ("<fis' d''>2 r", "<d, d>2 r")}
for a, b in {30: 28, 31: 29, 33: 32, 45: 43, 46: 44, 95: 9, 96: 2, 97: 3, 98: 4, 99: 5, 100: 5, 132: 131, 140: 138, 141: 139}.items(): S[a] = S[b]
S[45] = (S[43][0], S[43][1]); S[36] = S[36]
DYN = {(60, 0): 'f', (62, 0): 'p', (64, 0): 'f', (66, 0): 'p', (156, 0): 'p', (157, 0): 'cresc.', (158, 0): 'p', (161, 0): 'cresc.', (162, 0): 'p', (164, 2): 'calando', (166, 0): 'pp'}
ORDER = list(range(1, 168)); LAST = 167; BL = {b: 4 for b in ORDER}; LABEL = {b: str(b) for b in ORDER}
REP_END = {59}; REP_START = set()
CUT = {b: 1 for b in (16, 53, 78, 90, 148)}; TAIL = {b: b + 200 for b in CUT}; BASE = {t: b for b, t in TAIL.items()}      # the cadence lands on beat 1; what comes after it begins the next piece
SORDER = [y for b in ORDER for y in ([b, TAIL[b]] if b in TAIL else [b])]
SBL = {b: CUT.get(b, 4) for b in ORDER} | {t: 3 for t in BASE}; SLABEL = LABEL | {t: '' for t in BASE}
H1, H2 = SORDER[:SORDER.index(60)], SORDER[SORDER.index(60):]; SHEARD = H1 * 2 + H2
