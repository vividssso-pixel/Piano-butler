#!/usr/bin/env python3
"""p78 (28 Dec 2026, her 21:35: a guide before practising, for first-timers, "뭘 요구하는지에 맞춰서"; "헬프버튼 좋네"). guides78.js beside this file: 37 guides, one a kind of
task. First time on a kind: the guide opens before the question (Watch / I know this, start). After that: "?" at the top right of every question, also in Today and the
ear check. The same scenes, in the examiner's words, are "See the exam first" on all nine grades. Run after p77, then precompile."""
import io, os, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'EAR_GUIDE_OF' in s: sys.exit('already applied')
new = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'guides78.js'), encoding='utf-8').read()
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
def cut(a, b, put=''):
    global s
    if s.count(a) != 1: sys.exit('STOP, nothing written: %d of %s' % (s.count(a), a[:90]))
    i = s.index(a); j = s.find(b, i)
    if j < 0: sys.exit('STOP, nothing written: no end %s' % b[:90])
    s = s[:i] + put + s[j:]
cut("const EAR_SHOW_NAMES = {", "// a hum: a soft voice-like tone")
cut("// one lane: the notes as bars in time, high notes high; a clap is a dot. upTo", "function EarGrade({ g, r, onBack })", new)
sub("const EarNav = { play: null,", "const EarNav = { guide: null, play: null,")
sub("const earNavTop = () => EarNav.play ||", "const earNavTop = () => EarNav.guide || EarNav.play ||")
sub("const f = () => setFocus(!!EarNav.play);", "const f = () => setFocus(!!(EarNav.play || EarNav.guide));")
# the grade page: the exam as it goes, every grade
sub("<EarShow g={g} tests={tests} onBack={() => setShow(false)}", "<EarShow list={guides} exam={g} kinds={tests.map((T, i) => earKind(g, i))} onBack={() => setShow(false)}")
sub("    {EAR_SHOWS[g] ? <div style={{margin:'14px 0 18px'}}>", "    {guides.every(Boolean) ? <div style={{margin:'14px 0 18px'}}>")
sub("  const G = auralLoad()[g] || {}, last = (G.mocks", "  const guides = tests.map(T => { const q = T.path[T.path.length - 1]; return q ? earGuide(q.d + ':' + q.n) : null; });\n  const G = auralLoad()[g] || {}, last = (G.mocks")
# a step: the guide first, the first time on this kind
sub("  return <div data-step-open={s.d + ':' + s.n} style={{maxWidth:560,margin:'0 auto'}}><EarPlayCx.Provider",
    "  const gid = EAR_GUIDE_OF[s.d + ':' + s.n], [first, setFirst] = useState(() => !!gid && !guideSeen(gid));\n  if (first) return <div data-step-open={s.d + ':' + s.n} style={{maxWidth:560,margin:'0 auto'}}><EarGuide id={gid} onBack={cx.back} onStart={() => setFirst(false)}/></div>;\n  return <div data-step-open={s.d + ':' + s.n} style={{maxWidth:560,margin:'0 auto'}}><EarPlayCx.Provider")
# "?" on the question: the question leaves the page while the guide is open and a new one comes back
sub("  const feedback = phase === 'feedback' && given;\n  if (ep && ep.next) return (",
    "  const feedback = phase === 'feedback' && given;\n  if (help && gid) return <EarGuide id={gid} auto onBack={() => setHelp(false)} onStart={() => setHelp(false)}/>;\n  if (ep && ep.next) return (")
sub("      <EarTop cx={ep}><EarDots marks={marks}", "      <EarTop cx={gid && !pendingNext ? { ...ep, right: <EarHelp onClick={() => { stopClicks(); setQ(gen(q)); setTurn(x => x + 1); setHelp(true); }}/> } : ep}><EarDots marks={marks}")
# the ear check
sub("  const Q = step.conc.Question;\n  useEarNav('play', true, onCancel);", "  const Q = step.conc.Question, [help, setHelp] = useState(false), gid = EAR_GUIDE_OF[step.d + ':' + step.n];\n  useEarNav('play', true, onCancel);\n  if (help && gid) return <EarGuide id={gid} auto onBack={() => setHelp(false)} onStart={() => setHelp(false)}/>;")
sub("    <EarTop cx={{ back: onCancel, cap: t('Ear check · ' + (si + 1)", "    <EarTop cx={{ right: gid && !given ? <EarHelp onClick={() => { stopClicks(); setQ(step.conc.generate(step.lv, q)); setHelp(true); }}/> : null, back: onCancel, cap: t('Ear check · ' + (si + 1)")
# one help on the page: "?" takes the place of the folded "How it works" there
sub("function EarLean({ children }) {", "function EarLean({ children, noHow }) {")
sub("    <div style={top ? {position:'absolute',right:0,top:0,zIndex:4} : {display:'flex',justifyContent:'flex-end',margin:'0 0 4px'}}>\n      <button type=\"button\" data-ear-how ", "    <div style={top || noHow ? {display:'none'} : {display:'flex',justifyContent:'flex-end',margin:'0 0 4px'}}>\n      <button type=\"button\" data-ear-how ")
sub("<EarStage turn={asked + (given ? 0 : 1)}><EarLean>", "<EarStage turn={asked + (given ? 0 : 1)}><EarLean noHow={!!gid}>")
# the state sits with the engine's other hooks, above its early returns
sub("  const [phase, setPhase] = useState(isGame ? 'title' : 'ask'); // title | ask | feedback | over\n", "  const [phase, setPhase] = useState(isGame ? 'title' : 'ask'); // title | ask | feedback | over\n  const [help, setHelp] = useState(false), gid = ep && ep.next ? EAR_GUIDE_OF[ep.key] : null;   // p78\n")
# found by the check: F sharp major showed its third as A sharp on the keys and B flat in the row under them; both now spell the chord
sub("function L6Gaps({ n, w = 260 }) {", "function L6Gaps({ n, w = 260, sp = l4Let }) {")
sub("color:BK.ink,background:'#fff'}}>{l4Let(x)}</span>;\n  const gap = (v)", "color:BK.ink,background:'#fff'}}>{sp(x)}</span>;\n  const gap = (v)")
sub("{res && <L6Gaps n={n}/>}", "{res && <L6Gaps n={n} sp={(k) => triSpell(x.r, x.q, k)}/>}")
sub("names={Object.fromEntries(nn.map(k => [k, l4Let(k)]))}/><L6Gaps n={nn}/></>", "names={Object.fromEntries(nn.map(k => [k, triSpell(r, 'maj', k)]))}/><L6Gaps n={nn} sp={(k) => triSpell(r, 'maj', k)}/></>")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p78')
