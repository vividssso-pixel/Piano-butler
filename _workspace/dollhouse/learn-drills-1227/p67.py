#!/usr/bin/env python3
"""p67: five findings on the drills the Learn chapters open (feedback inbox, Library room window, 25-26 Dec 2026; her 27 Dec 11:11). On ear-access-1225/p66.
  note-values   every level follows ?nv= (genNvQuestion never read it); with nv, level 2 asks single quavers and semiquavers too
  note-values   levels 7 and 9: "Its other name is a eighth note." is gone (her 24 Nov: British names only)
  rhythm-2      level 3: three more triplet questions, so a duplet is one in seven, not one in four; ?only=triplet asks no duplet
  hb-offbeat    level 1 does not ask for "straight"; level 2 says Even or Swing
  ledger-lines  level 3: both clefs, first ledger lines too (Middle C, treble A, bass E); the drill says "ledger line", as the lesson does"""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'llLedger' in s: sys.exit('already applied')
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('expected %d, found %d: %r' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
# note-values
rep("function genNvQuestion(lv, prev) {\n  const uid = Math.random();\n", """// p67: the room's own shapes as nv= names them (w = semibreve, p = two quavers, hr = a minim rest ...); a list with nothing allowed stays whole
const NV_CODE = { w: 'semibreve', h: 'minim', hd: 'dminim', q: 'crotchet', p: 'quaver', r: 'rcrotchet', hr: 'rminim', wr: 'rsemibreve' };
const nvCodes = (l) => { const a = NV_ALLOW ? l.filter(k => NV_ALLOW.has(NV_CODE[k])) : l; return a.length ? a : l; };
const nvBars = (l) => { const a = NV_ALLOW ? l.filter(r => r.every(([k]) => NV_ALLOW.has(NV_CODE[k]))) : l; return a.length > 1 ? a : l; };
const nvItems = (l) => { const a = l.filter(nvOk); return a.length > 1 ? a : l; };
function genNvQuestion(lv, prev) {
  const uid = Math.random();
""")
rep("const k = notPrev(['w', 'h', 'hd', 'q', 'p'], x => 'n' + x);", "const k = notPrev(nvCodes(['w', 'h', 'hd', 'q', 'p']), x => 'n' + x);")
rep("  if (lv.kind === 'beats') {\n    const k = notPrev(['w',", """  if (lv.kind === 'beats' && NV_ALLOW && QZ_ALL.filter(nvOk).length > 1) {   // the notes met so far, one by one
    const l = QZ_ALL.filter(nvOk), it = notPrev(l, x => 'b' + x.key), vals = [...new Set(l.map(x => x.beats).concat([1, 2, 4, 0.5]))].filter(v => Math.abs(v - it.beats) > 1e-9);
    return { kind: 'hbeats', item: it, key: 'b' + it.key, answer: it.beats, choices: [it.beats, ...sampleN(vals, 3)].sort((x, y) => x - y), uid };
  }
  if (lv.kind === 'beats') {
    const k = notPrev(['w',""")
rep("const k = notPrev(['w', 'h', 'q'], x => 'r' + x);", "const k = notPrev(nvCodes(['w', 'h', 'q']), x => 'r' + x);")
rep("const bars = lv.kind === 'tap' ? NV_TAP_BARS : NV_REST_BARS;", "const bars = nvBars(lv.kind === 'tap' ? NV_TAP_BARS : NV_REST_BARS);")
rep("row = pick(NV_TAP_BARS.slice(1).concat(NV_REST_BARS.slice(1)));", "row = pick(nvBars(NV_TAP_BARS.slice(1).concat(NV_REST_BARS.slice(1))));")
rep("  const pool = NV_HI[lv.kind]();", "  const pool = nvItems(NV_HI[lv.kind]());")
rep("cap(q.item.uk) + '. Its other name is a ' + q.item.us + '.'}", "cap(q.item.uk)}")
# triplets
rep("  trip: () => { const v = Math.floor(Math.random() * 4); return [", "  trip: () => { const v = Math.floor(Math.random() * (R2_TRIP_ONLY ? 6 : 7)); return [")
rep("    { fig: 'duA', prompt: ['In 6/8, a duplet fits", """    { prompt: ['What does the small 3 over the beam mean?', '빔 위의 작은 3은 무슨 뜻일까요?'], opts: [['time', t('three in the time of two', '둘의 시간에 셋')], ['finger', t('use finger 3', '3번 손가락')], ['times', t('play it three times', '세 번 쳐요')]], ans: 'time', yes: ['Three notes in the time of two.', '둘의 시간에 음 셋.'], no: ['It counts the notes: three in the time of two.', '음의 수예요: 둘의 시간에 셋.'] },
    { prompt: ['A triplet of quavers lasts as long as…', '8분음표 셋잇단음표 한 묶음의 길이는?'], opts: [['two', t('two quavers', '8분음표 둘')], ['three', t('three quavers', '8분음표 셋')], ['four', t('four quavers', '8분음표 넷')]], ans: 'two', yes: ['Two quavers: one crotchet beat.', '8분음표 둘: 4분음표 한 박.'], no: ['Three notes, but only the time of two quavers.', '음은 셋이지만 8분음표 둘의 시간이에요.'] },
    { prompt: ['Which is shorter: a plain quaver, or one note of a triplet?', '보통 8분음표와 셋잇단음표의 한 음 중 어느 쪽이 짧을까요?'], opts: [['plain', t('a plain quaver', '보통 8분음표')], ['trip', t('one note of a triplet', '셋잇단음표의 한 음')], ['same', t('the same', '같아요')]], ans: 'trip', yes: ['The triplet note: three share the beat, not two.', '셋잇단음표의 한 음: 한 박을 둘이 아니라 셋이 나눠요.'], no: ['Three notes share one beat, so each is shorter than a quaver.', '한 박을 셋이 나누니까 8분음표보다 짧아요.'] },
    { fig: 'duA', prompt: ['In 6/8, a duplet fits""")
i = s.index("const R2_Q = {"); s = s[:i] + "const R2_TRIP_ONLY = (() => { try { return new URLSearchParams(location.search).get('only') === 'triplet'; } catch (e) { return false; } })();   // p67: a page that teaches triplets only\n" + s[i:]
rep("{ n: 3, label: 'Triplets and duplets', kind: 'trip', time: 12 },", "{ n: 3, label: R2_TRIP_ONLY ? 'Triplets' : 'Triplets and duplets', kind: 'trip', time: 12 },")
rep("Object.assign(LEVEL_KO, { 'Semiquavers': '16분음표',", "Object.assign(LEVEL_KO, { 'Triplets': '셋잇단음표', 'Semiquavers': '16분음표',")
# off the beat
i = s.index("  [['straight', '스트레이트'], ['Pairs of quavers played exactly even',"); s = s[:i] + s[s.index("\n", i) + 1:]
rep("hbPack(['Listen. Straight or swing?', '들어 보세요. 스트레이트일까요, 스윙일까요?']", "hbPack(['Listen. Are the quavers even, or swing?', '들어 보세요. 8분음표가 고른가요, 스윙인가요?']")
rep("swing ? ['Swing', '스윙'] : ['Straight', '스트레이트'], [swing ? ['Straight', '스트레이트'] : ['Swing', '스윙']]", "swing ? ['Swing', '스윙'] : ['Even', '고르게'], [swing ? ['Even', '고르게'] : ['Swing', '스윙']]")
rep("Swing quavers are written differently from straight quavers.', '스윙 8분음표는 스트레이트 8분음표와 다르게 적어요.'", "Swing quavers are written differently from even quavers.', '스윙 8분음표는 고른 8분음표와 다르게 적어요.'")
k = s.count('Straight or swing? (by ear)')
if k != 2: sys.exit('level name %d' % k)
s = s.replace('Straight or swing? (by ear)', 'Even or swing? (by ear)').replace("'Even or swing? (by ear)': '스트레이트일까 스윙일까? (듣고)'", "'Even or swing? (by ear)': '고를까 스윙일까? (듣고)'")
# ledger lines
rep("pool: llPool([42, 43, 26], [14, 13, 30])", "pool: llPool([28, 40, 41, 42, 43, 26], [28, 16, 15, 14, 13, 30])")
rep("answerLabel: (q) => withSolfa(dName(q.d)) + ' (' + llPlace(q.clef, q.d) +", "answerLabel: (q) => withSolfa(dName(q.d)) + ' (' + llLedger(q.clef, q.d) +")
rep("' = ' + llPlace(q.clef === 'treble' ? 'bass' : 'treble', q.d) : '') + ')',", "' = ' + llLedger(q.clef === 'treble' ? 'bass' : 'treble', q.d) : '') + ')',")
rep("const LEDGER_DRILL = {", "const llLedger = (c, d) => llPlace(c, d).replace(/\\bladder\\b/g, 'ledger line').replace(/발판/g, '덧줄');   // p67: the drill says the real name\nconst LEDGER_DRILL = {")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p67 applied to', F)
