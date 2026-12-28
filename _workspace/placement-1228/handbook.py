"""Test paper for the whole Handbook, 28 Dec 2026 (her word: covering the whole Handbook; English). One page a part, 16 questions,
each taught on the Handbook page named in the answer table, with the level the Handbook gives it.   python3 handbook.py <outdir>"""
import sys, math, random
from build import *
LV = {}
for lv, ps in {'Beginner': (18, 19, 20, 22, 23, 24, 25, 26, 39, 40, 41, 48, 59, 60, 127, 128),
  'Prelim': (27, 28, 29, 32, 33, 34, 42, 43, 49, 50, 56, 57, 61, 62, 63, 67, 75, 76, 77, 85, 86, 129, 130),
  'Grade 1': (30, 31, 35, 36, 51, 52, 64, 65, 66, 78, 79, 80, 81, 87, 88, 131), 'Grade 2': (37, 44, 54, 55, 68, 69, 89, 90, 115, 116),
  'Grade 3': (70, 71, 72, 73, 82, 83, 91, 117, 118, 132, 133), 'Grade 4': (45, 46, 108, 109, 110, 111, 119, 120, 121),
  'Grade 5': (53, 104, 105, 106, 107, 112, 113, 122, 123, 124, 125, 134, 135, 136, 137, 139, 140), 'Grade 6': (92, 93, 100, 101),
  'Grade 7': (94, 95, 96, 97), 'Grade 8': (98, 99)}.items():
    for p in ps: LV[p] = lv
def where(p): return f'p. {p} · {LV[p]}'
# ── pictures: f(c, cx, y), as in build.py ──
WHITE = HexColor('#ffffff')
def big(s, z=17): return lambda c, cx, y: text(c, cx, y + 5 * mm, s, z, True, NAVY, 'c')
def keys(whites=(), blacks=(), n=7, kw=6.6, lab=''):   # dots: white key index; black key right of that white key
    def f(c, cx, y):
        x = cx - n * kw * mm / 2; keyboard(c, x, y + .4 * mm, n, kw * mm, 13.6 * mm, [(w, lab) for w in whites])
        for k in blacks: c.setFillColor(CORAL); c.setStrokeColor(WHITE); c.setLineWidth(.6); c.circle(x + (k + 1) * kw * mm, y + (.4 + 13.6 * .58) * mm, 1.5 * mm, stroke=1, fill=1)
    return f
S4 = [('sharp', 8), ('sharp', 5), ('sharp', 9)]; F4 = [('flat', 4), ('flat', 7), ('flat', 3)]
def heads(qs, k='G', w=48, gap=9, kind=2):
    def f(c, cx, y):
        s = st(c, cx, y, w); x = s.clef(k)
        for i, q in enumerate(qs): s.note(x + (4 + i * gap) * mm, q, kind)
    return f
def chord(qs, accs=(), w=44):
    def f(c, cx, y):
        s = st(c, cx, y, w); s.clef('G')
        for q in qs: s.head(cx + 5 * mm, q, 0)
        for g, q in accs: s.acc(g, cx + .4 * mm, q, CORAL)
    return f
def trebleclef(c, cx, y): st(c, cx, y, 36).clef('G')
def natural(c, cx, y): s = st(c, cx, y, 40); s.clef('G'); s.acc('natural', cx + 1 * mm, 4, CORAL); s.note(cx + 5 * mm, 4, 0)
def barline(c, cx, y):
    s = st(c, cx, y, 58, 'bar'); x = s.clef('G'); s.acc('sharp', x + 1.5 * mm, 1)
    for d, q in ((5, 1), (13, 3), (21, 2)): s.note(x + d * mm, q)
    s.bar(x + 28 * mm); s.note(x + 34 * mm, 1, col=CORAL); s.note(x + 43 * mm, 0)
def met(c, cx, y): bare(c, y + .8 * mm).note(cx - 11 * mm, 2, up=True); text(c, cx - 7 * mm, y + 2.4 * mm, '= 120', 16, True)
def beamed(n, bars=1, three=False, gap=6):
    def f(c, cx, y):
        bare(c, y + (1.2 if not three else .2) * mm).beam([cx + (i - (n - 1) / 2) * gap * mm for i in range(n)], [1] * n, bars)
        if three: text(c, cx + 1 * mm, y + 11.2 * mm, '3', 10, True, NAVY, 'c')
    return f
def rest(n): return lambda c, cx, y: st(c, cx, y, 40).rest(cx, n)
def bigrest(g, q, sig):   # semibreve rest hangs from line 4, minim rest sits on line 3
    def f(c, cx, y):
        s = st(c, cx, y, 50 if sig else 40, 'bar' if sig else None); x = s.time(3, 4, s.clef('G') + .3 * SP) if sig else 2 * cx - (s.x + s.w); bb = box(g)
        glyph(c, g, (x + s.x + s.w) / 2 - (bb[0] + bb[2]) / 2 * SP, s.at(q), SP)
    return f
def dotq(c, cx, y): s = bare(c, y + 1.2 * mm); s.note(cx - 5 * mm, 2, 2, True, up=True); s.note(cx + 6 * mm, 2, 2, flag=1, up=True)
def tied(c, cx, y): s = st(c, cx, y, 48); x = s.clef('G'); s.note(x + 6 * mm, 2, 1); s.note(x + 22 * mm, 2); s.curve(x + 6.6 * mm, x + 21.4 * mm, s.at(0) + .25 * SP, 1.1 * SP)
def end(kind):
    def f(c, cx, y):
        s = st(c, cx, y, 44, 'double' if kind == 'final' else 'bar'); x = s.clef('G'); s.note(x + 6 * mm, 2); s.note(x + 17 * mm, 0, 1)
        if kind == 'dbl': s.bar(cx + 22 * mm - .6 * SP)
    return f
def ts(a, z=None):
    def f(c, cx, y):
        s = st(c, cx, y, 36, 'bar'); x = s.clef('G') + .8 * SP
        if z is None: glyph(c, a, x, s.at(4), SP)
        else: s.time(a, z, x)
    return f
def seven(c, cx, y):
    s = st(c, cx, y, 66, 'bar'); x = s.time(7, 8, s.clef('G') + .3 * SP); p = 3
    for g in (2, 2, 3): s.beam([x + (p + i * 5) * mm for i in range(g)], [1] * g); p += g * 5 + 2
def pair(c, cx, y):   # A: beams of one beat each; B: beams across the beats and the middle
    for l, x0, pat in (('A', cx - 41 * mm, ((0, 2), (2, 4), (4, 6), (6, 8))), ('B', cx + 2 * mm, ((0, 1), (1, 3), (3, 5), (5, 7), (7, 8)))):
        text(c, x0, y + 5.6 * mm, l, 11, True, CORAL); s = Staff(c, x0 + 5 * mm, y + 2.2 * mm, 34 * mm, 1.7 * mm, 'bar')
        for a, z in pat:
            xs = [x0 + (7.4 + i * 4) * mm for i in range(a, z)]
            s.note(xs[0], 1, flag=1, up=True) if len(xs) == 1 else s.beam(xs, [1] * len(xs))
def upbeat(c, cx, y):
    s = st(c, cx, y, 70, 'double'); x = s.time(3, 4, s.clef('G') + .3 * SP); s.note(x + 2 * mm, 1); s.bar(x + 7 * mm)
    for i, q in enumerate((2, 2, 1)): s.note(x + (12 + i * 8) * mm, q)
    s.bar(x + 33 * mm); m = (x + 33 * mm + s.x + s.w) / 2; c.setFillColor(WHITE); c.circle(m, s.at(4), 3 * mm, stroke=0, fill=1); text(c, m, s.at(4) - 5, '?', 15, True, CORAL, 'c')
def letters(c, cx, y):
    s = st(c, cx, y, 62, 'bar'); X = s.x; w = 62 * mm / 3; d = X + 2 * w; s.bar(X + w); s.bar(d - .75 * SP); s.thick(d - .25 * SP)
    for q in (3, 5): glyph_c(c, 'dots.dot', d - 1.35 * SP, s.at(q), SP)
    for l, m in (('A', X + w / 2), ('B', X + 1.42 * w), ('C', X + 2.5 * w)): c.setFillColor(WHITE); c.circle(m, s.at(4), 3 * mm, stroke=0, fill=1); text(c, m, s.at(4) - 4.6, l, 13, True, NAVY, 'c')
def volta(c, cx, y):
    s = Staff(c, cx - 33 * mm, y + 1.2 * mm, 66 * mm, 1.7 * mm, 'double'); X = s.x; s.bar(X + 24 * mm); m = X + 45 * mm; s.bar(m - 1.3 * mm); s.thick(m - .4 * mm)
    for q in (3, 5): glyph_c(c, 'dots.dot', m - 2.3 * mm, s.at(q), 1.7 * mm)
    for x, q in ((4, 0), (11, 1), (18, 2)): s.note(X + x * mm, q)
    s.note(X + 33 * mm, 1, 1); s.note(X + 54 * mm, 2, 1); t = s.at(8) + 1.6 * mm; c.setStrokeColor(NAVY); c.setLineWidth(.8)
    for a, z, n in ((24.4, 44.4, '1.'), (45.6, 65, '2.')): c.line(X + a * mm, t + 3 * mm, X + z * mm, t + 3 * mm); c.line(X + a * mm, t, X + a * mm, t + 3 * mm); text(c, X + (a + 1) * mm, t - .2 * mm, n, 8, True)
def closing(c, cx, y):
    c.setStrokeColor(NAVY); c.setLineWidth(1.3); m = y + 7 * mm; w = 21 * mm
    for d in (2.6, -2.6): c.line(cx - w, m + d * mm, cx + w, m)
def mark(g, q=5):   # stem down, the mark above the head
    def f(c, cx, y): s = st(c, cx, y, 40); s.clef('G'); s.note(cx + 5 * mm, q); glyph_c(c, g, cx + 5 * mm, s.at(9.4), SP, CORAL)
    return f
def slur4(c, cx, y):
    s = st(c, cx, y, 58); x = s.clef('G'); xs = [x + (4 + i * 9.5) * mm for i in range(4)]
    for X, q in zip(xs, (0, 1, 2, 3)): s.note(X, q)
    s.curve(xs[0], xs[3], s.at(-1.4), 1.1 * SP)
def over(g): return lambda c, cx, y: (lambda s: (s.clef('G'), s.note(cx + 5 * mm, 2, 0), glyph_c(c, g, cx + 5 * mm, s.at(9.7), SP * .8, CORAL)))(st(c, cx, y, 40))
def grace(c, cx, y):
    s = st(c, cx, y, 44); s.clef('G'); s.note(cx + 9 * mm, 2, 1); g = Staff.__new__(Staff); g.c, g.x, g.w, g.sp = c, 0, 0, SP * .62; g.y = s.at(3) - 3 * g.sp / 2
    X = cx + 3.5 * mm; g.note(X, 3, flag=1, up=True); c.setStrokeColor(NAVY); c.setLineWidth(.9); c.line(X - .6 * mm, s.at(3) + 1.7 * mm, X + 2.9 * mm, s.at(3) + 4 * mm)
def ped(c, cx, y): glyph_c(c, 'pedal.Ped', cx - 14 * mm, y + 6.8 * mm, SP * 1.2); glyph_c(c, 'pedal.*', cx + 14 * mm, y + 6.8 * mm, SP * 1.2, CORAL)
def segno(c, cx, y): glyph_c(c, 'scripts.segno', cx, y + 7 * mm, SP * 1.4)
def circ(k):   # the circle of fifths: C at the top, a question mark k steps clockwise
    def f(c, cx, y):
        cy, r = y + 6.6 * mm, 5 * mm; c.setStrokeColor(NAVY); c.setLineWidth(.9); c.circle(cx, cy, r, stroke=1, fill=0)
        for i in range(12):
            a = math.pi / 2 - i * math.pi / 6; far = r if i not in (k,) else r + 1.6 * mm; X, Y = cx + far * math.cos(a), cy + far * math.sin(a)
            if i in (0, k): c.setFillColor(WHITE); c.setStrokeColor(CORAL if i else NAVY); c.circle(X, Y, 1.9 * mm, stroke=1, fill=1); text(c, X, Y - 3, '?' if i else 'C', 8.4, True, CORAL if i else NAVY, 'c')
            else: c.setFillColor(NAVY); c.circle(X, Y, .5 * mm, stroke=0, fill=1)
    return f
def arrow(a, z):
    def f(c, cx, y):
        text(c, cx - 7 * mm, y + 5 * mm, a, 18, True, NAVY, 'r'); text(c, cx + 7 * mm, y + 5 * mm, z, 18, True, NAVY); m = y + 7.2 * mm
        c.setStrokeColor(CORAL); c.setLineWidth(1.4); c.line(cx - 4 * mm, m, cx + 3.6 * mm, m)
        for d in (1.6, -1.6): c.line(cx + 1.4 * mm, m + d * mm, cx + 3.8 * mm, m)
    return f
def alberti(c, cx, y):
    s = st(c, cx, y, 66, 'bar'); x = s.clef('G')
    for o in (4, 30): s.beam([x + (o + i * 6) * mm for i in range(4)], [-2, 2, 0, 2])
def fifth(c, cx, y):
    s = st(c, cx, y, 58, 'bar'); x = s.clef('G'); s.rest(x + 2 * mm, 3); s.beam([x + (8 + i * 6) * mm for i in range(3)], [2, 2, 2]); s.bar(x + 25 * mm); s.acc('flat', x + 31 * mm, 0); s.note(x + 35 * mm, 0, 1)
def tune(a, z):
    def f(c, cx, y):
        s = st(c, cx, y, 70, 'bar'); x = s.clef('G')
        for i, q in enumerate(a): s.note(x + (4 + i * 8) * mm, q)
        s.bar(x + 28.5 * mm)
        for i, q in enumerate(z): s.note(x + (36 + i * 8) * mm, q)
    return f
def overc(qs):   # a tune over a C chord, the middle note red
    def f(c, cx, y):
        s = st(c, cx - 9 * mm, y, 50, 'bar'); x = s.clef('G')
        for i, q in enumerate(qs): s.note(x + (6 + i * 12) * mm, q, col=CORAL if i == 1 else NAVY)
        text(c, cx + 19 * mm, s.at(4) - 4, 'over C', 9.6, True, MUTE)
    return f
def held(c, cx, y):   # F over the F chord, held into the C chord, then down to E
    s = st(c, cx, y, 62, 'bar'); x = s.clef('G'); a, d = x + 6 * mm, x + 24 * mm; s.note(a, 8, 1); s.bar(x + 15 * mm); s.note(d, 8, 1, col=CORAL); s.note(x + 40 * mm, 7, 1)
    s.curve(a + .8 * mm, d - .8 * mm, s.at(9.3), 1 * SP, True)
# ── questions: prompt, picture, choices, answer, Handbook page ──
P1 = [
 ('What is the name of the key with the red dot?', keys([6]), 'A B C F', 'B', 22),
 ('From one C to the next C: what is it called?', kb(8, [(0, 'C'), (7, 'C')]), ['a scale', 'an octave', 'a chord'], 'an octave', 24),
 ('This clef curls round one line. Which note is it?', trebleclef, 'C F G', 'G', 25),
 ('What is the name of this note?', p_grand(10), ['Bass C', 'Middle C', 'Treble C'], 'Middle C', 26),
 ('What is the name of this note?', one(2, 'F'), 'B D E G', 'B', 29),
 ('The bass clef spaces: name them from the bottom up.', heads((1, 3, 5, 7), 'F', 52, 9, 0), ['F A C E', 'G B D F', 'A C E G'], 'A C E G', 29),
 ('What is the name of this note?', lambda c, cx, y: one(-3)(c, cx, y + 1.3 * mm), 'A B C D', 'B', 30),
 ('From dot to dot: a tone or a semitone?', keys([0, 1]), ['tone', 'semitone'], 'tone', 32),
 ('This key is C♯. What is its other name?', keys((), [0]), ['B♭', 'D♭', 'E♭'], 'D♭', 33),
 ('What does the red sign do?', natural, ['cancels a sharp', 'one key higher'], 'cancels a sharp', 33),
 ('After the bar line, what is the red note?', barline, ['F♯', 'F'], 'F', 34),
 ('How far is it? Count both notes.', heads((-2, 3), 'G', 46, 13, 0), ['4th', '5th', '6th', '7th'], '6th', 35),
 ('A step or a skip?', heads((2, 3), 'G', 46, 13, 0), ['step', 'skip'], 'step', 36),
 ('Two notes played together: which kind of interval?', chord((0, 4)), ['melodic', 'harmonic'], 'harmonic', 36),
 ('C to E♭: which kind of 3rd?', keys([0], [1]), ['major 3rd', 'minor 3rd'], 'minor 3rd', 37),
 ('Which interval is called perfect?', None, ['3rd', '5th', '6th', '7th'], '5th', 37)]
P2 = [
 ('Which beat of the bar is the strongest?', None, '1 2 3 4', '1', 39),
 ('At this speed, how many beats are in one second?', met, '1 2 4', '2', 39),
 ('How many crotchets fit in this note?', solo(0), '2 3 4 8', '4', 40),
 ('How many beats do these four notes last together?', beamed(4), '1 2 3 4', '2', 40),
 ('What is this note called?', solo(2, False, 2), ['crotchet', 'quaver', 'semiquaver'], 'semiquaver', 40),
 ('Which note lasts as long as this rest?', rest(2), ['minim', 'crotchet', 'quaver'], 'crotchet', 41),
 ('How many beats of silence is this rest?', bigrest('rests.1', 4, False), '1 2 3 4', '2', 41),
 ('This rest fills the bar. How many beats is it?', bigrest('rests.0', 6, True), '2 3 4', '3', 41),
 ('How many beats do the two notes last together?', dotq, '1½ 2 2½ 3', '2', 42),
 ('How many beats does this note last?', solo(2, True, 1), '½ ¾ 1 1½', '¾', 42),
 ('How many times do you play G?', tied, ['once', 'twice'], 'once', 43),
 ('How many beats does G last?', tied, '1 2 3 4', '3', 43),
 ('How many beats do these three notes last together?', beamed(3, 1, True), '1 1½ 2 3', '1', 44),
 ('How do you count these four notes?', beamed(4, 2), ['1 + 2 +', '1 + a', '1 e + a'], '1 e + a', 44),
 ('Where does the red note start?', p_sync, ['on beat 2', 'on the + after 1'], 'on the + after 1', 45),
 ('This word is at the top. How do you play two quavers?', word('Swing'), ['evenly', 'long–short', 'short–long'], 'long–short', 45)]
P3 = [
 ('What does the bar line at the end tell you?', end('final'), ['the piece ends', 'play it again'], 'the piece ends', 48),
 ('What does the double bar line tell you?', end('dbl'), ['the piece ends', 'a section ends'], 'a section ends', 48),
 ('What does the top number tell you?', ts(3, 4), ['how fast it goes', 'counts in a bar'], 'counts in a bar', 49),
 ('Which note gets one count?', ts(3, 8), ['minim', 'crotchet', 'quaver'], 'quaver', 49),
 ('How many minim beats are in each bar?', ts('timesig.C22'), '2 3 4', '2', 50),
 ('Which time signature is compound?', None, ['3/4', '4/4', '6/8'], '6/8', 51),
 ('Which note is one big beat?', ts(6, 8), ['crotchet', 'dotted crotchet'], 'dotted crotchet', 52),
 ('How many big beats are in each bar?', ts(9, 8), '2 3 4 9', '3', 52),
 ('How are the quavers grouped?', seven, ['3 + 2 + 2', '2 + 3 + 2', '2 + 2 + 3'], '2 + 2 + 3', 53),
 ('Two bars of 4/4. Which one shows the beats clearly?', pair, 'A B', 'A', 54),
 ('The tune starts on an upbeat. How long is the last bar?', upbeat, ['1 beat', '2 beats', '3 beats'], '2 beats', 55),
 ('Which order do you play?', letters, ['A B C', 'A B B C', 'A B A B C'], 'A B A B C', 56),
 ('The second time, which ending do you play?', volta, ['ending 1', 'ending 2'], 'ending 2', 56),
 ('Where do you go back to?', word('D.C.'), ['the start', 'the last bar', 'the sign'], 'the start', 57),
 ('What is this sign called?', segno, ['segno', 'coda', 'fermata'], 'segno', 57),
 ('After going back, where do you stop?', word('D.C. al Fine'), ['at the last bar', 'at Fine'], 'at Fine', 57)]
P4 = [
 ('What does this sign tell you?', dyn('pp'), ['very soft', 'soft', 'very loud'], 'very soft', 59),
 ('Which sign is louder than this one?', dyn('mf'), 'p mp f', 'f', 59),
 ('What does this sign tell you?', closing, ['get louder', 'get softer'], 'get softer', 60),
 ('How do you play this?', dyn('fp'), ['loud, then soft', 'soft, then loud'], 'loud, then soft', 60),
 ('What does the red line tell you?', mark('scripts.tenuto'), ['hold the full length', 'play it short'], 'hold the full length', 61),
 ('What does the red arrow tell you?', mark('scripts.sforzato'), ['a gentle start', 'a strong start'], 'a strong start', 61),
 ('When do you lift your hand?', slur4, ['after the first note', 'after the last note'], 'after the last note', 62),
 ('A two-note slur: how do you play the second note?', p_slur, ['lighter', 'louder'], 'lighter', 63),
 ('Which word is the slowest?', None, ['Andante', 'Allegro', 'Largo'], 'Largo', 64),
 ('What does this word tell you?', word('rit.'), ['gradually slower', 'gradually faster'], 'gradually slower', 65),
 ('What does this word tell you?', word('a tempo'), ['get slower', 'back to first speed'], 'back to first speed', 65),
 ('What does the red sign tell you?', over('scripts.ufermata'), ['hold it longer', 'play it shorter'], 'hold it longer', 65),
 ('What does this word tell you?', word('cantabile'), ['playfully', 'in a singing style'], 'in a singing style', 67),
 ('At the red star, what does your foot do?', ped, ['press down', 'come up'], 'come up', 69),
 ('A trill on G: which two notes do you play?', over('scripts.trill'), ['G and A', 'G and F'], 'G and A', 71),
 ('How do you play the small note with a slash?', grace, ['as fast as you can', 'slowly'], 'as fast as you can', 73)]
P5 = [
 ('A major scale: which step comes last?', big('T T S T T T ?'), ['tone (T)', 'semitone (S)'], 'semitone (S)', 75),
 ('Which black key is in this scale?', big('G major'), ['F♯', 'C♯', 'B♭'], 'F♯', 75),
 ('How many sharps are in this scale?', big('D major'), '1 2 3', '2', 75),
 ('C major to C natural minor: which notes go down?', None, ['2, 4, 5', '3, 6, 7', '1, 4, 5'], '3, 6, 7', 76),
 ('Harmonic minor: which note is raised again?', None, ['the 3rd', 'the 6th', 'the 7th'], 'the 7th', 76),
 ('A melodic minor, coming down: which notes?', None, ['G♯ and F♯', 'G and F'], 'G and F', 77),
 ('Name these sharps in order.', p_key(*S4), ['F G C', 'F C G', 'C F G'], 'F C G', 78),
 ('Which flat comes next?', p_key(*F4[:2]), ['A♭', 'D♭', 'G♭'], 'A♭', 78),
 ('Which major key has this key signature?', p_key(*S4), ['G major', 'D major', 'A major'], 'A major', 79),
 ('Which major key has this key signature?', p_key(*F4), ['B♭ major', 'E♭ major', 'A♭ major'], 'E♭ major', 79),
 ('What is the relative minor of C major?', None, ['A minor', 'C minor', 'E minor'], 'A minor', 80),
 ('G major, or which minor key?', p_key(*S4[:1]), ['A minor', 'E minor', 'D minor'], 'E minor', 80),
 ('With this signature, C♯ keeps coming. Which key?', p_key(*F4[:1]), ['F major', 'D minor'], 'D minor', 81),
 ('Circle of fifths: which key is at the red mark?', circ(1), ['F major', 'G major', 'D major'], 'G major', 82),
 ('Circle of fifths: how many flats at the red mark?', circ(10), '1 2 3', '2', 82),
 ('Which key sits next to C major on the circle?', None, ['F major', 'D major', 'A major'], 'F major', 83)]
P6 = [
 ('Which note is the root?', chord((-1, 1, 3)), 'A D F', 'D', 85),
 ('Blocked or broken?', chord((0, 2, 4)), ['blocked', 'broken'], 'blocked', 86),
 ('Which kind of triad is this?', keys([0, 4], [1]), ['major', 'minor'], 'minor', 87),
 ('Which kind of triad is this?', keys([0, 2], [4]), ['diminished', 'augmented', 'minor'], 'augmented', 87),
 ('What does this chord name mean?', big('Am'), ['A major', 'A minor'], 'A minor', 87),
 ('In C major, which chord is V?', None, 'F G Am', 'G', 89),
 ('In a major key, what kind of chord is this?', big('ii'), ['major', 'minor'], 'minor', 89),
 ('Which are the three primary chords?', None, ['I ii iii', 'I IV V', 'I V vi'], 'I IV V', 90),
 ('Chord V in A minor: what is the middle note?', big('E ? B'), ['G', 'G♯', 'F♯'], 'G♯', 90),
 ('A chord of C: which position is this?', chord((0, 2, 5)), ['root', '1st inversion', '2nd inversion'], '1st inversion', 91),
 ('Restack it in 3rds. Which note is the root?', chord((2, 5, 7)), 'G C E', 'C', 91),
 ('What is this chord called?', keys([0, 2, 4], [5]), 'Cmaj7 C7 Cm7', 'C7', 92),
 ('Which note takes the place of E?', big('Csus4'), 'D F A', 'F', 94),
 ('C E G and one more note: which one?', big('Cadd9'), ['D', 'A', 'B♭'], 'D', 96),
 ('Which note is the 13th above C?', big('C13'), 'D F A', 'A', 98),
 ('Which note is the lowest?', big('C/E'), 'C E G', 'E', 100)]
P7 = [
 ('C major: F♯ pushes up. Which chord comes next?', chord((-1, 1, 3), [('sharp', 1)]), 'F G Am', 'G', 105),
 ('C major: G♯ pushes up. Which chord comes next?', chord((0, 2, 4), [('sharp', 2)]), 'C F Am', 'Am', 105),
 ('C major: this chord leads to Dm. What is its name?', big('A C♯ E'), ['V of ii', 'V of V', 'V of vi'], 'V of ii', 105),
 ('C major: which note does A♭ sigh down to?', chord((1, 3, 5), [('flat', 3)]), 'G A F', 'G', 106),
 ('In C major, which key is this chord borrowed from?', big('Fm'), ['A minor', 'C minor', 'G major'], 'C minor', 107),
 ('Which cadence is this?', arrow('V', 'I'), ['perfect', 'plagal', 'imperfect'], 'perfect', 108),
 ('Which cadence is this?', arrow('IV', 'I'), ['interrupted', 'perfect', 'plagal'], 'plagal', 108),
 ('Which cadence is this?', arrow('I', 'V'), ['perfect', 'imperfect', 'plagal'], 'imperfect', 108),
 ('Which cadence is this?', arrow('V', 'vi'), ['interrupted', 'imperfect', 'perfect'], 'interrupted', 108),
 ('Where does the F in G7 go?', arrow('G7', 'C'), 'C E G', 'E', 109),
 ('Main notes A and F: which chord holds them?', heads((3, 1), 'G', 46, 13, 1), 'C F G', 'F', 110),
 ('Main notes D and B: which chord holds them?', heads((6, 4), 'G', 46, 13, 1), 'C F G', 'G', 110),
 ('What is this left-hand pattern called?', alberti, ['blocked chords', 'Alberti bass'], 'Alberti bass', 111),
 ('I V vi IV in C major: which chord comes last?', big('C G Am ?'), 'Dm Em F', 'F', 112),
 ('In C major, what are the numbers of these chords?', big('C Am F G'), ['I V vi IV', 'I vi IV V', 'ii V I'], 'I vi IV V', 112),
 ('Twelve-bar blues: which chord is in bar 5?', None, 'I IV V', 'IV', 113)]
P8 = [
 ('What is a motif?', None, ['a short idea', 'a whole piece'], 'a short idea', 115),
 ('Who wrote this famous motif?', fifth, ['Mozart', 'Beethoven', 'Chopin'], 'Beethoven', 115),
 ('How many bars long is a phrase, usually?', None, '1 2 4', '4', 116),
 ('C major: this phrase ends on D. Question or answer?', heads((0, 0, -1), 'G', 50, 10), ['a question', 'an answer'], 'a question', 116),
 ('Where does an answer phrase end?', None, ['on the key note', 'away from it'], 'on the key note', 116),
 ('Repetition or sequence?', tune((-2, -1, 0), (-1, 0, 1)), ['repetition', 'sequence'], 'sequence', 117),
 ('Repetition or sequence?', tune((0, 2, 1), (0, 2, 1)), ['repetition', 'sequence'], 'repetition', 117),
 ('The other hand copies the idea. What is it called?', None, ['contrast', 'imitation', 'sequence'], 'imitation', 117),
 ('A tune with chords underneath: which texture?', None, ['monophonic', 'homophonic', 'polyphonic'], 'homophonic', 119),
 ('Two tunes at once: which texture?', None, ['monophonic', 'homophonic', 'polyphonic'], 'polyphonic', 119),
 ('A piece in C major: F♯ keeps coming. Which new key?', None, ['F major', 'G major', 'A minor'], 'G major', 121),
 ('Moving to a new key: what is it called?', None, ['cadence', 'modulation', 'sequence'], 'modulation', 121),
 ('Which form is this?', big('A B A'), ['binary', 'ternary', 'rondo'], 'ternary', 122),
 ('Which form is this?', big('A B A C A'), ['binary', 'ternary', 'rondo'], 'rondo', 122),
 ('Which period is Mozart?', None, ['Baroque', 'Classical', 'Romantic'], 'Classical', 124),
 ('Baroque music: how much pedal?', None, ['little or none', 'a lot'], 'little or none', 125)]
P9 = [
 ('How are your forearms when you play?', None, ['below the keys', 'level with the keys'], 'level with the keys', 18),
 ('Which finger number is the thumb?', None, '1 2 5', '1', 127),
 ('Left hand, C up to G: which finger starts?', keys([0], lab='?'), '1 3 5', '5', 128),
 ('How many times right in a row before you go faster?', None, '1 2 3', '3', 129),
 ('What gets most of your practice time?', None, ['the hard bars', 'the easy bars'], 'the hard bars', 130),
 ('Sight-reading: you play a wrong note. What next?', None, ['go back', 'keep the beat going'], 'keep the beat going', 131),
 ('Sight-reading: where do your eyes go?', None, ['to your hands', 'to the next bar'], 'to the next bar', 131),
 ('C major to C minor: which note of the chord changes?', chord((-2, 0, 2)), ['top', 'middle', 'bottom'], 'middle', 132),
 ('Music stops on chord V. How does it sound?', None, ['finished', 'not finished'], 'not finished', 132),
 ('Which interval begins “My Bonnie”?', None, ['major 2nd', 'perfect 4th', 'major 6th'], 'major 6th', 133),
 ('Which interval begins “Amazing Grace”?', None, ['perfect 4th', 'major 6th', 'octave'], 'perfect 4th', 133),
 ('Before the first note, what do you feel in your head?', None, ['one bar of the beat', 'the last bar'], 'one bar of the beat', 134),
 ('What kind of note is the red one?', overc((-2, -1, 0)), ['passing note', 'auxiliary note'], 'passing note', 139),
 ('What kind of note is the red one?', overc((-2, -1, -2)), ['passing note', 'auxiliary note'], 'auxiliary note', 139),
 ('The red note is held over, then falls. What is it?', held, ['anticipation', 'suspension'], 'suspension', 140),
 ('A note of the next chord, played early. What is it?', None, ['anticipation', 'suspension'], 'anticipation', 140)]
PARTS = [('Pitch', P1), ('Rhythm', P2), ('Bars and time', P3), ('Expression', P4), ('Scales and keys', P5), ('Chords', P6), ('Harmony in music', P7), ('Shape and style', P8), ('Playing and more', P9)]
NAMES = {'Playing and more': 'Playing and listening'}
def ready(qs):   # words are turned round so the answers spread over the places; numbers keep their order
    out, used, rnd = [], [0] * 4, random.Random(qs[0][0])
    for en, pic, ch, a, p in qs:
        ch = ch.split() if isinstance(ch, str) else list(ch); assert ch.count(a) == 1, (en, ch, a); m = len(ch)
        if not (ch[0][0].isdigit() or ch[0][0] == '½' or ch in (['A', 'B'], ['ending 1', 'ending 2'])):
            k = min(range(m), key=lambda i: used[i] + rnd.random() * 2.5); r = (ch.index(a) - k) % m; ch = ch[r:] + ch[:r]
        i = ch.index(a); used[i] += 1; out.append((en, en, pic, ch, i, p))
    assert len(out) == 16, len(out); return out
if __name__ == '__main__':
    BK = [(n, ready(q)) for n, q in PARTS]; p = sys.argv[1] + '/Test paper - Handbook.pdf'; c = canvas.Canvas(p, pagesize=(W, H)); c.setTitle('Test paper, the Handbook | The Piano Butler'); c.setAuthor('Piano Butler')
    for i, (n, q) in enumerate(BK): page(c, i + 1, NAMES.get(n, n), q, f'THE HANDBOOK, PART {i + 1}' if i < 8 else 'THE HANDBOOK, PARTS 9 AND 10')
    for k in range(3):
        teacher(c, 10 + k, 'Answers', 'Give the page of the part your student has just finished, or all nine to see the whole picture.',
          (('Up to which level?', 'Each row has a Handbook page and a level. Count only up to your student’s level.'),
           ('One or two wrong', 'This part is known. Go on to the next one.'),
           ('Three or more wrong', 'Read those Handbook pages again, then do the matching Workbook pages.')), BK[k * 3:k * 3 + 3], where)
    c.save(); print(p)
    for n, q in BK: print(n, ''.join(str(x[4] + 1) for x in q))
