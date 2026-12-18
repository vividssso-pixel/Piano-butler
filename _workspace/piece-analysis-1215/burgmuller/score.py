"""Burgmueller, L'arabesque Op. 100 No. 2: every note, typed by us from the first edition (Paris: Benoit aine [1851],
plate 410. B., IMSLP #888592, public domain) and read again on Schott [1852], plate 11509 (IMSLP #213101, public domain).
One table -> the engraving (LilyPond), the sound (notes.json) and the lights.
Event = (pitches, duration, marks). Pitches are LilyPond absolute names, 'r' a rest, 'R' a whole-bar rest.
Marks: . staccato  ^ wedge  > accent  ( ) slur  ~ tie  digits = the first edition's own fingers  F fermata
       text marks go in TEXT. Bars are counted as printed: 33 written bars, both endings counted (10 and 11; 27 and 28)."""
AE = "a c' e'"; DF = "a d' f'"; GC = "g c' e'"; GB = "g b f'"; DE = "a d' e'"
def run(a, m='', last='.'):
    n = a.split()
    return [(n[0], '16', '(' + m), (n[1], '16', ''), (n[2], '16', ''), (n[3], '16', ''), (n[4], '8', ')' + last), ('r', '8', '')]
two = lambda c, m='': [(c, '4', m), (c, '4', m)]
RH = {
 1: [('R', '2', '')], 2: [('R', '2', '')],
 3: run("a' b' c'' b' a'", '1'), 4: run("a' b' c'' d'' e''"), 5: run("d'' e'' f'' g'' a''", '1'), 6: run("a'' b'' c''' d''' e'''", '1'),
 7: [('r', '8', ''), ("e''", '8', '.3'), ("e''", '8', '('), ("f''", '8', '')],
 8: [("d''", '8', ').'), ('r', '8', ''), ("d''", '4', '>~')],
 9: [("d''", '8', '('), ("g''", '8', ''), ("d''", '8', ''), ("e''", '8', ')')],
 10: [("c''", '8', ''), ('r', '8', ''), ("e''", '4', '>5')],
 11: [("c''", '4', '('), ("c'''", '8', ').'), ('r', '8', '')],
 12: [("e''", '4.', '(5'), ("b'", '8', ')')], 13: [("c''", '4.', '('), ("a'", '8', ')')],
 14: [("e''", '4.', '('), ("b'", '8', ')')], 15: [("c''", '4.', '('), ("a'", '8', ')')],
 16: [("a''", '4.', '(>'), ("e''", '8', ')')], 17: [("f''", '4.', '(3'), ("e''", '8', ')')],
 18: [("d''", '8', '(1'), ("c''", '8', '3'), ("b'", '8', ''), ("a'", '8', ')')],
 19: [("gis'", '4', '(2'), ("e''", '4', ')5')],
 24: [('r', '8', ''), ("b'", '8', '.2'), ("b'", '8', '('), ("c''", '8', ')')],
 25: [("a'", '4', '('), ("e''", '4', ')>~')],
 26: [("e''", '8', ''), ("b'", '8', '.'), ("b'", '8', '('), ("c''", '8', ')')],
 27: [("a'", '2', '')],
 28: run("a' b' c'' b' a'"), 29: run("d'' e'' f'' g'' a''", '1'), 30: run("a'' b'' c''' b'' a''", '1'), 31: run("d''' e''' f''' g''' a'''", '1'),
 32: run("e' d' c' b a"), 33: [("c'' a''", '2', '>F')]}
LH = {
 1: two(AE, '^'), 2: two(AE, '^'), 3: two(AE), 4: two(AE), 5: two(DF), 6: two(AE),
 7: [(GC, '4', '521'), (GC, '4', '')], 8: two(GB), 9: two(GB),
 10: [("c' e'", '8', ''), ('r', '8', ''), ("e'", '4', '')], 11: [("c' e'", '4.', ''), ('r', '8', '')],
 12: run("gis a b a gis", '3'), 13: run("a b c' d' e'", '5'), 14: run("gis a b a gis", '3'), 15: run("a b c' d' e'", '5'),
 16: run("cis' d' e' d' cis'", '3'),
 17: [("d'", '16', '(5'), ("e'", '16', ''), ("f'", '16', ''), ("g'", '16', ')'), ("a'", '8', '('), ("g'", '8', ')2')],
 18: [("f'", '8', '(1'), ("e'", '8', ''), ("d'", '8', ''), ("dis'", '8', ')2')],
 19: [("e'", '8', '(1'), ("d'", '8', ''), ("c'", '8', ''), ("b", '8', ')')],
 24: two(DE), 25: two(AE), 26: two(DE), 27: two(AE), 28: two(AE), 29: two(DF), 30: two(AE), 31: two(DF),
 32: run("e d c b, a,"), 33: [("a e'", '2', 'F')]}
for a, b in ((20, 3), (21, 4), (22, 5), (23, 6)): RH[a], LH[a] = RH[b], LH[b]
# words and dynamics: bar -> list of (where: 'mid' between the staves, 'top' above, 'low' under the left hand; text; kind)
TEXT = {1: [('low', 'p', 'dyn'), ('top', 'Allegro scherzando  (♩ = 152)', 'tempo')], 3: [('mid', 'p', 'dyn'), ('mid2', 'legg.', 'it')], 5: [('mid', 'cresc.', 'it')],
 10: [('mid4', 'sf', 'dynL')], 12: [('mid', 'f', 'dyn')], 18: [('mid', 'dimin. e poco', 'it')], 19: [('mid', 'rall.', 'it')], 20: [('mid', 'p', 'dyn'), ('top', 'In tempo', 'tempo')],
 22: [('mid', 'cresc.', 'it')], 24: [('mid', 'p', 'dyn'), ('mid2', 'dolce', 'it')], 29: [('mid', 'cresc.', 'it')], 32: [('top', 'Risoluto', 'itb'), ('mid', 'f', 'dyn')], 33: [('mid', 'sf', 'dynL')]}
VOLTA = {10: '1.', 11: '2.', 27: '1.', 28: '2.'}
REP_START, REP_END = {3, 12}, {10, 27}
NBARS = 33
HEARD = list(range(1, 11)) + list(range(3, 10)) + [11] + list(range(12, 28)) + list(range(12, 27)) + list(range(28, 34))
