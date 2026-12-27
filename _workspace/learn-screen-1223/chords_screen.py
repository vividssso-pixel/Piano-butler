#!/usr/bin/env python3
"""Chords 1 to 10 on the lesson screen (Library, 27 Dec 2026; her 21:07 "계속 가줘 어차피 바꿔야하니"). HELD. From the repo root:
    python3 _workspace/learn-screen-1223/chords_screen.py                                      source pages and chapters.json
    make_figs.py <h1..h10> learn/scr <its print pages>   (h4: then page 1 of hb-h3.pdf)        pictures
    build_sample.py h1 ... h10                                                                 pages"""
import sys
from screen_kit import *
from src_kit import source
D = lambda x, y, w=.055, h=.036: at(x, y, w, h)       # a ring round one disc
A = []
def ch(*a, **k): A.append(Chapter(*a, **k)); return A[-1]
SRC = {}

# 1 ------------------------------------------------------------------------------------------------ Handbook 85, 86
SRC['h1'] = ('Build a triad on any note', 'Play one, skip one, play one, skip one, play one: that is a triad, the chord most music is built from.', 'Three notes stacked one above the other, like the layers of a cake.', 'chords&tab=drill&level=1')
c = ch('H1', name='Chords and triads', hook='Three notes stacked, like the layers of a cake.', hook_from=SRC['h1'][2], idea='Play one, skip one, play one, skip one, play one: a triad.', idea_src='Handbook p. 85, REMEMBER',
       drill_title='Drill: which letters make the triad?', again=[[1, 'Play one, skip one'], [3, 'Build a triad on G']])
c.fig('a', 85, [.08, .322, .315, .142], what='the triad C E G as a stack'); c.fig('b', 85, [.48, .3155, .402, .108], what='C, E and G on the keys, the skipped keys shaded')
c.fig('c', 86, [.09, .228, .81, .08], 2, what='triads on lines and in spaces'); c.fig('d', 86, [.095, .535, .79, .109], 2, what='one chord solid, then broken')
kb = lambda i: [.4875 + .0485 * i, .3805, .0485, .0385]; CEG = [kb(0), kb(2), kb(4)]; st = at(.1845, .3933, .05, .108)
c.show(0, [0, 1, 3, 4], 'b'); c.show(0, 2, 'a'); c.show(0, 5, 'c')
c.say(0, 0, ('at once', CEG)); c.say(0, 2, ('three notes', st)); c.say(0, 3, ('play one', kb(0)), ('skip one', kb(1)), (('play one', 2), kb(2)), ('Pick a note', kb(0)), ('Skip a letter', kb(1)), ('take E', kb(2)), ('Skip again', kb(3)), ('take G', kb(4)))
c.notes(0, 4, [kb(0), kb(2), kb(4), CEG]); ln = lambda x, y: at(x, y, .042, .036)
c.say(0, 5, ('three lines', [ln(.222, .268), ln(.562, .2595)]), ('three spaces', [ln(.391, .263), ln(.732, .256)]))
c.show(1, [0, 1, 2], 'd'); sol, bro = [.172, .586, .072, .054], [.43, .55, .355, .086]; bn = [at(x, y, .042, .028) for x, y in ((.4635, .6285), (.565, .614), (.667, .6), (.768, .614))]
c.say(1, 0, ('Played', sol), ('One note', bro), ('Spread', None)); c.notes(1, 1, [sol, bn[0], bn[1], bn[2]] + [bro] * 7)
c.cut('H1-1', [.24, .2, .54, .43]); c.pop['H1-2-q'] = [.23, .26, .47, .24]; c.pop['H1-2'] = [.23, .26, .62, .24]; c.cut('H1-3', [.0, .12, .46, .86]); c.cut('H1-5', [.06, .35, .42, .41])
k3 = [[x, .62, .053, .31] for x in (.021, .1244, .2308)]; c.say_r(4, 0, ('Thumb', k3[0]), ('fingers', k3), pop='H1-3')
q = [at(.287, .365, .05, .17), at(.432, .36, .06, .13), at(.567, .345, .05, .21)]; c.say_r(3, 2, ('Chord one', q[0]), ('Chord two', q[1]), ('chord three', q[2]), pop='H1-2')

# 2 ------------------------------------------------------------------------------------------------ 87, 88
SRC['h2'] = ('Tell four kinds of triad apart', 'Count the keys in between: three and two is major, two and three is minor, two and two diminished, three and three augmented.', 'To tell the kinds apart, count the keys in between that you do not play.', 'chords&tab=drill&level=3')
c = ch('H2', name='Four kinds of triad', hook='Count the keys in between that you do not play.', hook_from=SRC['h2'][2], idea='Count the keys between: 3 + 2 is major, 2 + 3 is minor.', idea_src='Handbook p. 87, REMEMBER',
       drill_title='Drill: major or minor?', again=[[2, 'Counting the keys between'], [1, 'The four kinds']])
c.fig('a', 87, [.06, .337, .86, .192], what='major, minor, diminished and augmented on C'); c.fig('b', 87, [.087, .8225, .34, .094], what='C to E, three keys between; E to G, two'); c.fig('c', 88, [.095, .182, .80, .088], 2, what='the triads on the white keys')
X = [.175, .391, .608, .825]; col = [at(x, .4275, .16, .160) for x in X]; num = [at(x, .4965, .085, .019) for x in X]; L, R = Z(.236, .4325, .54), Z(.743, .4325, .54)
w = .0407; key = lambda i: [.0945 + w * i, .872, w, .038]; bk = lambda x: at(x, .8505, .0205, .05); cs, ds, fs = bk(.135), bk(.1755), bk(.257); mid = lambda i: at((.155, .235)[i > 1], .848, .0165, .028); g3, g2 = span(cs, ds), span(at(.235, .8505, .018, .05), fs)
c.show(0, 0, 'b'); c.say(0, 0, ('keys in between', [g3, g2]), ('root to third', g3), ('then third', g2))
c.show(0, [1, 2, 3, 4, 5], 'a', L); c.show(0, [6, 7, 8, 9], 'a', R); c.show(0, 10, 'a')
c.say(0, 1, ('three and two', num[0]), ('Two and three', num[1]))
for m, i in ((2, 0), (3, 0), (4, 1), (5, 1), (6, 2), (7, 2), (8, 3), (9, 3)): c.say(0, m, (None, col[i]))
c.say(0, 10, *[(q, col[i]) for i, q in enumerate(('Sunny', 'rainy', 'spooky', 'dreamy'))])
c.show(1, 0, 'b'); c.say(1, 0, ('C sharp', cs), ('D and', mid(1)), ('D sharp', ds), ('three', g3), ('F and', mid(3)), ('F sharp', fs), ('two', g2), ('Three and two', [g3, g2]))
cx = [(.168, .2305), (.271, .227), (.375, .2235), (.480, .219), (.584, .2145), (.688, .21), (.791, .206)]; tri = [at(x, y - .003, .046, .034) for x, y in cx]
c.show(1, [1, 2], 'c'); c.say(1, 1, ('three major', [tri[0], tri[3], tri[4]]), ('three minor', [tri[1], tri[2], tri[5]]), ('one diminished', tri[6])); c.notes(1, 2, tri)
c.pop['H2-1-q'] = [.28, .17, .58, .4]; c.pop['H2-1'] = [.28, .17, .62, .4]; c.cut('H2-4', [.36, .19, .28, .45])
kk = [at(x, .47, .052, .12) for x in (.372, .486, .601)]; c.say_r(2, 2, ('D minor', kk), pop='H2-1'); c.notes_r(2, 4, [kk], pop='H2-1')
s_ = at(.5, .385, .062, .33); c.say_r(3, 2, ('B diminished', s_), pop='H2-4'); c.notes_r(3, 4, [s_], pop='H2-4'); c.cut('H2-5', [.36, .27, .28, .4])

# 3 ------------------------------------------------------------------------------------------------ 89
SRC['h3'] = ('Find all seven chords of a key', 'Build a triad on every note of the scale and number it by the note it stands on.', 'Build a triad on every note of a scale and you have the chords of that key.', 'chords&tab=drill&level=8')
c = ch('H3', name='Chords in a key', hook='Build a triad on every note of a scale.', hook_from=SRC['h3'][2], idea='Build a triad on every note of the scale, and number it by the note it stands on.', idea_src='Handbook p. 89, REMEMBER',
       drill_title='Drill: I, IV or V?', again=[[1, 'Seven chords, seven numerals'], [2, 'The chord on note six']])
c.fig('a', 89, [.075, .327, .855, .142], what='the seven triads of C major with their numerals')
X = [.131, .2545, .3775, .4995, .6225, .746, .869]; col = [at(x, .3965, .105, .134) for x in X]; num = [at(x, .4525, .055, .028) for x in X]; L, R = Z(.325, .397, .55), Z(.68, .397, .55)
c.show(0, 0, 'a'); c.show(0, 1, 'a', [(0, L), (15.1, R), (19.4, L)]); c.notes(0, 1, col + [col[0]])
c.show(0, 2, 'a'); c.say(0, 2, ('every note', [D(x, .3978) for x in X]), ('Roman', num), ('capitals', [num[0], num[3], num[4]]), ('small for', [num[1], num[2], num[5]]), ('small with', num[6]))
c.show(0, 3, 'a', [(0, L), ('Five, G', R)]); c.say(0, 3, *[(q, col[i]) for i, q in enumerate(('one, the', 'Two', 'Three', 'Four', 'Five', 'Six', 'seven'))])
c.show(0, 4, 'a'); c.say(0, 4, ('One', col[0]), ('four', col[3]), ('five', col[4]), ('do most', [col[0], col[3], col[4]]))
c.show(2, 0, 'a', [(0, L), ('up to B', R), ('saying', 'whole')]); c.say(2, 0, ('from C', col[0]), ('up to B', col[6]), ('saying', num)); c.cut('H3-3', [.39, .19, .22, .47])
s_, vi = at(.5, .385, .062, .33), at(.5, .61, .06, .075); c.say_r(1, 2, ('A C E', s_), ('Small six', vi), pop='H3-3'); c.notes_r(1, 4, [s_], pop='H3-3')

# 4 ------------------------------------------------------------------------------------------------ 90 (and the discs of 89)
SRC['h4'] = ('Find the three main chords of any key', 'One, four and five: three chords that between them hold every note of the scale.', 'Three chords do most of the work in a key: one, four and five.', 'chords&tab=drill&level=9')
c = ch('H4', name='Primary chords: I, IV and V', hook='Three chords do most of the work in a key.', hook_from=SRC['h4'][2], idea='I, IV and V are major in a major key, and between them they hold every note of the scale.', idea_src='Handbook p. 90, REMEMBER',
       drill_title='Drill: spell I, IV and V', again=[[1, 'One, four and five'], [3, 'Five in a minor key']])
x3 = [.28, .5, .72]; c.fig('a', 89, [.2, .327, .6, .142], 2, paint=[[[.07, .325, .87, .145], [255, 255, 255]]], copy=[[[X[i] - .05, .328, .1, .1395], x3[j], .3977, 1] for j, i in enumerate((0, 3, 4))], what='I, IV and V of C major, side by side (p. 89)')
c.fig('b', 90, [.095, .605, .79, .125], what='i, iv and V of A minor on the staff')
co = [at(x, .397, .115, .136) for x in x3]; c.show(0, [0, 1, 2, 3], 'a'); c.show(0, 4, 'b'); disc = lambda x: [D(x, y) for y in (.3447, .3708, .3947)]
c.say(0, 0, ('one', co[0]), ('four', co[1]), ('five', co[2])); c.say(0, 1, (None, co)); c.say(0, 2, ('one', co[0]), ('four', co[1]), ('five', co[2]), ('between them', None), ('C E G', span(*disc(x3[0]))), ('F A C', span(*disc(x3[1]))), ('G B D', span(*disc(x3[2]))))
c.notes(0, 3, [co[0], co[1], co[2], co[0]]); m3 = [at(.189, .6445, .05, .05), at(.425, .669, .05, .05), at(.65, .6625, .078, .052)]
c.say(0, 4, ('one, A', m3[0]), ('four, D', m3[1]), ('five, E', m3[2]), ('raised', m3[2]))
for n, f, wh in (('c', 'pops/H4-1-q', 'the example: G at the bottom of I, the rest to find'), ('d', 'pops/H4-1', 'the answer: G B D, C E G, D F sharp A')): c.fig(n, 90, [.2, .33, .6, .1448], cols={'from': f, 'cuts': [[x - .08, .185, .16, .405] for x in (.168, .504, .84)]}, what=wh)
c.show(1, [0, 1, 2, 3], 'c'); c.show(1, [4, 5, 6], 'd'); gc = [at(x, .3895, .11, .116) for x in (.3, .5, .7)]; c.say(1, 4, ('G B D', gc[0]), ('C E G', gc[1]), ('D F sharp', gc[2])); c.notes(1, 6, [gc[0], gc[1], gc[2], gc[0]])
c.show(3, [0, 1], 'a'); c.say(3, 0, ('of C', co[0]), ('F and', co[1]), ('G.', co[2]), ('sing', co)); c.notes(3, 1, [co[0], co[1], co[2], co[0]])
c.cut('H4-4', [.38, .17, .24, .385])
s_ = at(.5, .332, .062, .29); c.say_r(2, 2, ('C becomes', at(.5, .332, .055, .1)), ('A C sharp', s_), pop='H4-4'); c.notes_r(2, 4, [s_, s_], pop='H4-4')

# 5 ------------------------------------------------------------------------------------------------ 91
SRC['h5'] = ('Same chord, new bass note', 'Move the bottom note to the top: the chord keeps its name, only the bass changes.', 'Same three notes, but a different one at the bottom.', 'harmony-3&tab=drill&level=4')
c = ch('H5', name='Inversions', hook='Same three notes, but a different one at the bottom.', hook_from=SRC['h5'][2], idea='Move the bottom note to the top: same chord, new bass.', idea_src='Handbook p. 91, REMEMBER',
       drill_title='Drill: root position or first inversion?', again=[[1, 'Move the bottom note to the top'], [4, 'Which position?']])
c.fig('a', 91, [.085, .272, .83, .186], what='C E G in root position, first and second inversion'); c.fig('b', 91, [.095, .531, .79, .108], what='the same three on the staff, C red')
P1, P2, P3 = [at(.235, .4, .15, .066), at(.507, .39, .15, .088), at(.779, .39, .15, .088)]; bot = [at(x, .4175, .115, .028) for x in (.224, .495, .766)]; L, R = Z(.355, .364, .56), Z(.655, .364, .56); rt = [D(.198, .4167), D(.469, .3496), D(.740, .3758)]
P1 = [.17, .345, .13, .09]; P2 = [.44, .333, .13, .102]; P3 = [.712, .333, .13, .102]; nm = [at(.235, .2875, .14, .022), at(.507, .2875, .14, .022), at(.777, .2875, .14, .022)]
c.show(0, [0, 1, 2, 3], 'a'); c.say(0, 2, ('Same three', [P1, P2, P3]), ('different one', bot), ('keeps its name', None), ('bass', bot)); c.say(0, 3, ('taking turns', bot))
c.show(0, 4, 'a', L); c.say(0, 4, ('bottom note', bot[0]), ('to the top', rt[1]), ('Same chord', P2), ('new bass', bot[1]))
c.show(0, 5, 'a', [(0, L), ('Second inversion', R)]); c.say(0, 5, ('Root position', P1), ('First inversion', P2), ('Second inversion', P3))
s3 = [at(.26, .588, .05, .046), at(.473, .577, .05, .052), at(.686, .5685, .05, .052)]; c.show(0, 6, 'b'); c.notes(0, 6, s3)
c.show(0, 7, 'a', [(0, R), ('The bottom', L)]); c.say(0, 7, ('restack', P3), ('bottom of', P1), ('is the root', bot[0]), ('Inversions', None))
c.cut('H5-2', [.19, .24, .63, .32]); c.cut('H5-4', [.36, .18, .28, .42]); c.cut('H5-7', [.36, .18, .28, .42])
fh = [at(x, .4, .045, .13) for x in (.253, .392, .53, .668)]; c.say_r(1, 2, ('C E G', fh[0]), ('C F A', fh[1]), ('B D G', fh[2]), ('and back', fh[3]), ('F stands', fh[1]), ('G stands', fh[2]), pop='H5-2'); c.notes_r(1, 4, fh, pop='H5-2')
s_ = at(.5, .36, .062, .3); c.say_r(2, 2, (None, s_), pop='H5-4'); c.notes_r(2, 4, [s_], pop='H5-4')
s_ = at(.507, .36, .062, .3); c.say_r(3, 2, ('Restacked', s_), ('A, the fifth', at(.507, .46, .055, .1)), ('second', at(.507, .57, .16, .07)), pop='H5-7'); c.notes_r(3, 4, [s_], pop='H5-7'); c.cut('H5-8', [.04, .36, .48, .38])

# 6 ------------------------------------------------------------------------------------------------ 92, 93
SRC['h6'] = ('Add a seventh to a chord', 'One more note on top and the chord changes colour: dreamy, bluesy, mellow, searching or spooky.', 'Add one more note on top and a chord can sound dreamy, bluesy or spooky.', 'hb-sevenths&tab=drill&level=1')
c = ch('H6', name='Seventh chords', hook='Add one more note on top and a chord can sound dreamy, bluesy or spooky.', hook_from=SRC['h6'][2], idea='One more note on top and the chord changes colour.', idea_src='Handbook p. 92, REMEMBER',
       drill_title='Drill: which seventh is it?', again=[[1, 'Five flavours on C'], [3, 'Which seventh is it?']])
c.fig('a', 92, [.11, .347, .29, .162], what='C E G with the 7th, B, on top'); c.fig('b', 92, [.07, .676, .86, .1635], what='the five sevenths on C')
c.fig('c', 93, [.095, .488, .79, .1], 2, what='C, C major seven and C seven on the staff')
s7 = [D(.162, y, .05, .040) for y in (.4888, .4495, .4105, .3722)]; cd = [at(x, .7575, .165, .160) for x in (.152, .326, .501, .674, .849)]; L, R = Z(.33, .7575, .55), Z(.67, .7575, .55)
c.show(0, [0, 1, 2, 3], 'a'); c.say(0, 0, ('Three notes', at(.162, .4497, .05, .116)), ('one more', s7[3]), ('The new note', s7[3])); c.say(0, 1, (None, s7[3])); c.say(0, 3, ('one more', s7[3]), ('Build', None), ('C E G', s7[0]), ('E G', s7[1]), ('G, skip', s7[2]), ('skip one', None), ('add B', s7[3]), ('C major', at(.162, .4305, .05, .154)))
c.show(0, [4, 5, 6, 7, 8, 9], 'b', L); c.show(0, [10, 11, 12, 13, 14], 'b', R); c.say(0, 4, ('Major seven', cd[0]))
for m, i in ((5, 0), (6, 1), (7, 1), (8, 2), (9, 2), (10, 3), (11, 3), (12, 4), (13, 4), (14, 4)): c.say(0, m, (None, cd[i]))
q3 = [at(.263, .5445, .05, .031), at(.473, .5385, .05, .04), at(.680, .5375, .07, .044)]; H = Z(.42, .538, .66); tb, tf = at(.473, .5265, .04, .02), at(.676, .5235, .055, .034)
c.show(1, [0, 1], 'c', H); c.say(1, 0, ('A major triad', q3[0]), ('is major seven', q3[1]), (('A major triad', 2), q3[0]), ('is plain', q3[2])); c.say(1, 1, ('seven alone', q3[2]), ('has B flat', tf), ('C major seven', q3[1]), ('has B.', tb))
c.show(4, [0, 1], 'c', H); c.say(4, 0, ('C seven', q3[2]), ('C major', q3[1]), ('One key', [tb, tf])); c.notes(4, 1, [q3[2], q3[1]])
c.pop['H6-1-q'] = [.32, .24, .4, .32]; c.pop['H6-1'] = [.32, .24, .4, .32]; c.cut('H6-6', [.37, .2, .26, .4])

# 7 ------------------------------------------------------------------------------------------------ 94, 95
SRC['h7'] = ('Make a chord hang in the air', 'Slide the third up or down a letter and the chord is neither major nor minor: sus four and sus two.', 'Slide the third up or down a letter and the chord hangs in the air, neither happy nor sad.', 'hb-colour&tab=drill&level=1&only=sus')
c = ch('H7', name='Sus chords', hook='Slide the third up or down a letter and the chord hangs in the air.', hook_from=SRC['h7'][2], idea='Move the 3rd up a letter for sus4, down a letter for sus2.', idea_src='Handbook p. 94, REMEMBER',
       drill_title='Drill: name the chord', again=[[1, 'Move the third'], [2, 'Build D sus four']])
c.fig('a', 94, [.18, .433, .64, .22], what='the third, E, moves to F or to D'); c.fig('b', 95, [.095, .251, .80, .076], 2, what='C, C sus four, C, C sus two, C')
k7 = dict(zip('CDEFG', [at(x, .579, .066, .05) for x in (.233, .3225, .4115, .5005, .590)])); g = lambda s: [k7[a] for a in s]
c.show(0, [0, 1, 2], 'a'); c.say(0, 0, ('The third', k7['E']), ('Slide it up', k7['F']), ('down a letter', k7['D']), ('hangs', [k7['D'], k7['F']])); c.say(0, 1, ('up a letter', k7['F']), ('down a letter', k7['D'])); c.notes(0, 2, [g('CEG'), g('CFG'), g('CDG')])
s5 = [at(x, .2902, w_, .029) for x, w_ in ((.212, .05), (.357, .066), (.487, .05), (.631, .066), (.760, .05))]; rf, rd = at(.349, .2902, .034, .02), at(.639, .298, .034, .02)
SL, SR = Z(.33, .289, .46), Z(.655, .289, .46); c.show(0, 3, 'b', [(0, SL), ('or D', SR)]); c.show(0, 4, 'b', [(0, SL), (c.t(0, 4, None) + 2.9, SR)]); c.say(0, 3, ('leans', s5[1]), ('slides', s5[2]), ('F steps', rf), ('to E', s5[2]), ('D steps', rd), (('to E', 2), s5[4])); c.notes(0, 4, s5)
c.show(2, [0, 1], 'a'); c.say(2, 0, ('C sus', g('CFG')), ('then C', g('CEG')), ('No third', g('CFG')), ('then a third', g('CEG'))); c.notes(2, 1, [g('CFG'), g('CEG')]); c.cut('H7-3', [.42, .2, .28, .46])
s_ = at(.555, .39, .068, .34); c.say_r(1, 2, ('F sharp', at(.555, .39, .06, .11)), ('D G A', s_), pop='H7-3'); c.notes_r(1, 4, [s_, s_], pop='H7-3')

# 8 ------------------------------------------------------------------------------------------------ 96, 97
SRC['h8'] = ('Add one note for a new colour', 'Six and add nine add one note to the chord; five takes the third away.', 'Keep the chord and add one note on top for a new colour: the sixth or the ninth.', 'hb-colour&tab=drill&level=2')
c = ch('H8', name='Added-note chords', hook='Keep the chord and add one note on top for a new colour.', hook_from=SRC['h8'][2], idea='6 and add9 add one note; 5 takes the 3rd away.', idea_src='Handbook p. 96, REMEMBER',
       drill_title='Drill: which notes are in the chord?', again=[[1, 'Five, six and add nine'], [4, 'Build F add nine']])
c.fig('a', 96, [.07, .373, .86, .206], paint=[[[.07, .37, .340, .212], [255, 255, 255]]], what='five colours on C'); c.fig('b', 97, [.10, .368, .335, .108], 2, what='C6 and A minor seven: the same four notes')
cd = [at(x, .476, .150, .186) for x in (.151, .326, .5, .675, .849)]; R = Z(.665, .476, .585)
c.show(0, range(0, 9), 'a', R); c.say(0, 0, ('add one note', [cd[3], cd[4]]), ('the sixth', cd[3]), ('the ninth', cd[4]), ('take the third', cd[2])); c.say(0, 1, ('six', cd[3]), ('add nine', cd[4]), ('five takes', cd[2]))
for m, i in ((2, 2), (3, 2), (4, 3), (5, 3), (6, 4), (7, 4)): c.say(0, m, (None, cd[i]))
c.say(0, 8, (None, cd[2:]))
c6, a7 = [.142, .403, .062, .036], [.300, .403, .048, .042]; b6, b7 = at(.169, .4285, .04, .02), at(.323, .4375, .04, .02)
c.show(1, [0, 1], 'b'); c.say(1, 0, ('C E G A', c6), ('the same four', [c6, a7]), ('The bottom', [b6, b7]), ('C at the bottom', b6), ('is C six', c6), ('A at the bottom', b7), ('is A minor', a7)); c.notes(1, 1, [c6, a7])
c.show(4, [0, 1], 'a', R); c.say(4, 0, ('C six', cd[3]), ('C add nine', cd[4]), ('the same', [cd[3], cd[4]])); c.notes(4, 1, [None, cd[3], cd[4]]); c.cut('H8-1', [.33, .24, .4, .37]); s_ = at(.437, .405, .05, .13); c.say_r(2, 2, ('G sus', s_), pop='H8-1'); c.notes_r(2, 4, [s_], pop='H8-1'); c.cut('H8-2', [.37, .13, .26, .5])

# 9 ------------------------------------------------------------------------------------------------ 98, 99
SRC['h9'] = ('Stack a chord up to the 13th', 'Keep skipping letters above the seventh: 9, 11 and 13 are 2, 4 and 6 an octave up.', 'Keep stacking thirds and the chord grows three more layers: the ninth, the eleventh and the thirteenth.', 'hb-tower&tab=drill&level=1')
c = ch('H9', name='9th, 11th and 13th chords', hook='Keep stacking thirds and the chord grows three more layers.', hook_from=SRC['h9'][2], idea='Keep skipping letters above the 7th: 9, 11, 13 are 2, 4, 6 an octave up.', idea_src='Handbook p. 98, REMEMBER',
       drill_title='Drill: which note is the 9th, 11th or 13th?', again=[[1, 'Nine, eleven, thirteen'], [2, 'Which notes to leave out']])
c.fig('a', 98, [.11, .279, .33, .267], what='seven layers on C'); c.fig('b', 98, [.215, .605, .57, .058], what='skip a letter, all the way up'); c.fig('c', 99, [.27, .295, .475, .152], 2, what='all seven notes, and the four that two hands play')
ly = dict(zip(['C', 'E', 'G', 'Bb', 'D', 'F', 'A'], [D(.183, y, .052, .037) for y in (.527, .489, .452, .4146, .377, .34, .302)])); lb = lambda i: at(.2433 + .0857 * i, .630, .047, .028)
al7 = span(*ly.values()); c.show(0, [0, 1, 3], 'a'); c.say(0, 0, ('the seventh', ly['Bb']), ('the ninth', ly['D']), ('the eleventh', ly['F']), ('the thirteenth', ly['A']), ('all seven', al7)); c.say(0, 1, (None, al7))
nb = lambda i: at(.2433 + .0857 * i, .6545, .036, .017); al = lambda i: at(.2433 + .0857 * .5 + .0857 * i, .6315, .044, .032)
c.show(0, 2, 'b'); c.say(0, 2, ('skipping', [lb(i) for i in range(4, 7)]), ('Nine', nb(4)), ('eleven', nb(5)), ('thirteen', nb(6)), ('are two', at(.2433 + .04285, .6315, .044, .032)), ('four', at(.2433 + .04285 * 3, .6315, .044, .032)), ('six', at(.2433 + .04285 * 5, .6315, .044, .032)), ('an octave', [lb(4), lb(5), lb(6)]))
c.notes(0, 3, list(ly.values()) + [al7]); a7, tw = [.336, .296, .05, .062], [.538, .325, .05, .036]; lh = at(.564, .407, .04, .02); n2 = dict(A=at(.564, .331, .034, .013), E=at(.564, .343, .034, .012), B=at(.557, .3545, .05, .022))
c.show(1, [0, 1], 'c'); c.say(1, 0, ('All seven', a7), ('players leave', [tw, lh]), ('the third', n2['E']), ('the seventh', n2['B']), ('the top layer', n2['A'])); c.notes(1, 1, [[tw, lh]])
c.show(3, [0, 1], 'a'); c.say(3, 0, ('C E G', span(ly['C'], ly['G'])), ('B flat', ly['Bb']), ('add D', ly['D']), ('You just', span(ly['C'], ly['D']))); c.notes(3, 1, [span(ly['C'], ly['Bb']), span(ly['C'], ly['D'])]); c.cut('H9-1', [.34, .23, .35, .36]); g7, n9 = at(.434, .36, .05, .17), at(.434, .285, .046, .06); c.say_r(2, 2, ('G seven', g7), ('with A', n9), ('G nine', span(g7, n9)), pop='H9-1'); c.notes_r(2, 4, [span(g7, n9)], pop='H9-1')

# 10 ----------------------------------------------------------------------------------------------- 100, 101, 102
SRC['h10'] = ('Read C/E: a chord over a bass note', 'Chord before the slash, bass note after it. C/E is a C chord with E as the lowest note.', 'C slash E means one chord with a chosen bass note.', 'hb-slash&tab=drill&level=1')
c = ch('H10', name='Slash chords', hook='C slash E means one chord with a chosen bass note.', hook_from=SRC['h10'][2], idea='Chord before the slash, bass note after it.', idea_src='Handbook p. 100, REMEMBER',
       drill_title='Drill: which note does the left hand play?', again=[[1, 'Chord, slash, bass'], [2, 'Walking basses and pedals']])
c.fig('a', 100, [.075, .285, .365, .175], what='C slash E: the chord, the bass'); c.fig('b', 100, [.51, .449, .39, .196], what='C over E on the staff'); c.fig('c', 100, [.075, .7365, .59, .19], what='the four jobs of a slash chord')
c.fig('d', 101, [.12, .236, .78, .158], 2, what='a bass that walks down'); c.fig('e', 101, [.095, .609, .81, .144], 2, what='a pedal: the bass holds C'); c.fig('f', 102, [.095, .186, .80, .215], 3, what='F over G, and D over C')
big, bas = [.145, .295, .08, .07], [.24, .386, .078, .068]; hc, hb = at(.624, .515, .05, .046), at(.624, .597, .05, .024)
c.show(0, 0, [(0, 'a'), ('play a C chord', 'b')]); c.say(0, 0, ('one chord', big), ('a chosen', bas), ('play a C', hc), ('with E', hb), ('It is not', None)); c.show(0, [1, 2, 3], 'a'); c.say(0, 1, ('The chord is', big), ('the bass is', bas)); c.say(0, 3, ('chord before', big), ('bass note', bas))
c.show(0, 4, 'b'); c.notes(0, 4, [[hc, hb]]); jb = [at(.37, y, .585, .044) for y in (.7606, .81, .860, .9095)]; c.show(0, 5, 'c'); c.say(0, 5, ('an inversion', jb[0]), ('a bass that', jb[1]), ('a pedal', jb[2]), ('a bass from', jb[3]))
bx, by = (.213, .352, .491, .630, .769), (.3687, .3729, .3772, .382, .387); wb = [at(x, y, .04, .021) for x, y in zip(bx, by)]; wc = [at(x, y, .045, .046) for x, y in zip(bx, (.2675, .2705, .266, .2675, .2645))]
c.show(1, [0, 1], 'd'); c.say(1, 0, ('C, B', wb[0]), ('B, A', wb[1]), ('A, G', wb[2]), ('G, while', wb[3]), ('the right', wc)); c.notes(1, 1, [[a, b] for a, b in zip(wb, wc)])
px = (.169, .355, .542, .728); pb = [at(x, .719, .04, .021) for x in px]; pc = [at(x, .6545, .045, .046) for x in px]; c.show(1, [2, 3], 'e'); c.say(1, 2, ('holds C', pb), ('the chords', pc)); c.notes(1, 3, [[a, b] for a, b in zip(pb, pc)])
fc, fg = at(.202, .2305, .055, .052), at(.202, .358, .05, .024); c.show(1, [4, 5], 'f'); c.say(1, 4, ('F over G', [fc, fg]), ('F A C', fc), ('over a G', fg)); c.notes(1, 5, [[fc, fg]])
c.show(3, [0, 1], 'b'); c.say(3, 0, ('C E G', hc), ('a low E', hb), ('C over E', [hc, hb]), ('Now', None)); c.notes(3, 1, [[hc, hb], hc]); c.cut('H10-1', [.33, .22, .37, .42]); g_, b_ = at(.415, .295, .036, .12), at(.415, .538, .036, .045); c.say_r(2, 2, ('G over B', [g_, b_]), ('B is in', b_), ('first', [g_, b_]), pop='H10-1'); c.notes_r(2, 4, [[g_, b_]], pop='H10-1')

NAMES = [('h1', 'Chords and triads'), ('h2', 'Four kinds of triad'), ('h3', 'Chords in a key'), ('h4', 'Primary chords: I, IV and V'), ('h5', 'Inversions'), ('h6', 'Seventh chords'), ('h7', 'Sus chords'), ('h8', 'Added-note chords'), ('h9', '9th, 11th and 13th chords'), ('h10', 'Slash chords')]
LINKS = [('s6', 'The circle of fifths')] + NAMES + [('m1', 'Secondary dominants')]
if __name__ == '__main__':
    for n, (k, name) in enumerate(NAMES): source('Chords', '&#9835;', k, n + 1, name, *SRC[k], LINKS[n], LINKS[n + 2])
    write(A, LINKS)
    if '--marks' in sys.argv: reader(A, 'Chords')
