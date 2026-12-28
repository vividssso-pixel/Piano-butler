"""Placement test, 28 Dec 2026 (her 'more questions, fill the page'): one full page a Lesson book, 16 questions, each from one
lesson of that book, and one page of answers for the teacher. EN and KO.   python3 build.py <outdir>"""
import sys, os
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from fontTools.ttLib import TTFont as FT, TTCollection, newTable
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools import subset
from engrave import *
HERE = os.path.dirname(os.path.abspath(__file__)); F = HERE + '/../level-books/fonts/'
W, H = 210 * mm, 297 * mm; L, R = 17 * mm, W - 17 * mm; BOX = HexColor('#9a9cc4')
KO = False
def T(en, ko): return ko if KO else en
for n, f in (('R0', 'zero-r'), ('B0', 'zero-b'), ('B', 'zero-b'), ('S', 'signs')): pdfmetrics.registerFont(TTFont(n, F + f + '.ttf'))
pdfmetrics.registerFont(TTFont('P', HERE + '/pf-lnum.ttf'))   # Playfair with lining figures, as on the book covers
def kofont(name, src, chars, tmp):   # Noto Sans CJK KR, only the letters used, as TrueType outlines (reportlab cannot embed CFF)
    t = TTCollection(src).fonts[1]; s = subset.Subsetter(); s.populate(text=chars); s.subset(t)
    gs, order, g = t.getGlyphSet(), t.getGlyphOrder(), {}
    for n in order: p = TTGlyphPen(None); gs[n].draw(Cu2QuPen(p, 1.0, reverse_direction=True)); g[n] = p.glyph()
    for k in ('CFF ', 'VORG', 'vhea', 'vmtx', 'GSUB', 'GPOS', 'GDEF', 'BASE'):
        if k in t: del t[k]
    t['loca'] = newTable('loca'); gl = t['glyf'] = newTable('glyf'); gl.glyphOrder = order; gl.glyphs = g
    m = t['maxp']; m.tableVersion = 0x00010000
    for a in ('maxZones maxTwilightPoints maxStorage maxFunctionDefs maxInstructionDefs maxStackElements maxSizeOfInstructions '
              'maxComponentElements maxPoints maxContours maxCompositePoints maxCompositeContours maxComponentDepth').split(): setattr(m, a, 0)
    m.maxZones = 1; t['post'].formatType = 3.0; t.sfntVersion = '\x00\x01\x00\x00'; t.save(tmp); pdfmetrics.registerFont(TTFont(name, tmp))
CH = ''.join(sorted({ch for f in ('build.py', 'handbook.py') for ch in open(HERE + '/' + f, encoding='utf8').read() if '\uac00' <= ch <= '\ud7a3'})) + ' '
for n, w in (('KR', 'Regular'), ('KB', 'Bold')): kofont(n, f'/usr/share/fonts/opentype/noto/NotoSansCJK-{w}.ttc', CH, f'/tmp/{n}.ttf')
def runs(s, bold):
    out = []
    for ch in s:
        f = 'S' if ch in '♯♭♮' else ('KB' if bold else 'KR') if '\uac00' <= ch <= '\ud7a3' else ('B0' if bold else 'R0')
        if out and out[-1][0] == f: out[-1][1] += ch
        else: out.append([f, ch])
    return out
def fz(f, z): return z * (.94 if f[0] == 'K' else 1)
def tw(s, z, bold=False): return sum(pdfmetrics.stringWidth(t, f, fz(f, z)) for f, t in runs(s, bold))
def text(c, x, y, s, z, bold=False, col=NAVY, al='l'):
    if al != 'l': x -= tw(s, z, bold) / (2 if al == 'c' else 1)
    c.setFillColor(col)
    for f, t in runs(s, bold): c.setFont(f, fz(f, z)); c.drawString(x, y, t); x += pdfmetrics.stringWidth(t, f, fz(f, z))
    return x
def serif(c, x, y, s, z, al='l'): c.setFillColor(NAVY); c.setFont('P', z); (c.drawCentredString if al == 'c' else c.drawString)(x, y, s)

# ── pictures: f(c, cx, y) draws between y and y + 14 mm, centred on cx ──
SP = 1.95 * mm
def st(c, cx, y, w, end=None): return Staff(c, cx - w * mm / 2, y + 3.2 * mm, w * mm, SP, end)
def bare(c, y, sp=SP * 1.15):   # notes with no staff
    s = Staff.__new__(Staff); s.c, s.x, s.y, s.w, s.sp = c, 0, y, 0, sp; return s
def one(q, k='G', w=40):
    def f(c, cx, y): s = st(c, cx, y, w); s.clef(k); s.note(cx + 4 * mm, q, 0)
    return f
def solo(kind, dot=False, flag=0): return lambda c, cx, y: bare(c, y + 1.2 * mm).note(cx, 2, kind, dot, flag, up=True)
def dyn(gs): return lambda c, cx, y: word_c(c, gs, cx, y + 5.4 * mm, SP * 1.75)
def kb(n, dots, kw=6.2): return lambda c, cx, y: keyboard(c, cx - n * kw * mm / 2, y + .4 * mm, n, kw * mm, 13.6 * mm, dots)
def word(t): return lambda c, cx, y: serif(c, cx, y + 5 * mm, t, 19, 'c')
def p_clef(c, cx, y): st(c, cx, y, 36).clef('F')
def p_notes3(c, cx, y):
    for i, (l, k) in enumerate((('A', 2), ('B', 1), ('C', 0))):
        x = cx + (i - 1) * 25 * mm; text(c, x - 7.5 * mm, y + 2.4 * mm, l, 11, True, CORAL); bare(c, y + 1.2 * mm).note(x + 1 * mm, 2, k, up=True)
def p_count(c, cx, y):
    s = st(c, cx, y, 62, 'double'); x = s.clef('G'); s.note(x + 5 * mm, 2); s.rest(x + 16 * mm, 2); s.note(x + 27 * mm, 3, 1); s.note(x + 41 * mm, 2)
def p_skip(c, cx, y): s = st(c, cx, y, 46); s.clef('G'); s.note(cx + 1 * mm, 0, 0); s.note(cx + 12 * mm, 2, 0)
def p_time(c, cx, y): s = st(c, cx, y, 40, 'bar'); s.time(3, 4, s.clef('G') + .6 * SP)
def p_stacc(c, cx, y):
    s = st(c, cx, y, 52, 'double'); x = s.clef('G')
    for i, q in enumerate((1, 2, 3, 2)): X = x + (4 + i * 9.4) * mm; s.note(X, q); glyph_c(c, 'dots.dot', X, s.at(q - (2 if q % 2 else 3)), SP)
br = FT(HERE + '/emmentaler-brace.otf'); bgs = br.getGlyphSet(); bn = [g for g in br.getGlyphOrder() if g.startswith('brace')][90]
_q = BoundsPen(bgs); bgs[bn].draw(_q); BB = _q.bounds
def p_grand(bass=None, both=((), ())):
    def f(c, cx, y):
        sp = 1.12 * mm; w = 52 * mm; x = cx - w / 2 + 1.5 * mm; a = Staff(c, x, y + 8 * mm, w, sp); b = Staff(c, x, y + .6 * mm, w, sp)
        c.setLineWidth(.16 * sp); c.line(x, b.y, x, a.y + 4 * sp); c.line(x + w, b.y, x + w, a.y + 4 * sp)
        k = (a.y + 4 * sp - b.y) / (BB[3] - BB[1]); p = c.beginPath(); bgs[bn].draw(P(p, x - .7 * mm - BB[2] * k, b.y - BB[1] * k, k)); c.setFillColor(NAVY); c.drawPath(p, stroke=0, fill=1)
        a.clef('G'); b.clef('F')
        if bass is not None: b.note(cx + 6 * mm, bass, 0)
        for s, qs in zip((a, b), both):
            for i, q in enumerate(qs): s.head(x + (14 + i * 10) * mm, q, 0)
    return f
def p_rep(c, cx, y):
    s = st(c, cx, y, 56, 'repeat'); x = s.clef('G')
    for i, q in enumerate((0, 1, 2, 2)): s.note(x + (4 + i * 9) * mm, q)
def p_hair(c, cx, y):
    c.setStrokeColor(NAVY); c.setLineWidth(1.3); m = y + 7 * mm; w = 21 * mm
    for d in (2.6, -2.6): c.line(cx - w, m, cx + w, m + d * mm)
def p_slur(c, cx, y): s = st(c, cx, y, 46); s.clef('G'); a, b = cx - 1 * mm, cx + 12 * mm; s.note(a, 1); s.note(b, 3); s.curve(a, b, s.at(-1) + .1 * SP, 1.1 * SP)
def p_two(c, cx, y): s = st(c, cx, y, 46); s.clef('G'); s.note(cx + 1 * mm, -2, 0); s.note(cx + 13 * mm, 2, 0)
def p_flat(c, cx, y): s = st(c, cx, y, 40); s.clef('G'); s.acc('flat', cx + 1.2 * mm, 4, CORAL); s.note(cx + 5 * mm, 4, 0)
def p_key(*accs):
    def f(c, cx, y):
        s = st(c, cx, y, 36); x = s.clef('G') + 1.1 * SP
        for i, (g, q) in enumerate(accs): s.acc(g, x + i * 1.15 * SP, q)
    return f
def p_upbeat(c, cx, y):
    s = st(c, cx, y, 68, 'double'); x = s.time(3, 4, s.clef('G') + .3 * SP); s.note(x + 2 * mm, 1); s.bar(x + 7 * mm)
    for i, q in enumerate((2, 2, 1)): s.note(x + (12 + i * 8) * mm, q)
    s.bar(x + 33 * mm); s.note(x + 38 * mm, 0, 1, up=True)
def p_chord(*qs):
    def f(c, cx, y):
        s = st(c, cx, y, 40); s.clef('G')
        for q in qs: s.head(cx + 4 * mm, q, 0)
    return f
def p_68(c, cx, y):
    s = st(c, cx, y, 58, 'bar'); x = s.time(6, 8, s.clef('G') + .3 * SP)
    for a in (3, 21.5): s.beam([x + (a + i * 5.6) * mm for i in range(3)], [1, 1, 1])
def p_broken(c, cx, y):
    s = st(c, cx, y, 52, 'bar'); x = s.clef('G')
    for i, q in enumerate((-2, 0, 2, 0)): s.note(x + (5 + i * 9) * mm, q)
def p_semi(c, cx, y): bare(c, y + 1.2 * mm).beam([cx - 2.8 * mm, cx + 2.8 * mm], [2, 2], 2)
def p_ped(c, cx, y): glyph_c(c, 'pedal.Ped', cx, y + 6.8 * mm, SP * 1.35)
def p_sync(c, cx, y):
    s = st(c, cx, y, 62, 'bar'); x = s.time(4, 4, s.clef('G') + .3 * SP)
    s.note(x + 3 * mm, 1, flag=1); s.note(x + 11.5 * mm, 1, col=CORAL); s.note(x + 21 * mm, 1, flag=1); s.note(x + 30 * mm, 1, 1)

# ── questions: prompt en, ko, picture, choices, index of the answer, lesson ──
B1 = [
 ('Which key sounds higher?', '어느 건반이 더 높은 소리인가요?', kb(8, [(1, '1'), (6, '2')]), ['1', '2'], 1, 'Part A'),
 ('What is the name of the key with the red dot?', '빨간 점이 있는 건반의 이름은?', kb(7, [(3, '')], 7), ['C', 'E', 'F', 'G'], 2, 'Part B'),
 ('How many beats does this note last?', '이 음표는 몇 박인가요?', solo(1), ['2', '3', '4', '5'], 0, 1),
 ('What does this sign tell you?', '이 기호는 무슨 뜻인가요?', dyn('f'), [('play loudly', '세게'), ('play softly', '여리게'), ('play fast', '빠르게')], 0, 2),
 ('Count the notes and the rest: how many beats?', '음표와 쉼표를 모두 세면 몇 박인가요?', p_count, ['3', '4', '5', '6'], 2, 3),
 ('Right thumb on C: which finger is on the red dot?', '오른손 엄지는 C. 빨간 점은 몇 번 손가락인가요?', kb(7, [(2, '')], 7), ['2', '3', '4', '5'], 1, 4),
 ('Which note lasts 4 beats?', '4박 음표는 어느 것인가요?', p_notes3, ['A', 'B', 'C'], 2, 6),
 ('Where does this note sit?', '이 음표는 어디에 있나요?', one(4), [('on a line', '줄'), ('in a space', '칸')], 0, 7),
 ('Which clef is this?', '이 음자리표의 이름은?', p_clef, [('bass clef', '낮은음자리표'), ('treble clef', '높은음자리표')], 0, 8),
 ('What is the name of this note?', '이 음의 이름은?', one(-1), ['B', 'C', 'D', 'E'], 2, 9),
 ('What is the name of this note?', '이 음의 이름은?', one(2), ['E', 'F', 'G', 'A'], 2, 10),
 ('From one note to the next: a step or a skip?', '한 걸음인가요, 건너뛰기인가요?', p_skip, [('step', '한 걸음'), ('skip', '건너뛰기')], 1, 11),
 ('How many beats are in each bar?', '한 마디는 몇 박인가요?', p_time, ['2', '3', '4'], 1, 12),
 ('How many beats does this note last?', '이 음표는 몇 박인가요?', solo(1, True), ['1', '2', '3', '4'], 2, 13),
 ('How do you play these notes?', '이 음들은 어떻게 치나요?', p_stacc, [('short and bouncy', '짧고 통통 튀게'), ('smooth and joined', '부드럽게 이어서')], 0, 14),
 ('Look at the clef. What is the name of this note?', '음자리표를 보세요. 이 음의 이름은?', one(6, 'F'), ['C', 'D', 'E', 'F'], 3, 15),
]
B2 = [
 ('Which hand plays this note?', '이 음은 어느 손으로 치나요?', p_grand(4), [('left hand', '왼손'), ('right hand', '오른손')], 0, 16),
 ('How many quavers fit in this note?', '이 음표 안에 8분음표가 몇 개 들어가나요?', solo(2), ['2', '3', '4', '6'], 0, 18),
 ('What does the sign at the end tell you?', '줄 끝의 기호는 무슨 뜻인가요?', p_rep, [('stop here', '여기서 끝'), ('play it again', '한 번 더')], 1, 19),
 ('What does this sign tell you?', '이 기호는 무슨 뜻인가요?', p_hair, [('get louder', '점점 세게'), ('get softer', '점점 여리게')], 0, 20),
 ('A tie or a slur?', '붙임줄인가요, 이음줄인가요?', p_slur, [('slur', '이음줄'), ('tie', '붙임줄')], 0, 21),
 ('How many beats does this note last?', '이 음표는 몇 박인가요?', solo(2, True), ['1', '1½', '2', '3'], 1, 22),
 ('What does this sign tell you?', '이 기호는 무슨 뜻인가요?', dyn('mp'), [('loud', '세게'), ('a little loud', '조금 세게'), ('a little soft', '조금 여리게')], 2, 23),
 ('How far is it? Count both notes.', '몇 도인가요? 두 음을 모두 세요.', p_two, [('2nd', '2도'), ('3rd', '3도'), ('5th', '5도'), ('octave', '옥타브')], 2, 25),
 ('What is the name of this note?', '이 음의 이름은?', one(4), ['B', 'C', 'D', 'E'], 0, 25),
 ('From dot to dot: a tone or a semitone?', '점에서 점까지: 온음인가요, 반음인가요?', kb(7, [(2, ''), (3, '')], 7), [('semitone', '반음'), ('tone', '온음')], 0, 26),
 ('What does the red sign do to the note?', '빨간 기호는 음을 어떻게 바꾸나요?', p_flat, [('a semitone higher', '반음 위로'), ('a semitone lower', '반음 아래로')], 1, 27),
 ('C major, right hand going up: which finger is next?', 'C장조, 오른손이 올라가요. 다음 손가락은?', kb(8, [(0, '1'), (1, '2'), (2, '3'), (3, '?')]), ['1', '2', '4', '5'], 0, 28),
 ('With this key signature, which note is always sharp?', '이 조표에서 늘 샤프인 음은?', p_key(('sharp', 8)), ['B', 'C', 'F', 'G'], 2, 29),
 ('A harmonic minor: which note goes up a semitone?', 'A 화성단음계: 반음 올라가는 음은?', word('A minor'), ['C', 'D', 'F', 'G'], 3, 31),
 ('Do the hands go the same way or opposite ways?', '두 손은 같은 쪽으로 가나요, 반대쪽으로 가나요?', p_grand(None, ((-1, 0, 1, 2), (8, 7, 6, 5))), [('the same way', '같은 쪽'), ('opposite ways', '반대쪽')], 1, 32),
 ('Which word is the quickest?', '가장 빠른 말은 어느 것인가요?', None, ['Andante', 'Moderato', 'Allegro'], 2, 33),
]
B3 = [
 ('What is the name of this note?', '이 음의 이름은?', one(8), ['D', 'E', 'F', 'G'], 2, 'New notes'),
 ('What is the name of this note?', '이 음의 이름은?', one(10), ['A', 'B', 'C', 'D'], 0, 'New notes'),
 ('On which beat does this tune start?', '이 선율은 몇째 박에서 시작하나요?', p_upbeat, [('beat 1', '첫 박'), ('beat 2', '둘째 박'), ('beat 3', '셋째 박')], 2, 34),
 ('What is this chord called?', '이 화음의 이름은?', p_chord(1, 3, 5), ['C', 'F', 'G'], 1, 34),
 ('Which major key has this key signature?', '이 조표를 쓰는 장조는?', p_key(('flat', 4)), [('F major', 'F장조'), ('C major', 'C장조'), ('G major', 'G장조')], 0, 36),
 ('How many big beats are in this bar?', '이 마디에는 큰 박이 몇 개인가요?', p_68, ['2', '3', '4', '6'], 0, 37),
 ('What does this sign tell you?', '이 기호는 무슨 뜻인가요?', dyn('ff'), [('very soft', '매우 여리게'), ('loud', '세게'), ('very loud', '매우 세게')], 2, 38),
 ('A blocked chord or a broken chord?', '한꺼번에 치나요, 하나씩 펼쳐 치나요?', p_broken, [('broken', '하나씩'), ('blocked', '한꺼번에')], 0, 39),
 ('How many notes like these fit in one crotchet?', '4분음표 하나에 이런 음표가 몇 개 들어가나요?', p_semi, ['2', '3', '4', '8'], 2, 40),
 ('This note lasts as long as how many semiquavers?', '이 음표는 16분음표 몇 개만큼 긴가요?', solo(2, True, 1), ['2', '3', '4', '6'], 1, 41),
 ('C major to C minor: which note goes down?', 'C장조 화음에서 단조 화음으로: 반음 내리는 음은?', p_chord(-2, 0, 2), ['C', 'E', 'G'], 1, 43),
 ('In A minor, which note pulls you home to A?', 'A단조에서 A로 끌어당기는 음은?', word('A minor'), ['E', 'F', 'G', 'G♯'], 3, 44),
 ('When do you press the pedal?', '페달은 언제 밟나요?', p_ped, [('just before the note', '음을 치기 직전'), ('just after the note', '음을 친 직후')], 1, 45),
 ('Which major key has this key signature?', '이 조표를 쓰는 장조는?', p_key(('sharp', 8), ('sharp', 5)), [('G major', 'G장조'), ('F major', 'F장조'), ('D major', 'D장조')], 2, 49),
 ('The red note: on the beat or off the beat?', '빨간 음은 박에 맞나요, 박 사이에 오나요?', p_sync, [('off the beat', '박 사이에'), ('on the beat', '박에 맞게')], 0, 50),
 ('What does this word tell you?', '이 말은 무슨 뜻인가요?', word('accel.'), [('get slower', '점점 느리게'), ('get faster', '점점 빠르게')], 1, 51),
]
BOOKS = [('Book 1', B1), ('Book 2', B2), ('Book 3', B3)]
def lab(v): return T(*v) if isinstance(v, tuple) else v
def les(l): return f'Lesson {l}' if isinstance(l, int) else l
def shrink(s, z, w, bold=False):
    while tw(s, z, bold) > w: z -= .1
    return z
def head(c, kick, right):
    text(c, L, H - 12.5 * mm, 'THE PIANO BUTLER', 6.6, True, MUTE); text(c, R, H - 12.5 * mm, right, 6.6, True, MUTE, 'r')
    c.setStrokeColor(NAVY); c.setLineWidth(1.5); c.line(L, H - 15 * mm, R, H - 15 * mm); text(c, L, H - 21 * mm, kick, 7, True, CORAL)
def page(c, no, name, qs, kick=None):
    head(c, kick or T('WHERE SHOULD YOU START?', '어디서 시작할까요?'), T('TEST PAPER', '테스트지')); y = H - 30.5 * mm; serif(c, L, y, name, 21 if kick else 25)
    text(c, L, H - 36.8 * mm, T('Circle one answer for each question. Not sure? Leave it out and go on.', '문제마다 답 하나에 동그라미 해요. 모르면 비워 두고 넘어가요.'), 9.6)
    c.setStrokeColor(NAVY); c.setLineWidth(.6)
    for a, b, s in ((74 if kick else 58, 110 if kick else 107, T('Name', '이름')), (114 if kick else 111, 143, T('Date', '날짜'))): x = text(c, L + a * mm, y, s, 9.4) + 2 * mm; c.line(x, y - 1, L + b * mm, y - 1)
    text(c, R, y, '/ 16', 12, True, NAVY, 'r'); c.setLineWidth(.9); c.setStrokeColor(CORAL); c.roundRect(R - 23 * mm, y - 2.4 * mm, 12.5 * mm, 8 * mm, 1.5 * mm)
    top, bot = H - 40.5 * mm, 13 * mm; rh = (top - bot) / 8; gap = 8 * mm; cw = (R - L - gap) / 2
    for n, (en, ko, pic, ch, ans, l) in enumerate(qs):
        r, k = divmod(n, 2); x0 = L + k * (cw + gap); yt = top - r * rh; mid = x0 + cw / 2
        c.setStrokeColor(NAVY if r == 0 else LINE); c.setLineWidth(.8); c.line(x0, yt, x0 + cw, yt)
        z = shrink(T(en, ko), 9.6, cw - 6 * mm, True)
        if z < 8.6: print('SMALL', name, n + 1, round(z, 1))
        text(c, x0, yt - 5 * mm, str(n + 1), 9.6, True, CORAL); text(c, x0 + 6 * mm, yt - 5 * mm, T(en, ko), z, True)
        by, bh, g = yt - rh + 2 * mm, 6.2 * mm, 2.4 * mm; ls = [lab(v) for v in ch]; m = len(ls)
        bw = max(16 * mm, max(tw(v, 9.8, True) for v in ls) + (7 if m < 3 or max(tw(v, 9.8, True) for v in ls) < 19 * mm else 5) * mm); tot = m * bw + (m - 1) * g
        if tot > cw: print('WIDE', name, n + 1, tot / mm, cw / mm)
        if pic: pic(c, mid, by + bh + 1 * mm)
        else: by += 5.5 * mm
        for j, v in enumerate(ls):
            X = mid - tot / 2 + j * (bw + g); c.setStrokeColor(BOX); c.setLineWidth(.7); c.roundRect(X, by, bw, bh, 1.5 * mm); text(c, X + bw / 2, by + bh / 2 - 3.3, v, 9.8, True, NAVY, 'c')
    text(c, W / 2, 7.5 * mm, str(no), 8, True, NAVY, 'c'); c.showPage()
def teacher(c, no, title=None, sub=None, rows=None, books=None, les=les):
    title = title or T('Answers, and which book', '정답과 책 고르기'); books = books or BOOKS
    sub = sub or T('Give the page of the book you have in mind. Not sure? Begin with Book 1.', '생각한 책의 쪽을 풀게 해요. 잘 모르겠으면 Book 1부터 해요.')
    rows = rows or ((T('14 to 16 right', '14개에서 16개 맞음'), T('Go on to the next page. After Book 3, choose pieces beyond it.', '다음 쪽도 풀어요. Book 3까지 맞으면 그 위의 곡을 골라요.')),
                 (T('13 or fewer', '13개 이하'), T('Start in this book. The table shows the lesson behind each question.', '이 책에서 시작해요. 아래 표에 문제마다 레슨이 적혀 있어요.')),
                 (T('Book 1: 1 and 2 wrong', 'Book 1의 1번, 2번 틀림'), T('A young child starts with First Keys.', '어린아이라면 First Keys에서 시작해요.')),
                 (T('Then, at the piano', '그다음 피아노에서'), T('Before Book 2, ask for The goldfinch (Book 1). Before Book 3, Allegretto (Book 2).', 'Book 2 전에는 The goldfinch (Book 1), Book 3 전에는 Allegretto (Book 2)를 쳐요.')))
    head(c, T('FOR THE TEACHER', '선생님용'), T('TEST PAPER', '테스트지')); y = H - 30.5 * mm
    if KO: text(c, L, y, title, 22, True)
    else: serif(c, L, y, title, 25)
    text(c, L, H - 36.8 * mm, sub, 9.6)
    y = H - 41.5 * mm; bh = (3.6 + 8.6 * len(rows)) * mm; c.setFillColor(PALE); c.roundRect(L, y - bh, R - L, bh, 1.6 * mm, stroke=0, fill=1); c.setFillColor(CORAL); c.rect(L, y - bh, 1.1 * mm, bh, stroke=0, fill=1)
    yy = y - 7.4 * mm
    for a, t in rows: text(c, L + 5 * mm, yy, a, 9.6, True, CORAL); text(c, L + 50 * mm, yy, t, shrink(t, 9.6, R - L - 53 * mm)); yy -= 8.6 * mm
    top, bot, g = y - bh - 9 * mm, 15 * mm, 7 * mm; cw = (R - L - 2 * g) / 3; rh = (top - 5 * mm - bot) / 16
    for k, (name, qs) in enumerate(books):
        x = L + k * (cw + g); z = 15
        while pdfmetrics.stringWidth(name, 'P', z) > cw: z -= .2
        serif(c, x, top - 1.5 * mm, name, z); c.setStrokeColor(NAVY); c.setLineWidth(1); c.line(x, top - 5 * mm, x + cw, top - 5 * mm)
        for n, q in enumerate(qs):
            Y = top - 5 * mm - (n + 1) * rh; v = lab(q[3][q[4]]); b = Y + rh / 2 - 3.3; z = shrink(v, 9.4, cw - 9 * mm - tw(les(q[5]), 7.8), True)
            if z < 7.4: print('TIGHT', name, n + 1, round(z, 1))
            text(c, x, b, str(n + 1), 9.4, True, CORAL); text(c, x + 6.5 * mm, b, v, z, True); text(c, x + cw, b, les(q[5]), 7.8, False, MUTE, 'r')
            c.setStrokeColor(LINE); c.setLineWidth(.5); c.line(x, Y, x + cw, Y)
    text(c, W / 2, 7.5 * mm, str(no), 8, True, NAVY, 'c'); c.showPage()
if __name__ == '__main__':
  for KO in (False, True):
      p = f"{sys.argv[1]}/Test paper ({'KO' if KO else 'EN'}).pdf"; c = canvas.Canvas(p, pagesize=(W, H)); c.setTitle('Test paper | The Piano Butler'); c.setAuthor('Piano Butler')
      for i, (n, q) in enumerate(BOOKS): page(c, i + 1, n, q)
      teacher(c, 4); c.save(); print(p)
  for n, q in BOOKS: assert len(q) == 16; print(n, 'answer places', ''.join(str(x[4] + 1) for x in q))
