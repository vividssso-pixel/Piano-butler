#!/usr/bin/env python3
"""p79 (28 Dec 2026, her 23:37 "문제가 계속 다르게 나오는거야? 시험준비든 등등", 23:38 "응"): a mock exam remembers what it asked, as the steps do, so a second sitting
is new; and the Prelim beat test has 72 passages (6 chord orders, blocks or bass and chords, two times, three speeds), where it had one chord order. After p78."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'EBK_CH' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
# the mock exam
sub("const auralFixed = (id) => id.startsWith('q:') ? Math.random() : AURAL_PADS[id][2]();",
    "const auralFixed = (id) => id.startsWith('q:') || id === 'phl' ? Math.random() : earFreshQ({ id: 'mock', generate: () => ({ v: AURAL_PADS[id][2]() }) }, { n: id }, null).v;   // p79: not one it asked before")
sub("useState(() => C && C.generate(lv, null)), [given, setGiven] = useState(null), cx = React.useContext(PbEarCx);",
    "useState(() => C && earFreshQ(C, lv, null)), [given, setGiven] = useState(null), cx = React.useContext(PbEarCx);")
sub("const next = () => { setGiven(null); setQ(C.generate(lv, q)); };", "const next = () => { setGiven(null); setQ(earFreshQ(C, lv, q)); };")
# the beat test
sub("const EBK_PLAN = ['C', 'G', null, null, 'G', 'C'];", """const EBK_PLAN = [['C', 'G', 'G', 'C'], ['C', 'F', 'G', 'C'], ['C', 'Am', 'G', 'C'], ['C', 'Dm', 'G', 'C'], ['C', 'Em', 'F', 'C'], ['C', 'C', 'G', 'C']].map(p => [p[0], p[1], null, null, p[2], p[3]]);   // p79
const EBK_CH = { C: [21, 25, 28, 30], G: [18, 22, 27, 29], F: [17, 24, 26, 28], Am: [19, 23, 26, 28], Dm: [22, 26, 29, 31], Em: [16, 23, 25, 27] };
const ebkNew = () => ({ m: pick([2, 3]), sp: pick(['slow', 'moderate', 'quick']), p: rnd(EBK_PLAN.length), f: rnd(2) });   // f 1: the bass on beat 1, the chord on the others""")
sub("function EarBeatKeep({ m = 2, sp = 'moderate', onResult }) {", "function EarBeatKeep({ m = 2, sp = 'moderate', p = 0, f = 0, onResult }) {")
sub("live = useLiveTap(), n = EBK_PLAN.length * m,", "live = useLiveTap(), plan = EBK_PLAN[p], n = plan.length * m,")
sub("const quiet = (i) => !EBK_PLAN[Math.floor(i / m)];", "const quiet = (i) => !plan[Math.floor(i / m)];")
sub("ch = EBK_PLAN[Math.floor(b / m)];\n    if (ch) LS_CHORD[ch].forEach(d => lsNote(ctx, tm, d, spb * 0.6, b % m === 0 ? 0.1 : 0.06)); } });",
    "ch = EBK_CH[plan[Math.floor(b / m)]], one = b % m === 0;\n    if (ch) (f ? (one ? ch.slice(0, 2) : ch.slice(1)) : ch).forEach(d => lsNote(ctx, tm, d, spb * 0.6, one ? (f ? 0.16 : 0.1) : 0.06)); } });")
sub("data-ebk={m + ':' + sp} data-ebk-phase", "data-ebk={m + ':' + sp} data-ebk-music={p + ':' + f} data-ebk-phase")
sub("<EarBeatKeep m={x.m} sp={x.sp} onResult={cb}/>, () => ({ m: Math.random() < 0.5 ? 2 : 3, sp: ['slow', 'moderate', 'quick'][rnd(3)] })],", "<EarBeatKeep {...x} onResult={cb}/>, () => ebkNew()],")
sub("...fresh(() => ({ m: pick([2, 3]), sp: pick(['slow', 'moderate', 'quick']) })) };", "...fresh(ebkNew) };")
sub("<EarBeatKeep key={q.uid} m={q.fx.m} sp={q.fx.sp} onResult={res}/>", "<EarBeatKeep key={q.uid} {...q.fx} onResult={res}/>")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p79')
