# p38 (her 23 Dec 19:38, part 2): the grade page and the home.
# (1) A grade's page (was the old room: paragraphs, and only Grade 4 had steps): how many tests are ready, each test with the
#     small steps up to it (dots), one tap opens the test with its steps, the mock exam, "On the day" folded. For every grade.
# (2) The home: three numbers counted from the data (steps, exam tests, mock exams); the exam grades right under Next;
#     Next goes by level across the ladders (it used to finish one whole ladder first).
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(P, encoding='utf-8').read()
def once(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('count %d (want %d) for %r' % (c, n, a[:100]))
    s = s.replace(a, b)
if 'function EarGrade(' in s: sys.exit('already applied')
if 'const LW_CLAP_X' not in s: sys.exit('p37 first')

# ---------- the level of each step ----------
once("""    steps: [['listen-sing', 11, 'Prelim'], ['time-signatures', 3], ['listen-4', 11], ['listen-4', 12], ['listen-3', 3], ['listen-4', 13], ['listen-4', 51]] },""",
     """    steps: [['listen-sing', 11, 'Prelim'], ['time-signatures', 3, null, 'Grade 1'], ['listen-4', 11, null, 'Grade 2'], ['listen-4', 12, null, 'Grade 2'], ['listen-3', 3, null, 'Grade 3'], ['listen-4', 13, null, 'Grade 3'], ['listen-4', 51, null, 'Grade 4']] },""")
once("""    steps: [['ear-prep', 1], ['listen-sing', 1, 'Prelim'], ['ear-prep', 4], ['listen-4', 53], ['ear-prep', 5]] },""",
     """    steps: [['ear-prep', 1], ['listen-sing', 1, 'Prelim'], ['ear-prep', 4, null, 'Prelim'], ['listen-4', 53, null, 'Grade 1'], ['ear-prep', 5, null, 'Grade 1']] },""")
once("""    steps: [['listen-write', 1, 'Grade 1'], ['listen-4', 54]] },""", """    steps: [['listen-write', 1, 'Grade 1'], ['listen-4', 54, null, 'Grade 2']] },""")
once("""  const seen = {}; return skill.steps.map(([d, n, g]) => earStep(d, n, g)).filter(Boolean).map(s => { const nm = s.name.replace(/\\s*\\((?:Grade|Level) [^)]*\\)/, ''), k = (seen[nm] = (seen[nm] || 0) + 1); return { ...s, name: nm + (k === 2 ? t(' · harder', ' · 더 어렵게') : k > 2 ? t(' · harder still', ' · 더욱 어렵게') : '') }; });
}""",
     """  const seen = {}, st = skill.steps.map(([d, n, g, f]) => { const s = earStep(d, n, g); return s && { ...s, f: f || null }; }).filter(Boolean).map(s => { const nm = s.name.replace(/\\s*\\((?:Grade|Level) [^)]*\\)/, ''), k = (seen[nm] = (seen[nm] || 0) + 1); return { ...s, name: nm + (k === 2 ? t(' · harder', ' · 더 어렵게') : k > 2 ? t(' · harder still', ' · 더욱 어렵게') : '') }; });
  // the level a step belongs to: its own test's grade, the grade named for it, or the next test's on this ladder (after the last test: that test's)
  let nextG = null; for (let j = st.length - 1; j >= 0; j--) { if (st[j].g) nextG = st[j].g; st[j].stage = st[j].g || st[j].f || nextG; }
  let lastG = null; st.forEach(s => { if (s.g) lastG = s.g; if (!s.stage) s.stage = lastG; });
  return st;
}""")

# ---------- one list of steps for a ladder and for a test's path ----------
a = s.index("function SkillLadder({ skill, ear, openNext }) {"); b = s.index("// the skills home: my exam")
LIST = r"""// a list of steps, each opening its drill in place: a whole ladder (the skill pages) or the steps up to one test (the grade pages)
function EarStepList({ id, steps, c0 = 0, fromCheck, openNext, examLast, onDone, doneLabel }) {
  const lastJ = steps.length - 1;
  const [open, setOpen] = useState(() => { if (!openNext) return null; const j = steps.findIndex((s, k) => k >= c0 && !(earBest(s.d, s.n) >= 8)); return j >= 0 ? j : examLast ? lastJ : null; }), [, bump] = useState(0);
  useEffect(() => { const iv = setInterval(() => bump(x => x + 1), 1500); return () => clearInterval(iv); }, []);
  const best = steps.map(s => earBest(s.d, s.n)), next = steps.findIndex((s, j) => j >= c0 && !(best[j] >= 8));
  return <div data-skill-ladder={id} data-check-start={c0}>
    <div style={{fontSize:13.5,color:'var(--muted)',lineHeight:1.45,margin:'0 0 8px'}}>{t('Small steps, easy to hard. Get 8 of 10 right and the next step is ready. You can open any step at any time.', '쉬운 것부터 어려운 것까지 작은 단계로 가요. 10개 중 8개를 맞히면 다음 단계로 가요. 어느 단계든 언제나 열 수 있어요.')}</div>
    {steps.map((s, j) => { const b = best[j], ok = b >= 8, here = j === next, on = open === j, key = s.d + ':' + s.n, exam = !!examLast && j === lastJ;
      return <React.Fragment key={key}>
        <button type="button" data-step={key} data-best={b == null ? '' : b} data-next={here ? '1' : '0'} data-exam={exam ? '1' : '0'} onClick={() => setOpen(on ? null : j)}
          style={{display:'grid',gridTemplateColumns:'30px 1fr auto',gap:10,alignItems:'center',width:'100%',textAlign:'left',padding:'9px 10px',margin:'0 0 6px',borderRadius:12,cursor:'pointer',font:'inherit',
            border:'1.5px solid ' + (on || here ? 'var(--coral)' : 'var(--navy-line)'),background:on ? '#fbe3da' : '#fff',color:'var(--navy)'}}>
          <span style={{width:28,height:28,borderRadius:'50%',display:'flex',alignItems:'center',justifyContent:'center',fontWeight:900,fontSize:14,background:ok ? 'var(--navy)' : exam ? 'var(--coral)' : '#fff',color:ok || exam ? '#fff' : 'var(--navy)',border:'1.5px solid ' + (exam && !ok ? 'var(--coral)' : 'var(--navy)')}}>{ok ? '✓' : j + 1}</span>
          <span style={{fontSize:14.5,fontWeight:800,lineHeight:1.3}}>{s.name}{s.tag ? <span data-step-tag style={{fontSize:12,fontWeight:700,color:'var(--muted)',whiteSpace:'nowrap'}}> · {s.tag}</span> : null}</span>
          <span style={{fontSize:12.5,fontWeight:900,color:here ? 'var(--coral)' : 'var(--muted)',whiteSpace:'nowrap'}}>{b != null ? b + '/10' : ''}{here ? (b != null ? ' · ' : '') + (fromCheck && j === c0 && !(b >= 8) ? t('start here', '여기부터') : t('next', '다음')) : ''}</span>
        </button>
        {on && <div style={{margin:'2px 0 12px'}} data-step-open={key}>
          {b >= 8 && (j < lastJ || onDone) && <div data-step-ready style={{display:'flex',gap:10,alignItems:'center',justifyContent:'space-between',flexWrap:'wrap',background:'#fff',border:'1.5px solid var(--navy-line)',borderRadius:12,padding:'8px 12px',margin:'0 0 8px'}}>
            <span style={{fontSize:14,fontWeight:800,color:'var(--navy)'}}>{j < lastJ ? t(b + ' of 10: ready for step ' + (j + 2) + '.', '10개 중 ' + b + '개: ' + (j + 2) + '단계로 갈 수 있어요.') : t(b + ' of 10: this test is ready.', '10개 중 ' + b + '개: 이 시험은 준비됐어요.')}</span>
            {j < lastJ ? <button type="button" className="primary-btn" style={{width:'auto',padding:'7px 14px'}} onClick={() => setOpen(j + 1)}>{t('Step ' + (j + 2) + ' ›', (j + 2) + '단계 ›')}</button>
              : <button type="button" className="primary-btn" style={{width:'auto',padding:'7px 14px'}} onClick={onDone}>{doneLabel}</button>}</div>}
          <EarLean key={'lean' + key}><ConceptView key={key} concept={s.conc} tab="drill" level={s.n} mode="lesson" locked={true} drillOnly={true} onChange={() => {}}/></EarLean>
        </div>}
      </React.Fragment>; })}
  </div>;
}
function SkillLadder({ skill, ear, openNext }) {
  const c0 = ear && ear.start && ear.start[skill.id] != null ? ear.start[skill.id] : 0;   // the ear check's start: the steps below it count as known
  return <EarStepList id={skill.id} steps={earSteps(skill)} c0={c0} fromCheck={!!ear} openNext={openNext}/>;
}
// ─── A grade's page (23 Dec audit; her 21 Dec 18:26 "시험은 떡하니 던져주고 그냥 해 라는 느낌이라 ... 점차적으로"): every test of
// the grade with the small steps up to it, how many tests are ready (8 of 10 on the test itself), and the mock exam.
const EAR_TEST_STEP = { pbeat: ['listen-sing', 11], pecho: ['listen-sing', 12], psing: ['listen-sing', 14], phl: ['listen-sing', 1], home: ['listen-write', 1], clap: ['listen-write', 4], sing: ['listen-write', 11] };
const EAR_PATH_MORE = { 'listen-3:4': [['listen-3', 3]] };   // a step from another ladder that the test needs first (Grade 3's clap test also asks "two or three")
function earGradeTests(g) {
  const r = HB_ROOMS.find(x => x.ear && ROOM_GRADE[x.id] === g); if (!r) return [];
  return auralCfg(r).tests.map(x => { let d, n, path = null; if (EAR_TEST_STEP[x.id]) [d, n] = EAR_TEST_STEP[x.id]; else { d = x.game[0]; n = x.game[1]; }
    const lt = !EAR_TEST_STEP[x.id] && L4_LADDER_OF[g] && L4_LADDER_OF[g][n];
    if (lt) path = L4_STEPS.filter(q => q.t === lt).map(q => earStep('listen-4', q.n, q.exam ? g : null));   // Grade 4: the ladder written for each test
    else for (const sk of EAR_SKILLS) { const st = earSteps(sk), j = st.findIndex(q => q.d === d && q.n === n); if (j < 0) continue; let from = j, below = 0; while (from > 0 && !st[from - 1].g) from--;
      if (from > 0 && EAR_GRADES.indexOf(g) - EAR_GRADES.indexOf(st[from - 1].g) === 1) { from--; below = 1; }   // and the grade below's test of the same kind, as the first step
      const run = st.slice(from, j + 1), more = (EAR_PATH_MORE[d + ':' + n] || []).map(([a2, b2]) => earStep(a2, b2));
      path = run.slice(0, below).concat(more, run.slice(below)); break; }
    return { x, path: (path || []).filter(Boolean).map(q => ({ ...q, name: q.name.replace(/ · (harder still|harder|더욱 어렵게|더 어렵게)$/, ''), tag: q.g && q.g !== g ? t(earGradeName(q.g) + ' test', earGradeName(q.g) + ' 시험') : null })) }; });
}
const earTestReady = (T) => { const q = T.path[T.path.length - 1]; return !!q && earBest(q.d, q.n) >= 8; };
function EarGrade({ g, r, onBack }) {
  const tests = useMemo(() => earGradeTests(g), [g]), cfg = auralCfg(r), N = tests.length;
  const [open, setOpen] = useState(null), [mock, setMock] = useState(false), [, bump] = useState(0);
  useEffect(() => { try { window.scrollTo(0, 0); } catch (e) {} }, [open, mock]);
  const G = auralLoad()[g] || {}, last = (G.mocks || [])[(G.mocks || []).length - 1];
  const ready = tests.map(earTestReady), nReady = ready.filter(Boolean).length, num = ['', 'One', 'Two', 'Three', 'Four', 'Five'][N] || String(N), gn = earGradeName(g);
  const back = (label, fn) => <button type="button" className="ghost-btn" style={{margin:'0 0 8px'}} onClick={fn}>{label}</button>;
  const cap = (txt) => <div style={{fontSize:12,fontWeight:900,letterSpacing:'0.1em',textTransform:'uppercase',color:'var(--coral)'}}>{txt}</div>;
  const H1 = (txt) => <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:26,fontWeight:900,color:'var(--navy)',lineHeight:1.15,margin:'4px 0 6px'}}>{txt}</div>;
  if (mock) return <div data-ear-grade-page={g} data-ear-grade-mode="mock">
    {back('← ' + gn, () => { setMock(false); bump(n => n + 1); })}
    <EarLean><AuralMockRun g={g} tests={cfg.tests} onDone={() => { setMock(false); bump(n => n + 1); }}/></EarLean>
  </div>;
  if (open != null && tests[open]) { const T = tests[open];
    return <div data-ear-grade-page={g} data-ear-grade-mode="test" data-ear-test={T.x.id}>
      {back('← ' + gn, () => setOpen(null))}
      {cap(gn + ' · ' + t('test ' + (open + 1) + ' of ' + N, N + '개 중 ' + (open + 1) + '번째'))}
      {H1(t(T.x.en, T.x.ko))}
      <div style={{fontSize:14.5,color:'#4a4d86',lineHeight:1.5,margin:'0 0 12px'}}><b style={{color:'var(--navy)'}}>{t('In the exam: ', '시험에서: ')}</b>{t(T.x.exam, T.x.examko)}</div>
      <EarStepList id={'g:' + g + ':' + T.x.id} steps={T.path} openNext examLast onDone={() => setOpen(null)} doneLabel={'← ' + gn}/>
    </div>; }
  return <div data-ear-grade-page={g} data-ear-grade-mode="home">
    {onBack && back(t('← Ear training', '← 청음'), onBack)}
    {cap(gn)}
    {H1(t(num + ' ear tests', '청음 시험 ' + N + '가지'))}
    <div style={{fontSize:15,color:'#4a4d86',margin:'0 0 14px'}}>{t('Small steps up to each test, then a mock exam.', '시험마다 작은 단계로 올라가고, 그다음 모의시험.')}</div>
    <div data-ear-ready={nReady + '/' + N} style={{border:'2px solid var(--navy)',borderRadius:18,background:'#fff',padding:'14px 16px',display:'flex',alignItems:'center',justifyContent:'space-between',gap:12,flexWrap:'wrap'}}>
      <div><div style={{fontSize:20,fontWeight:900,color:'var(--navy)'}}>{t(nReady + ' of ' + N + ' tests ready', N + '개 중 ' + nReady + '개 준비됨')}</div>
        <div style={{fontSize:13,color:'var(--muted)',marginTop:2}}>{t('A test is ready at 8 of 10.', '10개 중 8개면 준비된 거예요.')}</div></div>
      <div style={{display:'flex',gap:6}}>{ready.map((ok, i) => <span key={i} style={{width:16,height:16,borderRadius:'50%',boxSizing:'border-box',border:'2px solid var(--navy)',background:ok ? 'var(--navy)' : '#fff'}}/>)}</div>
    </div>
    <div style={{border:'1.5px solid var(--navy-line)',borderRadius:14,background:'#fff',overflow:'hidden',marginTop:14}}>
      {tests.map((T, i) => { const bests = T.path.map(q => earBest(q.d, q.n)), nxt = bests.findIndex(v => !(v >= 8)), ok = ready[i], L = T.path.length - 1, lastB = bests[L];
        return <button key={T.x.id} type="button" data-ear-test-row={T.x.id} data-ready={ok ? '1' : '0'} data-steps={T.path.length} onClick={() => setOpen(i)}
          style={{display:'grid',gridTemplateColumns:'30px 1fr auto',gap:12,alignItems:'center',width:'100%',textAlign:'left',padding:'13px 14px',border:'none',borderTop:i ? '1px solid var(--navy-line)' : 'none',background:'#fff',cursor:'pointer',font:'inherit',color:'var(--navy)'}}>
          <span style={{width:28,height:28,borderRadius:'50%',display:'flex',alignItems:'center',justifyContent:'center',fontWeight:900,fontSize:14,background:ok ? 'var(--navy)' : 'var(--coral)',color:'#fff'}}>{ok ? '✓' : i + 1}</span>
          <span style={{minWidth:0}}><span style={{display:'block',fontSize:16,fontWeight:800,lineHeight:1.3}}>{t(T.x.en, T.x.ko)}</span>
            <span style={{display:'flex',gap:4,alignItems:'center',marginTop:6,flexWrap:'wrap'}}>{T.path.map((q, j) => <span key={j} style={{width:j === L ? 11 : 8,height:j === L ? 11 : 8,borderRadius:'50%',boxSizing:'border-box',border:'1.5px solid ' + (j === L ? 'var(--coral)' : 'var(--navy)'),background:bests[j] >= 8 ? (j === L ? 'var(--coral)' : 'var(--navy)') : '#fff'}}/>)}
              <span style={{fontSize:12.5,fontWeight:700,color:'var(--muted)',marginLeft:4}}>{ok ? t('ready', '준비됨') + ' · ' + lastB + '/10' : L > 0 ? t('step ' + (nxt + 1) + ' of ' + (L + 1), (L + 1) + '단계 중 ' + (nxt + 1)) : lastB != null ? lastB + '/10' : t('the test', '시험')}</span></span></span>
          <span style={{fontSize:22,fontWeight:900}}>›</span>
        </button>; })}
    </div>
    <div data-ear-mock-card style={{border:'1.5px solid var(--navy-line)',borderRadius:14,background:'#fff',padding:'14px 16px',marginTop:14}}>
      {cap(t('Mock exam', '모의시험'))}
      <div style={{fontSize:15,color:'var(--navy)',fontWeight:600,margin:'4px 0 12px',lineHeight:1.45}}>{t('The ' + num.toLowerCase() + ' tests in a row, once each.', '시험 ' + N + '가지를 이어서, 한 번씩.')}{last ? ' ' + t('Last time: ' + last.s + ' / ' + last.n + '.', '지난번: ' + last.s + ' / ' + last.n + '.') : ''}</div>
      <button type="button" className="primary-btn" data-aural="mock-start" style={{width:'100%',maxWidth:320,minHeight:50,fontSize:16}} onClick={() => setMock(true)}>{t('▶ Start the mock exam', '▶ 모의시험 시작')}</button>
    </div>
    <details data-ear-day style={{marginTop:14,border:'1.5px solid var(--navy-line)',borderRadius:14,background:'#fff',padding:'11px 16px'}}>
      <summary style={{fontSize:15,fontWeight:800,color:'var(--navy)',cursor:'pointer'}}>{t('On the day', '시험 날')}</summary>
      <div style={{fontSize:14,color:'#4a4d86',lineHeight:1.6,marginTop:8}}>
        {[t('Sing out. A clear, loud voice sounds sure, even when you are not.', '크게 불러요. 또렷한 목소리는 자신 없을 때도 자신 있게 들려요.'),
          t('Breathe before the first note, and count one bar in your head.', '첫 음 전에 숨을 쉬고, 머릿속으로 한 마디를 세요.'),
          t('Missed it? Keep going to the end; one slip costs little.', '놓쳤나요? 끝까지 계속해요. 한 번의 실수는 별것 아니에요.'),
          t('It is fine to whistle if your voice is breaking.', '변성기라면 휘파람으로 해도 괜찮아요.')].map((x, i) => <div key={i}>• {x}</div>)}</div>
    </details>
    <div style={{fontSize:12.5,color:'var(--muted)',lineHeight:1.45,margin:'12px 2px 0'}}>{t('Check the current syllabus with your teacher before an exam.', '시험 전에는 선생님과 최신 실러버스를 확인하세요.')}</div>
  </div>;
}
"""
s = s[:a] + LIST + s[b:]

# ---------- the ear pages open the grade page ----------
once("""    {r ? <>
      {!cfg.grade && <button type="button" className="ghost-btn" style={{margin:'0 0 8px'}} onClick={() => setG(null)}>{t('← Ear training', '← 청음')}</button>}
      <HbAuralRoom key={r.id} r={r}/>
    </> : <EarSkillsHome onGrade={setG}/>}""",
     """    {r ? <EarGrade key={r.id} g={g} r={r} onBack={cfg.grade ? null : () => setG(null)}/> : <EarSkillsHome onGrade={setG}/>}""")

# ---------- the home ----------
once("""  const nx = (() => { for (const x of EAR_SKILLS) { const st = earSteps(x); if (!st.length) continue; const c = ear && ear.start && ear.start[x.id] != null ? ear.start[x.id] : 0, j = st.findIndex((q, k) => k >= c && !(earBest(q.d, q.n) >= 8)); if (j >= 0) return { x, j, q: st[j], n: st.length }; } return null; })();""",
     """  // by level: of each ladder's first step not yet at 8 of 10, the one of the lowest grade (ties: the ladders' order)
  const nx = (() => { let best = null; EAR_SKILLS.forEach((x, k) => { const st = earSteps(x); if (!st.length) return; const c = ear && ear.start && ear.start[x.id] != null ? ear.start[x.id] : 0, j = st.findIndex((q, i) => i >= c && !(earBest(q.d, q.n) >= 8)); if (j < 0) return;
    const rank = EAR_GRADES.indexOf(st[j].stage), key = (rank < 0 ? 99 : rank) * 100 + k; if (!best || key < best.key) best = { x, j, q: st[j], n: st.length, key }; }); return best; })();
  const byGrade = EAR_GRADES.map(earGradeTests), nSteps = EAR_SKILLS.reduce((n0, x) => n0 + earSteps(x).length, 0), nTests = byGrade.reduce((n0, T) => n0 + T.length, 0);""")
# the grades leave the foot of the page ...
a = s.index("    {H('Exam practice', '시험 연습')}\n"); b = s.index("    <div data-ear-check-card=")
if not (0 < a < b and b - a < 1600): sys.exit('exam chips block not found as expected')
s = s[:a] + s[b:]
# ... and sit right under Next; the three numbers above it
once("""  return <div data-ear-home="2">
    {nx ? <div data-ear-next={nx.x.id + ':' + nx.j}""",
     """  return <div data-ear-home="3">
    <div data-ear-strip={nSteps + '/' + nTests + '/' + EAR_GRADES.length} style={{display:'grid',gridTemplateColumns:'repeat(3, minmax(0, 1fr))',border:'1.5px solid var(--navy-line)',borderRadius:14,background:'#fff',margin:'0 0 14px',overflow:'hidden'}}>
      {[[nSteps, t('small steps', '작은 단계')], [nTests, t('exam tests, Prelim to Grade 8', '시험 문항, 프렐림~8급')], [EAR_GRADES.length, t('mock exams', '모의시험')]].map(([n0, lab], i) => <div key={i} style={{padding:'11px 8px 10px',textAlign:'center',borderLeft:i ? '1px solid var(--navy-line)' : 'none'}}>
        <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:27,fontWeight:900,color:'var(--navy)',lineHeight:1}}>{n0}</div>
        <div style={{fontSize:12,fontWeight:700,color:'var(--muted)',lineHeight:1.3,marginTop:5}}>{lab}</div></div>)}
    </div>
    {nx ? <div data-ear-next={nx.x.id + ':' + nx.j}""")
once("""    <button type="button" data-ear-read onClick={() => open('rhythm', false)}""",
     """    <div data-ear-exam style={{margin:'14px 0 2px'}}>
      <div style={{fontSize:12,fontWeight:900,letterSpacing:'0.1em',textTransform:'uppercase',color:'var(--coral)',margin:'0 2px 7px'}}>{t('Your exam grade', '내 시험 급수')}</div>
      <div style={{display:'grid',gridTemplateColumns:'minmax(56px, 1.9fr) repeat(8, minmax(0, 1fr))',gap:4}}>
        {EAR_GRADES.map((g, k) => { if (!rooms.find(x => ROOM_GRADE[x.id] === g)) return null; const mine = g === ex, sug = g === sugg, T = byGrade[k], all = T.length > 0 && T.every(earTestReady);
          return <button key={g} type="button" data-ear-grade={g} title={mine ? t('My exam', '내 시험') : sug ? t('Suggested', '추천') : earGradeName(g)} aria-label={earGradeName(g)} onClick={() => onGrade(g)}
            style={{font:'inherit',minWidth:0,height:36,padding:0,borderRadius:18,border:'1.5px solid ' + (mine || sug ? 'var(--coral)' : 'var(--navy-line)'),background:all ? 'var(--navy)' : '#fff',color:all ? '#fff' : 'var(--navy)',fontSize:14.5,fontWeight:800,cursor:'pointer'}}>{g === 'Prelim' ? t('Prelim', '프렐림') : g.replace('Grade ', '')}</button>; })}
      </div>
    </div>
    <button type="button" data-ear-read onClick={() => open('rhythm', false)}""")
open(P, 'w', encoding='utf-8').write(s)
print('p38 applied', len(s))
