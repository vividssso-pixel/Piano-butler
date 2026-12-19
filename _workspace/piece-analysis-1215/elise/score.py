"""Beethoven, Klavierstueck in A minor WoO 59 (Fuer Elise): every note in one table -> the engraving (LilyPond), the sound
(notes.json) and the lights. Started from the Mutopia encoding no. 931 (Stelios Samelis, CC0, from Breitkopf 1888), then every
bar laid beside two public-domain editions: Nohl 1867 (first edition) and Breitkopf & Haertel 1888 (README: what was changed).
Bars are numbered as in scholarly editions, 1-103: pickup = 0; first endings 8 and 22, second endings 108 and 122 (printed 8, 22).
Tokens: pitch or <chord> + duration (sticky); r rest, R whole bar; ',' ends a beam; ( ) slur; { } slur over the bar line;
& % beam over the bar line; g:a+b grace notes; a:x small note; clefT clefB. 'TRIP' bars: right hand in triplets."""
T1 = "e''16 dis'' e'' b' d'' c''"; T2 = "a'8 r16 c' e' a'"; T3 = "b'8 r16 e' gis' b'"; T4 = "c''8 r16 e' e'' dis''"; T7 = "b'8 r16 d' c'' b'"; TB = "a'8 r16 b' c'' d''"
L2 = "a,16 e a r r8"; L3 = "e,16 e gis r r8"
RUN1 = "c''32 g'' g' g'' , a' g'' b' g'' , c'' g'' d'' g''"; RUN2 = "e''32 g'' c''' b'' , a'' g'' f'' e'' , d'' g'' f'' d''"
F = "f16 a c' a c' a"; rep = lambda p: ' '.join([p + '16'] + [p] * 5)
S = {0: ("e''16 dis''", "r8"), 1: (T1, "R"), 2: (T2, L2), 3: (T3, L3), 4: (T4, L2), 5: (T1, "R"), 6: (T2, L2), 7: (T7, L3), 8: ("a'4", "a,16 e a r"), 108: (TB, L2),
 9: ("e''8. , g'16 f'' e''", "c16 g c' r r8"), 10: ("d''8. , f'16 e'' d''", "g,16 g b r r8"), 11: ("c''8. , e'16 d'' c''", L2),
 12: ("b'8 r16 e' e'' r", "e,16 e e' r r clefT e'&{"), 13: ("r16 e'' e''' r r dis''", "e''16%} r r dis'' e'' r"), 14: ("e''8 r16 dis'' e'' dis''", "r16 dis'' e'' r r8"),
 122: ("a'8 r16 <e' c''> <f' c''> <e' g' c''>", "a,16 e a , <bes c'> <a c'> <g bes c'>"),
 23: ("g:f'+a' c''4 f''16. e''32", F), 24: ("e''8( d'') , bes''16. a''32", "f16 bes d' bes d' bes"), 25: ("a''16( g'' f'' e'' d'' c'')", "f16 e' <f g bes> e' <f g bes> e'"),
 26: ("bes'8 a' , a:bes' a'32 g' a' bes'", F), 27: ("c''4 d''16 dis''", F), 28: ("e''8. , e''16 f'' a'", "e16 a c' a <d d'> f"), 29: ("c''4 d''16. b'32", "g16 e' g f' g f'"),
 30: (RUN1, "clefT <c' e'>8 r16 <f' g'> <e' g'> <d' f' g'>"), 31: (RUN2, "<c' e' g'>8 , clefB <f a> <g b>"), 32: (RUN1, "clefT c'8 r16 <f' g'> <e' g'> <d' f' g'>"), 33: (RUN2, "<c' e'>8 , clefB <f a> <g b>"),
 34: ("e''32 f'' e'' dis'' , e'' b' e'' dis'' , e'' b' e'' dis''", "<gis b>8 r r"), 35: ("e''8. , b'16 e'' dis''", "R"), 36: ("e''8. , b'16( e'') , dis''{", "R"),
 37: ("e''16} , dis''( e'') , dis''( e'') , dis''{", "R"), 38: ("e''16} dis'' e'' b' d'' c''", "R"), 45: (TB, L2),
 49: ("b'8 r16 e'( e'') r", "e,16 e e' r r clefT e'&{"), 50: ("r16 e''( e''') r r dis''{", "e''16%} r r dis''( e'') r"), 51: ("e''16} r r dis'' e'' dis''", "r16 dis''( e'') r r8"),
 59: ("a'8 r r", rep("a,")), 60: ("<e' g' bes' cis''>4.", rep("a,")), 61: ("<f' a' d''>4 <cis'' e''>16 <d'' f''>", rep("a,")), 62: ("<gis' d'' f''>4 <gis' d'' f''>8", rep("a,")),
 63: ("<a' c''! e''>4.", rep("a,")), 64: ("<f' d''>4 <e' c''>16 <d' b'>", rep("<d, a,>")), 65: ("<c' fis' a'>4 <c' a'>8", rep("<dis, a,>")),
 66: ("<c' a'>8 <e' c''> <d' b'>", "<e, a,>16 <e, a,> <e, a,> <e, a,> <e, gis,> <e, gis,>"), 67: ("<c' a'>4.", "<a,, a,>16 a, a, a, a, a,"),
 70: ("<d'' f''>4 <d'' f''>8", rep("a,")), 71: ("<d'' f''>4.", rep("bes,")), 72: ("<g' ees''>4 <f' d''>16 <ees' c''>", rep("bes,")), 73: ("<d' f' bes'>4 <d' f' a'>8", rep("bes,")),
 74: ("<d' f' gis'>4 <d' f' gis'>8", "b,!16 b, b, b, b, b,"), 75: ("<c' e'! a'>4 r8", "c4 r8"), 76: ("<e' b'>8 r r", "<e gis>8 r r"),
 77: ("a16 c' e' , a' c'' e'' , d'' c'' b'", "a,,8 r <a c' e'>"), 78: ("a'16 c'' e'' , a'' c''' e''' , d''' c''' b''", "<a c' e'>8 r <a c' e'>"),
 79: ("a''16 c''' e''' , a''' c'''' e'''' , d'''' c'''' b'''", "<a c' e'>8 r <a c' e'>"), 80: ("bes'''16 a''' gis''' , g''' fis''' f''' , e''' dis''' d'''", "<a c' e'>8 r r"),
 81: ("cis'''16 c''' b'' , bes'' a'' gis'' , g'' fis'' f''", "R"), 93: ("b'8 r16 e'( e'') r", "e,16 e( e') r r clefT e'&{"), 103: ("a'8 r", "<a,, a,>8 r")}
for a, b in {15: 1, 16: 2, 17: 3, 18: 4, 19: 1, 20: 2, 21: 7, 22: 108, 39: 2, 40: 3, 41: 4, 42: 1, 43: 2, 44: 7, 46: 9, 47: 10, 48: 11, 52: 1, 53: 2, 54: 3, 55: 4, 56: 1, 57: 2, 58: 7, 68: 60, 69: 61,
             82: 1, 83: 2, 84: 3, 85: 4, 86: 1, 87: 2, 88: 7, 89: 108, 90: 9, 91: 10, 92: 11, 94: 50, 95: 51, 96: 1, 97: 2, 98: 3, 99: 4, 100: 1, 101: 2, 102: 7}.items(): S[a] = S[b]
ORDER = [0] + list(range(1, 9)) + [108] + list(range(9, 23)) + [122] + list(range(23, 104))
LABEL = {b: {0: '', 108: '8', 122: '22'}.get(b, str(b)) for b in ORDER}
BL = {b: {0: 1, 8: 2, 103: 2}.get(b, 3) for b in ORDER}        # quavers in the bar
TRIP = set(range(77, 82)); OTT = {79}                          # 8va over 79 and the first four notes of 80
VOLTA = {8: '1.', 108: '2.', 22: '1.', 122: '2.'}; REP_END = {8, 22}; REP_START = {9}    # the start-repeat sign at 9 is ours
PED = {b: b for b in (2, 3, 4, 6, 7, 9, 10, 16, 17, 18, 20, 21, 40, 41, 43, 44, 46, 83, 84, 85, 87, 88, 90, 91, 92, 97, 98, 99, 101, 102)}
PED.update({11: 13, 49: 50, 77: 81, 93: 94})
PP = {0, 77}
HEARD = list(range(0, 9)) + list(range(0, 8)) + [108] + list(range(9, 23)) + list(range(9, 22)) + [122] + list(range(23, 104))
# bars 14 and 52 are read into a clef change: the left hand is in the treble clef in 13-15, 50-52, 94-96
LTREBLE = {13, 14, 15, 50, 51, 52, 94, 95, 96, 31, 33}
# ---- phrases that start before the bar line: the bar is cut there (position in quavers); the end gets its own key, 200 + the bar's, and belongs to the next piece
CUT = {4: 2, 108: 1.5, 14: 2, 37: 2, 45: 1.5, 51: 2, 89: 1.5, 95: 2}
TAIL = {b: b + 200 for b in CUT}; BASE = {t: b for b, t in TAIL.items()}
expand = lambda bars: [y for b in bars for y in ([b, TAIL[b]] if b in TAIL else [b])]
SORDER, SHEARD = expand(ORDER), expand(HEARD)
SBL = {b: CUT.get(b, BL.get(b)) for b in ORDER} | {t: BL[b] - CUT[b] for b, t in TAIL.items()}
SLABEL = LABEL | {t: '' for t in BASE}
