#!/usr/bin/env python3
"""p64: Today. The app decides what to practise; nobody has to choose (her 26 Dec 2026 20:46 "심플하게 쓸 수 있되 필요한 것 다 들어가야해
체계적으로", 20:47 "내가 선택하는게 아니라 너가 판단해서 어떤걸 보완해야할지 알아서 도와야해 그렇게 될 수 있게 시스템을"). On p63.
Three rounds a day, chosen from the records every step already keeps (date and score of its last 20 rounds):
  fix   a step whose last round was under 4 of 5. Two misses in a row, or 2 of 5 or fewer: the step before it comes first
  due   a step passed 3, 7, 21, then 60 days ago (longer each time it is passed on another day): still there?
  new   the lowest-grade next step, a skill the ear check found hard first; the child's exam grade before what lies beyond it
  sure  what the check took as known after one right answer: asked once more
  Round 1 looks for fix, due, new; round 2 new first (not while two or more wait to be fixed); round 3 due first; never the same step twice a day, another skill where it can.
The choice is made again after every round. With no record at all, Start is the ear check. The reason is said in one line on each."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'function earPick(' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
ENGINE = r"""// ─── Today: what to practise, decided here (p64) ───
const EAR_DAY = 864e5, EAR_GAP = [3, 7, 21, 60], EAR_TODAY = 3;
const earKey = (q) => q.d + ':' + q.n, earSameDay = (a, b) => new Date(a).toDateString() === new Date(b).toDateString();
function earHist(q) { const r = getRecord(q.d, q.n, 'lesson'); if (!r) return []; return Array.isArray(r.history) && r.history.length ? r.history : [{ at: +r.lastAt || 0, score: r.best || 0 }]; }
// the steps played today, in the order they were first played, with today's best round
function earDoneToday(now) {
  const out = []; EAR_SKILLS.forEach(x => earSteps(x).forEach((q, j, st) => { const h = earHist(q).filter(e => earSameDay(e.at, now)); if (h.length) out.push({ x, j, q, n: st.length, at: h[0].at, score: Math.max(...h.map(e => e.score)) }); }));
  return out.sort((a, b) => a.at - b.at);
}
function earPick({ full, ear, exam, used, now }) {
  const fix = [], due = [], neu = [], old = [], has = (q) => used.some(u => earKey(u.q) === earKey(q)), ex = EAR_GRADES.indexOf(exam);
  EAR_SKILLS.forEach((x, k) => { const st = earSteps(x), n = st.length, s0 = full && ear && ear.start && ear.start[x.id] != null ? ear.start[x.id] : 0, hard = !!(ear && ear.start && ear.start[x.id] === 0);
    st.forEach((q, j) => { if (!full && j > 0) return; const h = earHist(q); if (!h.length || has(q)) return; const last = h[h.length - 1];
      if (last.score < 8) { const before = h[h.length - 2], stuck = last.score <= 4 || (before && before.score < 8), b = stuck && j > 0 ? st[j - 1] : null, bh = b ? earHist(b) : [];
        if (b && !has(b) && !(bh.length && bh[bh.length - 1].at > last.at)) fix.push({ x, j: j - 1, q: b, n, why: 'back', w: last.at }); else fix.push({ x, j, q, n, why: 'fix', w: last.at }); return; }
      const days = []; for (let i = h.length - 1; i >= 0 && h[i].score >= 8; i--) if (!days.some(d => earSameDay(d, h[i].at))) days.push(h[i].at);
      const gap = EAR_GAP[Math.min(days.length, EAR_GAP.length) - 1], ago = (now - last.at) / EAR_DAY;
      if (ago >= gap - 0.5) due.push({ x, j, q, n, why: 'due', days: Math.max(1, Math.round(ago)), w: -ago / gap }); else old.push({ x, j, q, n, why: 'old', w: last.at }); });
    // what the check took as known after one right answer is asked once more, from the next day on
    const v = st[s0 - 1], ago0 = ear ? (now - ear.at) / EAR_DAY : 0; if (v && ago0 >= 0.5 && !has(v) && !st.slice(s0 - 1).some(q => earHist(q).length)) due.push({ x, j: s0 - 1, q: v, n, why: 'sure', w: -0.6 - ago0 / 7 });
    const j = st.findIndex((q, i) => i >= s0 && !(earBest(q.d, q.n) >= 8)); if (j < 0 || (!full && j > 0) || has(st[j]) || earHist(st[j]).length) return;
    const r = EAR_GRADES.indexOf(st[j].stage), rank = r < 0 ? 99 : r; neu.push({ x, j, q: st[j], n, why: hard && j === 0 ? 'hard' : 'new', w: rank * 100 + (ex >= 0 && rank > ex ? 5000 : 0) - (hard && j < 2 ? 3000 : 0) + (earDoes(st[j]) ? 50 : 0) + k }); });
  [fix, due, neu, old].forEach(l => l.sort((a, b) => a.w - b.w));
  const order = used.length % 3 === 0 ? [fix, due, neu, old] : used.length % 3 === 1 ? (fix.length > 1 ? [fix, neu, due, old] : [neu, fix, due, old]) : [due, fix, neu, old], fresh = (c) => !used.some(u => u.x.id === c.x.id);
  for (const l of order.slice(0, 3)) { const c = l.find(fresh); if (c) return c; }
  for (const l of order) if (l.length) return l.find(fresh) || l[0];
  return null;
}
// today's three: what is done, then what would come next
function earPlan(o) {
  const done = earDoneToday(o.now), used = done.slice(), next = []; while (used.length < EAR_TODAY) { const c = earPick({ ...o, used }); if (!c) break; next.push(c); used.push(c); }
  return { done, next };
}
const earWhy = (c) => c.why === 'fix' ? t('You missed it last time', '지난번에 틀렸어요') : c.why === 'back' ? t('One step back first, then the hard one', '한 단계 쉬운 것부터') : c.why === 'due' ? t(c.days === 1 ? 'You knew it yesterday. Still there?' : 'You knew it ' + c.days + ' days ago. Still there?', c.days + '일 전에 알았어요. 아직 기억나요?')
  : c.why === 'sure' ? t('Right in the ear check. Once more, to be sure', '진단에서 맞혔어요. 한 번 더 확인') : c.why === 'hard' ? t('The ear check found this one hard', '진단에서 어려웠어요') : c.why === 'old' ? t('Keep it fresh', '잊지 않게 한 번 더') : t(c.j ? 'New: the next step' : 'New', c.j ? '새로운 단계' : '새로워요');
// the three rounds as a list: a tick when done, the reason when not
function EarTodayList({ plan }) {
  const row = (c, k, done) => <div key={earKey(c.q)} data-today-row={earKey(c.q)} data-why={done ? 'done' : c.why} style={{display:'grid',gridTemplateColumns:'30px minmax(0, 1fr) auto',gap:11,alignItems:'center',padding:'9px 0',borderTop:k ? '1px solid var(--navy-line)' : 'none'}}>
    <span style={{width:28,height:28,boxSizing:'border-box',borderRadius:'50%',display:'flex',alignItems:'center',justifyContent:'center',fontSize:14,fontWeight:900,border:'1.5px solid var(--navy)',background:done ? 'var(--navy)' : '#fff',color:done ? '#fff' : 'var(--navy)'}}>{done && c.score >= 8 ? '✓' : k + 1}</span>
    <span><span style={{display:'block',fontSize:17,fontWeight:900,color:'var(--navy)',lineHeight:1.25}}>{t(c.x.en, c.x.ko)}</span><span style={{display:'block',fontSize:14,fontWeight:600,color:'var(--muted)',lineHeight:1.35}}>{done ? c.q.name : earWhy(c)}</span></span>
    {done ? <span style={{fontSize:15,fontWeight:900,color:c.score >= 8 ? 'var(--good)' : 'var(--navy)'}}>{earOf5(c.score)}/5</span> : <span/>}</div>;
  return <div data-today-list={plan.done.length + '+' + plan.next.length}>{plan.done.slice(-EAR_TODAY).map((c, k) => row(c, k, true))}{plan.next.map((c, k) => row(c, plan.done.length + k, false))}</div>;
}
"""
i = s.index("function EarSkillsHome({ onGrade, onInner }) {"); s = s[:i] + ENGINE + s[i:]
# ── the home ──
rep("  const S = sk && EAR_SKILLS.find(x => x.id === sk);\n  useEarNav('inner', !!sk || mode !== 'home', () => { if (sk) setSk(null); else setMode('home'); });",
"""  const S = sk && EAR_SKILLS.find(x => x.id === sk);
  const [cur, setCur] = useState(null), pickArgs = () => ({ full, ear, exam: ex, now: Date.now() });
  const start = (c) => { setSk(null); setCur(c); setMode(c ? 'today' : 'home'); };
  const goToday = () => { const p = earPlan(pickArgs()); start(p.next[0] || earPick({ ...pickArgs(), used: p.done })); };
  useEarNav('play', mode === 'today' && !!cur, () => { stopClicks(); setMode('home'); });
  useEarNav('inner', !!sk || mode !== 'home', () => { if (sk) setSk(null); else setMode('home'); });""")
rep("  if (mode === 'read') return <div data-rr-start>", """  if (mode === 'today' && cur) { const p = earPlan(pickArgs()), seen = p.done.some(u => earKey(u.q) === earKey(cur.q)), no = p.done.length + (seen ? 0 : 1);
    const nextOf = () => { const q = earPlan(pickArgs()); return q.next.length ? { label: t('Next: ' + q.next[0].x.en + ' ›', '다음: ' + q.next[0].x.ko + ' ›'), go: () => start(q.next[0]) } : { label: t('See today ›', '오늘 결과 ›'), go: () => { setMode('done'); setCur(null); top(); } }; };
    return <EarStepPage key={earKey(cur.q)} s={cur.q} auto cap={(no <= EAR_TODAY ? t('Today ' + no + ' of ' + EAR_TODAY, '오늘 ' + EAR_TODAY + '개 중 ' + no) : t('One more', '하나 더')) + ' · ' + t(cur.x.en, cur.x.ko)} back={() => { stopClicks(); setMode('home'); }} next={nextOf}/>; }
  if (mode === 'done') { const p = earPlan(pickArgs()), tm = earPlan({ ...pickArgs(), now: Date.now() + EAR_DAY }).next[0], missed = p.done.filter(c => c.score < 8);
    return <div data-today-done={p.done.length} style={{maxWidth:460,margin:'0 auto'}}>
      <div style={{textAlign:'center',margin:'6px 0 14px'}}><div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:36,fontWeight:900,color:'var(--navy)',lineHeight:1.12}}>{t('Done for today', '오늘은 끝!')}</div>
        <div data-today-say="" style={{fontSize:16,fontWeight:600,color:'#4a4d86',lineHeight:1.45,marginTop:8,textWrap:'balance'}}>{missed.length > 2 ? t('All three will come back next time.', '세 가지 모두 다음에 다시 나와요.') : missed.length ? t(missed.map(c => c.x.en).join(' and ') + ' will come back next time.', missed.map(c => c.x.ko).join(', ') + '은(는) 다음에 다시 나와요.') : t('All of it right. Each one comes back in a few days, to see if it is still there.', '모두 맞혔어요. 며칠 뒤에 아직 기억나는지 다시 나와요.')}</div></div>
      <div style={{border:'1.5px solid var(--navy-line)',borderRadius:18,background:'#fff',padding:'6px 18px',margin:'0 0 16px'}}><EarTodayList plan={{ done: p.done, next: [] }}/></div>
      <button type="button" className="primary-btn" data-today-home="" style={{width:'100%',minHeight:56,fontSize:18}} onClick={() => { setMode('home'); top(); }}>{t('Finish', '마치기')}</button>
      <button type="button" className="ghost-btn" data-today-more="" style={{display:'block',margin:'10px auto 0',minHeight:46,padding:'8px 20px'}} onClick={goToday}>{t('One more round', '한 판 더')}</button>
    </div>; }
  if (mode === 'read') return <div data-rr-start>""")
# the Next card becomes Today
i = s.index("    {nx ? <div data-ear-next={nx.x.id + ':' + nx.j}"); j = s.index("    <div data-ear-exam style=", i)
s = s[:i] + r"""    {(() => { const p = earPlan(pickArgs()), first = !ear && !EAR_SKILLS.some(x => earSteps(x).some(q => earHist(q).length)), over = !p.next.length, T0 = ex ? earGradeTests(ex) : [], mockOn = full && T0.length > 0 && T0.every(earTestReady);
      const box = { border:'2px solid var(--navy)', borderRadius:18, background:'#fff', padding:'18px 18px 16px' }, tag = { fontSize:12, fontWeight:900, letterSpacing:'0.1em', textTransform:'uppercase', color:'var(--coral)' }, big = { fontFamily:"'Playfair Display', Georgia, serif", fontSize:26, fontWeight:900, color:'var(--navy)', lineHeight:1.15, margin:'4px 0 4px' };
      if (first) return <div data-ear-next="check" style={box}>
        <div style={tag}>{t('Start here', '여기서 시작')}</div><div style={big}>{t('Ear check', '청음 진단')}</div>
        <div style={{fontSize:16,color:'var(--navy)',fontWeight:600,lineHeight:1.45,margin:'0 0 14px'}}>{t('Nine questions, about 3 minutes. After that, each day’s practice is chosen for you.', '아홉 문제, 3분쯤. 그다음부터는 매일 연습할 것을 골라 드려요.')}</div>
        <button type="button" className="primary-btn" data-ear-check-start="" style={{width:'100%',minHeight:52,fontSize:17}} onClick={() => setMode('check')}>{t('▶ Start', '▶ 시작')}</button>
        <div style={{textAlign:'center'}}><button type="button" data-ear-next-go="" onClick={goToday} style={{border:'none',background:'none',font:'inherit',fontSize:15,fontWeight:800,color:'var(--navy)',minHeight:46,marginTop:6,padding:'8px 14px',cursor:'pointer',textDecoration:'underline',textUnderlineOffset:4}}>{t('Skip it, start from the beginning', '건너뛰고 처음부터')}</button></div></div>;
      return <div data-ear-next={over ? 'done' : earKey(p.next[0].q)} style={box}>
        <div style={tag}>{over ? t('Today ✓', '오늘 ✓') : t('Today', '오늘')}</div><div style={big}>{over ? t('Done for today', '오늘은 끝!') : p.done.length ? t((EAR_TODAY - p.done.length) + ' to go', EAR_TODAY - p.done.length + '개 남았어요') : t('Three short rounds', '짧게 세 판')}</div>
        <div style={{margin:'6px 0 12px'}}><EarTodayList plan={p}/></div>
        <button type="button" className={over ? 'ghost-btn' : 'primary-btn'} data-ear-next-go="" style={{width:'100%',minHeight:52,fontSize:17}} onClick={goToday}>{over ? t('One more round', '한 판 더') : p.done.length ? t('▶ Go on', '▶ 이어서') : t('▶ Start', '▶ 시작')}</button>
        {mockOn && <button type="button" className="ghost-btn" data-today-mock="" style={{width:'100%',minHeight:48,marginTop:10}} onClick={() => onGrade(ex)}>{t('You are ready for a ' + earGradeName(ex) + ' mock exam ›', earGradeName(ex) + ' 모의시험을 볼 준비가 됐어요 ›')}</button>}
        {ear ? <button type="button" className="ghost-btn" data-ear-check-see="" style={{marginTop:10,minHeight:46,padding:'6px 18px'}} onClick={() => { setMode('result'); top(); }}>{t('Your ear map ›', '나의 귀 지도 ›')}</button>
          : <button type="button" className="ghost-btn" data-ear-check-start="" style={{marginTop:10,minHeight:46,padding:'6px 18px'}} onClick={() => setMode('check')}>{t('Ear check, 3 minutes ›', '청음 진단, 3분 ›')}</button>}
      </div>; })()}
""" + s[j:]
rep("  const nx = nextStep(), byGrade = EAR_GRADES.map(earGradeTests);", "  const byGrade = EAR_GRADES.map(earGradeTests);")
# ── the round's end: the app goes on by itself; Go again is the quiet one ──
rep("function EarStepPage({ s, cap, back, next }) {", "function EarStepPage({ s, cap, back, next, auto }) {")
rep("const cx = useMemo(() => ({ key: s.d + ':' + s.n, cap, back,", "const cx = useMemo(() => ({ auto: !!auto, key: s.d + ':' + s.n, cap, back,")
rep("t('Four right finishes this step.', '네 개를 맞히면 이 단계를 마쳐요.')", "cx.auto ? t('It will come back next time.', '다음에 다시 나와요.') : t('Four right finishes this step.', '네 개를 맞히면 이 단계를 마쳐요.')")
rep("    {pass ? <><button type=\"button\" className=\"primary-btn\" data-ep-next=\"\"", "    {pass || cx.auto ? <><button type=\"button\" className=\"primary-btn\" data-ep-next=\"\"")
# ── the ear map: the same plan, one button ──
rep("function EarCheckResult({ ear, onGrade, onSkill, onStart, onAgain }) {", "function EarCheckResult({ ear, onGrade, onSkill, onStart, onAgain }) {   // p64: the two cards and their choice are gone; the plan is Today's")
i = s.index("  const rank = (x) => { const g = EAR_GRADES.indexOf((x.st[x.next] || {}).stage);"); j = s.index("  const fam = ['r', 't', 'h']", i); s = s[:i] + "  const plan = earPlan({ full, ear, exam: loadExam(), now: Date.now() });\n" + s[j:]
i = s.index("    {next.length > 0 && <><div style={{...head,margin:'0 2px 8px'}}>"); j = s.index("    <button type=\"button\" data-ear-result-all=\"\"", i)
s = s[:i] + r"""    <div data-ear-result-plan="" style={{border:'2px solid var(--navy)',borderRadius:18,background:'#fff',padding:'16px 18px',margin:'0 0 12px'}}>
      <div style={head}>{t('Your practice today', '오늘의 연습')}</div>
      <div style={{margin:'4px 0 12px'}}><EarTodayList plan={plan}/></div>
      <button type="button" className={plan.next.length ? 'primary-btn' : 'ghost-btn'} data-ear-result-go="" style={{width:'100%',minHeight:52,fontSize:17}} onClick={onStart}>{plan.next.length ? t('▶ Start', '▶ 시작') : t('One more round', '한 판 더')}</button>
      {plan.next[0] && <div data-ear-help="" style={{fontSize:14.5,fontWeight:600,color:'var(--muted)',lineHeight:1.4,margin:'10px 0 0',textAlign:'center',textWrap:'balance'}}>{t(plan.next[0].x.en + ': ' + EAR_ABOUT[plan.next[0].x.id][1][0], plan.next[0].x.ko + ': ' + EAR_ABOUT[plan.next[0].x.id][1][1])}</div>}
    </div>
""" + s[j:]
rep("onStart={(id) => open(id, true)} onAgain=", "onStart={goToday} onAgain=")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p64 applied to', F)
