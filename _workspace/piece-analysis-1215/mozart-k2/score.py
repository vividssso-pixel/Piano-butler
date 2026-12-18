"""Mozart, Minuet in F, K. 2: every note, typed by us from Mozarts Werke, Serie XXII No. 2 (Breitkopf & Haertel 1878, plate W.A.M. 2.4.,
IMSLP #56677, public domain), then compared with the first print (Nissen, Biographie W. A. Mozarts, Leipzig 1828, music sheet to p. 15, No. 15)
where its scans show the page (bars 9-14, 23-24). One table -> engraving, sound, lights.
Unit: the crotchet. Tokens: pitch + duration (sticky); ( ) slur; F pause; 't' before three quavers = a triplet."""
A = {1: "f''8( a'' c''4) c''", 2: "d''8( f'' bes'4) bes'", 3: "a'8( c'' f'4) e'", 4: "e'2( f'4)"}
RH = {**A, 5: "c'8( e' g'4) g'", 6: "c'8( f' a'4) a'", 7: "t c'8( e' g' bes'4) a'", 8: "a'2 g'4",
 9: "c''8( ees'' a'4) a'", 10: "bes'8( d'' g'4) g'", 11: "a'8( c'' fis'4) fis'", 12: "fis'2( g'4)",
 13: "bes'8( d'' g'4) g'", 14: "a'8( c'' f'4) f'", 15: "g'8( bes' e'4) e'", 16: "e'2( f'4)",
 17: A[1], 18: A[2], 19: A[3], 20: "e'2( f'4)F", 21: A[1], 22: A[2], 23: A[3], 24: A[4]}
LH = {1: "f2 a4", 2: "bes2 bes4", 3: "c'2 c4", 4: "f4 c f,", 5: "c2.", 6: "c2.", 7: "c4 e f", 8: "c'4 g c",
 9: "fis2.", 10: "g2.", 11: "c'4 d' d", 12: "g4 d g,", 13: "e2.", 14: "f2.", 15: "bes4 c' c", 16: "f4 c f,",
 17: "a2.", 18: "bes2.", 19: "c'2 c4", 20: "d2.F", 21: "a2.", 22: "bes2.", 23: "c'2 c4", 24: "f4 c f,"}
ORDER = list(range(1, 25)); BL = {b: 3 for b in ORDER}; REP_END = {8}      # both old editions repeat the first half only
HEARD = list(range(1, 9)) + ORDER
