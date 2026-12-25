#!/usr/bin/env python3
"""p50: what a visitor may use in Ear training (her 25 Dec 2026 18:10 "B", 18:12 before 6 Jan, 18:13 "응").
Free for anyone: the ear check, step 1 of every ladder, Rhythm reading levels 1 and 2, Ode to Joy.
Everything for: a student's own link (kept on the device, or #k= on the address), and a device signed in to the teacher's dashboard.
Only the ear-training/ pages change (EarOnly gives the access); the house's rooms in drills.html keep the default, everything open.
It is a soft lock: the code is in the page. Look at the visitor's view on any device: /ear-training/?visitor=1
Run from the repo root: python3 _workspace/dollhouse/ear-access-1225/p50.py [path], then precompile."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'const EarAccessCx' in s: sys.exit('already applied')
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('expected %d, found %d: %r' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)

# 1. the access, the lock's picture and the "opening soon" card
rep("// a list of steps, each opening its drill in place: a whole ladder (the skill pages) or the steps up to one test (the grade pages)\n", """// ─── What a visitor may use (her 25 Dec 2026 18:10 "B") ───
// Free: the ear check, step 1 of every ladder, Rhythm reading levels 1-2, Ode to Joy. The rest: a student's own link, or the
// teacher's device. The default is everything open (the house's rooms); only EarOnly narrows it. A soft lock, not a secret.
const EarAccessCx = React.createContext(true);
const EAR_FREE_RR = 2;
const earFree = (d, n) => EAR_SKILLS.some(sk => { const q = earSteps(sk)[0]; return !!q && q.d === d && q.n === n; });
function earWho(sl) {   // 'student' | 'teacher' | 'visitor'
  try { if (new URLSearchParams(location.search).get('visitor') === '1') return 'visitor'; } catch (e) {}
  if (sl && sl.link && sl.state !== 'invalid') return 'student';
  try { if (!learnerWho()) for (let i = 0; i < localStorage.length; i++) if (/^sb-.*-auth-token$/.test(localStorage.key(i) || '')) return 'teacher'; } catch (e) {}
  return 'visitor';
}
const earSend = (name, p) => { try { if (typeof window.gtag === 'function') window.gtag('event', name, p || {}); } catch (e) {} };   // counts only: never a name or a link
function EarLock({ size = 15 }) { return <svg data-ear-lock width={size} height={size} viewBox="0 0 16 16" aria-hidden="true" style={{display:'block'}}><path d="M4.6 7V5.1a3.4 3.4 0 0 1 6.8 0V7" fill="none" stroke="currentColor" strokeWidth="1.6"/><rect x="2.8" y="7" width="10.4" height="7.2" rx="1.6" fill="currentColor"/></svg>; }
function EarSoon({ what }) {   // opens only on a tap, so each one counted is someone who wanted it
  useEffect(() => { earSend('ear_locked', { what }); }, [what]);
  return <div data-ear-soon={what} style={{border:'1.5px solid var(--navy-line)',borderRadius:12,background:'#fff',padding:'14px 16px',margin:'0 0 10px',color:'var(--navy)'}}>
    <div style={{display:'flex',alignItems:'center',gap:8,fontSize:17,fontWeight:900}}><EarLock/>{t('Opening soon', '곧 열려요')}</div>
    <div style={{fontSize:14.5,lineHeight:1.5,marginTop:5}}>{t('For now, step 1 of every skill and the ear check are free.', '지금은 모든 기술의 1단계와 청음 진단이 무료예요.')}</div>
    <div style={{fontSize:13.5,lineHeight:1.5,marginTop:4,color:'var(--muted)'}}>{t('Have a student link? Open it once on this device.', '학생 링크가 있나요? 이 기기에서 한 번 열어 주세요.')}</div>
  </div>;
}
// a list of steps, each opening its drill in place: a whole ladder (the skill pages) or the steps up to one test (the grade pages)
""")

# 2. the step list
rep("""  const lastJ = steps.length - 1;
  const [open, setOpen] = useState(() => { if (!openNext) return null; const j""", """  const lastJ = steps.length - 1, full = React.useContext(EarAccessCx), shut = (s) => !full && !earFree(s.d, s.n);
  const [open, setOpen] = useState(() => { if (!openNext) return null; if (!full) { const f = steps.findIndex(s => !shut(s) && !(earBest(s.d, s.n) >= 8)); return f >= 0 ? f : null; } const j""")
rep("""<div data-skill-ladder={id} data-check-start={c0}>\n    <div style={{fontSize:13.5,color:'var(--muted)',lineHeight:1.45,margin:'0 0 8px'}}>{t('Five questions a step. Get 4 right and the next step is ready.', '한 단계에 다섯 문제. 4개를 맞히면 다음 단계로 가요.')}""",
    """<div data-skill-ladder={id} data-check-start={c0}>\n    <div style={{fontSize:13.5,color:'var(--muted)',lineHeight:1.45,margin:'0 0 8px'}}>{full ? t('Five questions a step. Get 4 right and the next step is ready.', '한 단계에 다섯 문제. 4개를 맞히면 다음 단계로 가요.') : t('Five questions a step. Step 1 of every skill is free.', '한 단계에 다섯 문제. 모든 기술의 1단계는 무료예요.')}""")
rep("on = open === j, key = s.d + ':' + s.n, exam = !!examLast && j === lastJ;", "on = open === j, key = s.d + ':' + s.n, exam = !!examLast && j === lastJ, no = shut(s);")
rep("data-exam={exam ? '1' : '0'} onClick={() => setOpen(on ? null : j)}", "data-exam={exam ? '1' : '0'} data-shut={no ? '1' : '0'} onClick={() => setOpen(on ? null : j)}")
rep("fromCheck && j === c0 && !(b >= 8) ? t('start here', '여기부터') : t('next', '다음')) : ''}</span>\n        </button>",
    "fromCheck && j === c0 && !(b >= 8) ? t('start here', '여기부터') : t('next', '다음')) : ''}{no ? <span style={{display:'inline-block',verticalAlign:'-2px',marginLeft:7,color:'var(--muted)'}}><EarLock/></span> : null}</span>\n        </button>")
rep("        {on && <div style={{margin:'2px 0 12px'}} data-step-open={key}>", "        {on && no && <EarSoon what={'step ' + key}/>}\n        {on && !no && <div style={{margin:'2px 0 12px'}} data-step-open={key}>")
rep("{j < lastJ ? t(earOf5(b) + ' of 5 so far. 4 opens step ' + (j + 2) + '.',", "{!full ? t(earOf5(b) + ' of 5 so far. Try for 4.', '지금까지 5개 중 ' + earOf5(b) + '개. 4개에 도전해 봐요.') : j < lastJ ? t(earOf5(b) + ' of 5 so far. 4 opens step ' + (j + 2) + '.',")

rep("style={{display:'grid',gridTemplateColumns:'30px 1fr auto',gap:10,alignItems:'center',width:'100%',textAlign:'left',padding:'9px 10px',margin:'0 0 6px'", "style={{display:'grid',gridTemplateColumns:'30px minmax(0, 1fr) auto',gap:10,alignItems:'center',width:'100%',textAlign:'left',padding:'9px 10px',margin:'0 0 6px'", 2)
rep("<span data-step-tag style={{fontSize:12,fontWeight:700,color:'var(--muted)',whiteSpace:'nowrap'}}>", "<span data-step-tag style={{fontSize:12,fontWeight:700,color:'var(--muted)'}}>", s.count("<span data-step-tag style={{fontSize:12,fontWeight:700,color:'var(--muted)',whiteSpace:'nowrap'}}>"))   # a long tag ran over the row's edge at 320 px

# 3. the grade page's mock exam
rep("  const [open, setOpen] = useState(null), [mock, setMock] = useState(false), [, bump] = useState(0);\n  useEffect(() => { try { window.scrollTo(0, 0); } catch (e) {} }, [open, mock]);",
    "  const full = React.useContext(EarAccessCx), [soon, setSoon] = useState(false);\n  const [open, setOpen] = useState(null), [mock, setMock] = useState(false), [, bump] = useState(0);\n  useEffect(() => { try { window.scrollTo(0, 0); } catch (e) {} }, [open, mock]);")
rep("""      <button type="button" className="primary-btn" data-aural="mock-start" style={{width:'100%',maxWidth:320,minHeight:50,fontSize:16}} onClick={() => setMock(true)}>{t('▶ Start the mock exam', '▶ 모의시험 시작')}</button>
    </div>
    <details data-ear-day""", """      {soon && !full ? <EarSoon what={'mock ' + g}/> : <button type="button" className={full ? 'primary-btn' : 'ghost-btn'} data-aural="mock-start" style={{width:'100%',maxWidth:320,minHeight:50,fontSize:16,...(full ? {} : {display:'flex',alignItems:'center',justifyContent:'center',gap:8})}} onClick={() => full ? setMock(true) : setSoon(true)}>{full ? null : <EarLock/>}{full ? t('▶ Start the mock exam', '▶ 모의시험 시작') : t('Mock exam', '모의시험')}</button>}
    </div>
    <details data-ear-day""")

# 4. the home
rep("  const [sk, setSk] = useState(null), [skNext, setSkNext] = useState(false), [mode,", "  const full = React.useContext(EarAccessCx);\n  const [sk, setSk] = useState(null), [skNext, setSkNext] = useState(false), [mode,")
rep("const c = ear && ear.start && ear.start[x.id] != null ? ear.start[x.id] : 0, j = st.findIndex((q, i) => i >= c && !(earBest(q.d, q.n) >= 8)); if (j < 0) return;",
    "const c = full && ear && ear.start && ear.start[x.id] != null ? ear.start[x.id] : 0, j = st.findIndex((q, i) => i >= c && (full || i === 0) && !(earBest(q.d, q.n) >= 8)); if (j < 0) return;")
rep("onClick={() => open(nx.x.id, true)}>{t('▶ Start', '▶ 시작')}</button>\n    </div> :", """onClick={() => open(nx.x.id, true)}>{t('▶ Start', '▶ 시작')}</button>
      {!full && !ear && <div style={{marginTop:12,fontSize:14,color:'var(--muted)',display:'flex',gap:10,flexWrap:'wrap',alignItems:'center'}}><span>{t('Not sure where to start?', '어디서 시작할지 모르겠다면?')}</span>
        <button type="button" className="ghost-btn" style={{minHeight:44,padding:'4px 14px'}} data-ear-check-start onClick={() => setMode('check')}>{t('Ear check, 3 minutes ›', '청음 진단, 3분 ›')}</button></div>}
    </div> : !full ? <EarSoon what="home"/> :""")
rep("    <div data-ear-check-card={ear ? 'done' : 'new'}", "    {(full || ear || !nx) && <div data-ear-check-card={ear ? 'done' : 'new'}")
rep("""onClick={() => setMode('check')}>{t('Ear check, 3 minutes ›', '청음 진단, 3분 ›')}</button></>}
    </div>
  </div>;
}""", """onClick={() => setMode('check')}>{t('Ear check, 3 minutes ›', '청음 진단, 3분 ›')}</button></>}
    </div>}
  </div>;
}""")
rep("onDone={(e) => { setEar(e); setMode('result'); top(); }}/>;", "onDone={(e) => { setEar(e); setMode('result'); top(); earSend('ear_check_done', { full: full ? 1 : 0 }); }}/>;")
rep("{t(earGradeName(ready) + ' mock exam ›', earGradeName(ready) + ' 모의시험 ›')}", "{full ? t(earGradeName(ready) + ' mock exam ›', earGradeName(ready) + ' 모의시험 ›') : t(earGradeName(ready) + ' tests ›', earGradeName(ready) + ' 문항 ›')}")
rep("function EarCheckResult({ ear, onGrade, onSkill, onAgain }) {\n", "function EarCheckResult({ ear, onGrade, onSkill, onAgain }) {\n  const full = React.useContext(EarAccessCx);\n")

# 5. Rhythm reading: levels 1 and 2
rep("  const T = usePlTimers(), live = useLiveTap();\n  const [st, setSt] = useState(rrLoad), [lv, setLv] = useState(() => Math.min((rrLoad().open || 0), RR_LEVELS.length - 1));",
    "  const T = usePlTimers(), live = useLiveTap(), full = React.useContext(EarAccessCx), topLv = full ? RR_LEVELS.length - 1 : EAR_FREE_RR - 1, [soon, setSoon] = useState(null);\n  const [st, setSt] = useState(rrLoad), [lv, setLv] = useState(() => Math.min((rrLoad().open || 0), topLv));")
rep("useState(() => rrMake(RR_LEVELS[Math.min((rrLoad().open || 0), RR_LEVELS.length - 1)], null));", "useState(() => rrMake(RR_LEVELS[Math.min((rrLoad().open || 0), topLv)], null));")
rep("  const pickLevel = (j) => { if (busy) return; stop();", "  const pickLevel = (j) => { if (busy) return; if (j > topLv) { setSoon(j); return; } setSoon(null); stop();")
rep("{ok && !on ? '✓' : j + 1}</button>; })}</div>\n    <div style={{textAlign:'center',fontSize:21", "{ok && !on ? '✓' : j > topLv ? <span style={{display:'flex',justifyContent:'center'}}><EarLock size={14}/></span> : j + 1}</button>; })}</div>\n    {soon != null && <EarSoon what={'rhythm ' + (soon + 1)}/>}\n    <div style={{textAlign:'center',fontSize:21")
rep("(lv + 1 < RR_LEVELS.length ? 'Level ' + (lv + 2) + ' is open.' : 'Every level done!')", "(lv + 1 > topLv && !full ? '' : lv + 1 < RR_LEVELS.length ? 'Level ' + (lv + 2) + ' is open.' : 'Every level done!')")
rep("(lv + 1 < RR_LEVELS.length ? (lv + 2) + '단계가 열렸어요.' : '모든 단계를 마쳤어요!')", "(lv + 1 > topLv && !full ? '' : lv + 1 < RR_LEVELS.length ? (lv + 2) + '단계가 열렸어요.' : '모든 단계를 마쳤어요!')")

# 6. the page gives the access
rep("  const sl = useStudentLink(false);\n  const rooms = HB_ROOMS.filter(r => r.ear), PAGES", "  const sl = useStudentLink(false), who = earWho(sl), full = who !== 'visitor';\n  useEffect(() => { earSend('ear_open', { who }); }, []);\n  const rooms = HB_ROOMS.filter(r => r.ear), PAGES")
rep("  return <div data-ear-only={g || 'hub'}>\n", "  return <EarAccessCx.Provider value={full}><div data-ear-only={g || 'hub'} data-ear-who={who}>\n")
rep("""    {r ? <EarGrade key={r.id} g={g} r={r} onBack={cfg.grade ? null : () => setG(null)}/> : <EarSkillsHome onGrade={setG} onInner={setInner}/>}
    </div>
  </div>;""", """    {sl && sl.state === 'invalid' && who === 'visitor' ? <div data-ear-badlink style={{fontSize:14,fontWeight:700,color:'var(--navy)',border:'1.5px solid var(--coral)',borderRadius:12,padding:'9px 12px',margin:'0 0 12px'}}>{t('This student link is not active. Ask your teacher for a new one.', '이 학생 링크는 지금 쓸 수 없어요. 선생님께 새 링크를 부탁하세요.')}</div> : null}
    {r ? <EarGrade key={r.id + full} g={g} r={r} onBack={cfg.grade ? null : () => setG(null)}/> : <EarSkillsHome key={String(full)} onGrade={setG} onInner={setInner}/>}
    </div>
  </div></EarAccessCx.Provider>;""")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p50 applied to', F)
