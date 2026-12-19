"""Satie, Gymnopedie No. 1: every note in one table -> the engraving (LilyPond), the sound (notes.json) and the lights.
Typed from the first separate edition (Paris: Erik Satie, 6 rue Cortot, 1895; BnF, Gallica btv1b520000770), then laid beside Satie's autograph
(BnF Ms. 8537, 1888; Gallica btv1b52000852z) and compared by machine with Mutopia 37 (Evin Robertson, CC0). See README.
Bars 1-78 as printed; no repeat signs. Unit: the crotchet.
A bar: (tune, chord, staff of the chord T/B, low). r rest, s empty; '~' tie into the next bar."""
C1, C2 = "r4 <b d' fis'>2", "r4 <a cis' fis'>2"
G, D = "g,2.", "d,2."
S = {1: ("R", C1, 'T', G), 2: ("R", C2, 'T', D), 3: ("R", C1, 'T', G), 4: ("R", C2, 'T', D),
 5: ("r4 fis'' a''", C1, 'T', G), 6: ("g''4 fis'' cis''", C2, 'T', D), 7: ("b'4 cis'' d''", C1, 'T', G), 8: ("a'2.", C2, 'T', D),
 9: ("fis'2.~", C1, 'T', G), 10: ("fis'2.~", C2, 'T', D), 11: ("fis'2.~", C1, 'T', G), 12: ("fis'2.", C2, 'T', D),
 17: ("cis''2.", C2, 'T', "fis,2."), 18: ("fis''2.", C1, 'T', "b,,2."),
 19: ("e'2.~", "r4 <g b>2", 'B', "e,2."), 20: ("e'2.~", "r4 <b d' g'>2", 'T', "e,2."), 21: ("e'2.", "r4 <f! a d'>2", 'B', D),
 22: ("a'4 b' c''!", "r4 <a c'! e'>2", 'T', "a,,2."), 23: ("e''4 d'' b'", "r4 <g b e'>2", 'B', D), 24: ("d''4 c''! b'", "r4 <d g b e'>2", 'B', D),
 25: ("d''2.~", "r4 <c! e a d'>2", 'B', D), 26: ("d''2 d''4", "r4 <c! fis a d'>2", 'B', D),
 27: ("e''4 f''! g''", "r4 <a c'! f'!>2", 'T', D), 28: ("a''4 c''! d''", "r4 <a c'! e'>2", 'T', D), 29: ("e''4 d'' b'", "r4 <d g b e'>2", 'B', D),
 32: ("g''2.", "r4 <b e' g'>2", 'T', "e,2."), 33: ("fis''2.", C2, 'T', "fis,2."), 34: ("b'4 a' b'", C1, 'T', "b,,2."),
 35: ("cis''4 d'' e''", "r4 <cis' e' a'>2", 'T', "e,2."), 36: ("cis''4 d'' e''", "r4 <a cis' fis' a'>2", 'T', "e,2."),
 37: ("fis'2.", "r4 <a d'> <b d' g'>", 'T', "e,2."), 38: ("<c'! e' a' c''!>2.", "", 'T', "<a, g>2."), 39: ("<d' fis' a' d''>2.", "", 'T', "<d, a, d>2."),
 72: ("f''!2.", "r4 <a d' f'! a'>2", 'T', "e,2."), 73: ("b'4 c''! f''!", "r4 <a c'! f'!>2", 'T', "e,2."), 74: ("e''4 d'' c''!", "r4 <c'! e' a'>2", 'T', "e,2."),
 75: ("e''4 d'' c''!", "r4 <a c'! f'! a'>2", 'T', "e,2."), 76: ("f'!2.", "r4 <a d'> <b d' g'>", 'T', "e,2."), 78: ("<d' f'! a' d''>2.", "", 'T', "<d, a, d>2.")}
S[77] = S[38]; INNER = {37: "r4 b, e", 76: "r4 b, e"}        # the left hand's second voice in bars 37 and 76
for a, b in {13: 5, 14: 6, 15: 7, 16: 8, 30: 25, 31: 26}.items(): S[a] = S[b]
for b in range(40, 72): S[b] = S[b - 39]                      # the second half is written out; checked bar by bar on the scan
ORDER = list(range(1, 79)); BL = {b: 3 for b in ORDER}; LABEL = {b: str(b) for b in ORDER}
# signs: (bar, beat from 0). Slurs that the print splits at a line end are one slur here; where they end is the print's own, so parallel places differ (5-9 but 44-47, 13-19 but 52-59).
SLUR = [((5, 1), (9, 0)), ((13, 1), (19, 0)), ((22, 0), (26, 0)), ((26, 2), (31, 0)), ((31, 2), (38, 0)),
        ((44, 1), (47, 0)), ((52, 1), (59, 0)), ((61, 0), (65, 0)), ((65, 2), (70, 0)), ((70, 2), (78, 0))]
HAIR = [('<', (5, 1), (7, 2)), ('>', (7, 2), (8, 2)), ('<', (13, 1), (15, 2)), ('>', (16, 0), (19, 0)), ('<', (22, 0), (24, 2)), ('>', (25, 0), (25, 2)),
        ('<', (26, 2), (28, 2)), ('>', (29, 0), (30, 2)), ('<', (31, 2), (33, 0)), ('>', (36, 1), (37, 2)),
        ('<', (44, 1), (45, 2)), ('>', (46, 0), (46, 2)), ('<', (52, 1), (54, 2)), ('>', (55, 0), (59, 0)), ('<', (61, 0), (62, 2)), ('>', (63, 0), (64, 0)),
        ('<', (65, 2), (67, 2)), ('>', (68, 0), (69, 0)), ('<', (70, 2), (72, 0)), ('>', (76, 0), (78, 0))]
DYN_UP = {(5, 1): 'pp', (44, 1): 'pp', (52, 1): 'pp'}; DYN = {(1, 0): 'pp', (9, 1): 'f', (13, 0): 'pp', (22, 0): 'p', (40, 1): 'pp', (48, 1): 'f', (61, 1): 'p'}
# the last note of these bars already belongs to the next phrase: the bar is cut there (elise/score.py, MODEL.md 9b)
CUT = {26: 2, 31: 2, 65: 2, 70: 2}; TAIL = {b: b + 200 for b in CUT}; BASE = {t: b for b, t in TAIL.items()}
SORDER = [y for b in ORDER for y in ([b, TAIL[b]] if b in TAIL else [b])]
SBL = {b: CUT.get(b, 3) for b in ORDER} | {t: 1 for t in BASE}; SLABEL = LABEL | {t: '' for t in BASE}
