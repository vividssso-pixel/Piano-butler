#!/usr/bin/env python3
"""Expression 1 to 10 (E1 to E10) on the lesson screen, HELD (Library, 27 Dec 2026, her 21:07 "계속 가줘 어차피 바꿔야하니").
  python3 _workspace/learn-screen-1223/expression_screen.py [--marks]; then make_figs.py per chapter (e4 also takes hb-t4's page after its own two), build_sample.py.
Handbook pages 59 to 73 (and 43 for the tie). Most lines have Read & listen's own moving pictures (Chef Pepe): here they are shown by the part that moves; the other lines get the page's picture.
Left out (they stay in Read & listen): the parts that only read words out of the Glossary, and what the chapter does not need."""
import sys
from screen_kit import *
from src_kit import source
A = []; SRC = {}
def ch(k, **kw): c = Chapter(k, **kw); c.wide = True; A.append(c); return c
def pops(c, box, *names):
    for a in names: c.pop[a] = box

def card(c, n, b, src, cuts, what, **kw): c.fig(n, c.figs[0]['p'], b, cols=dict({'from': 'pops/' + src, 'cuts': cuts}, **kw), what=what)      # a moment of Read & listen's own moving picture, standing still
# 1 --------------------------------------------------------------------------------------------- Handbook 59
SRC['e1'] = ('Read the six loud and soft signs', 'From pianissimo to fortissimo: six steps from a whisper to a shout. A sign lasts until the next one.', 'A voice can whisper, chat or shout. Music does the same, and small Italian words tell you which.', 'dynamics&tab=drill&level=1')
c = ch('E1', name='Loud and soft', hook='A voice can whisper, chat or shout. Music does the same.', hook_from=SRC['e1'][2], idea='pp p mp mf f ff: six steps from a whisper to a shout. m means half.', idea_src='Handbook p. 59, REMEMBER',
       drill_title='Drill: what does the sign mean?', again=[[2, 'More weight, more sound'], [5, 'A sign lasts until the next']], parts=[1, 2, 3, 4, 5, 7, 8], parts_why='6 (more words) only reads two entries out of the Glossary')
c.fig('a', 59, [.115, .358, .765, .236], what='the six steps, pp to ff')
col = [at(x, .4775, .112, .222) for x in (.183, .309, .435, .5605, .6865, .8125)]
c.show(0, [0, 1], 'a'); c.show(3, 9, 'a'); c.say(3, 9, ('Pianissimo', col[0]), ('piano, mezzo', col[1]), ('mezzo-piano', col[2]), ('mezzo-forte', col[3]), ('forte, fort', col[4]), ('fortissimo', col[5]), ('Mezzo means', [col[2], col[3]]))
pops(c, [0, .45, .5, .55], 'E1-k1', 'E1-k2', 'E1-k3'); pops(c, [.49, .36, .51, .64], 'E1-k4', 'E1-k5'); c.pop['E1-k6'] = [.49, .325, .51, .675]; c.cut('E1-rule', [0, .36, 1, .6]); c.cut('E1-1', [.32, .2, .4, .335]); c.cut('E1-2', [.12, .28, .26, .56]); c.cut('E1-3', [.02, .34, .52, .38])

# 2 --------------------------------------------------------------------------------------------- 60
SRC['e2'] = ('Grow louder, fade, or strike one note', 'A hairpin that opens grows louder; one that closes fades. sfz and fp change a single moment.', 'Music can grow louder or fade little by little, or make a single note suddenly strong.', 'dynamics&tab=drill&level=3')
c = ch('E2', name='Crescendo and accents', hook='Music can grow louder or fade little by little.', hook_from=SRC['e2'][2], idea='Opens: louder. Closes: softer. The beat stays the same.', idea_src='Handbook p. 60, REMEMBER and TRAP',
       drill_title='Drill: louder or softer?', again=[[2, 'Crescendo'], [3, 'Diminuendo']], parts=[1, 2, 3, 4, 5, 6, 7, 8, 9, 11], parts_why='10 (the loudest note) is a third example of the same thing')
c.fig('a', 60, [.10, .633, .79, .125], what='crescendo, diminuendo, sfz and fp drawn as loudness'); c.fig('b', 60, [.095, .278, .81, .104], what='a tune from p to ff with cresc.')
g = [at(x, .6955, .186, .118) for x in (.201, .396, .5905, .7855)]
for n, y, w in (('c', .465, 'fp: loud, then soft at once'), ('d', .735, 'subito p: suddenly soft')): c.fig(n, 60, [.1, .633, .8, .1257 if n == 'c' else .172], card='pops/E2-acc', cut=[0, y, 1, .194 if n == 'c' else .265], what=w)
c.show(0, 0, 'a'); c.say(0, 0, ('grow louder', g[0]), ('or fade', g[1]), ('or make', g[2])); c.show(2, 4, 'a'); c.say(2, 4, ('opens', g[0]), ('one that closes', g[1]))
nb = [at(x, .329, .042, .092) for x in (.2015, .2657, .3275, .3929, .4685, .534, .597, .66, .7406)]
c.show(3, [0, 1, 2], 'b'); c.say(3, 0, ('starts piano', nb[0]), ('grows', at(.327, .351, .13, .026)), ('fortissimo', nb[8])); c.notes(3, 1, nb)
c.show(5, 0, 'c'); c.show(5, [2, 4, 5], 'd'); c.say(5, 0, (None, at(.253, .7355, .072, .036))); c.say(5, 2, (None, at(.582, .741, .165, .036))); c._put(5, 3, [(20.13, at(.192, .926, .06, .075)), (22.61, at(.602, .905, .205, .062))], 'E2-acc', True); c.show(6, [0, 1], 'b'); c.notes(6, 1, nb[:8])
pops(c, [.01, .405, .34, .595], 'E2-c-0', 'E2-c'); pops(c, [.32, .37, .35, .63], 'E2-d-0', 'E2-d'); pops(c, [.64, .4, .36, .6], 'E2-s-0', 'E2-s'); c.pop['0:1'] = [0, .4, 1, .6]
c.pop['5:1'] = [0, .465, 1, .212]; c.pop['5:3'] = [0, .735, 1, .265]; card(c, 'e', [.2, .3, .6, .2186], 'E2-c', [[.03, .685, .285, .3]], 'crescendo: the hairpin opens', frame=-1); card(c, 'f', [.2, .3, .6, .2186], 'E2-d', [[.355, .685, .285, .3]], 'diminuendo: the hairpin closes', frame=-1); hp = [.284, .388, .432, .044]
c.show(1, 0, 'e'); c.say(1, 0, ('a hairpin', hp)); c.show(2, 0, 'f'); c.say(2, 0, ('A hairpin', hp)); ta, tb, tt = [0, .16, .5, .42], [.5, .16, .5, .42], [0, .16, 1, .42]
c.pop['7:0'] = [[0, ta], [c.t(7, 0, 'tune B'), tb]]; c.pop['7:1'] = tt; c.pop['7:2'] = [[0, ta], [c.t(7, 2, 'Forte-piano'), tb]]; c.pop['7:3'] = tt; c.cut('E2-2', [.06, .19, .72, .42]); c.pop['E2-2'] = [.06, .19, .94, .42]; c.cut('E2-try', [0, .38, 1, .6])

# 3 --------------------------------------------------------------------------------------------- 61
SRC['e3'] = ('Play the same notes with four touches', 'Curve: join. Dot: short. Line: hold. Arrow: strong. Small marks tell your fingers how to touch the keys.', 'The same four notes can sound smooth or bouncy, gentle or strong.', 'dynamics&tab=drill&level=4')
c = ch('E3', name='Touch: smooth, short, strong', hook='The same four notes can sound smooth or bouncy, gentle or strong.', hook_from=SRC['e3'][2], idea='Curve: join. Dot: short. Line: hold. Arrow: strong.', idea_src='Handbook p. 61, REMEMBER',
       drill_title='Drill: legato or staccato?', again=[[2, 'Legato: join'], [3, 'Staccato: short']], parts=[1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12], parts_why='9 (non-legato in Baroque music) is said again in the styles chapters')
c.fig('a', 61, [.215, .270, .565, .154], what='how long each note sounds: legato, staccato, tenuto, accent')
c.fig('b', 61, [.072, .5165, .37, .113], what='staccato, mezzo-staccato, staccatissimo'); c.fig('c', 61, [.072, .6575, .37, .105], what='accent, marcato, sforzando')
row = [[.222, y, .552, .030] for y in (.2865, .3228, .3553, .3885)]; tr = lambda y, h: [.075, y, .363, h]; s3 = [tr(.5215, .026), tr(.557, .0285), tr(.5945, .0275)]; k3 = [tr(.6625, .0245), tr(.6955, .0245), tr(.7285, .0275)]
c.show(0, 0, 'a'); c.say(0, 0, ('smooth', row[0]), ('bouncy', row[1]), ('gentle', None), ('strong', row[3]), ('Small', None))
card(c, 'd', [.3, .3, .4, .2126], 'E3-1-q', [[.08, .2, .16, .32]], 'a C with a tenuto line'); c.show(3, 0, [(0, 'd'), ('hold it', 'a')]); c.show(3, [1, 2, 3], 'a'); c.say(3, 0, ('A short line', at(.545, .3895, .075, .024)), ('hold it', row[2])); c.notes(3, 1, [[x, .3612, .076, .021] for x in (.4375, .519, .601, .683)])
c.show(5, [0, 1, 2], 'a'); c.li['5:0'] = []; c.notes(5, 1, [row[i // 4] for i in range(16)]); c.say(5, 2, ('curve', row[0]), ('Dot', row[1]), ('Line', row[2]), ('Arrow', row[3]))
c.show(6, range(0, 8), 'b'); c.show(7, range(0, 8), 'c')
for n, R in ((6, s3), (7, k3)):
    for m in range(6): c.say(n, m, (None, R[m // 2]))
c.li['6:0'] = []; c.say(6, 0, ('A dot', s3[0])); c.li['7:0'] = []; c.say(7, 0, ('An accent', k3[0])); c.say(6, 7, (None, s3[2]))
c.show(9, [0, 1, 2, 3, 4], 'a'); c.say(9, 0, ('staccato', row[1])); c.notes(9, 1, [[x, .3290, .034, .021] for x in (.4365, .5178, .600, .6815)]); c.say(9, 2, (None, row[3]))
c.show(11, 0, 'a'); c.say(11, 0, ('all legato', row[0]), ('all staccato', row[1]), ('then as', None))
pops(c, [0, .435, .34, .565], 'E3-l-0', 'E3-l'); pops(c, [.32, .4, .36, .6], 'E3-s-0', 'E3-s'); pops(c, [.64, .4, .36, .6], 'E3-a-0', 'E3-a'); c.pop['0:1'] = [0, .435, 1, .565]; c.cut('E3-1', [.075, .19, .755, .34])

# 4 --------------------------------------------------------------------------------------------- 62, 63, and 43 for the tie
SRC['e4'] = ('Join under the curve, lift where it ends', 'A curve over different notes is a slur: join them, then lift at its end, like a breath.', 'A long slur over a whole line of tune is a phrase: one musical sentence.', 'dynamics&tab=drill&level=5')
c = ch('E4', name='Slurs and phrases', hook='A long slur over a whole line of tune is a phrase: one musical sentence.', hook_from=SRC['e4'][2], idea='Join everything under the curve; lift where it ends.', idea_src='Handbook p. 62, REMEMBER',
       drill_title='Drill: a tie or a slur?', again=[[1, 'Join, then lift'], [2, 'Two notes: drop, lift']])
c.fig('a', 62, [.10, .535, .80, .120], what='E D C under a slur, twice'); c.fig('b', 63, [.095, .165, .81, .092], 2, what='slurs over two notes'); c.fig('c', 63, [.13, .360, .77, .192], 2, what='drop, lift'); c.fig('d', 43, [.07, .63, .86, .17], 3, what='a tie and a slur (Handbook p. 43, Ties)')
sl = [[.180, .556, .240, .094], [.530, .556, .240, .094]]; c.show(0, [1, 2, 3, 6], 'a'); c.say(0, 6, ('Join everything', sl), ('lift where', [at(.395, .597, .05, .05), at(.745, .597, .05, .05)]))
c.show(0, 7, 'd'); c.say(0, 7, (None, [.0735, .6345, .407, .157])); dr, lf = [at(.206, .411, .125, .078), at(.616, .411, .125, .078)], [at(.41, .404, .105, .078), at(.82, .404, .105, .078)]
c.show(1, 0, 'c'); c.say(1, 0, ('drop into', dr), ('then lift', lf), (('Drop', 2), dr), (('lift', 2), lf)); c.show(1, [1, 2], 'b'); x7 = (.1915, .2816, .372, .462, .566, .656, .747); c.notes(1, 1, [at(x, .212, .042, .078) for x in x7])
pr = [[.172, .180, .135, .070], [.352, .180, .130, .070], [.546, .180, .130, .070]]; c.say(1, 2, ('Keep every', pr))
L, R = [.04, .432, .49, .478], [.512, .432, .473, .478]; c.pop['0:0'] = c.pop['0:4'] = L; c.pop['0:5'] = [[0, L], [35.6, R]]; c.cut('E4-1', [.05, .2, .822, .37]); c.pop['3:0'] = [0, .34, 1, .62]; c.pop['3:1'] = [[0, [0, .34, .55, .62]], [14.44, [.53, .34, .47, .62]]]

# 5 --------------------------------------------------------------------------------------------- 64
SRC['e5'] = ('Know how fast from one word', 'Largo to Presto: one Italian word at the top of the music tells you the speed of the beat.', 'A word at the top of the music tells you how fast the beat is, usually in Italian.', 'terms&tab=drill&level=1')
c = ch('E5', name='Speed words', hook='A word at the top of the music tells you how fast the beat is.', hook_from=SRC['e5'][2], idea='The word sets the character; the number pins down the speed.', idea_src='Handbook p. 64, REMEMBER',
       drill_title='Drill: what does the speed word mean?', again=[[3, 'Walking pace'], [5, 'All nine, slow to fast']], parts=[1, 2, 3, 4, 5, 6, 8, 9], parts_why='7 (more speed words) only reads entries out of the Glossary')
c.fig('a', 64, [.30, .2825, .42, .1235], what='the speed dial, from Largo to Presto'); c.fig('b', 64, [.072, .4735, .56, .242], what='the nine speed words and their meanings'); c.fig('c', 64, [.072, .4735, .86, .242], what='the same with the numbers')
d = lambda x, y, w=.085: at(x, y, w, .024); D = dict(La=d(.343, .367, .062), Ad=d(.373, .323, .072), An=d(.4535, .294, .084), Mo=d(.554, .294, .094), Al=d(.629, .323, .076), Pr=d(.660, .367, .068)); r9 = [[.078, .4755 + .02645 * i, .548, .0245] for i in range(9)]
c.show(0, 2, 'a'); c.show(4, 0, 'b'); c.say(4, 0, *[(w, r9[i]) for i, w in enumerate(('Largo', 'Lento', 'Adagio', 'Andante', 'Moderato', 'Allegretto', 'Allegro,', 'Vivace', 'Presto'))]); c.show(4, 1, 'c'); c.say(4, 1, ('The numbers', [.675, .4755, .11, .236]), ('The music', None))
c.show(5, [0, 1, 2, 3], 'a'); c.say(5, 0, ('Andante is', D['An']), ('Adagio, then', D['Ad']), ('then Andante', D['An'])); c.notes(5, 1, [D['Ad']] * 5 + [D['An']] * 5); c.say(5, 2, (None, D['An']))
for i, (y, w) in enumerate(((.312, .66), (.398, .66), (.468, .68), (.605, .78), (.690, .88), (.793, 1))): pops(c, [0, y, w, .395 + .1075 * i - y], 'E5-a%d-0' % i, 'E5-a%d' % i)
pops(c, [0, .30, 1, .69], 'E5-all-0', 'E5-all'); c.cut('E5-2', [.34, .2, .46, .36]); c.cut('E5-1', [0, .32, .5, .68])
for i, (x, w, n, m) in enumerate(((.395, 'Largo', 1, [0]), (.42, 'Adagio', 1, [2, 4, 5]), (.465, 'Andante', 2, [0, 2]), (.51, 'Moderato', 2, [3, 5, 6]), (.555, 'Allegro', 3, [0]), (.63, 'Presto', 3, [2, 4, 5]))): y = .355 + .1055 * i - (.085 if i else .048); card(c, 'ghijkl'[i], [.1, .4, .8, .136], 'E5-a%d-0' % i, [[.03, y, .20, .135], [x - .085, y, .17, .135]], w + ' and its animal', fade=196); c.show(n, m, 'ghijkl'[i])

# 6 --------------------------------------------------------------------------------------------- 65, 66
SRC['e6'] = ('Slow down, speed up and come back', 'rit. slows little by little, accel. speeds up, and a tempo brings the first speed straight back.', 'Words inside the music ask you to slow down, speed up or wait, and then to come back to the first speed.', 'terms&tab=drill&level=3')
c = ch('E6', name='Slowing down and speeding up', hook='Words inside the music ask you to slow down, speed up or wait.', hook_from=SRC['e6'][2], idea='rit. brakes gently; a tempo drives off again at the first speed.', idea_src='Handbook p. 65, REMEMBER',
       drill_title='Drill: slower, faster or back?', again=[[2, 'Slowing down'], [4, 'A tempo']], parts=[1, 2, 3, 4, 5, 6, 7, 9, 10, 11], parts_why='8 (more words for changing speed) only reads entries out of the Glossary')
c.fig('a', 65, [.11, .803, .78, .088], what='rit.: beats further apart; accel.: beats closer together'); c.fig('b', 66, [.095, .130, .80, .090], 2, what='rit. and a fermata in a tune'); c.fig('c', 65, [.072, .6585, .86, .092], what='poco a poco, molto, poco, piu, meno')
dt = [[.115, .814, .765, .030], [.115, .8525, .765, .030]]; c.show(0, 0, 'a'); c.say(0, 0, ('slow down', dt[0]), ('speed up', dt[1]), ('or wait', None)); c.show(0, 1, 'a'); c.say(0, 1, ('rit.', dt[0]), ('a tempo', None))
pp_, ml, mm = [.076, .6605, .852, .0285], [.076, .6925, .852, .0525], [.076, .6925, .852, .0525]; c.show(5, [0, 1], 'c'); c.say(5, 0, ('poco a poco', pp_), ('Molto', ml)); c.say(5, 1, (None, mm)); c.show(6, 0, 'b'); c.say(6, 0, ('at rit', at(.485, .143, .06, .022)), ('And forgetting', at(.599, .4186, .09, .024))); card(c, 'd', [.1, .4, .8, .070], 'E6-1-q', [[.04, .22, .845, .32]], 'rall., then a tempo'); c.show(6, 0, [(0, 'b'), ('And forgetting', 'd')])
# the trains: the whole picture (its width sets the size, so a part would be no larger)
c.cut('E6-1', [.02, .19, .825, .38]); c.cut('E6-2', [.10, .17, .76, .42]); c.cut('E6-3', [0, .3, .53, .42])
tw = [at(x + .0046, y + .017, .030, .135) for x, y in ((.0739, .5678), (.134, .5678), (.1941, .5847), (.2532, .5847), (.3216, .6017), (.3808, .6017), (.4409, .6186))]; c.notes_r(10, 1, tw * 2, pop='E6-3')

# 7 --------------------------------------------------------------------------------------------- 67
SRC['e7'] = ('Know the mood from one word', 'dolce, cantabile, maestoso: some words say how the music should feel, not how fast it goes.', 'Some words describe the mood, not the speed: how the music should feel.', 'terms&tab=drill&level=6')
c = ch('E7', name='Mood words', hook='Some words describe the mood, not the speed: how the music should feel.', hook_from=SRC['e7'][2], idea='Speed words say how fast; mood words say how it feels.', idea_src='Handbook p. 67, REMEMBER',
       drill_title='Drill: what does the mood word mean?', again=[[2, 'Sweet and singing'], [5, 'Strong and moving']], parts=[1, 2, 3, 4, 5, 8, 9], parts_why='6 speaks of an exam; 7 only reads entries out of the Glossary')
c.fig('a', 67, [.072, .3735, .86, .252], what='sixteen mood words and their meanings')
r8 = lambda i: [.078, .3745 + .0313 * i, .405, .0285]; c.show(7, 0, 'a'); c.say(7, 0, ('legato', r8(2))); c.show(8, range(0, 5), 'a'); c.say(8, 0, ('dolce', r8(0))); c.say(8, 1, (None, r8(0))); c.say(8, 2, ('maestoso', r8(3))); c.say(8, 3, (None, r8(3))); c.say(8, 4, ('dolce', r8(0)), ('maestoso', r8(3)), ('cantabile', r8(1)), ('Can someone', None))
pops(c, [.2, .2, .77, .78], 'E7-all'); pops(c, [.21, .30, .36, .22], 'E7-0'); pops(c, [.56, .30, .36, .22], 'E7-1'); pops(c, [.21, .64, .36, .22], 'E7-2'); pops(c, [.56, .64, .38, .28], 'E7-3')

# 8 --------------------------------------------------------------------------------------------- 68, 69
SRC['e8'] = ('Play first, then change the pedal', 'The right pedal lets the strings ring on. Play the new chord, then lift the pedal and press it straight down again.', 'Press the sustain pedal and every damper lifts at once: the strings ring on after your fingers let go.', 'hb-pedals&tab=drill&level=1')
c = ch('E8', name='The pedals', hook='Press the sustain pedal and the strings ring on after your fingers let go.', hook_from=SRC['e8'][2], idea='Play first, then change the pedal: up and straight down again.', idea_src='Handbook p. 68, REMEMBER',
       drill_title='Drill: pedal signs and words', again=[[2, 'The sustain pedal'], [4, 'Changing the pedal']])
c.fig('a', 68, [.275, .275, .45, .135], what='the three pedals'); c.fig('b', 68, [.225, .490, .56, .125], what='dampers on the strings, dampers lifted'); c.fig('c', 69, [.080, .148, .83, .120], 2, what='each notch comes just after the new chord')
c.fig('d', 69, [.072, .388, .86, .115], 2, what='Ped. and a star'); c.fig('e', 69, [.072, .503, .86, .098], 2, what='a line with hooks, a line with notches'); c.fig('f', 69, [.072, .385, .86, .330], 2, what='six ways to write the pedal')
P = [at(x, .375, .125, .066) for x in (.365, .5005, .6355)]; up, dn = [.232, .494, .256, .117], [.515, .494, .262, .117]; q = [[x, .1535, w, .0915] for x, w in ((.1977, .1574), (.3728, .1562), (.5466, .1574), (.7204, .1574))]
c.show(0, [0, 1, 2], 'a'); c.say(0, 2, ('left', P[0]), ('middle', P[1]), ('right', P[2])); c.show(1, 0, [(0, 'a'), ('Every string', 'b')]); c.say(1, 0, (None, P[2]), ('Every string', up)); c.show(1, 3, 'b'); c.say(1, 3, (None, dn))
c.show(2, 0, 'a'); c.say(2, 0, (None, P[0])); c.show(2, 3, 'a'); c.say(2, 3, (None, P[1]))
nt = [at(x, .2255, .034, .034) for x in (.394, .568, .742)]; c.show(3, [0, 1, 2, 3], 'c'); c.say(3, 0, ('play the new', q[1]), ('then change', nt[0]), ('Up,', nt[0])); c.say(3, 1, (None, nt)); c._put(3, 2, [(16.02, q[0]), (17.63, q[1]), (19.24, q[2]), (20.86, q[3])], None); c.say(3, 3, ('play first', q[1]), ('then change', nt[0]))
c.show(4, 0, [(0, 'd'), ('as a line', 'e'), ('Six ways', 'f')]); c.say(4, 0, ('Ped', at(.105, .4125, .06, .026)), ('a star', at(.28, .4115, .04, .026)), ('as a line', [.080, .5145, .245, .030]), ('each notch', [at(.166, .5745, .036, .026), at(.239, .5745, .036, .026)]), ('Six ways', None))
co, wh = [228, 87, 46], [255, 255, 255]; clean = [[[.19, .205, .73, .0385], wh], [[.30, .2445, .50, .02], wh]]; ln_ = lambda a, b: [[[a, .2385, b - a, .0022], co], [[a, .214, .0022, .0265], co], [[b - .0022, .214, .0022, .0265], co]]
c.fig('i', 69, [.080, .148, .83, .108], 2, paint=clean + ln_(.1977, .335) + ln_(.395, .510) + ln_(.568, .685) + ln_(.742, .897), what='the first trap: the pedal comes up before the new notes, a gap'); c.fig('j', 69, [.080, .148, .83, .108], 2, paint=clean + ln_(.1977, .897), what='the second trap: the pedal stays down through every chord')
c.show(5, [0, 1], 'i'); c.show(5, [2, 3, 4], 'j'); c.show(5, 5, 'c'); c.say(5, 0, ('Lift the pedal', [at(x, .2275, .052, .034) for x in (.365, .539, .7135)])); c.say(5, 2, ('and the two', [.204, .233, .686, .013])); c._put(5, 1, [(5.74, q[0]), (7.81, q[1])], None); c._put(5, 3, [(17.7, q[0]), (19.77, [q[0], q[1]]), (21.84, [q[0], q[1], q[2]])], None); c.say(5, 5, ('Play first', q[1]), ('then change', nt[0]), ('and every', None))
card(c, 'g', [.1, .4, .8, .1767], 'E8-on', [[.06, .42, .80, .48]], 'the right pedal is a lid on the pot', frame=20); card(c, 'h', [.1, .4, .8, .1767], 'E8-uc', [[.06, .42, .80, .48]], 'the left pedal is a tea towel over the pot', frame=-1); c.show(1, 2, 'g'); c.show(2, 1, 'h'); c.cut('E8-1', [.25, .14, .57, .56]); c.cut('E8-2', [.05, .19, .775, .36]); c.cut('E8-4', [.1, .3, .28, .5])

# 9 --------------------------------------------------------------------------------------------- 70, 71, 72
SRC['e9'] = ('Read a trill, a mordent and a turn', 'An ornament is a small sign for a quick burst of notes. It borrows the notes next door.', 'Ornaments are decorations: a small sign that stands for a quick burst of notes around the main note.', 'hb-ornaments&tab=drill&level=2')
c = ch('E9', name='Ornaments', hook='A small sign that stands for a quick burst of notes around the main note.', hook_from=SRC['e9'][2], idea='An ornament borrows the next-door notes; the main note still lands on time.', idea_src='Handbook p. 70, REMEMBER',
       drill_title='Drill: how do you play it?', again=[[1, 'Next-door notes'], [2, 'The trill']])
c.fig('a', 70, [.28, .728, .44, .178], what='D and its next-door notes, C and E'); c.fig('b', 70, [.25, .325, .50, .100], what='a trill as it is written'); c.fig('c', 70, [.135, .528, .72, .102], what='the same trill as it is played')
c.fig('d', 72, [.225, .155, .54, .100], 3, what='a lower mordent as it is written'); c.fig('e', 72, [.23, .320, .54, .088], 3, what='the same lower mordent as it is played')
kC, kD, kE = [[x, .855, .0803, .024] for x in (.3796, .4599, .5401)]; tr9 = at(.369, .3415, .045, .021); burst = [.244, .545, .378, .062]; mn = at(.3705, .366, .04, .024)
c.show(0, 0, [(0, 'b'), ('a quick burst', 'c')]); c.say(0, 0, ('a small sign', tr9), ('a quick burst', burst)); c.show(0, 1, 'a'); c.say(0, 1, ('On D', kD), ('is E', [kD, kE]), ('is C', [kD, kC])); c.show(0, 2, [(0, 'b'), ('It borrows', 'a'), ('and the main', 'c')]); c.say(0, 2, ('an ornament', tr9), ('It borrows', [kC, kE]), ('and the main', None)); c.show(0, [3, 4, 5], 'b'); c.say(0, 3, ('Play the ornament', tr9), ('so the main', mn))
c.show(2, 3, [(0, 'd'), ('note, below', 'e')]); m3 = [at(x, .362, .040, .062) for x in (.3445, .3875, .4285)]; c.say(2, 3, (None, at(.361, .1735, .05, .026)), ('note, below', m3)); c.show(2, 4, 'e'); c.notes(2, 4, m3)
pops(c, [0, .395, .34, .605], 'E9-t', 'E9-t-0'); pops(c, [.32, .36, .36, .64], 'E9-m', 'E9-m-0'); pops(c, [.65, .36, .35, .64], 'E9-r', 'E9-r-0'); c.cut('E9-1', [.27, .14, .48, .54]); c.cut('E9-2', [.07, .19, .79, .40]); c.cut('E9-4', [0, .33, .56, .42]); kF, kG = [.3813, .468, .0868, .118], [.4681, .468, .0868, .118]; c._put(4, 2, [(8.46, kF), (9.56, kG), (9.8, kF), (9.99, kG)], 'E9-1', True); c.notes_r(4, 4, [kG, kF, kG], pop='E9-1')

# 10 -------------------------------------------------------------------------------------------- 73
SRC['e10'] = ('Slash or no slash: crush it or lean', 'A tiny note with a slash is crushed in as fast as you can. Without a slash it leans, taking about half the time.', 'Some notes come with a tiny note just before them, and a slash tells you how much time it takes.', 'hb-ornaments&tab=drill&level=1')
c = ch('E10', name='Grace notes', hook='Some notes come with a tiny note just before them.', hook_from=SRC['e10'][2], idea='Slash: crushed in, as fast as you can. No slash: it leans, taking about half the time.', idea_src='Handbook p. 73, REMEMBER',
       drill_title='Drill: name the ornament', again=[[2, 'With a slash'], [3, 'Without a slash']])
c.fig('a', 73, [.070, .3795, .865, .150], what='acciaccatura with a slash, appoggiatura without'); lt, rt = [.0745, .3835, .411, .143], [.517, .3835, .414, .145]; t1, t2 = at(.1785, .4215, .026, .034), at(.6225, .4235, .022, .027)
zl, zr = Z(.2315, .4365, .3125), Z(.673, .4365, .3125); c.show(0, 0, 'a', [(0, 'whole'), ('and a slash', zl)]); c.show(0, 1, 'a', [(0, zl), ('No slash', zr)]); c.show(1, 0, 'a', zl); c.show(2, 0, 'a', zr);      # close up: no ring, it would cover the slash
c.say(0, 0, ('a tiny note', [t1, t2]), ('and a slash', None)); c.show(3, [0, 1, 2], 'a'); c.say(3, 0, ('an acciaccatura', lt))
pops(c, [.13, .40, .74, .60], 'E10-acc', 'E10-acc-0', 'E10-app', 'E10-app-0')

NAMES = [('e1', 'Loud and soft'), ('e2', 'Crescendo and accents'), ('e3', 'Touch: smooth, short, strong'), ('e4', 'Slurs and phrases'), ('e5', 'Speed words'), ('e6', 'Slowing down and speeding up'), ('e7', 'Mood words'), ('e8', 'The pedals'), ('e9', 'Ornaments'), ('e10', 'Grace notes')]
LINKS = [('b3', 'Road signs')] + NAMES + [('s1', 'Major scales')]
if __name__ == '__main__':
    for n, (k, name) in enumerate(NAMES): source('Expression', '&#8904;', k, n + 1, name, *SRC[k], LINKS[n], LINKS[n + 2])
    write(A, LINKS)
    if '--marks' in sys.argv: reader(A, 'Expression')
