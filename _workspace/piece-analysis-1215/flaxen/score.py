"""Debussy, La fille aux cheveux de lin (Préludes, Book 1, no. 8): every note in one table -> the engraving (LilyPond), the sound (notes.json) and the lights.
Typed from the first edition, Paris: Durand, 1910 (D. & F. 7687, separate issue; archive.org lafilleauxcheveu00debu). README: what stands differently.
Unit: the crotchet. S[bar] = (right-hand staff, left-hand staff); ' | ' parts the voices of a staff (up to three). Tokens: pitch or <chord> + duration (sticky) + marks;
r rest, s nothing printed, R empty bar; ~ tie (after a pitch inside a chord: only that note); ( ) slur; - tenuto; ^ dot; A arpeggio; L a tie that goes on to the other hand; W the tie waits (it passes over a note);
c: a small note before the beat's note, tied to it; 3{ } triplet; clefT / clefB; U D N the stems that follow go up / down / free. The low notes of the right hand in bars 24-26 stand on the left-hand staff, as printed (RIGHT)."""
S = {
 1: ("des''4~( des''8 bes'16 ges' es'8 ges'16 bes'", "clefB R"),
 2: ("des''8 bes'16 ges' es'8 ges'16 bes' ges'8) ges'16-( es' | s2 s8 <ges ces'>8", "r4 r r8 <ces es>8("),
 3: ("ges'8 f'16 es' des'2~) | <ges bes>2.~", "<ges, des>2.~)"),
 4: ("des'2( es'8 ges') | <ges bes>2 r4", "<ges, des>2 r4"),
 5: ("<des' f' as'>4.( <des' f' des''>8 <es' ges' bes'>8 <des' ges'>16 bes'", "<des as>4.( <bes, f bes>8 <es bes>8 <ges bes>"),
 6: ("as'8 des'' <d'! f' bes'>4 <es' bes' es''>4~-) | <des' f'>4 s2", "<des as>4 <bes, f bes>4 <es, bes, g! bes>4~-)"),
 7: ("<es' bes' es''>4 bes'4.-( ces''8)", "<es, bes, g bes>4 r r"),
 8: ("des''4~( des''8 bes'16 ges' es'8 ges'16 bes' | des'2 es'4", "<f ges! bes>2( <ges as c'!>4"),
 9: ("des''8 bes'16 ges' es'8 ges'16 bes' ges'8) ges'16( es' | des'4 es' <bes des'>8 <as ces'!>", "<f ges! bes>4 <ges as c'!>4) es4( | s2 r8 des,8("),
 10: ("ges'8 f'16 es' des'2~) | <ges bes>2. | s4 des'4~( des'16 ces' bes~W as)", "des2.L) | ges,2.~)"),
 11: ("des'2 r8 bes16( des' | ges8 s8 s2 | bes2 s4", "s8 f16( es des4~ des16 ces bes, as,) | <ges, des>2."),
 12: ("es'8 ges'16 as' ces''8 des'' es'' ges''~ | <ces' des'>2.A", "<des as>2.A | <ges,,~ des, ges,>2."),
 13: ("ges''8 f''16 es'' des''4~ des''16 ces'' bes' as') | <ges' bes'>2 r4", "<des ges bes des'>2 s4 | ges,,2 ges,,4-"),
 14: ("ges'16( as' bes'8~ bes'16 as' ges'8~ ges'16 f' es'8~ | es'8. f'16 es'8. des'16 ces'8. bes16", "<ges ces'>8.( <as des'>16 <ges ces'>8. <f bes>16 <es as>8. <des ges>16"),
 15: ("es'16 des' ces'8~ ces'16 des' fes'! as' ces'' des'' fes''! as'') | as2.", "<ces fes!>2.) | r4 ges,,2-"),
 16: ("ces'''8-( bes''16 as'' ges''2) | <ces'' es''>2.", "<ges ces' es' ges'>2. | c:ces, ces,2."),
 17: ("bes''8( as''16 ges'' es''4~ es''8 des''16 ces'') | ces''4 f'2", "<as es' ges'>4( <des as ces'>2)"),
 18: ("bes'8( as'16 ges' es'4~) es'8 es'16( c'! | ces'4 s2", "<as, es ges>4( <f as bes>2) | s4 bes,,2 | s4 D bes,8 r8 U bes,4~-"),
 19: ("<g! bes es'>2) c'!8-( es'16 c' | s2 <f as bes>4", "D s8 bes,8~ bes,2~ | es,2. | U bes,8 bes,16( c! es f g! bes)L s4"),
 20: ("<g! bes es'>2) c''!8( es''16 c'' | s8 bes16( c'! es' f' g'! bes') <f' as' bes'>4", "bes,8 bes,16( c! es f g! bes)L c'!8( es'16 c' | es,2 <es bes>4"),
 21: ("es''8) bes'16( c''! es'' f'' g''! bes'') es'''4~- | <g'! bes'>2 <es'' ges''! ces'''!>4~", "es'8) bes16( c'! clefT es' f' g'! bes') <ces'! es' ges'! ces''!>4~- | <es bes>8 s8 s2"),
 22: ("es'''8( 3{ des'''16 es''' des''' } bes''8) as''8~-( as''16 ges'' f'' es'') | <es'' ges'' ces'''>8 <f'' as''> <es'' ges''> <as' c''! es''>4.", "<ces' es' ges' ces''>8( <des' f' as' des''> <es' ges' bes'>) clefB <es as c'! es'>4.- | s4. r8 as,4"),
 23: ("es''8( 3{ des''16 es'' des'' } bes'8) <es' as'>4( ges'16 <f' as'>) | <es' ges' ces''!>8 <f' as'> <es' ges'> s4 ces'!8", "<ces ges ces'!>8( <des as des'> <es bes>) <as c'!>4 s8 | s2 s8 des8~"),
 24: ("<es' bes'>8.( <des' ges'>16 <bes es'>8 <des' ges'> <es' bes'> <ges' des''>", "bes8. ges16 es8 ges bes des' | <ges, des>8.( <es, bes,>16 <des, ges,>8 <es, bes,> <ges, des> <bes, es>"),
 25: ("<es' bes'>8 <des' ges'> es'4 ges')", "bes8 ges <es bes>4 <ges ces'> | <ges, des>8 <es, bes,> <ces, ges,>4 <des, as,>)"),
 26: ("<es' bes'>8.( <des' ges'>16 <es' bes'>8 <des' ges' des''> <es' bes' es''> <ges' des'' ges''>", "bes8. ges16 bes8 s4. | <ges, des>8.( <bes, es>16 <des ges>8 <es bes> <ges des'> <bes es'>"),
 27: ("<bes' es'' bes''>8 <ges' des'' ges''>) <ces' bes'>4-( <as des'>-)", "s2. | <des' ges'>8 <bes es'>) <as, es ges>4-( <des f>-)"),
 28: ("r4 r r8 des'''~-( | <ges ces' es' ges'>2.~", "<ges, ces>2.~ | ces,2.~"),
 29: ("des'''4~ des'''8 bes''16 ges'' es''8 ges''16 bes'' | <ges ces' es' ges'>2.", "<ges, ces>2. | ces,2.~"),
 30: ("des'''8 bes''16 ges'' es''8 ges''16 bes'' ges''8) ges''16( es''", "ges'2 as'4 | ces,2. | <ges ces' es'>2."),
 31: ("ges''4 f'' es'' | <ges' bes'>2.", "<ges bes es'>2. | <es, bes,>2.("),
 32: ("des''4. ces''8 bes' as') | <des' ges'>2.", "s2. | <ges, des bes>2.)"),
 33: ("ges'16( as' bes'8~ bes'16 as' ges'8~ ges'16 f' es'8~ | es'8. f'16 es'8. des'16 ces'8. bes16", "<ges ces'>8.( <as des'>16 <ges ces'>8. <f bes>16 <es as>8. <des ges>16"),
 34: ("es'16 des' es'8~ es'16 des' es'8~ es'16 des' es'8~) | as8. bes16 ces'8. bes16 as8. bes16", "<ces f>8. <des ges>16 <es as>8. <des ges>16 <ces f>8. <des ges>16"),
 35: ("es'16^( <des' ges'>^ <es' as'>^ <ges' ces''>^ <as' des''>^ <ces'' es''>^ <des'' ges''>^ <es'' as''>^) 3{ <ges'' ces'''>8^( <as'' des'''>^ <ces''' es'''>^) } | ces'2. s", "<es as>2.)"),
 36: ("<ges'' bes'' des''' ges'''>2.~", "clefT <ges' bes' des''>2.~A | <ges des'>2.~A"),
 37: ("<ges'' bes''~ des'''~ ges'''>2.", "<ges' bes' des''>2.~ | <ges des'>2.~ | U <des' des''>4-AH r r"),
 38: ("D <bes'' des'''>2.~ | U <ges'' ges'''>4-AH r r", "<ges' bes' des''>2.~ | <ges des'>2.~"),
 39: ("<bes'' des'''>4 r r", "<ges' bes' des''>4 r r | <ges des'>4 s2")}
S[35] = ("es'16^( <des' ges'>^ <es' as'>^ <ges' ces''>^ <as' des''>^ <ces'' es''>^ <des'' ges''>^ <es'' as''>^) 3{ <ges'' ces'''>8^( <as'' des'''>^ <ces''' es'''>^) } | ces'2.", "<es as>2.)")
# loud and soft, as printed; > and < open a hairpin, ! closes it
DYN = {(1, 0): 'p', (1, .5): 'sans rigueur', (2, 2.5): '>', (2, 2.9): '!', (6, 1): '<', (6, 2): '!', (7, 0): 'p', (10, .5): 'dim.', (12, 0): 'p', (12, 1.75): '<', (12, 2.75): '!', (13, 0): 'p>', (13, 1): '!', (14, 0): 'più p', (15, .5): '<', (15, 2.75): '!',
 (16, 0): 'p', (16, .5): '>', (16, 1.5): '!', (17, 0): 'p', (17, 2): '>', (17, 2.75): '!', (18, 0): 'p', (18, 2): '>', (18, 2.75): '!', (20, .5): '<', (20, 1.75): '!', (20, 2): 'p>', (20, 2.75): '!', (21, .5): '<', (21, 1.75): '!', (21, 2): 'mf', (22, 2): '>', (22, 2.75): '!',
 (23, 0): 'p', (23, 1.5): '>', (23, 2.5): '!', (24, 0): 'pp', (25, 1): '<', (25, 2): '!', (26, 0): 'p', (26, 1.5): '<', (26, 2.5): '!', (27, 1): '>', (27, 2): '!', (28, 0): 'pp', (30, 0): '<', (30, 1.5): '!', (32, 1.5): '>', (32, 2.5): '!', (33, 0): 'pp', (35, 0): 'perdendo', (36, 0): 'pp'}
# the words over the staff, as printed
TXT = {(1, 0): 'Très calme et doucement expressif (♩ = 66)', (11, .5): 'Cédez', (12, 0): 'Mouvᵗ', (19, 0): 'Un peu animé', (23, 1.5): 'Cédez', (24, 0): 'Mouvᵗ (sans lourdeur)', (27, 1): 'Cédez', (28, 0): 'au Mouvᵗ', (29, 0): '/très doux', (33, 0): 'Murmuré et en retenant peu à peu'}
RIGHT = {(24, 1), (25, 1), (26, 1)}      # (bar, voice): printed on the left-hand staff, played by the right hand
ORDER = list(range(1, 40)); LAST = 39; BL = {b: 3 for b in ORDER}; LABEL = {b: str(b) for b in ORDER}; REP_END = set(); REP_START = set(); CUT = {}; TAIL = {}; BASE = {}
SORDER = ORDER; SBL = BL; SLABEL = LABEL; SHEARD = ORDER
