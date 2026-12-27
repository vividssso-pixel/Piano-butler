#!/usr/bin/env python3
"""Harmony in music 1 to 7 (M1 to M7) on the lesson screen, HELD (Library, 27 Dec 2026, her 23:24 "다음").
  python3 _workspace/learn-screen-1223/harmony_screen.py [--marks]; then make_figs.py per chapter (m2 also takes hb-m1's first page after its own two), build_sample.py.
Handbook pages 104 to 113."""
import sys
from screen_kit import *
from src_kit import source
A = []; SRC = {}
def ch(k, **kw): c = Chapter(k, **kw); c.wide = True; A.append(c); return c
def card(c, n, b, src, cuts, what, **kw): c.fig(n, c.figs[0]['p'], b, cols=dict({'from': 'pops/' + src, 'cuts': cuts}, **kw), what=what)
def pair(c, q, a, src, what, X):      # an example card's two chords and the arrow between them, set close together: figure q the question, a the answer; gives the rings of the two chords and of one disc
    for n, s, w in ((q, src + '-q', 'the question'), (a, src, 'the answer'))[:2 if a else 1]: card(c, n, [.2, .4, .6, .1577], s, [[.15, .165, .18, .42], [.46, .165, .10, .42], [.68, .165, .18, .42]], what + ': ' + w)
    Y = lambda v: .4 + (v - .165) / .42 * .1577; return [at(x, Y(.352), .085, .124) for x in X], lambda j, i: at(X[j], Y((.47, .36, .25)[i]), .062, .032)

# 1 --------------------------------------------------------------------------------------------- Handbook 104, 105
SRC['m1'] = ('Follow a sharp to the next chord', 'In C major a sharp in a chord steps up one key, and the note it lands on shows you the chord that comes next.', 'In C major, home is the white keys. So a black key in a chord is a guest, and it shows you which chord comes next.', 'hb-guest&tab=drill&level=1')
c = ch('M1', name='Secondary dominants', hook='In C major, home is the white keys. So a black key in a chord is a guest.', hook_from=SRC['m1'][2], idea='A sharp guest pushes up one key, into the next chord.', idea_src='Handbook p. 104, REMEMBER',
       drill_title='Drill: which note is the guest?', again=[[1, 'A guest on the black keys'], [2, 'Up one key']])
c.fig('a', 104, [.070, .428, .49, .170], what='C sharp, F sharp and G sharp, each stepping up one key'); c.fig('b', 104, [.10, .655, .78, .150], what='C, D, G, C on the staff, F sharp red')
c.fig('c', 105, [.075, .165, .855, .115], 2, what='A to D minor, D to G, E to A minor'); c.fig('d', 105, [.072, .458, .86, .120], 2, what='the three chords and their names')
dk = lambda x, y: at(x, y, .046, .033); Cs, Fs, Gs = dk(.1385, .5092), dk(.3165, .5092), dk(.3755, .5092); kD, kG, kA = dk(.168, .559), dk(.346, .559), dk(.405, .559)
st = [at(x, .714, .066, .090) for x in (.196, .364, .541, .714)]; fn = at(.357, .7165, .054, .034); sm = lambda x: at(x, .2175, .048, .061); row = [at(.427, y, .70, .029) for y in (.4975, .5285, .5597)]
P = [Z(x, .222, .3125) for x in (.211, .501, .789)]
c.show(0, [0, 1, 2], 'a'); c.say(0, 0, ('a black key', [Cs, Fs, Gs])); c.say(0, 1, ('I step', Fs), ('next key', kG), ('and that', None)); c.say(0, 2, ('a sharp guest', Fs), ('into the next', kG), ('It is that', None))
c.show(0, [3, 4], 'b'); c.say(0, 3, (24.85, st[0]), (25.3, st[1]), (25.64, st[2]), (25.95, st[3]), ('The F sharp', fn), ('pushes', fn), ('up into G', st[2]), ('home to C', st[3])); c.notes(0, 4, st)
c.show(1, 0, 'c', [(0, P[0]), ('F sharp', P[1]), ('G sharp', P[2])]); c.say(1, 0, ('C sharp', sm(.117)), ('up to D', sm(.305)), ('F sharp', sm(.407)), ('up to G', sm(.595)), ('G sharp', sm(.695)), ('up to A', sm(.883)))
c.show(1, 1, 'd', Z(.435, .520, .74)); c.say(1, 1, ('D F sharp', row[0]), ('A C sharp', row[1]), ('E G sharp', row[2])); c.show(1, 2, 'a')
cc, dd = pair(c, 'e', 'f', 'M1-1', 'B D sharp F sharp, and the chord it leads to', (.318, .697)); c.show(2, [0, 1], 'e'); c.show(2, [2, 3, 4], 'f'); c.say(2, 0, ('Two guests', [dd(0, 1), dd(0, 2)]), ('Move each', None)); c.say(2, 2, ('D sharp', dd(0, 1)), ('up to E', dd(1, 0)), ('F sharp', dd(0, 2)), ('up to G', dd(1, 1)), ('E minor', cc[1])); c.notes(2, 4, cc)
c.show(3, [0, 1], 'b'); c.say(3, 0, ('the F sharp', fn), ('up into G', st[2])); c.notes(3, 1, st)

# 2 --------------------------------------------------------------------------------------------- 106, 107
SRC['m2'] = ('Borrow a chord from the minor', 'C, F, F minor, C: one flat borrowed from C minor sighs down one key and takes you home.', 'A flat guest in a major key is borrowed from its minor twin: the minor on the same home note.', 'hb-guest&tab=drill&level=3')
c = ch('M2', name='Borrowed chords', hook='A flat guest in a major key is borrowed from its minor twin.', hook_from=SRC['m2'][2], idea='Borrow a chord from the minor on the same home note; its flat sighs down one key.', idea_src='Handbook p. 106, REMEMBER',
       drill_title='Drill: which chord comes next?', again=[[1, 'A flat that sighs down'], [2, 'The three borrowed chords']])
c.fig('a', 106, [.070, .403, .49, .170], what='E flat and A flat, each stepping down one key'); c.fig('b', 106, [.10, .620, .78, .140], what='C, F, F minor, C on the staff, A flat red'); c.fig('c', 107, [.072, .130, .86, .246], 2, what='the chords of C major over the chords of C minor, three to borrow')
c.fig('d', 107, [.072, .484, .86, .120], 2, what='the three borrowed chords and their names'); c.fig('e', 104, [.10, .655, .78, .150], 3, what='C, D, G, C (p. 104)')
Af, dG = dk(.3755, .4835), dk(.346, .534); s2 = [at(x, .686, .066, .080) for x in (.196, .369, .541, .714)]; an = at(.529, .6755, .054, .034); lw = [[.4435, .2665, .1145, .1085], [.6885, .2665, .1145, .1085], [.8115, .2665, .1165, .1085]]; up = lambda x: at(x, .1835, .098, .107); lo = lambda x: at(x, .319, .098, .110); W = Z(.684, .3105, .50)
c.show(0, 0, 'a'); c.say(0, 0, ('A flat guest', Af), ('the minor on', None), ('It sighs', Af), ('down one', dG)); c.show(0, 1, [(0, 'c'), ('its flat', 'a')], [(0, 'whole'), ('borrow a chord', W), ('its flat', 'whole')]); c.say(0, 1, ('borrow a chord', lw), ('its flat', Af), ('down one', dG))
c.show(0, [2, 3], 'b'); c.say(0, 2, (19.4, s2[0]), (19.8, s2[1]), (20.18, s2[2]), (20.7, s2[3]), ('The A flat', an), ('down to G', at(.714, .6858, .045, .027))); c.notes(0, 3, s2); c.show(0, 4, 'a')
c.show(1, 0, 'c', W); c.say(1, 0, ('F A flat', lw[0]), (('A flat C', 2), lw[1]), ('And B flat', lw[2])); c.show(1, [1, 2], 'c'); c.notes(1, 1, [lw[2], up(.1325)]); c.say(1, 2, ('C major and C', [up(.1325), lo(.1325)]), ('C major and A', [up(.1325), up(.745)]))
c.show(2, 0, [(0, 'b'), ('Then C', 'e')]); c.say(2, 0, (.3, s2[0]), (.6, s2[1]), (.87, s2[2]), (1.45, s2[3]), ('the A flat', an), ('Then C', None), ('the F sharp', fn), ('One sighs', None))

# 3 --------------------------------------------------------------------------------------------- 108, 109
SRC['m3'] = ('Hear how a phrase ends', 'Full stop, Amen, comma or surprise: the last two chords of a phrase are its cadence, and there are four to know.', 'A phrase is a musical sentence, and it needs punctuation. Its last two chords are its cadence.', 'harmony-3&tab=drill&level=6')
c = ch('M3', name='Cadences', hook='A phrase is a musical sentence, and it needs punctuation.', hook_from=SRC['m3'][2], idea='Music has full stops and commas too: listen to the last two chords of a phrase.', idea_src='Handbook p. 108, REMEMBER',
       drill_title='Drill: perfect or plagal?', again=[[1, 'The four cadences'], [2, 'Why G7 pulls home']])
c.fig('a', 109, [.095, .150, .83, .088], 2, what='the four cadences on the staff, the second chord red')
for n, x, y, sg, w in (('b', .082, .361, [.270, .344, .026, .014], 'perfect: V to I'), ('c', .516, .361, [.660, .320, .112, .038], 'plagal: IV to I'), ('d', .082, .6075, [.270, .589, .026, .017], 'imperfect: ending on V'), ('e', .516, .6075, [.688, .563, .060, .044], 'interrupted: V to vi')):      # each card without its frame, its punctuation set beside its name
    c.fig(n, 108, [x, y, .403, .174], copy=[[sg, x + dict(b=.135, c=.058, d=.108, e=.052)[n], y + (.012 if n in 'bd' else .021), 2 if n in 'bd' else 1]], what=w)
c.fig('f', 109, [.10, .455, .80, .165], 2, what='G7 to C: B rises to C, F falls to E')
co = lambda x, y: at(x, y - .0035, .066, .109); T = {'b': [co(.205, .4555), co(.360, .4555)], 'c': [co(.640, .4555), co(.795, .4555)], 'd': [co(.205, .702), co(.360, .702)], 'e': [co(.640, .702), co(.795, .702)]}
c.show(0, [0, 1], 'a'); red = [at(x, .193, .050, .080) for x in (.245, .437, .631, .826)]; blu = [at(x, .193, .036, .080) for x in (.154, .347, .540, .734)]; c.say(0, 0, ('Its last two', [span(a, b) for a, b in zip(blu, red)])); c.say(0, 1, ('the last two', [span(a, b) for a, b in zip(blu, red)]))
for m, f in ((2, 'b'), (4, 'c'), (7, 'd'), (9, 'e')): c.show(0, m, f)
c.show(0, 5, 'c'); c.show(0, 11, 'e'); c.say(0, 2, ('five', T['b'][0]), ('to one', T['b'][1]), ('home', None)); c.say(0, 4, ('four', T['c'][0]), ('to one', T['c'][1]), ('a soft', None)); c.say(0, 7, ('ending on five', T['d'][1]), ('to be', None)); c.say(0, 9, ('five', T['e'][0]), ('to six', T['e'][1]), ('surprise', None))
for m, f in ((3, 'b'), (6, 'c'), (8, 'd'), (10, 'e')): c.show(0, m, f); c.notes(0, m, T[f])
g7, c1 = at(.200, .549, .082, .058), at(.543, .545, .070, .056); n = lambda x, y: at(x, y, .036, .0205); G = Z(.365, .545, .56)
c.show(1, [0, 1], 'f', [(0, G)]); c.say(1, 0, ('In G seven', g7), ('B rises', n(.1885, .562)), ('to C', n(.543, .556)), ('F falls', n(.1885, .538)), ('to E', n(.543, .544)), ('two tiny', None)); c.notes(1, 1, [g7, c1]); c.show(1, 2, [(0, 'c'), ('A perfect', 'b')]); c.say(1, 2, ('comes from five', T['b'][0]))
c.pop['M3-1-q'] = [.235, .2, .42, .37]; c.pop['M3-1'] = [.235, .2, .615, .37]; r4 = [at(x, .413, .062, .145) for x in (.2868, .389, .4912, .5945)]; c.notes_r(2, 4, r4, pop='M3-1'); c.say(2, 2, ('Four', r4[2]), ('to five', r4[3]), ('the comma', None), pop='M3-1')
cc, dd = pair(c, 'g', None, 'M3-4', 'G seven, then A minor', (.331, .682)); c.show(3, [0, 1], 'g'); c.show(3, [2, 3, 4], 'e'); c.say(3, 0, ('G seven', cc[0]), ('then A minor', cc[1]), ('Which numeral', None)); c.say(3, 2, ('Five', T['e'][0]), ('to six', T['e'][1]), ('an inter', None)); c.notes(3, 4, T['e'])
c.show(4, 0, [(0, 'f'), (('G seven', 2), 'e'), ('Then F', 'c')]); c.say(4, 0, ('G seven', g7), ('then C', c1), (('G seven', 2), T['e'][0]), ('then A minor', T['e'][1]), ('Then F', T['c'][0]), (('then C', 2), T['c'][1]), ('and sing', None)); c.show(4, 1, 'a')

# 4 --------------------------------------------------------------------------------------------- 110
SRC['m4'] = ('Pick the chord that fits the tune', 'Look at the main notes of a melody, then choose the chord that holds them: in C major, C, F or G.', 'The melody is the singer; the chords are the band. A good band plays chords that hold the singer’s main notes.', 'hb-melchords&tab=drill&level=2')
c = ch('M4', name='Choosing chords for a melody', hook='The melody is the singer; the chords are the band.', hook_from=SRC['m4'][2], idea='Look at the melody’s main notes, then pick the chord that holds them.', idea_src='Handbook p. 110, REMEMBER',
       drill_title='Drill: which chord goes under the bar?', again=[[1, 'Main notes, then the chord'], [2, 'Mary had a little lamb']])
xs, x3 = (.211, .500, .790), (.33, .50, .67); c.fig('a', 110, [.095, .640, .81, .088], what='Twinkle with its chords')
c.fig('b', 110, [.24, .296, .52, .118], paint=[[[.07, .29, .87, .125], [255, 255, 255]]], copy=[[[x - .058, .303, .116, .108], q, .357, 1] for x, q in zip(xs, x3)], what='I, IV and V of C major, side by side'); c.fig('c', 110, [.070, .418, .862, .092], what='each note of C major and the chords it lives in')
card(c, 'd', [.2, .4, .6, .0664], 'M4-2', [[.01, .18, .475, .20]], 'three bars of notes to find a chord for')
c.show(0, [0, 1], 'a'); mel, let = [.160, .650, .690, .0545], [.160, .7085, .690, .0170]; c.say(0, 0, ('The melody', mel), ('the chords', let), ('A good', None)); c.show(0, 2, [(0, 'a'), ('then pick', 'b')]); c.say(0, 2, ('look at', mel)); col = [at(x, .3445, .068, .085) for x in x3]
hs = [at(x, .4637, .112, .084) for x in (.13, .2535, .377, .500, .6235, .747, .8705)]; c.show(0, 3, [(0, 'b'), ('C and G', 'c')]); c.say(0, 3, ('one, four', col[0]), ('four or', col[1]), ('or five', col[2]), ('C and G', [hs[0], hs[4]]))
L, R = Z(.317, .684, .44), Z(.702, .684, .40); c.show(0, 4, 'a'); nx = (.180, .226, .270, .315, .371, .415, .460, .540, .586, .630, .674, .731, .775, .822); ch_ = ((0, 3), (4, 5), (6, 6), (7, 8), (9, 10), (11, 12), (13, 13))      # the notes under one chord, its letter with them
c.show(0, 5, 'a', [(0, L), (line('M4', 0, 5)['notes'][7] - .3, R)]); c.notes(0, 5, [[nx[a] - .015, .650, nx[b] - nx[a] + .032, .0765] for a, b in ch_ for _ in range(a, b + 1)])
c.cut('M4-1', [.36, .20, .30, .21]); dC = lambda j, i: at(x3[j], (.3728, .3465, .319)[i], .046, .031); c.show(1, 2, 'b'); c.say(1, 2, ('E and C', span(dC(0, 1), dC(0, 0))), ('so does E', dC(0, 1)), ('both bars', col[0])); c.show(1, 3, 'b')
g3 = [[x, .4035, w, .060] for x, w in ((.213, .168), (.397, .190), (.597, .182))]; c.show(2, 0, [(0, 'd'), ('Four', 'b')]); c.say(2, 0, ('F A F A', g3[0]), ('D B G B', g3[1]), ('and G E', g3[2]), ('Which chord', None), ('Four', col[1]), ('five', col[2]), ('and one', col[0]))

# 5 --------------------------------------------------------------------------------------------- 111
SRC['m5'] = ('Play one chord three ways', 'Block, broken or Alberti: three left-hand patterns from the same three notes.', 'Once you know the chord, the left hand can play it three ways.', 'hb-melchords&tab=drill&level=1')
c = ch('M5', name='Left-hand accompaniment patterns', hook='Once you know the chord, the left hand can play it three ways.', hook_from=SRC['m5'][2], idea='Same chord, three shapes: block, broken, or Alberti (low, high, middle, high).', idea_src='Handbook p. 111, REMEMBER',
       drill_title='Drill: which chord holds the note?', again=[[1, 'Block, broken, Alberti'], [2, 'C G E G']])
c.fig('a', 111, [.10, .350, .80, .102], what='the C chord blocked, broken and as an Alberti bass'); c.fig('b', 111, [.085, .587, .83, .078], what='Mozart, Sonata in C, K. 545: the left hand')
WH = [255, 255, 255]; c.fig('c', 111, [.10, .350, .80, .102], paint=[[[.19, .431, .121, .022], WH], [[.60, .431, .11, .022], WH]], what='the same with one name, for the close view of the broken chord')
blk = at(.2475, .3895, .048, .042); br = [.333, .370, .402, .434, .468, .504, .536, .569]; al = [.614, .651, .684, .716, .752, .786, .818, .850]; nn = lambda x: at(x, .390, .025, .064); z1, z2, z3 = Z(.2575, .400, .3125), Z(.4525, .400, .3125), Z(.7335, .400, .3125)
c.show(0, 0, 'a'); c.show(0, 1, 'a', [(0, 'whole'), ('Block', z1)]); c.say(0, 1, ('Block', blk)); c.show(0, 2, 'a', z1); c.notes(0, 2, [blk, blk]); c.show(0, [3, 4], 'c', z2); c.say(0, 3, ('Broken', [.318, .357, .268, .066])); c.notes(0, 4, [nn(x) for x in br]); c.show(0, [5, 6], 'a', z3); c.say(0, 5, ('low', nn(al[0])), ('high', nn(al[1])), ('middle', nn(al[2])), (('high', 2), nn(al[3])), ('named', None)); c.notes(0, 6, [nn(x) for x in al])
b1, b2, b3 = [.156, .592, .349, .047], [.528, .592, .167, .047], [.712, .592, .165, .047]; c.show(0, 7, 'b'); c.say(0, 7, ('opens with', b1)); c.show(0, 8, 'b', [(0, Z(.315, .625, .46)), (38.0, Z(.705, .625, .43))]); c.notes(0, 8, [b1, b1, b1, b2, b2, b2, b3]); c.cut('M5-1', [.535, .13, .45, .37])

# 6 --------------------------------------------------------------------------------------------- 112
SRC['m6'] = ('Play one chord trip in any key', 'I V vi IV, I vi IV V: learn a chord progression by its numbers and it works in every key.', 'A progression is a trip from chord to chord. A handful of trips turn up in song after song.', 'hb-progressions&tab=drill&level=2')
c = ch('M6', name='Common chord progressions', hook='A progression is a trip from chord to chord.', hook_from=SRC['m6'][2], idea='Most songs take the same few trips: home, away, a pull, and home again.', idea_src='Handbook p. 112, REMEMBER',
       drill_title='Drill: turn the numbers into chords', again=[[1, 'The pop four and the fifties'], [2, 'The pop four in A']])
c.fig('a', 112, [.068, .305, .505, .122], what='the pop four and the fifties, numbers and chords'); c.fig('b', 112, [.072, .655, .80, .124], what='the pop four in C, G, F and D')
bx = lambda y: [at(x, y, .058, .046) for x in (.2995, .379, .4585, .538)]; pf, ff = bx(.3345), bx(.3972); tr = [at(.468, y, .785, .0215) for y in (.6935, .7178, .7422, .7663)]
c.show(0, range(0, 7), 'a'); c.say(0, 2, ('Home', ff[0]), ('away', ff[2]), ('a pull', ff[3]), ('and home', ff[0])); c.say(0, 3, (None, span(*pf))); c.notes(0, 4, pf); c.say(0, 5, (None, span(*ff))); c.notes(0, 6, ff)
c.show(0, 7, 'b'); c.say(0, 7, ('in any key', span(*tr)), ('The numbers', at(.468, .6702, .785, .0215))); c.cut('M6-1', [0, .213, .39, .259]); r6 = [at(x, .3445, .074, .19) for x in (.046, .146, .247, .346)]; c.notes_r(1, 4, r6, pop='M6-1')
c.show(2, 0, 'a'); c.say(2, 0, ('Play C', pf[0]), ('G, A minor', pf[1]), ('A minor', pf[2]), ('F, four', pf[3]), ('four beats', span(*pf)), ('and hum', None))

# 7 --------------------------------------------------------------------------------------------- 113
SRC['m7'] = ('Play the twelve-bar blues', 'Twelve bars, three chords: the pattern under blues, boogie-woogie and early rock ’n’ roll.', 'Blues, boogie-woogie and early rock ’n’ roll all ride on one pattern of chords, twelve bars long.', 'styles&tab=drill&level=5')
c = ch('M7', name='The twelve-bar blues', hook='Blues, boogie-woogie and early rock ’n’ roll all ride on one pattern of chords.', hook_from=SRC['m7'][2], idea='Twelve bars, three chords: four of I, two of IV, two of I, then V, IV, I, V.', idea_src='Handbook p. 113, REMEMBER',
       drill_title='Drill: which chord goes in the bar?', again=[[1, 'Twelve bars, three chords']])
c.fig('a', 113, [.067, .412, .384, .160], what='the twelve bars in C, four to a line'); ce = [at(x, y, .090, .0475) for y in (.4408, .4922, .5428) for x in (.1163, .2115, .3065, .4015)]
c.show(0, range(0, 8), 'a'); c.say(0, 1, ('Four of', span(*ce[:4])), ('two of four', span(*ce[4:6])), ('two of one', span(*ce[6:8])), ('then five', ce[8]), ('four, one', ce[9]), (17.0, ce[10]), (17.4, ce[11])); c.notes(0, 2, ce)

NAMES = [('m1', 'Secondary dominants'), ('m2', 'Borrowed chords'), ('m3', 'Cadences'), ('m4', 'Choosing chords for a melody'), ('m5', 'Left-hand accompaniment patterns'), ('m6', 'Common chord progressions'), ('m7', 'The twelve-bar blues')]
LINKS = [('h10', 'Slash chords')] + NAMES + [('f1', 'Motifs')]
if __name__ == '__main__':
    for n, (k, name) in enumerate(NAMES): source('Harmony in music', '&#8904;', k, n + 1, name, *SRC[k], LINKS[n], LINKS[n + 2])
    write(A, LINKS)
    if '--marks' in sys.argv: reader(A, 'Harmony in music')
