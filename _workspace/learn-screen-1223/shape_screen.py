#!/usr/bin/env python3
"""Shape and style 1 to 7 (F1 to F7) on the lesson screen, HELD (Library, 28 Dec 2026, her 02:26 "다음").
  python3 _workspace/learn-screen-1223/shape_screen.py; then make_figs.py per chapter, build_sample.py.
Handbook pages 115 to 125. Boxes are written in the pixels of a page 1000 wide (R), measured from 13% down the page."""
import sys
from screen_kit import *
from src_kit import source
A = []; SRC = {}
def ch(k, **kw): c = Chapter(k, **kw); c.wide = True; A.append(c); return c
def card(c, n, b, src, cuts, what, **kw): c.fig(n, c.figs[0]['p'], b, cols=dict({'from': 'pops/' + src, 'cuts': cuts}, **kw), what=what)
def Y(v): return .13 + v / 1416
def R(x0, y0, x1, y1): return [x0 / 1000, round(Y(y0), 4), round((x1 - x0) / 1000, 4), round((y1 - y0) / 1416, 4)]
def cp(r, x, y, k): return [r, x, y, k]      # a piece of the page set down again with its centre at x, y, k times as large

# 1 --------------------------------------------------------------------------------------------- Handbook 115
SRC['f1'] = ('Find the motif in a tune', 'A motif is a short idea, a few notes long, that keeps coming back. Hear it in Beethoven’s Fifth, then find one yourself.', 'A tune is built like a story. Its smallest idea, the motif, is like a word: a few notes you can recognise when they come back.', 'melody&tab=drill&level=6')
c = ch('F1', name='Motifs', hook='A tune is built like a story. Its smallest idea, the motif, is like a word.', hook_from=SRC['f1'][2], idea='A motif is a short idea, a few notes long, that keeps coming back.', idea_src='Handbook p. 115, REMEMBER',
       drill_title='Drill: where does the motif come back?', again=[[1, 'Short, short, short, long'], [2, 'The same idea, a step higher']])
c.fig('a', 115, R(95, 435, 895, 562), what='Beethoven, Symphony No. 5: the first four bars')
m1, m2 = R(222, 444, 440, 558), R(590, 444, 788, 534); c.show(0, range(0, 6), 'a')
c.say(0, 0, ('the motif', m1), ('when they come', [m1, m2])); c.say(0, 3, ('a motif', m1), ('keeps coming', [m1, m2])); c.say(0, 4, ('four notes', m1), ('Beethoven builds', [m1, m2])); c.notes(0, 5, [m1] * 4 + [m2] * 4)
for x in ('F1-1', 'F1-1-q'): c.pop[x] = [0, .26, .915, .30]
b3 = [[.069, .30, .153, .215], [.290, .30, .160, .215], [.510, .30, .160, .215]]; c.say(1, 0, ('bar one', b3[0]), ('bars two', b3[1:]), pop='F1-1-q'); c.say(1, 2, ('Step, step', b3[0]), ('three times', b3), pop='F1-1'); hL, hM, hR = [0, .20, .47, .385], [.265, .20, .43, .385], [.485, .20, .43, .385]; c.pop['1:0'] = [[0, hL], [c.t(1, 0, 'bars two'), hM]]; c.pop['1:2'] = [[0, hL], [c.t(1, 2, 'three times'), [0, .26, .915, .30]]]; c.pop['1:4'] = [[0, hL], [line('F1', 1, 4)['notes'][6] - .2, hR]]
c.pop['F1-2'] = [.02, .32, .51, .38]

# 2 --------------------------------------------------------------------------------------------- 116
SRC['f2'] = ('Hear a question and its answer in a tune', 'A question phrase ends away from home; the answer comes home to the key note. Ode to Joy has one of each.', 'A phrase is a musical sentence, usually four bars long. Two phrases often make a question and its answer.', 'melody&tab=drill&level=4')
c = ch('F2', name='Phrases: question and answer', hook='A phrase is a musical sentence. Two phrases often make a question and its answer.', hook_from=SRC['f2'][2], idea='A question phrase ends away from home; the answer comes home to the key note.', idea_src='Handbook p. 116, REMEMBER',
       drill_title='Drill: question or answer?', again=[[1, 'Ode to Joy'], [2, 'Does it end at home?']])
c.fig('a', 116, R(90, 603, 902, 740), what='Ode to Joy: a question, then its answer'); c.fig('b', 116, R(155, 254, 885, 518), what='a word, a sentence, a question and its answer')
q, a = Z(.335, .610, .44), Z(.705, .610, .41); D, C = R(488, 658, 514, 714), R(847, 658, 874, 718)
c.show(0, [0, 1], 'b'); c.say(0, 0, ('A phrase', R(294, 254, 576, 384)), ('Two phrases', R(604, 376, 877, 518))); c.show(0, 2, 'a'); c.say(0, 2, ('a question', D), ('the answer comes', C)); c.show(0, [3, 4], 'a', q); c.say(0, 3, ('ends on', D)); c.show(0, [5, 6], 'a', a); c.say(0, 5, ('home to', C))
n = lambda x, y=0: R(x - 10, 645, x + 11, 718)
c.notes(0, 4, [n(x) for x in (180, 199, 218, 238, 269, 289, 308, 328, 359, 379, 398, 419, 448, 474, 498)]); c.notes(0, 6, [n(x) for x in (540, 559, 578, 598, 630, 650, 669, 689, 719, 739, 759, 779, 809, 834, 858)])
for x in ('F2-1', 'F2-1-q'): c.pop[x] = [.06, .23, .85, .32]
c.say(1, 0, ('ends on D', [.805, .33, .034, .16]), ('Question or', None), pop='F2-1-q'); c.say(1, 2, ('D is not', [.805, .33, .034, .16]), pop='F2-1')
c.pop['1:0'] = [[0, [.06, .23, .85, .32]], [c.t(1, 0, 'ends on D'), [.49, .20, .42, .375]]]; c.pop['1:2'] = [.49, .20, .42, .375]
c.show(2, 0, 'a'); c.say(2, 0, ('stop on D', D), ('land on C', C))

# 3 --------------------------------------------------------------------------------------------- 117, 118
SRC['f3'] = ('Tell a repeat, a sequence and a copy apart', 'The same notes again, the same shape higher or lower, or a copy in the other hand: three ways to use one idea.', 'Composers make one idea go a long way: again, again higher, again in the other hand, or something new.', 'melody&tab=drill&level=7')
c = ch('F3', name='Repetition, sequence and imitation', hook='Composers make one idea go a long way.', hook_from=SRC['f3'][2], idea='Again, again higher, again in the other hand, or something new.', idea_src='Handbook p. 117, REMEMBER',
       drill_title='Drill: repetition or sequence?', again=[[1, 'Four ways to use one idea'], [2, 'The same shape, new notes']])
c.fig('a', 117, R(76, 552, 924, 704), what='one idea four ways: again, higher, copied below, something new'); c.fig('b', 118, R(100, -4, 895, 104), 2, what='a rising sequence'); c.fig('c', 118, R(100, 286, 895, 388), 2, what='a falling sequence')
g = [R(80, 586, 240, 700), R(292, 572, 474, 700), R(512, 554, 706, 700), R(730, 586, 920, 700)]; W = Z(.142, .572, .3125)
c.show(0, [0, 1, 2], 'a'); c.say(0, 2, ('again,', g[0]), ('again higher', g[1]), ('again in', g[2]), ('or something', g[3])); c.show(0, [3, 4], 'a', W); d6 = [R(80, 588, 142, 634)] * 4 + [R(176, 588, 237, 634)] * 4; c.notes(0, 4, d6)
c.show(0, 5, [(0, 'b'), ('or lower', 'c')]); h = lambda x: R(x - 17, 16, x + 17, 102); s9 = [h(x) for x in (205, 266, 328, 328, 433, 495, 558, 558, 664, 725, 788, 788)]; c.show(0, 6, 'b'); c.notes(0, 6, s9)
c.show(0, [7, 8], 'a'); c.say(0, 7, ('another hand', R(606, 620, 672, 662)), ('contrast', g[3])); c.say(0, 8, (None, g[2]))
for x in ('F3-2', 'F3-2-q'): c.pop[x] = [.085, .24, .81, .26]
b3 = [[.148, .27, .165, .185], [.392, .27, .168, .185], [.637, .27, .168, .185]]; c.say(1, 0, ('Bar one', b3[0]), ('bar two', b3[1]), ('bar three', b3[2]), ('the same notes', None), pop='F3-2-q'); c.say(1, 2, ('The same', b3), pop='F3-2')
c.pop['F3-3-q'] = c.pop['F3-3'] = [.20, .205, .57, .385]; rh, lh = [.250, .25, .508, .135], [.395, .42, .36, .135]; c.say(2, 0, ('The right', rh), ('the left', [.250, .42, .143, .135]), ('Then what', None), pop='F3-3-q'); c.say(2, 2, ('The left', lh), ('one bar', None), pop='F3-3')
c.pop['F3-6'] = [.0, .30, .56, .40]; c.pop['3:0'] = [[0, [.0, .28, .30, .46]], [c.t(3, 0, 'Sung as'), [.0, .30, .56, .40]]]; c.pop['3:1'] = [[0, [.0, .28, .30, .46]], [line('F3', 3, 1)['notes'][8] - .2, [.283, .28, .275, .46]]]; c.notes(3, 1, [at(x, .535, .026, .17) for x in (.049, .082, .113, .145, .180, .212, .245, .279, .312, .345, .377, .429, .462, .494)], pop='F3-6')

# 4 --------------------------------------------------------------------------------------------- 119
SRC['f4'] = ('Name the texture: one line, chords or two tunes', 'Count the lines you hear at once: one alone, a tune with chords, or tunes woven together. Then learn the word for each.', 'How many lines are sounding at once, and how do they fit together? That is the texture of the music.', 'styles&tab=drill&level=1')
c = ch('F4', name='Texture: monophonic, homophonic, polyphonic', hook='How many lines are sounding at once, and how do they fit together?', hook_from=SRC['f4'][2], idea='Count the lines: one alone, a tune with chords, or tunes woven together.', idea_src='Handbook p. 119, REMEMBER',
       drill_title='Drill: which texture?', again=[[1, 'One, two or woven'], [2, 'Which hand has the tune?']])
c.fig('a', 119, R(68, 414, 908, 732), what='four textures drawn as lines'); B = [.24, .40, .52, .150]; WH = [[[.0, .39, 1, .17], [255, 255, 255]]]
for k, big, lab, wv, w in (('b', R(84, 867, 232, 895), R(66, 423, 156, 449), R(398, 416, 906, 452), 'one line alone'), ('c', R(84, 927, 232, 955), R(66, 506, 258, 532), R(398, 499, 906, 572), 'a tune with chords'), ('d', R(84, 989, 232, 1018), R(66, 671, 252, 697), R(398, 665, 906, 732), 'two tunes at once')): c.fig(k, 119, B, paint=WH, copy=[cp(big, .5, .424, 1.6), cp(lab, .5, .456, 1.1), cp(wv, .5, .513, 1)], what=w)      # the word the voice says, its plain meaning, the lines
r3 = [R(396, 414, 908, 454), R(396, 497, 908, 574), R(396, 663, 908, 733)]; c.show(0, [0, 1, 2], 'a'); c.say(0, 2, ('One alone', r3[0]), ('a tune with', r3[1]), ('or tunes', r3[2]))
c.show(0, [3, 4], 'b'); c.show(0, [5, 6], 'c'); c.show(0, [7, 8], 'd')
c.pop['F4-3-q'] = [.25, .185, .485, .42]; c.pop['F4-3'] = [.25, .185, .625, .42]; u, l = [.317, .235, .395, .15], [.317, .42, .395, .15]; c.say(1, 0, ('The right', u), ('the left', l), ('Which should', None), pop='F4-3-q'); c.say(1, 2, ('The left', l), ('and keep', u), pop='F4-3')
c.pop['F4-4'] = [.015, .27, .54, .50]; c.say_r(2, 0, ('the right', [.065, .315, .475, .175]), ('the left', [.065, .56, .475, .165]), pop='F4-4')

# 5 --------------------------------------------------------------------------------------------- 121
SRC['f5'] = ('Spot the note that changes the key', 'A new sharp or flat that keeps coming back, then a cadence: the music has moved to a new key.', 'Music can travel to a new key, and it usually comes home before the end. The move is called a modulation.', 'hb-modulation&tab=drill&level=2')
c = ch('F5', name='Changing key (modulation)', hook='Music can travel to a new key, and it usually comes home before the end.', hook_from=SRC['f5'][2], idea='A new sharp or flat that keeps coming back, then a cadence: you are in a new key.', idea_src='Handbook p. 121, REMEMBER',
       drill_title='Drill: follow the new note', again=[[1, 'Away and home again'], [2, 'Where does it land?']])
c.fig('a', 121, R(148, 278, 852, 428), what='from C major to G major and home again'); c.fig('b', 121, R(92, 766, 916, 872), what='F sharp twice in bar 2, then the phrase lands on G'); c.fig('c', 121, R(72, 590, 929, 690), what='from C major to G major or F major: the note that appears')
h = [R(156, 284, 305, 424), R(426, 284, 574, 424), R(696, 284, 845, 424)]; sh = [R(410, 776, 442, 832), R(508, 776, 540, 832)]; G = R(782, 806, 810, 834)
c.show(0, [0, 1], 'a'); c.say(0, 0, ('Music can', h[0]), ('new key', h[1]), ('comes home', h[2]), ('The move', None)); c.show(0, 2, 'b'); c.say(0, 2, ('a new sharp', sh), ('and you are', G)); c.show(0, 3, [(0, 'a'), ('F sharp takes', 'c')], [(0, 'whole'), ('F sharp takes', Z(.285, .582, .45))]); c.say(0, 3, ('A piece in', h[0]), ('F sharp takes', R(74, 617, 486, 651)), ('B flat takes', R(74, 652, 486, 687)))
c.show(0, 4, 'a'); c.notes(0, 4, [h[0]] * 4 + [h[1]] * 5)
card(c, 'd', [.05, .4, .90, .0551], 'F5-1-q', [[0, .26, .915, .26]], 'B flat in bars 2 and 3, landing on F (the name F major taken off: it is the answer)', patch=[[.832, .4472, .05, .07, .764, .4472], [.832, .43, .05, .09, .7795, .43]])
px = lambda x: .05 + x / .915 * .9; py = lambda v: .4 + (v - .26) / .26 * .0551; bb = [at(px(x), py(.385), .034, .036) for x in (.416, .594)]; fn = at(px(.771), py(.418), .034, .022); mid, end = Z(px(.485), py(.39), .413), Z(px(.705), py(.39), .413)
c.show(1, 0, 'd', [(0, mid), ('lands on', end)]); c.show(1, 1, 'd', mid); c.show(1, [2, 3], 'd', mid); c.say(1, 0, ('B flat', bb[0]), ('again in', bb), ('lands on', fn), ('Which key', None)); c.say(1, 2, ('one flat', bb))
c.pop['F5-3-q'] = [.255, .24, .53, .35]; c.pop['F5-3'] = [.255, .24, .56, .35]; c.show(3, 0, 'b'); c.say(3, 0, ('once with F sharp', sh), ('With the F', sh), ('the G at', G))

# 6 --------------------------------------------------------------------------------------------- 122, 123
SRC['f6'] = ('Map a whole piece with letters', 'Same music, same letter; new music, next letter. A B is binary, A B A is ternary and A B A C A is a rondo.', 'Form is the map of a whole piece: which sections come, in what order, and which come back. Letters name them.', 'form&tab=drill&level=5')
c = ch('F6', name='Musical form: binary, ternary, rondo', hook='Form is the map of a whole piece.', hook_from=SRC['f6'][2], idea='Same music, same letter. New music, next letter.', idea_src='Handbook p. 122, REMEMBER',
       drill_title='Drill: binary or ternary?', again=[[1, 'The maps in letters'], [3, 'Out, away and back']])
c.fig('a', 122, R(145, 318, 820, 586), what='binary A B, ternary A B A, rondo A B A C A, variations'); c.fig('b', 123, R(86, 204, 910, 380), 2, what='three pieces and their forms')
c.fig('c', 123, [.10, .30, .80, .20], 2, paint=[[[0, .27, 1, .26], [255, 255, 255]]], copy=[cp(R(93, 498, 240, 526), .5, .352, 1.7), cp(R(702, 539, 828, 566), .222, .43, 1.5), cp(R(482, 575, 636, 602), .468, .43, 1.5), cp(R(443, 612, 610, 639), .748, .43, 1.5)], what='sonata form: exposition, development, recapitulation')
bx = lambda x, y: R(x, y, x + 101, y + 61); X = (294, 398, 501, 605, 708); row = lambda i, k: R(148, 323 + 67.5 * i, X[k - 1] + 101, 323 + 67.5 * i + 60); T = [bx(x, 389) for x in X[:3]]
c.show(0, range(0, 5), 'a'); c.say(0, 1, ('same music', [T[0], T[2]]), ('New music', T[1])); c.say(0, 2, ('Binary', row(0, 2)), ('Ternary', row(1, 3)), ('Rondo', row(2, 5)), ('theme and', row(3, 4))); c.say(0, 3, (None, row(3, 4))); c.say(0, 4, (None, row(3, 4)))
c.show(1, 0, 'b', [(0, Z(.19, .3355, .34)), ('Für Elise', Z(.48, .3355, .3125)), ('And Mozart', Z(.79, .3355, .33))]); c.show(1, 1, 'c'); w3 = [at(.222, .43, .21, .036), at(.468, .43, .25, .036), at(.748, .43, .27, .036)]; c.say(1, 1, ('an exposition', w3[0]), ('a development', w3[1]), ('recapitulation', w3[2]))
c.pop['F6-1-q'] = c.pop['F6-1'] = [.29, .215, .45, .38]; c.say(2, 2, ('A!', [.572, .235, .128, .335]), pop='F6-1')
card(c, 'e', [.05, .4, .90, .0426], 'F6-3-q', [[0, .30, .915, .20]], 'Twinkle, bars 1 to 8'); c.fig('g', 122, R(288, 382, 610, 458), what='A B A'); c.fig('h', 122, R(145, 382, 610, 458), what='ternary: A B A')
hA, hB = Z(.275, .4213, .47), Z(.735, .4213, .45); aa, bb = [.113, .4025, .398, .039], [.519, .4025, .400, .039]; c.show(3, 0, [(0, 'e'), ('The last', 'g')], [(0, hA), ('Bars five', hB), ('The last', 'whole')]); c.show(3, 1, 'g'); c.show(3, [2, 3], 'h'); c.say(3, 0, ('bars one', aa), ('Bars five', bb), ('The last', T[2]), ('Pause', None)); c.say(3, 2, (None, row(1, 3)))
c.pop['F6-8'] = [.005, .32, .565, .42]; a3 = [[x, .355, .098, .345] for x in (.029, .237, .445)]; c.say(4, 0, ('is A', a3[0]), ('three times', a3), ('with two', [[.134, .355, .098, .345], [.341, .355, .098, .345]]), ('Listen', None), ('every time', a3), pop='F6-8'); c.notes(4, 1, [a3[0]] * 9, pop='F6-8')

# 7 --------------------------------------------------------------------------------------------- 124, 125
SRC['f7'] = ('Tell Baroque, Classical, Romantic and Modern apart', 'Listen for the texture, the ornaments and the pedal: they tell you when a piece was written, and how to play it.', 'Music changes with its time, like clothes and buildings. Four big periods cover most piano music.', 'styles&tab=drill&level=3')
c = ch('F7', name='Musical periods: Baroque to Modern', hook='Music changes with its time, like clothes and buildings.', hook_from=SRC['f7'][2], idea='Listen for the texture, the ornaments and the pedal: they tell you the century.', idea_src='Handbook p. 124, REMEMBER',
       drill_title='Drill: which period sounds like this?', again=[[1, 'Four periods, four sounds'], [2, 'Pedal, time and touch']])
c.fig('a', 124, R(76, 462, 900, 622), what='the four periods from 1600 to today, with their composers'); c.fig('b', 125, R(72, 78, 930, 352), 2, what='how each period uses the pedal, time and touch')
p = [R(98, 492, 381, 553), R(382, 492, 513, 553), R(514, 492, 662, 553), R(663, 492, 898, 553)]; c.show(0, [0, 1, 2], 'a'); c.say(0, 0, ('Four big', p)); c.show(0, 3, 'a', [(0, Z(.25, .512, .38)), ('Classical', Z(.45, .512, .46)), ('Romantic', Z(.59, .512, .46)), ('Modern', Z(.72, .512, .40))]); c.say(0, 3, ('Baroque', p[0]), ('Classical', p[1]), ('Romantic', p[2]), ('Modern', p[3]))
r = [R(74, 110, 930, 152), R(74, 153, 930, 229), R(74, 230, 930, 275), R(74, 276, 930, 352)]; c.show(1, 0, 'b'); c.say(1, 0, ('Baroque', r[0]), ('Classical', r[1]), ('Romantic', r[2]), ('Modern', r[3]))
c.pop['F7-1-q'] = [.31, .22, .67, .315]; c.pop['F7-1'] = [.28, .24, .68, .33]; c.pop['F7-3-q'] = [.26, .20, .73, .34]; c.pop['F7-3'] = [.24, .23, .73, .32]; c.pop['F7-4'] = [0, .30, 1, .36]

NAMES = [('f1', 'Motifs'), ('f2', 'Phrases: question and answer'), ('f3', 'Repetition, sequence and imitation'), ('f4', 'Texture: monophonic, homophonic, polyphonic'), ('f5', 'Changing key (modulation)'), ('f6', 'Musical form: binary, ternary, rondo'), ('f7', 'Musical periods: Baroque to Modern')]
LINKS = [('m7', 'The twelve-bar blues')] + NAMES + [('l1', 'Piano finger numbers and fingering')]
if __name__ == '__main__':
    for n, (k, name) in enumerate(NAMES): source('Shape and style', '&#8904;', k, n + 1, name, *SRC[k], LINKS[n], LINKS[n + 2])
    write(A, LINKS)
    if '--marks' in sys.argv: reader(A, 'Shape and style')
