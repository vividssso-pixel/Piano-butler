#!/usr/bin/env python3
"""p51: Ear training, one thing on the screen (her 25 Dec 2026 20:01 "심플하면서 재미요소 잃지 않게 ... 올릴 수 있을 정도의
퀄리티까지", and the note she passed on at 20:03). On top of p50.
1 a step opens on its own page: back, five dots, the question; no site header, no list. 2 after five: the result, one big button,
a quiet Go again. 3 Rhythm reading has its own page, from its card only. 4 a reward on ONE step (Rhythm, step 1): the rhythm just
heard, as a tune over a piano. 5 the same page for every step: one big Play, answers after it, Next always at the foot.
Also: the phone's own Back button goes one page back instead of leaving the site.
The house's rooms and drills.html keep their look (the new page needs EarPlayCx, which only the ladders give)."""
import io, re, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'const EarPlayCx' in s: sys.exit('already applied')
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('expected %d, found %d: %r' % (n, s.count(a), a[:100]))
    s = s.replace(a, b)

# ── the scope, the dots, the Play button ──
rep("const LESSON_TOTAL = 10;\nconst GAME_LIVES = 3;\n", """// ─── One thing on the screen (her 25 Dec 20:01, 20:03). EarPlayCx is given only by a ladder's own page (EarStepPage) and the
// ear check: { turn, heard, setHeard } plus, on a step's page, { back, cap, next, reward }. Without it nothing changes.
const EarPlayCx = React.createContext(null);
const EAR_PLAY_CSS = [
  '[data-ep] p[style*="font-size: 15px"][style*="text-align: center"],[data-ep] .try-box>div:first-child{font-size:23px!important;font-weight:900!important;color:var(--navy)!important;line-height:1.25!important;margin:0 0 12px!important;text-align:center!important;text-wrap:balance}',
  '[data-ep] .try-box .ghost-btn{min-height:50px!important;min-width:160px;font-size:16px!important;border-color:var(--navy)}',
  '[data-ep] .try-box{border:none!important;box-shadow:none!important;padding:0!important;margin:0!important;background:none!important}[data-ep] .try-box::before{display:none!important}',
  '[data-ep] [data-hp-ask]{font-size:19px!important;margin:-6px 0 6px!important}',
  '[data-ep] .choice-btn{min-height:60px;justify-content:center}',
  '[data-ep][data-heard="0"] .choice-btn,[data-ep][data-heard="0"] [data-ep-late]{visibility:hidden}',
  '[data-ep] [data-ep-foot]{position:sticky;bottom:0;background:linear-gradient(rgba(255,255,255,0),#fff 14px);padding:16px 0 12px;margin-top:8px;z-index:3}',
  '@keyframes epPop{0%{transform:scale(0.4)}60%{transform:scale(1.25)}100%{transform:scale(1)}}@keyframes epUp{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}',
  '@media (prefers-reduced-motion:reduce){[data-ep] *{animation:none!important}}'].join('');
function DrillPlay({ pixel, onClick, attr }) {   // ▶ Play: the drills' small button; on an ear page the one big button, then a quiet Again
  const cx = React.useContext(EarPlayCx), set = cx && cx.setHeard, turn = cx ? cx.turn : 0;
  React.useLayoutEffect(() => { if (set) set(false); return () => { if (set) set(true); }; }, [turn]);
  if (!cx) return <button type="button" className={pixel ? 'pixel-btn' : 'ghost-btn'} style={{minHeight:44}} {...(attr || {})} onClick={onClick}>{t('▶ Play', '▶ 듣기')}</button>;
  return <button type="button" data-ep-play={cx.heard ? 'again' : 'first'} className={cx.heard ? 'ghost-btn' : 'primary-btn'} style={{...lwBtn,width:'auto',minWidth:160,minHeight:50,fontSize:16}} {...(attr || {})} onClick={() => { set(true); onClick(); }}>{cx.heard ? t('▶ Again', '▶ 다시 듣기') : t('▶ Play', '▶ 듣기')}</button>;
}
function EarPressFirst() { return React.useContext(EarPlayCx) ? null : t('Press ▶ first: the answers come after you hear it.', '먼저 ▶를 눌러요. 들은 다음에 답이 나와요.'); }
function EarScope({ turn, base, children }) {
  const [heard, setHeard] = useState(true), v = useMemo(() => ({ ...(base || {}), turn, heard, setHeard }), [base, turn, heard]);
  return <div data-ep="" data-heard={heard ? '1' : '0'}><style>{EAR_PLAY_CSS}</style><EarPlayCx.Provider value={v}>{children}</EarPlayCx.Provider></div>;
}
function EarDots({ marks, total, big }) {
  const z = big ? 34 : 18;
  return <div data-ear-dots={marks.map(m => (m ? '1' : '0')).join('')} role="img" aria-label={t(marks.filter(Boolean).length + ' right of ' + marks.length, marks.length + '개 중 ' + marks.filter(Boolean).length + '개 정답')} style={{display:'flex',gap:big ? 10 : 9,justifyContent:'center',alignItems:'center'}}>
    {Array.from({ length: total }, (_, j) => { const m = marks[j], now = j === marks.length;
      return <span key={j + (m == null ? 'o' : 'x')} style={{width:z,height:z,borderRadius:'50%',boxSizing:'border-box',display:'flex',alignItems:'center',justifyContent:'center',fontSize:big ? 19 : 11,fontWeight:900,lineHeight:1,color:'#fff',
        background:m ? 'var(--good)' : '#fff',border:(m == null ? (now ? '2.5px solid var(--navy)' : '2px solid var(--navy-line)') : m ? '2px solid var(--good)' : '2px solid var(--coral)'),
        ...(m === false ? {color:'var(--coral)'} : {}),animation:m == null ? 'none' : 'epPop 0.35s ease' + (big ? ' ' + j * 0.09 + 's both' : '')}}>{m == null ? '' : m ? '✓' : '✗'}</span>; })}
  </div>;
}
const LESSON_TOTAL = 10;
const GAME_LIVES = 3;
""")
rep("<button className={pixel ? 'pixel-btn' : 'ghost-btn'} style={{minHeight:44}} onClick={play}>{t('▶ Play', '▶ 듣기')}</button>", "<DrillPlay pixel={pixel} onClick={play}/>", s.count("<button className={pixel ? 'pixel-btn' : 'ghost-btn'} style={{minHeight:44}} onClick={play}>{t('▶ Play', '▶ 듣기')}</button>"))
rep("""<button type="button" data-which-play className="ghost-btn" style={{minHeight:44}} onClick={play}>{t('▶ Play', '▶ 듣기')}</button>""", "<DrillPlay attr={{ 'data-which-play': '' }} onClick={play}/>")
rep("""{t('Press ▶ first: the answers come after you hear it.', '먼저 ▶를 눌러요. 들은 다음에 답이 나와요.')}</div>""", "<EarPressFirst/></div>", s.count("{t('Press ▶ first: the answers come after you hear it.', '먼저 ▶를 눌러요. 들은 다음에 답이 나와요.')}</div>"))

# ── the engine: the same round, on the one page ──
rep("  const earCx = React.useContext(PbEarCx), ear = !!earCx && !isGame,", "  const epCx = React.useContext(EarPlayCx), ep = isGame ? null : epCx, [marks, setMarks] = useState([]), [turn, setTurn] = useState(0), heardQs = useRef([]);\n  const earCx = React.useContext(PbEarCx), ear = !!earCx && !isGame,")
rep("    setQ(gen(null)); setGiven(null); setAsked(0);", "    setMarks([]); setTurn(x => x + 1); heardQs.current = []; setPendingNext(null);\n    setQ(gen(null)); setGiven(null); setAsked(0);")
rep("    setGiven(null); setTimeLeft(lv.time); setPhase('ask');\n  }\n\n  function answer(ans) {", "    setTurn(x => x + 1); setGiven(null); setTimeLeft(lv.time); setPhase('ask');\n  }\n\n  function answer(ans) {")
rep("    setGiven({ ans, ok, timedOut });\n    setAsked(s.asked); setCorrect(s.correct);", "    setMarks(m => m.concat([ok])); heardQs.current.push({ q, ok });\n    setGiven({ ans, ok, timedOut });\n    setAsked(s.asked); setCorrect(s.correct);")
rep("  if (phase === 'over' && result) {\n", "  if (ep && ep.next && phase === 'over' && result) return <EarRoundEnd cx={ep} marks={marks} result={result} qs={heardQs.current} onAgain={start}/>;\n  if (phase === 'over' && result) {\n")
rep("  const feedback = phase === 'feedback' && given;\n  return (\n", """  const feedback = phase === 'feedback' && given;
  if (ep && ep.next) return (
    <EarScope turn={turn} base={ep}>
      <EarTop cx={ep}><EarDots marks={marks} total={TOTAL}/></EarTop>
      <div data-ep-q={turn} style={{minHeight:'min(46vh, 380px)'}}>
        <Q q={q} level={lv} given={given} locked={phase !== 'ask'} onAnswer={answer} pixel={false} stats={{ correct, asked, streak }} />
      </div>
      {pendingNext && <div data-ep-foot={given && given.ok ? 'ok' : 'no'}>
        <div style={{textAlign:'center',margin:'0 0 8px',minHeight:22}}>{feedback && <DrillFeedback given={given} isGame={false} drill={drill} q={q}/>}</div>
        <button className="primary-btn" style={{minHeight:56,fontSize:18}} onClick={goNext}>{marks.length >= TOTAL ? t('See how you did →', '결과 보기 →') : t('Next →', '다음 →')}</button>
      </div>}
    </EarScope>
  );
  return (
""")

# ── the page of one step, its top line, its end, the reward ──
rep("// a list of steps, each opening its drill in place:", """function EarTop({ cx, children }) {
  return <div data-ep-top="" style={{display:'grid',gridTemplateColumns:'48px 1fr 48px',alignItems:'center',margin:'0 0 22px'}}>
    <button type="button" data-ep-back="" aria-label={t('Back to the steps', '단계 목록으로')} onClick={cx.back} style={{width:48,height:48,borderRadius:'50%',border:'1.5px solid var(--navy-line)',background:'#fff',color:'var(--navy)',fontSize:20,fontWeight:900,cursor:'pointer',font:'inherit',padding:0}}>←</button>
    <div>{children}<div data-ep-cap="" style={{textAlign:'center',fontSize:12.5,fontWeight:700,color:'var(--muted)',marginTop:7}}>{cx.cap}</div></div><span/>
  </div>;
}
// after five questions: how it went, one big button, one quiet one
function EarRoundEnd({ cx, marks, result, qs, onAgain }) {
  const n = marks.filter(Boolean).length, pass = n >= EAR_ROUND - 1, nx = useMemo(() => cx.next(pass), []), Rw = pass ? cx.reward : null;
  useEffect(() => { try { window.scrollTo(0, 0); } catch (e) {} earSend('ear_round', { step: cx.key, right: n }); }, []);
  const go = () => { stopClicks(); nx.go(); }, again = () => { stopClicks(); onAgain(); };
  const big = { width:'100%', minHeight:58, fontSize:18, lineHeight:1.25, padding:'10px 16px' }, quiet = { display:'block', margin:'10px auto 0', minHeight:46, padding:'8px 20px', fontSize:15 };
  return <div data-ep="" data-ear-end={pass ? 'pass' : 'again'} style={{maxWidth:460,margin:'0 auto'}}><style>{EAR_PLAY_CSS}</style>
    <EarTop cx={cx}/>
    <EarDots marks={marks} total={EAR_ROUND} big/>
    <div style={{textAlign:'center',margin:'18px 0 22px'}}>
      <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:34,fontWeight:900,color:'var(--navy)',lineHeight:1.15}}>{n === EAR_ROUND ? t('All five!', '다섯 개 모두!') : pass ? t('Four of five!', '다섯 중 네 개!') : t(n + ' of 5', '5개 중 ' + n + '개')}</div>
      <div style={{fontSize:16,fontWeight:600,color:pass ? 'var(--good)' : '#4a4d86',marginTop:7}}>{pass ? t('This step is done.', '이 단계를 마쳤어요.') : t('Four right finishes this step.', '네 개를 맞히면 이 단계를 마쳐요.')}</div>
      {result.unsaved && <div style={{fontSize:12,color:'var(--muted)',marginTop:8}}>{t('(This browser isn’t saving records.)', '(이 브라우저는 기록을 저장하지 않아요.)')}</div>}
    </div>
    {Rw && <Rw qs={qs}/>}
    {pass ? <><button type="button" className="primary-btn" data-ep-next="" style={big} onClick={go}>{nx.label}</button>
      <button type="button" className="ghost-btn" data-ep-again="" style={quiet} onClick={again}>{t('Go again', '다시 하기')}</button></>
      : <><button type="button" className="primary-btn" data-ep-again="" style={big} onClick={again}>{t('Go again', '다시 하기')}</button>
      <button type="button" className="ghost-btn" data-ep-next="" style={quiet} onClick={go}>{nx.label}</button></>}
  </div>;
}
// The reward, on one step first (her 20:03 "ONE step first for my look"): a rhythm the child has just heard comes back as a tune.
// Our own few bars: the rhythm three times over C, G7, then F and G, then home to C; bass on 1 and 3, chord on 2 and 4.
const ERW_BPM = 116, ERW_MEL = [[4, 5, 7, 9, 7, 5, 4, 2], [2, 4, 5, 7, 5, 4, 2, -1], [9, 11, 12, 9, 11, 9, 7, 5]];   // a pitch for each half beat of a bar
const ERW_BACK = [[[-24, [-12, -8, -5]], [-17, [-12, -8, -5]]], [[-17, [-13, -10, -7]], [-22, [-13, -10, -7]]], [[-19, [-12, -7, -3]], [-17, [-13, -10, -5]]]];
function erwTune(cells) {   // [beat, length, pitch, which sound of the rhythm]
  const out = []; [0, 1, 2].forEach(b => { let k = 0; cells.forEach((c, i) => { if (c === 'w') out.push([b * 4 + i, lsHold(cells, i), ERW_MEL[b][i * 2], k++]); else if (c === 'r') [0, 1].forEach(h => out.push([b * 4 + i + h / 2, 0.5, ERW_MEL[b][i * 2 + h], k++])); }); });
  return out.concat([[12, 2, 4, -1], [14, 2, 0, -1]]);
}
const erwEvents = (cells) => erwTune(cells).map(([at, len, p]) => ({ at, len, keys: [p], vol: 0.2 })).concat(
  ERW_BACK.flatMap((bar, b) => bar.flatMap(([bs, ch], h) => [{ at: b * 4 + h * 2, len: 1.8, keys: [bs], vol: 0.09 }, { at: b * 4 + h * 2 + 1, len: 0.8, keys: ch, vol: 0.045 }])),
  [{ at: 12, len: 4, keys: [-24], vol: 0.1 }, { at: 13, len: 3, keys: [-12, -8, -5], vol: 0.045 }]);
function EarRewardRhythm({ qs }) {
  const T = useSpTimers(), [on, setOn] = useState(false), [lit, setLit] = useState(-1);
  const cells = useMemo(() => { const n = (c) => c.reduce((a, x) => a + (x === 'r' ? 2 : x === 'w' ? 1 : 0), 0), ok = qs.filter(x => x.ok && x.q.a).map(x => x.q.a); return ok.sort((a, b) => n(b) - n(a))[0] || null; }, []);
  const play = () => { if (!cells) return; T.clear(); const r = spPlay(erwEvents(cells), ERW_BPM); if (!r) return; setOn(true); setLit(-1);
    erwTune(cells).forEach(([at, , , k]) => T.at(r.ms(at), () => setLit(k))); T.at(r.end + 100, () => { setOn(false); setLit(-1); }); };
  useEffect(() => { const x = setTimeout(play, 1100); return () => clearTimeout(x); }, []);
  if (!cells) return null;
  let k = 0; const w = 100 / 4;   // the rhythm as four beats: a sound lights as it is played
  return <button type="button" data-ear-reward={on ? 'on' : 'off'} onClick={play} style={{display:'block',width:'100%',boxSizing:'border-box',font:'inherit',color:'var(--navy)',cursor:'pointer',border:'2px solid var(--navy-line)',borderRadius:18,background:'#fff',padding:'14px 16px 16px',margin:'0 0 18px',animation:'epUp 0.4s ease 0.6s both'}}>
    <span style={{display:'block',fontSize:16,fontWeight:900}}>{t('A rhythm you heard, now a tune', '방금 들은 리듬이 선율이 됐어요')}</span>
    <span style={{position:'relative',display:'block',height:30,margin:'14px 0 12px'}}>{cells.map((c, i) => { if (c === '-') return null; const sp = c === 'r' ? [0, 0.5] : [0];
      return sp.map(h => { const j = k++, len = c === 'r' ? 0.5 : lsHold(cells, i), hot = lit === j; return <span key={i + '-' + h} style={{position:'absolute',left:'calc(' + (i + h) * w + '% + 2px)',width:'calc(' + len * w + '% - 4px)',top:0,height:30,borderRadius:10,background:hot ? 'var(--coral)' : '#e3e3ef',transform:hot ? 'translateY(-4px)' : 'none',transition:'transform 0.12s, background 0.12s'}}/>; }); })}</span>
    <span style={{display:'block',fontSize:14,fontWeight:800,color:'var(--muted)'}}>{on ? '♪' : t('▶ Hear it again', '▶ 다시 듣기')}</span>
  </button>;
}
const EAR_REWARD = { 'ear-prep:2': EarRewardRhythm };
// one step on its own page
function EarStepPage({ s, cap, back, next }) {
  const nxRef = useRef(next); nxRef.current = next;
  const cx = useMemo(() => ({ key: s.d + ':' + s.n, cap, back, next: (pass) => nxRef.current(pass), reward: EAR_REWARD[s.d + ':' + s.n] || null }), [s.d, s.n, cap]);
  useEffect(() => { try { window.scrollTo(0, 0); } catch (e) {} }, [s.d, s.n]);
  return <div data-step-open={s.d + ':' + s.n} style={{maxWidth:560,margin:'0 auto'}}><EarPlayCx.Provider value={cx}><EarLean><ConceptView key={cx.key} concept={s.conc} tab="drill" level={s.n} mode="lesson" locked={true} drillOnly={true} onChange={() => {}}/></EarLean></EarPlayCx.Provider></div>;
}
// The phone's Back button: one page back inside ear training. One history entry stands for "not on the home".
const EarNav = { play: null, inner: null, grade: null };
const earNavTop = () => EarNav.play || EarNav.inner || EarNav.grade;
function useEarNav(slot, on, fn) { const f = useRef(fn); f.current = fn; useEffect(() => { if (!on) return; const g = () => f.current(); EarNav[slot] = g; try { window.dispatchEvent(new Event('ear-nav')); } catch (e) {} return () => { if (EarNav[slot] === g) EarNav[slot] = null; try { window.dispatchEvent(new Event('ear-nav')); } catch (e) {} }; }, [slot, on]); }
function useEarHistory() {
  useEffect(() => { let pushed = false, skip = false, tm = null; try { history.scrollRestoration = 'manual'; } catch (e) {}
    const settle = () => { clearTimeout(tm); tm = setTimeout(() => { const deep = !!earNavTop(); try { if (deep && !pushed) { history.pushState({ ear: 1 }, ''); pushed = true; } else if (!deep && pushed) { pushed = false; skip = true; history.back(); } } catch (e) {} }, 60); };
    const pop = () => { if (skip) { skip = false; return; } if (!pushed) return; pushed = false; const f = earNavTop(); if (f) f(); settle(); };
    window.addEventListener('popstate', pop); window.addEventListener('ear-nav', settle); settle();
    return () => { clearTimeout(tm); window.removeEventListener('popstate', pop); window.removeEventListener('ear-nav', settle); }; }, []);
}
// a list of steps, each opening its drill in place:""")

# ── the list: a step opens its own page ──
rep("function EarStepList({ id, steps, c0 = 0, fromCheck, openNext, examLast, onDone, doneLabel }) {", "function EarStepList({ id, steps, c0 = 0, fromCheck, openNext, examLast, onDone, doneLabel, capName, after, onPlaying }) {")
a = s.index("  useEffect(() => { if (open == null || !steps[open]) return; const go = (again) => {")
b = s.index("  const best = steps.map(s => earBest(s.d, s.n)), next = steps.findIndex(", a)
s = s[:a] + """  const playing = open != null && !!steps[open] && !shut(steps[open]);
  useEffect(() => { if (onPlaying) onPlaying(playing); return () => { if (onPlaying) onPlaying(false); }; }, [playing]);
  useEarNav('play', playing, () => setOpen(null));
""" + s[b:]
rep("  return <div data-skill-ladder={id} data-check-start={c0}>\n    <div style={{fontSize:13.5", """  if (playing) { const j = open, st = steps[j];
    const nextOf = () => { if (j < lastJ && !shut(steps[j + 1])) return { label: t('Next: step ' + (j + 2) + ' ›', '다음: ' + (j + 2) + '단계 ›'), go: () => setOpen(j + 1) };
      const x = onDone ? { label: doneLabel, go: onDone } : after ? after() : null; return x || { label: t('All the steps ›', '단계 목록 ›'), go: () => setOpen(null) }; };
    return <EarStepPage key={st.d + ':' + st.n} s={st} cap={(capName ? capName + ' · ' : '') + t('step ' + (j + 1) + ' of ' + steps.length, steps.length + '단계 중 ' + (j + 1))} back={() => { stopClicks(); setOpen(null); }} next={nextOf}/>; }
  return <div data-skill-ladder={id} data-check-start={c0}>
    <div style={{fontSize:13.5""")
a = s.index("        {on && !no && <div style={{margin:'2px 0 12px'}} data-step-open={key}>"); b = s.index("      </React.Fragment>; })}\n  </div>;\n}\nfunction SkillLadder(", a)
s = s[:a] + s[b:]
rep("function SkillLadder({ skill, ear, openNext }) {", "function SkillLadder({ skill, ear, openNext, after, onPlaying }) {")
rep("fromCheck={!!ear} openNext={openNext}/>;", "fromCheck={!!ear} openNext={openNext} capName={t(skill.en, skill.ko)} after={after} onPlaying={onPlaying}/>;")

# ── a grade's test: straight to its next step; Back shows the steps ──
rep("  const full = React.useContext(EarAccessCx), [soon, setSoon] = useState(false);\n  const [open, setOpen]", "  const full = React.useContext(EarAccessCx), [soon, setSoon] = useState(false), [pl, setPl] = useState(false);\n  const [open, setOpen]")
rep("  if (mock) return <div data-ear-grade-page={g} data-ear-grade-mode=\"mock\">", "  useEarNav('inner', open != null || mock, () => { setOpen(null); setMock(false); });\n  if (mock) return <div data-ear-grade-page={g} data-ear-grade-mode=\"mock\">")
rep("""      {back('← ' + gn, () => setOpen(null))}
      {cap(gn + ' · '""", """      {!pl && <>{back('← ' + gn, () => setOpen(null))}
      {cap(gn + ' · '""")
rep("{t(T.x.exam, T.x.examko)}</div>\n      <EarStepList", "{t(T.x.exam, T.x.examko)}</div></>}\n      <EarStepList")
rep("openNext examLast onDone={() => setOpen(null)} doneLabel={'← ' + gn}/>", "openNext examLast onDone={() => setOpen(null)} doneLabel={t(gn + ' tests ›', gn + ' 시험 ›')} capName={gn} onPlaying={setPl}/>")

# ── the home: Rhythm reading on its own page; the page without the site header while a step is open ──
rep("  const [sk, setSk] = useState(null), [skNext, setSkNext] = useState(false), [mode,", "  const [pl, setPl] = useState(false);\n  const [sk, setSk] = useState(null), [skNext, setSkNext] = useState(false), [mode,")
rep("  const S = sk && EAR_SKILLS.find(x => x.id === sk);\n", """  const S = sk && EAR_SKILLS.find(x => x.id === sk);
  useEarNav('inner', !!sk || mode !== 'home', () => { if (sk) setSk(null); else setMode('home'); });
""")
a = s.index("  // the next step: the first skill with a step not yet at 8 of 10 (from the ear check's start, if there is one)\n"); b = s.index("  const byGrade = EAR_GRADES.map(earGradeTests), nSteps", a); nxsrc = s[a:b]; s = s[:a] + s[b:]
assert nxsrc.count("const nx = (() => {") == 1 and nxsrc.rstrip().endswith("return best; })();")
nxfn = nxsrc.replace("const nx = (() => {", "const nextStep = (not) => {").replace("EAR_SKILLS.forEach((x, k) => { const st", "EAR_SKILLS.forEach((x, k) => { if (x.id === not) return; const st")
assert "x.id === not" in nxfn
nxfn = nxfn.rstrip()[:-len("})();")] + "};\n"
rep("  const top = (el) => { try { window.scrollTo(0, 0); } catch (e) {} return el; };\n", nxfn + "  const top = (el) => { try { window.scrollTo(0, 0); } catch (e) {} return el; }, open = (id, next) => { setSkNext(!!next); setSk(id); top(); };\n  const after = () => { const x = nextStep(sk); return x ? { label: t('Next: ' + x.x.en + ' ›', '다음: ' + x.x.ko + ' ›'), go: () => open(x.x.id, true) } : { label: t('Ear training ›', '청음 ›'), go: () => { setSk(null); top(); } }; };\n")
rep("  const open = (id, next) => { setSkNext(!!next); setSk(id); top(); };\n", "")
rep("  const byGrade = EAR_GRADES.map(earGradeTests), nSteps", "  const nx = nextStep(), byGrade = EAR_GRADES.map(earGradeTests), nSteps")
rep("""  if (S) return <div data-ear-skill={S.id}>
    <button""", """  if (S) return <div data-ear-skill={S.id}>
    {!pl && <><button""")
a = s.index("    {S.id === 'rhythm' && <div data-rr-start>"); b = s.index("    <SkillLadder skill={S} ear={ear} openNext={skNext}/>", a); s = s[:a] + "    </>}\n" + s[b:]
rep("    <SkillLadder skill={S} ear={ear} openNext={skNext}/>", "    <SkillLadder key={S.id} skill={S} ear={ear} openNext={skNext} after={after} onPlaying={setPl}/>")
rep("  if (mode === 'play') return <div data-ear-play-page>", """  if (mode === 'read') return <div data-rr-start>
    <button type="button" className="ghost-btn" style={{margin:'0 0 8px'}} onClick={() => setMode('home')}>{t('← Ear training', '← 청음')}</button>
    <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:22,fontWeight:900,color:'var(--navy)',margin:'0 0 2px'}}>{t('Rhythm reading', '리듬 읽기')}</div>
    <div style={{fontSize:14,color:'var(--muted)',margin:'0 0 10px'}}>{t('Read the notes, then tap them.', '음표를 읽고, 그다음 쳐요.')}</div>
    <RhythmRead/>
  </div>;
  if (mode === 'play') return <div data-ear-play-page>""")
rep("data-ear-read onClick={() => open('rhythm', false)}", "data-ear-read onClick={() => { setMode('read'); top(); }}")
rep("  const [g, setG] = useState(cfg.grade || null), [inner, setInner] = useState(false);\n", "  const [g, setG] = useState(cfg.grade || null), [inner, setInner] = useState(false), [focus, setFocus] = useState(false);\n  useEarHistory(); useEarNav('grade', !!g && !cfg.grade, () => setG(null));\n  useEffect(() => { const f = () => setFocus(!!EarNav.play); window.addEventListener('ear-nav', f); return () => window.removeEventListener('ear-nav', f); }, []);\n")
rep("    <header data-ear-sign style={{display:'flex',", "    <header data-ear-sign style={{display:focus ? 'none' : 'flex',")

# the explanation's button sits in the top line, and the name of the student is on the home only
rep("""  const [open, setOpen] = useState(false);
  return <div data-ear-lean={open ? 'open' : '1'}>""", """  const [open, setOpen] = useState(false), ep = React.useContext(EarPlayCx), top = !!(ep && ep.next);
  return <div data-ear-lean={open ? 'open' : '1'} style={{position:'relative'}}>""")
rep("""<div style={{display:'flex',justifyContent:'flex-end',margin:'0 0 4px'}}>
      <button type="button" data-ear-how onClick={() => setOpen(o => !o)} style={{border:'none',background:'none',padding:'4px 2px',font:'inherit',fontSize:13,fontWeight:800,color:'var(--muted)',cursor:'pointer'}}>{open ?""", """<div style={top ? {position:'absolute',right:0,top:0,zIndex:4} : {display:'flex',justifyContent:'flex-end',margin:'0 0 4px'}}>
      <button type="button" data-ear-how aria-label={t('How it works', '설명')} onClick={() => setOpen(o => !o)} style={{border:'none',background:'none',padding:'4px 2px',font:'inherit',fontSize:13,fontWeight:800,color:'var(--muted)',cursor:'pointer',...(top ? {width:48,height:48,fontSize:22} : {})}}>{top ? (open ? '✕' : 'ⓘ') : open ?""")
rep("    {sl && sl.link && sl.link.name ? <div", "    {!focus && sl && sl.link && sl.link.name ? <div")

# ── the ear check: the same page ──

# ── the home: the one thing to do comes first, the numbers after the cards; no TRY IT tag on the two game pages ──
a = s.index("    <div data-ear-strip="); b = s.index("    {nx ? <div data-ear-next=", a); strip = s[a:b]; s = s[:a] + s[b:]
rep("    {H('Skills', '기술')}\n", strip.replace("margin:'0 0 14px',overflow", "margin:'22px 0 0',overflow") + "    {H('Skills', '기술')}\n")
rep("  return <div data-ear-home=\"3\">", "  return <div data-ear-home=\"4\">")
rep("    <RhythmRead/>\n  </div>;\n  if (mode === 'play')", "    <style>{'[data-rr-start] .try-box::before,[data-ear-play-page] .try-box::before{display:none}'}</style>\n    <RhythmRead/>\n  </div>;\n  if (mode === 'play')")
rep("    <PlayMusic/>\n  </div>;", "    <style>{'[data-ear-play-page] .try-box::before{display:none}'}</style>\n    <PlayMusic/>\n  </div>;")
rep("const vis = q.kind === 'rhythm' ? <div style={{", "const vis = q.kind === 'rhythm' ? <div data-ep-late=\"\" style={{")
rep(": q.kind === 'tune' ? <div style={{display:'flex',justifyContent:'center',gap:14", ": q.kind === 'tune' ? <div data-ep-late=\"\" style={{display:'flex',justifyContent:'center',gap:14")

a = s.index("  return <div data-ear-check={cur.sk.id} data-ear-check-step={step.d + ':' + step.n}>\n"); b = s.index("function EarCheckResult(", a)
s = s[:a] + """  useEarNav('play', true, onCancel);
  return <div data-ear-check={cur.sk.id} data-ear-check-step={step.d + ':' + step.n} style={{maxWidth:560,margin:'0 auto'}}>
    <EarTop cx={{ back: onCancel, cap: t('Ear check · ' + (si + 1) + ' of ' + total, '청음 진단 · ' + total + '개 중 ' + (si + 1)) }}>
      <div style={{height:8,borderRadius:4,background:'var(--navy-line)',overflow:'hidden',margin:'6px 14px 3px'}}><div style={{height:'100%',width:Math.round((si + (given ? 1 : 0)) / total * 100) + '%',background:'var(--navy)',transition:'width 0.3s'}}/></div></EarTop>
    <EarScope turn={asked + (given ? 0 : 1)}>
      <div style={{minHeight:'min(46vh, 380px)'}}><EarLean><Q key={q.uid || q.key || String(asked)} q={q} level={step.lv} given={given} locked={!!given} onAnswer={answer}/></EarLean></div>
      <div data-ep-foot="">{given ? <button type="button" className="primary-btn" style={{minHeight:56,fontSize:18}} data-ear-check-next onClick={nextQ}>{si + 1 >= total ? t('See your result →', '결과 보기 →') : t('Next →', '다음 →')}</button>
        : <button type="button" className="ghost-btn" style={{display:'block',margin:'0 auto',minHeight:48,padding:'8px 20px'}} data-ear-check-dunno onClick={() => answer(null)}>{t("I don't know", '모르겠어요')}</button>}</div>
    </EarScope>
  </div>;
}
""" + s[b:]

# ── questions said in one breath ──
rep("m234: t('Listen for the strong beat. How many beats in each bar: two, three or four?', '센박을 들어요. 마디마다 몇 박: 두 박, 세 박, 네 박?')", "m234: t('How many beats in each bar?', '마디마다 몇 박일까요?')")
rep("tempo: t('Listen to the speed. Does it get faster, get slower, or stay the same?', '빠르기를 들어요. 빨라질까, 느려질까, 그대로일까?')", "tempo: t('Faster, slower, or the same?', '빨라질까, 느려질까, 그대로일까?')")
rep("flast: t('Five notes. Is the last note higher or lower than the first? Sing the first one, keep it, and compare.', '다섯 음. 마지막 음이 첫 음보다 높을까, 낮을까? 첫 음을 불러 기억하고 비교해요.')", "flast: t('Is the last note higher or lower than the first?', '마지막 음이 첫 음보다 높을까요, 낮을까요?')")
rep("mmaj: t('A short tune and its chord. Major (bright) or minor (darker)? Listen to the third note.', '짧은 선율과 화음. 장조(밝게)일까, 단조(어둡게)일까? 셋째 음을 들어요.')", "mmaj: t('Major (bright) or minor (darker)?', '장조(밝게)일까요, 단조(어둡게)일까요?')")
rep("fin: t('Four chords. Does the music end at home, finished, or does it stop in the air?', '화음 네 개. 집에서 끝났을까, 아니면 공중에서 멈췄을까?')", "fin: t('Does the music sound finished?', '음악이 끝난 것처럼 들리나요?')")
rep("pimp: t('Four chords. Perfect cadence: V then I, finished. Imperfect: it ends on V, not finished.', '화음 네 개. 완전 종지: V 다음 I, 끝났어요. 불완전 종지: V에서 끝나요, 안 끝났어요.')", "pimp: t('Perfect (finished) or imperfect (not finished)?', '완전 종지(끝났어요)일까요, 불완전 종지(안 끝났어요)일까요?')")
rep("t('The keynote, then a note of its major scale: name the interval.', '으뜸음, 그다음 그 장음계의 음: 음정 이름은?')", "t('Which interval above the keynote?', '으뜸음 위로 몇 도일까요?')", 2)
rep("t('The keynote, then a note of its scale. Sing up the scale from ' + l4Deg(0) + ' to that note: which one is it?', '으뜸음, 그다음 그 음계의 음. 1부터 그 음까지 음계를 올라가며 불러요: 몇 번째 음?')", "t('Sing up from ' + l4Deg(0) + ' to the second note. Which one is it?', '1부터 두 번째 음까지 올라가며 불러요. 몇 번째 음일까요?')")
rep("t('The keynote, then a note of its scale. Sing up to it, then name the interval.', '으뜸음, 그다음 그 음계의 음. 올라가며 불러 보고 음정 이름을 말해요.')", "t('Sing up to the second note. Which interval is it?', '두 번째 음까지 올라가며 불러요. 어떤 음정일까요?')")
rep("title = t('The keynote, then a note: the 2nd, 3rd, 4th or 5th?', '으뜸음, 그다음 음: 2도, 3도, 4도, 5도?');", "title = t('How far above the keynote?', '으뜸음 위로 몇 도일까요?');")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p51 applied to', F)
