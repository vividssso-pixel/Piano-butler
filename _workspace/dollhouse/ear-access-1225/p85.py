#!/usr/bin/env python3
"""p85 (29 Dec 2026, her 16:50 "너가 올려도 되겠다 싶을정도로 끌어올려줘"): what happens after a wrong answer, on every step. Seen by playing all 53 steps wrong and right.
The right sound is heard again by itself, everywhere; the answers can be tapped to hear them and compare; one message, said once; notes spelt by their key (D flat to B flat, not
C sharp to B flat); the right keys are green; the Grade 8 phrase is two lines on a phone. Run after p84, then precompile."""
import io, sys, re
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'earSpell' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:110]))
    s = s.replace(a, b)
# 1. spelling: the key with the fewest signs that holds all the notes (flats when even)
sub("const l4Let = (i) => lwLet(((i % 12) + 12) % 12);", """const l4Let = (i) => lwLet(((i % 12) + 12) % 12);
const EAR_KEYS = [0, -1, 1, -2, 2, -3, 3, -4, 4, -5, 5, -6, 6].map(n => { const m = {}; 'FCGDAEB'.split('').forEach((L, j) => { const a = n > 0 && j < n ? 1 : n < 0 && j >= 7 + n ? -1 : 0; m[(({ C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 })[L] + a + 12) % 12] = L + (a > 0 ? '♯' : a < 0 ? '♭' : ''); }); return m; });
function earSpell(ks) { const pcs = [...new Set(ks.map(k => ((k % 12) + 12) % 12))], M = EAR_KEYS.find(m => pcs.every(p => m[p])); return (k) => (M && M[((k % 12) + 12) % 12]) || l4Let(k); }
const earIvWhy = (k, d, nm) => { const L = earSpell([k, k + d]); return t('It was a ' + nm + ': ' + L(k) + ' to ' + L(k + d) + '.', nm + '였어요: ' + L(k) + '에서 ' + L(k + d) + '.'); };""")
sub("names[k] = l4Let(k); }); right.forEach(k => { lit[k] = res.ok ? 'good' : 'cor'; names[k] = l4Let(k); }); }", "names[k] = nameOf(k); }); right.forEach(k => { lit[k] = 'good'; names[k] = nameOf(k); }); }")
sub("  const right = opts[oi].map(hpK), lit = {}, names = {};", "  const right = opts[oi].map(hpK), lit = {}, names = {}, nameOf = earSpell((show || []).concat(right));")
sub("said = right.length <= 2 ? right.map(l4Let).join(", "said = right.length <= 2 ? right.map(nameOf).join(")
# 2. one message
sub("t('Not right: it was ♪ ' + (oi + 1) + (said ? ', ' + said : '') + '.', '이번엔 아니에요. 답: ♪ ' + (oi + 1) + (said ? ', ' + said : '') + '.'), res.ok ? BK.green : BK.coral)}", "earLate ? t('It was ♪ ' + (oi + 1) + (said ? ': ' + said : '') + '.', '답: ♪ ' + (oi + 1) + (said ? ', ' + said : '') + '.') : t('Not right: it was ♪ ' + (oi + 1) + (said ? ', ' + said : '') + '.', '이번엔 아니에요. 답: ♪ ' + (oi + 1) + (said ? ', ' + said : '') + '.'), res.ok ? BK.green : earLate ? undefined : BK.coral)}")
sub("  const heard = st === 'ask', dis = pick1 == null;", "  const heard = st === 'ask', dis = pick1 == null, earLate = earFoot(React.useContext(EarPlayCx));")
sub("t('Not right: the green one was played.', '이번엔 아니에요: 초록색이 들은 리듬이에요.'), ok ? BK.green : BK.coral)", "earLate ? t('The green one was played.', '초록색이 들은 리듬이에요.') : t('Not right: the green one was played.', '이번엔 아니에요: 초록색이 들은 리듬이에요.'), ok ? BK.green : earLate ? undefined : BK.coral)")
# the rhythms can be tapped and heard once answered; the right one is brought into view
sub("function EarWhichCore({ title, play, opts, oi, draw, metre, twice, onResult }) {", "function EarWhichCore({ title, play, opts, oi, draw, metre, twice, onResult, hear }) {\n  const earLate = earFoot(React.useContext(EarPlayCx)), box = useRef(null);")
sub("  const choose = (j) => { if (done) return; T.clear();", "  useEffect(() => { if (done && !ok && earLate && box.current) { const e = box.current.querySelector('[data-wp-opt=\"' + oi + '\"]'), r = e && e.getBoundingClientRect(); if (r && (r.bottom > window.innerHeight - 96 || r.top < 0)) try { e.scrollIntoView({ block: 'center', behavior: 'smooth' }); } catch (x) {} } }, [done]);\n  const choose = (j) => { if (done) { if (earLate && hear) { T.clear(); stopClicks(); hear(opts[j]); } return; } T.clear();")
sub("""  return <div className="try-box no-tag" style={actBox} data-which-pad=""", """  return <div ref={box} className="try-box no-tag" style={actBox} data-which-pad=""")
sub("data-wp-opt={j} disabled={done} className", "data-wp-opt={j} disabled={done && !(earLate && hear)} className")
sub("opts={pool} oi={pool.indexOf(i)} draw=", "opts={pool} oi={pool.indexOf(i)} hear={(j) => rqRunS(it(j), { bpm, ...(playO || {}) })} draw=")
sub("opts={opts} oi={opts.indexOf(cells)} onResult={onResult}", "opts={opts} oi={opts.indexOf(cells)} hear={(c) => lsCallRun(c, 0)} onResult={onResult}")
# 3. words after an answer: short, one fact
old = "const why = !done ? null : q.kind === 'iv' ? t(l4Let(q.k) + ' to ' + l4Let(q.k + L4_IV.find(y => y[0] === q.n)[1]) + ': a ' + l4IvName(q.n) + ' (in a major scale, 4, 5, 8 perfect; 2, 3, 6, 7 major).', l4Let(q.k) + '에서 ' + l4Let(q.k + L4_IV.find(y => y[0] === q.n)[1]) + ': ' + l4IvName(q.n) + '(장음계에서 4, 5, 8은 완전, 2, 3, 6, 7은 장음정).') : null;"
sub(old, "const why = !done ? null : q.kind === 'iv' ? earIvWhy(q.k, L4_IV.find(y => y[0] === q.n)[1], l4IvName(q.n)) : null;", 2)
i = s.index("t('It was the ' + l2DegName(q.n) + ' of ' + l2Let(q.k) + ' major: '"); e = "[1]) + '.')"; j = s.index(e, i) + len(e)
s = s[:i] + "earIvWhy(q.k, L2_DEG.find(y => y[0] === q.n)[1], l2DegName(q.n))" + s[j:]
i = s.index("t('It was a ' + l4IvName(q.n) + ': count up the scale, '"); e = "7은 장음정.')"; j = s.index(e, i) + len(e)
s = s[:i] + "earIvWhy(q.k, L4_SCALE[q.n - 1], l4IvName(q.n))" + s[j:]
sub("'. The third note decides: a major 3rd above the keynote sounds bright, a minor 3rd darker.'", "(q.answer === 'min' ? '. Its 3rd is smaller, so it sounds darker.' : '. Its 3rd is larger, so it sounds brighter.')")
sub("? 'The same rhythm twice.' : 'Tap Again, and listen for the place where they differ.'", "? 'It was the same rhythm twice.' : 'They were different. Listen for the place.'")
sub("? 'The same tune twice.' : 'Different: one note changed.'", "? 'It was the same tune twice.' : 'They were different: one note changed.'")
sub("const lsShapeName = (s) => s.split('')", "const lsShapeName = (s) => (s === 'uu' ? t('up, then up again', '위로, 또 위로') : s === 'dd' ? t('down, then down again', '아래로, 또 아래로') : null) || s.split('')")
sub("', degree ' + x.n + ' of the ' + (x.mode === 'maj' ? 'major.' : 'harmonic minor.') + minorNote,", "(x.mode === 'maj' ? ', in the major scale.' : ', in the harmonic minor scale.') + (tryOn ? '' : minorNote),")
sub("', degree ' + x.n + ' of the ' + (x.mode === 'maj' ? 'major' : 'harmonic minor') + '. ' + (run > 1", "(x.mode === 'maj' ? ', in the major scale' : ', in the harmonic minor scale') + '. ' + (run > 1")
sub("const l6PosWhy = (inv) => [t('No 4th: root position.', '4도가 없어요: 기본형.'), t('The 4th on top: first inversion.', '4도가 위에: 첫째 자리바꿈.'), t('The 4th at the bottom: second inversion.', '4도가 아래에: 둘째 자리바꿈.')][inv];",
    "const l6PosWhy = (inv) => [t('It has no 4th.', '4도가 없어요.'), t('The 4th is on top.', '4도가 위에 있어요.'), t('The 4th is at the bottom.', '4도가 아래에 있어요.')][inv];")
# 4. the answers can be heard
sub("  const cx = React.useContext(PbEarCx);\n  const T = useSpTimers(), done = !!given;\n", "  const cx = React.useContext(PbEarCx), tryOn = earFoot(React.useContext(EarPlayCx));\n  const T = useSpTimers(), done = !!given;\n")
sub("  const pickIt = (c) => { if (locked || done) return; T.clear(); stopClicks(); onAnswer(c); };\n  const okNo", "  const pickIt = (c) => { if (done && tryOn && (q.kind === 'icount' || q.kind === 'iname')) { T.clear(); stopClicks(); playIv(q.k, c); return; } if (locked || done) return; T.clear(); stopClicks(); onAnswer(c); };\n  const okNo")
sub("gridTemplateColumns:'repeat(' + Math.min(4, q.choices.length) + ',minmax(0,1fr))',gap:6,marginTop:10}}>{q.choices.map(c => <button key={c} disabled={locked}", "gridTemplateColumns:'repeat(' + Math.min(4, q.choices.length) + ',minmax(0,1fr))',gap:6,marginTop:10}}>{q.choices.map(c => <button key={c} disabled={locked && !(tryOn && q.kind !== 'cmetre')}")
iv = "gridTemplateColumns:'repeat(4,minmax(0,1fr))',gap:6}}>{[2, 3, 4, 5, 6, 7, 8].map(c => <button key={c} disabled={locked} className={cls(c)} style={{padding:'10px 2px',fontSize:13.5,fontWeight:900,lineHeight:1.15}} onClick={() => pickIt(c)}>"
sub(iv, "gridTemplateColumns:'repeat(4,minmax(0,1fr))',gap:6}}>{[2, 3, 4, 5, 6, 7, 8].map(c => <button key={c} disabled={locked && !tryOn} className={cls(c)} style={{padding:'12px 2px',fontSize:14,fontWeight:900,lineHeight:1.15}} onClick={() => { if (done && tryOn) { stopClicks(); l4PlayIv(q.k, L4_IV.find(y => y[0] === c)[1]); } else pickIt(c); }}>", 2)
# the name on two lines, the same way on every button: "major" over "3rd"
sub("const l4IvName = (n) =>", "const IvTwo = ({ w }) => { const p = String(w).split(' '); return React.useContext(EarPlayCx) && p.length === 2 ? <><span style={{display:'block',fontSize:12.5,fontWeight:700}}>{p[0]}</span><span style={{display:'block',fontSize:17}}>{p[1]}</span></> : w; };\nconst l4IvName = (n) =>")
sub("else pickIt(c); }}>{l4IvName(c)}</button>", "else pickIt(c); }}><IvTwo w={l4IvName(c)}/></button>", 2)
sub("onClick={() => pickIt(c)}>{lab(c)}</button>)}</div>}\n      {!heard &&", "onClick={() => pickIt(c)}><IvTwo w={lab(c)}/></button>)}</div>}\n      {!heard &&")
sub("{heard && <div style={{display:'grid',gridTemplateColumns:'repeat(3,minmax(0,1fr))',gap:6,marginTop:10}}>{L6_IVS.map(", "{heard && <div style={{display:'grid',gridTemplateColumns:'repeat(' + (tryOn ? 5 : 3) + ',minmax(0,1fr))',gap:6,marginTop:10}}>{L6_IVS.map(")
sub("lineHeight:1.15}}>{l6IvName(id)}</button>", "lineHeight:1.15}}><IvTwo w={l6IvName(id)}/></button>")
sub("lit[ks[0]] = 'cor'; lit[ks[1]] = given.ok ? 'good' : 'cor'; }", "lit[ks[0]] = 'good'; lit[ks[1]] = 'good'; }")
sub("{[2, 3, 4, 5].map(c => <button key={c} disabled={locked} className={cls(c)} style={{padding:'12px 4px',fontSize:16,fontWeight:900}} onClick={() => pickIt(c)}>{l2DegName(c)}</button>)}</div>; }\n  else if (q.kind === 'metre')", "{[2, 3, 4, 5].map(c => <button key={c} disabled={locked && !tryOn} className={cls(c)} style={{padding:'12px 4px',fontSize:16,fontWeight:900}} onClick={() => { if (done && tryOn) { stopClicks(); l2PlayDeg(q.k, L2_DEG.find(y => y[0] === c)[1]); } else pickIt(c); }}>{l2DegName(c)}</button>)}</div>; }\n  else if (q.kind === 'metre')")
# what it was, in plain ink: the foot says that it was not right
sub("ans ? (ans === iv[0] ? BK.green : BK.coral) : undefined)}", "ans ? (ans === iv[0] ? BK.green : tryOn ? undefined : BK.coral) : undefined)}")
sub("res ? (res.ok ? BK.green : BK.coral) : undefined)}\n      {lwRow(<>\n        <button className=\"ghost-btn\" data-first={!heard ? '1' : undefined} style={lwBtn} onClick={heard && !fixed ? fresh : play}>{!heard ? <EarOr ear={t('▶ Play', '▶ 듣기')}>{t('▶ Play a triad'", "res ? (res.ok ? BK.green : tryOn ? undefined : BK.coral) : undefined)}\n      {lwRow(<>\n        <button className=\"ghost-btn\" data-first={!heard ? '1' : undefined} style={lwBtn} onClick={heard && !fixed ? fresh : play}>{!heard ? <EarOr ear={t('▶ Play', '▶ 듣기')}>{t('▶ Play a triad'")
sub("ans ? (ans === x.cad ? BK.green : BK.coral) : undefined)}", "ans ? (ans === x.cad ? BK.green : tryOn ? undefined : BK.coral) : undefined)}")
sub("phase === 'done' ? (miss === 0 ? BK.green : BK.coral) : undefined)}\n      <div style={{display:'flex',gap:8,justifyContent:'center',flexWrap:'wrap',marginTop:8}}>\n        {phase === 'ready' && <button className=\"ghost-btn\" data-first=\"1\"", "phase === 'done' ? (miss === 0 ? BK.green : foot ? undefined : BK.coral) : undefined)}\n      <div style={{display:'flex',gap:8,justifyContent:'center',flexWrap:'wrap',marginTop:8}}>\n        {phase === 'ready' && <button className=\"ghost-btn\" data-first=\"1\"")
s = re.sub(r"fixed \? t\('♪ Again', '♪ 다시'\) : t\(", "fixed ? <EarOr ear={t('▶ Again', '▶ 다시 듣기')}>{t('♪ Again', '♪ 다시')}</EarOr> : t(", s)
for name in ('L4Question', 'L5Question', 'L2Question'):
    m = re.search(r"function %s\(\{[^}]*\}\) \{\n" % name, s)
    if not m: sys.exit('STOP, nothing written: no ' + name)
    s = s[:m.end()] + "  const tryOn = earFoot(React.useContext(EarPlayCx));\n" + s[m.end():]
sub("  const iv = l6Iv(x.mode, x.n), d = iv[2];\n", "  const iv = l6Iv(x.mode, x.n), d = iv[2], tryOn = earFoot(React.useContext(EarPlayCx));\n")
sub("  const say = (id) => { if (!heard || ans) return; setAns(id); const ok = id === iv[0];", "  const say = (id) => { if (ans && tryOn) { const v = L6_IVS.find(z => z[0] === id); stopClicks(); l4PlayIv(x.k, v[2]); return; } if (!heard || ans) return; setAns(id); const ok = id === iv[0];")
sub("lit[x.k] = 'pale'; lit[x.k + d] = ans === iv[0] ? 'good' : 'cor'; }", "lit[x.k] = 'pale'; lit[x.k + d] = 'good'; }")
sub("  const pickQ = (q) => { if (!heard || res) return;", "  const tryOn = earFoot(React.useContext(EarPlayCx)), tryT = (q, inv) => { stopClicks(); l4PlayTri(l6Tri(x.r, q, q === 'dim' ? 0 : inv)); };\n  const pickQ = (q) => { if (res && tryOn) return tryT(q, x.inv); if (!heard || res) return;")
sub("  const pickI = (inv) => { if (!heard || res || pq === 'dim') return;", "  const pickI = (inv) => { if (res && tryOn && x.q !== 'dim') return tryT(x.q, inv); if (!heard || res || pq === 'dim') return;")
sub("if (res) n.forEach(k => { lit[k] = res.ok ? 'good' : 'cor'; });\n  const rootN", "if (res) n.forEach(k => { lit[k] = 'good'; });\n  const rootN")
sub("  const say = (c) => { if (!heard || ans) return; setAns(c); const ok = c === x.cad;", "  const tryOn = earFoot(React.useContext(EarPlayCx));\n  const say = (c) => { if (ans && tryOn) { stopClicks(); cadPlay({ ...x, cad: c }, true); return; } if (!heard || ans) return; setAns(c); const ok = c === x.cad;")
sub("disabled={pq === 'dim'}", "disabled={pq === 'dim' || (!!res && tryOn && x.q === 'dim')}")   # a diminished triad comes in root position only
# "Again" of these pads is the page's Again
sub("style={lwBtn} onClick={heard && !fixed ? fresh : play}>{!heard ? <EarOr ear={t('▶ Play', '▶ 듣기')}>", "data-ep-play2=\"\" style={lwBtn} onClick={heard && !fixed ? fresh : play}>{!heard ? <EarOr ear={t('▶ Play', '▶ 듣기')}>", 6)
sub("const lwMsg = (txt, col) => <div style=", "const lwMsg = (txt, col) => <div data-lw-msg=\"\" style=")
sub("{t('♪ One at a time, from the bottom', '♪ 아래부터 하나씩')}</button>}", "<EarOr ear={t('♪ Note by note', '♪ 한 음씩')}>{t('♪ One at a time, from the bottom', '♪ 아래부터 하나씩')}</EarOr></button>}")
sub("if (ans) { lit[x.k] = 'pale'; lit[x.k + d] = 'good'; }", "if (ans) { lit[x.k] = tryOn ? 'good' : 'pale'; lit[x.k + d] = 'good'; }")
sub("function EarOr({ ear, children }) {", "const earFoot = (c) => !!(c && c.next);   // p85: a round's page, where the foot says that it was not right (not the mock exam, nor the level test)\nfunction EarOr({ ear, children }) {")
sub("  const onEar = !!React.useContext(EarPlayCx);   // one thing at a time there", "  const onEar = !!React.useContext(EarPlayCx), foot = earFoot(React.useContext(EarPlayCx));   // one thing at a time there")
# 5. the round: the dots, the one line at the foot, the sound again
sub("function EarDots({ marks, total, big }) {", "function EarDots({ marks, total, big, busy }) {"); sub("now = j === marks.length;", "now = j === marks.length && !busy;")
sub("<EarDots marks={marks} total={TOTAL}/>", "<EarDots marks={marks} total={TOTAL} busy={!!pendingNext}/>")
sub("{feedback && <DrillFeedback given={given} isGame={false} drill={drill} q={q}/>}</div>\n        <button className=\"primary-btn\" style={{minHeight:56,fontSize:18}} onClick={goNext}>",
    "{feedback && (given.ok ? <DrillFeedback given={given} isGame={false} drill={drill} q={q}/> : <div data-ep-wrong=\"\" style={{color:'var(--bad)',fontWeight:800,fontSize:16,lineHeight:1.35,textWrap:'balance'}}>{/^(xbeat|mem)/.test(q.kind || '') ? t('Not right this time.', '이번엔 아니에요.') : /^(m234|flast|mmaj|fin|pimp|updown|hml|rhythm|tune|shape|cmetre|metre)$/.test(q.kind || '') ? t('Not right. Listen once more.', '이번엔 아니에요. 한 번 더 들어 봐요.') : t('Not right. Tap the answers to compare.', '이번엔 아니에요. 답을 눌러 비교해 봐요.')}</div>)}</div>\n        <button className=\"primary-btn\" style={{minHeight:56,fontSize:18}} onClick={() => { stopClicks(); goNext(); }}>")
sub("  const Q = drill.Question;\n  const cls = isGame ? 'pixel pixel-panel' : 'card';", """  // p85: after a wrong answer the question sounds once more by itself, unless its page is doing so already
  const stageEl = useRef(null);
  useEffect(() => { if (!ep || !ep.next || !given || given.ok) return; const a0 = _clickNodes, n0 = a0.length, id = setTimeout(() => { if (_clickNodes === a0 ? a0.length > n0 : _clickNodes.length) return; const b = document.querySelector('[data-ep] [data-ep-play],[data-ep] [data-wp-play],[data-ep] [data-ep-play2]'); if (b) b.click(); }, 1000); return () => clearTimeout(id); }, [given]);
  const Q = drill.Question;
  const cls = isGame ? 'pixel pixel-panel' : 'card';""")
sub("  const stageEl = useRef(null);\n", "")
sub("  '[data-ep] [data-hp-ask]{font-size:19px!important;margin:-6px 0 6px!important}',", "  '[data-ep] [data-hp-ask]{font-size:19px!important;margin:-6px 0 6px!important;text-wrap:balance}[data-ep] [data-lw-msg]{margin-top:10px}[data-ep] .ghost-btn[data-ep-play]{border-color:var(--navy)}',")
# 6. the phrase to remember: two lines on a phone
sub("fingers = false, counts = false, showTime = true, ink = '#26296b', colors }) {", "fingers = false, counts = false, showTime = true, ink = '#26296b', colors, barsOn = false, open = false }) {")
sub("const bars = []; if (showTime) for (let b = beats; b < total; b += beats)", "const bars = []; if (showTime || barsOn) for (let b = beats; b < total; b += beats)")
s2 = "      <line x1={width - 8} x2={width - 8} y1={dY(c.high)} y2={dY(c.low)} stroke={ink} strokeWidth=\"1.2\"/><line x1={width - 4} x2={width - 4} y1={dY(c.high)} y2={dY(c.low)} stroke={ink} strokeWidth=\"3\"/>"
k = s.index('function MelodyStaff('); m = s.find(s2, k)
if m < 0 or m > k + 9000: sys.exit('STOP, nothing written: the final bar line')
s = s[:m] + "      {open ? <line x1={width - 4} x2={width - 4} y1={dY(c.high)} y2={dY(c.low)} stroke={ink} strokeWidth=\"1.2\"/> : <>" + s2.strip() + "</>}" + s[m + len(s2):]
sub("<MelodyStaff notes={memNotes(P)} beats={P.beats} width={memW(P)} colors={phase === 'done' ? P.n.map((_, j) => j < got ? '#2e8a6e' : '#26296b') : null}/></div>",
    "{memLines(P).map((L, li, a) => <MelodyStaff key={li} notes={memNotes({ n: L.n })} beats={P.beats} width={a.length > 1 ? 330 : memW(P)} showTime={!li} barsOn open={li < a.length - 1} colors={phase === 'done' ? L.n.map((_, j) => L.from + j < got ? '#2e8a6e' : '#26296b') : null}/>)}</div>")
sub("const memPlay = (P, bpm = 80, key = true)", """// p85: on a phone a phrase of more than two bars is two lines, cut at a bar line
const memLines = (P) => { const nb = Math.round(memLen(P) / P.beats), all = [{ n: P.n, from: 0 }]; if (nb < 3 || typeof window === 'undefined' || window.innerWidth >= 560) return all;
  const at = Math.ceil(nb / 2) * P.beats; let b = 0, k = 0; while (k < P.n.length && b < at - 1e-6) b += P.n[k++][1]; return Math.abs(b - at) < 1e-6 ? [{ n: P.n.slice(0, k), from: 0 }, { n: P.n.slice(k), from: k }] : all; };
const memPlay = (P, bpm = 80, key = true)""")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p85')
