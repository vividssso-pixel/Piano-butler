// ─── Find my level (p81, her 29 Dec 00:22 "모르겠는 사람한테 너는 여기쯤이야 알려주는거니까 자세하게 가르쳐줄 수록 좋지") ───
// The questions follow the player: right, and the next is from a higher grade; wrong, a lower one; one skill after another, then again where it is still unclear.
// 14 questions at most, fewer for a beginner (a skill that starts far above is not asked). A right answer can be luck, so the level is weighed over all the
// answers (each question's grade, and the chance of guessing it), never read off one. Kept in the placement store (pb_place_v1, key 'ear', v 2):
// lvl the level (-1 before Prelim, 0 Prelim ... 8), sk each skill's level (null: not asked), start the steps taken as known, ans the answers.
const EAR_GRADES = ['Prelim', 'Grade 1', 'Grade 2', 'Grade 3', 'Grade 4', 'Grade 5', 'Grade 6', 'Grade 7', 'Grade 8'];
const EAR_CHECK_MAX = 14, EAR_CHECK_ORDER = ['rhythm', 'sing', 'updown', 'home', 'parts', 'interval', 'beat', 'chords', 'cadence'], EAR_RUN_KEY = 'pb_ear_check_run', EAR_MU = 1.5;
const EAR_TWO = { 'ear-prep:2': 1, 'ear-prep:3': 1, 'listen-sing:1': 1, 'listen-3:3': 1, 'listen-4:53': 1, 'listen-4:54': 1, 'listen-4:55': 1, 'listen-4:56': 1, 'listen-6:4': 1 };   // two answers to choose from: half can be luck
const loadEarCheck = () => { const p = loadPlace(); return p && p.ear && typeof p.ear === 'object' && p.ear.start ? p.ear : null; };
const saveEarCheck = (ear) => { try { const p = loadPlace() || {}; localStorage.setItem(PLACE_KEY, JSON.stringify({ ...p, ear })); } catch (e) {} };
const earGradeName = (x) => (LANG === 'ko' ? (x === 'Prelim' ? '프렐림' : x.replace('Grade ', '') + '급') : x);
const earStageNo = (s) => EAR_GRADES.indexOf(s.stage);
// how likely each level is, given the answers: mu and sd what was thought before them
function earWeigh(ans, mu, sd) {
  const lp = []; for (let g = -1; g <= 8; g++) { let l = -(g - mu) * (g - mu) / (2 * sd * sd); ans.forEach(a => { const c = a.two ? 0.5 : 0.33, p = c + (0.97 - c) / (1 + Math.exp(-1.7 * (g - a.g + 0.5))); l += Math.log(a.ok ? p : 1 - p); }); lp.push(l); }
  const top = Math.max(...lp), w = lp.map(l => Math.exp(l - top)), sum = w.reduce((a, b) => a + b, 0); return { mean: w.reduce((a, x, i) => a + x * (i - 1), 0) / sum, best: lp.indexOf(top) - 1 };
}
function earCheckNext(ans) {   // the next question: { sk, j }, or null when nothing is left to ask
  if (ans.length >= EAR_CHECK_MAX) return null;
  const all = earWeigh(ans, EAR_MU, 3.5).mean, L = EAR_CHECK_ORDER.map(id => EAR_SKILLS.find(x => x.id === id)).filter(Boolean).map(sk => ({ sk, st: earSteps(sk), a: ans.filter(x => x.id === sk.id) }));
  const near = (x, at, ok) => { let b = -1, bd = 99; x.st.forEach((s, j) => { if (earDoes(s) || x.a.some(q => q.j === j) || (ok && !ok(s, j))) return; const d = Math.abs(earStageNo(s) - at) - (s.g ? 0.2 : 0); if (d <= bd) { bd = d; b = j; } }); return b; };
  // first each skill once, but not one that starts far above, nor one that ends far below
  for (const x of L) if (!x.a.length && Math.min(...x.st.filter(s => !earDoes(s)).map(earStageNo)) <= all + 1.2 && Math.max(...x.st.map(earStageNo)) >= all - 2.5) { const j = near(x, all); if (j >= 0) return { sk: x.sk, j }; }
  for (const x of L) { if (x.a.length !== 1) continue; const q = x.a[0], e = earWeigh(x.a, all, 1.3).mean, j = q.ok ? near(x, Math.max(e, q.g + 1), (s) => earStageNo(s) > q.g && earStageNo(s) <= all + 2.5) : near(x, Math.min(e, q.g - 1), (s, i) => i < q.j); if (j >= 0) return { sk: x.sk, j }; }
  for (const x of L) { if (x.a.length !== 2) continue; const up = x.a.every(q => q.ok), no = x.a.every(q => !q.ok); if (!up && !no) continue; const hi = Math.max(...x.a.map(q => q.g)), lo = Math.min(...x.a.map(q => q.j)), j = up ? near(x, hi + 1, (s) => earStageNo(s) > hi) : near(x, all - 1, (s, i) => i < lo); if (j >= 0) return { sk: x.sk, j }; }
  return null;
}
function earCheckSum(ans) {   // what the answers say
  const all = earWeigh(ans, EAR_MU, 3.5), sk = {}, start = {}, n = {};
  EAR_SKILLS.forEach(x => { const st = earSteps(x), a = ans.filter(q => q.id === x.id); n[x.id] = st.length; if (!a.length) { sk[x.id] = null; let u = 0; while (u < st.length && earStageNo(st[u]) < all.best) u++; start[x.id] = u; return; }   // not asked: what is below the level is not the place to begin
    const e = earWeigh(a, all.mean, 1.3).best, no = Math.min(99, ...a.filter(q => !q.ok).map(q => q.j)), yes = Math.max(-1, ...a.filter(q => q.ok).map(q => q.j)), top = Math.max(yes >= 0 ? earStageNo(st[yes]) : -1, e - 1);
    let k = 0; while (k < st.length && k < (no > yes ? no : 99) && earStageNo(st[k]) <= Math.min(e, top) && !(earDoes(st[k]) && k > yes && k > 0)) k++; start[x.id] = k; sk[x.id] = e; });
  return { v: 2, at: Date.now(), lvl: all.best, sk, start, n, ans: ans.map(({ id, j, g, ok }) => ({ id, j, g, ok: ok ? 1 : 0 })) };
}
const earRunLoad = () => { try { const r = JSON.parse(sessionStorage.getItem(EAR_RUN_KEY)); return r && Date.now() - r.at < 3600000 && Array.isArray(r.ans) ? r.ans : []; } catch (e) { return []; } };
const earRunSave = (ans) => { try { if (ans) sessionStorage.setItem(EAR_RUN_KEY, JSON.stringify({ at: Date.now(), ans })); else sessionStorage.removeItem(EAR_RUN_KEY); } catch (e) {} };
function EarCheck({ onCancel, onDone }) {
  const [ans, setAns] = useState(earRunLoad), [cur, setCur] = useState(() => earCheckNext(ans) || earCheckNext([]));
  const step = earSteps(cur.sk)[cur.j], [q, setQ] = useState(() => earFreshQ(step.conc, step.lv, null)), [given, setGiven] = useState(null), [help, setHelp] = useState(false), gid = EAR_GUIDE_OF[step.d + ':' + step.n];
  const no = ans.length + (given ? 0 : 1);
  const answer = (v) => { if (given) return; let ok = false; try { ok = v !== null && v !== undefined && !!step.conc.check(q, v); } catch (e) {} setGiven({ ans: v, ok, timedOut: false });
    const a = ans.concat([{ id: cur.sk.id, j: cur.j, g: earStageNo(step), ok, two: !!EAR_TWO[step.d + ':' + step.n] }]); setAns(a); earRunSave(a); };
  const nx = given ? earCheckNext(ans) : null;
  const next = () => { stopClicks(); if (!nx) { const e = earCheckSum(ans); saveEarCheck(e); earRunSave(null); onDone(e); return; } const s = earSteps(nx.sk)[nx.j]; setCur(nx); setGiven(null); setQ(earFreshQ(s.conc, s.lv, null)); };
  const Q = step.conc.Question;
  useEarNav('play', true, onCancel);
  if (help && gid) return <EarGuide id={gid} auto onBack={() => setHelp(false)} onStart={() => setHelp(false)}/>;
  return <div data-ear-check={cur.sk.id} data-ear-check-step={step.d + ':' + step.n} data-ear-check-no={no} style={{maxWidth:560,margin:'0 auto'}}>
    <EarTop cx={{ right: gid && !given ? <EarHelp onClick={() => { stopClicks(); setQ(earFreshQ(step.conc, step.lv, q)); setHelp(true); }}/> : null, back: onCancel, cap: t('Question ' + no + ', ' + EAR_CHECK_MAX + ' at most', no + '번째 문제, 많아야 ' + EAR_CHECK_MAX + '개') }}>
      <div style={{height:8,borderRadius:4,background:'var(--navy-line)',overflow:'hidden',margin:'6px 14px 3px'}}><div style={{height:'100%',width:Math.round((given && !nx ? 1 : ans.length / EAR_CHECK_MAX) * 100) + '%',background:'var(--navy)',transition:'width 0.3s'}}/></div></EarTop>
    <EarScope turn={no}>
      <EarStage turn={no}><EarLean noHow={!!gid}><Q key={q.uid || q.key || String(no)} q={q} level={step.lv} given={given} locked={!!given} onAnswer={answer}/></EarLean></EarStage>
      <div data-ep-foot="">{given ? <button type="button" className="primary-btn" style={{minHeight:56,fontSize:18}} data-ear-check-next onClick={next}>{nx ? t('Next →', '다음 →') : t('See your level →', '내 단계 보기 →')}</button>
        : <button type="button" className="ghost-btn" style={{display:'block',margin:'0 auto',minHeight:48,padding:'8px 20px'}} data-ear-check-dunno onClick={() => answer(null)}>{t("I don't know", '모르겠어요')}</button>}</div>
    </EarScope>
  </div>;
}
// each step as a thing you can do: "You can ...", "Next: ..."
const EAR_CAN = {
  'listen-sing:11': 'keep the beat when the music stops', 'listen-3:3': 'tell two beats in a bar from three', 'listen-4:51': 'tell two, three and four beats in a bar apart',
  'ear-prep:2': 'hear if two rhythms are the same', 'listen-sing:12': 'echo a two-bar rhythm', 'listen-write:4': 'clap back a short rhythm', 'listen-23:2': 'clap back a longer rhythm', 'listen-3:4': 'clap it back and say if it is in twos or threes', 'listen-4:15': 'clap back a rhythm with rests and dotted quavers', 'listen-5:4': 'clap back triplets and semiquavers',
  'ear-prep:1': 'hear if a note is low or high', 'listen-sing:1': 'say which of two notes is higher', 'ear-prep:4': 'follow the shape of three notes', 'listen-4:53': 'compare the first and last notes of a tune',
  'listen-write:1': 'hum the note a tune wants to end on', 'listen-4:54': 'tell major from minor',
  'ear-prep:3': 'hear if two tunes are the same', 'listen-sing:13': 'sing three notes back', 'listen-sing:14': 'sing five or six notes back', 'listen-write:11': 'sing a short tune back', 'listen-23:3': 'sing a longer tune back', 'listen-3:5': 'sing back a tune of Grade 3 length', 'listen-7:3': 'remember a two-bar phrase', 'listen-8:3': 'remember a phrase of three or four bars',
  'listen-4:21': 'sing the keynote back', 'listen-4:22': 'count up the scale to a note', 'listen-3:2': 'name a 2nd, 3rd, 4th or 5th', 'listen-4:25': 'name an interval from a 2nd to an 8ve', 'listen-4:26': 'sing and name any interval of a major scale', 'listen-5:1': 'name major and perfect intervals from any note', 'listen-6:1': 'name minor intervals too',
  'listen-23:1': 'pick out one of two notes a 3rd or a 5th apart', 'listen-3:1': 'pick out one of any two notes', 'listen-4:33': 'sing one part of two intervals', 'listen-4:35': 'sing the part you are asked for, from memory', 'listen-5:2': 'sing one part of three intervals', 'listen-6:3': 'sing one part of four intervals', 'listen-7:4': 'sing one part of a six-note phrase', 'listen-8:4': 'sing the lower part with passing notes',
  'listen-4:41': 'hum the middle of a broken chord', 'listen-4:42': 'hum the bottom and the middle of a chord', 'listen-4:43': 'hum the middle of a minor chord', 'listen-4:44': 'hum the middle of an inverted chord', 'listen-4:46': 'hum the middle note of any triad', 'listen-5:3': 'sing all three notes of a triad', 'listen-6:2': 'hear the position of a triad', 'listen-7:1': 'say if a triad is major or minor, and its position', 'listen-8:1': 'hear diminished triads too',
  'listen-4:55': 'hear if the music sounds finished', 'listen-4:56': 'tell perfect from imperfect cadences', 'listen-6:4': 'tell perfect from plagal cadences', 'listen-7:2': 'hear interrupted cadences too', 'listen-8:2': 'name all four cadences',
};
const EAR_WITH = { beat: 'the beat', rhythm: 'rhythm', updown: 'higher or lower', home: 'the home note', sing: 'singing it back', interval: 'intervals', parts: 'hearing the parts', chords: 'chords', cadence: 'cadences' };
// how far each skill has come: the check, and every step passed in practice since
function earLevelRows(ear) {
  return EAR_SKILLS.map(sk => { const st = earSteps(sk), s0 = ear.start[sk.id] || 0, pass = st.map(q => earBest(q.d, q.n) >= 8); let k = 0; while (k < st.length && (k < s0 || pass[k])) k++;
    const known = (ear.ans || []).some(a => a.id === sk.id) || pass.includes(true), last = Math.max(k - 1, pass.lastIndexOf(true)), nx = st.findIndex((q, j) => j >= s0 && !pass[j]);
    return { sk, st, last, nx, asked: known, at: known && last >= 0 ? earStageNo(st[last]) : -1, lo: Math.min(...st.map(earStageNo)), hi: Math.max(...st.map(earStageNo)) }; });
}
const earShort = (g) => (g === 0 ? 'Prelim' : 'Grade ' + g);
function EarLevelLine({ at }) {   // Prelim to Grade 8 on one line, and you
  const W = 340, x = (g) => 34 + g * 34, me = Math.max(-0.55, at);
  return <svg data-level-line={at} viewBox={`0 0 ${W} 74`} role="img" aria-label={at < 0 ? 'You are just before Prelim' : 'You are about ' + earShort(at)} style={{width:'100%',maxWidth:460,display:'block',margin:'0 auto'}}>
    <line x1={x(0) - 19} y1="44" x2={x(8)} y2="44" stroke="rgba(38,41,107,0.25)" strokeWidth="3" strokeLinecap="round"/><line x1={x(0) - 19} y1="44" x2={x(me)} y2="44" stroke="#26296b" strokeWidth="3" strokeLinecap="round"/>
    {EAR_GRADES.map((_, g) => <g key={g}><circle cx={x(g)} cy="44" r="5" fill={g <= at ? '#26296b' : '#fff'} stroke="#26296b" strokeWidth="1.8"/><text x={x(g)} y="67" textAnchor="middle" fontSize="12.5" fontWeight="800" fill={g === at ? '#c0431f' : '#4a4d86'}>{g ? g : 'Prelim'}</text></g>)}
    <circle cx={x(me)} cy="44" r="9.5" fill="#e4572e" stroke="#fff" strokeWidth="2"/><text x={Math.max(20, Math.min(W - 20, x(me)))} y="25" textAnchor="middle" fontSize="15" fontWeight="900" fill="#c0431f">You</text></svg>;
}
function EarCheckResult({ ear, onGrade, onSkill, onStart, onAgain }) {
  const full = React.useContext(EarAccessCx), rows = earLevelRows(ear), L = ear.lvl, A = ear.ans, near = Math.max(0, L), box = { border: '1.5px solid var(--navy-line)', borderRadius: 16, background: '#fff', overflow: 'hidden' };
  const lowA = A.filter(a => a.g <= near), hiA = A.filter(a => a.g > near), okOf = (l) => l.filter(a => a.ok).length;
  const args = { full: true, ear, exam: loadExam(), now: Date.now() }, used = earDoneToday(args.now), picks = [];   // the same choice Start makes, and the two after it
  while (picks.length < 3) { const c = earPick({ ...args, used: used.concat(picks) }); if (!c || picks.some(p => p.x.id === c.x.id)) break; picks.push(c); }
  const P = picks[0], shut = P && !full && !earFree(P.q.d, P.q.n), exam = EAR_GRADES[near], date = new Date(ear.at).toLocaleDateString('en-AU', { day: 'numeric', month: 'short' });
  const head = { fontSize: 12, fontWeight: 900, letterSpacing: '0.1em', textTransform: 'uppercase', color: 'var(--coral)' }, serif = "'Playfair Display', Georgia, serif", h2 = { fontFamily: serif, fontSize: 24, fontWeight: 900, color: 'var(--navy)', textAlign: 'center', lineHeight: 1.2, margin: '36px 0 12px' };
  const strong = L < 0 ? [] : rows.filter(r => r.asked && r.at > L && r.at >= 0).sort((a, b) => b.at - a.at).slice(0, 2), weak = rows.filter(r => r.asked && r.lo <= L && r.at < Math.min(L, r.hi)).sort((a, b) => a.at - b.at).slice(0, 2), names = (l) => l.map(r => r.sk.en).join(' and ');
  return <div data-ear-result={L} data-ear-got={okOf(A)} style={{maxWidth:520,margin:'0 auto'}}>
    <div style={{textAlign:'center'}}><div style={head}>{'Your ear · ' + date}</div>
      <div data-ear-level="" style={{fontFamily:serif,fontSize:'clamp(30px, 8.4vw, 42px)',fontWeight:900,color:'var(--navy)',lineHeight:1.12,margin:'6px 0 10px',textWrap:'balance'}}>{L < 0 ? 'You are at the start' : 'You are about ' + earShort(L)}</div></div>
    <EarLevelLine at={L}/>
    <div data-ear-level-why="" style={{textAlign:'center',fontSize:16,fontWeight:600,color:'#4a4d86',lineHeight:1.5,margin:'8px 0 0',textWrap:'balance'}}>
      {'Questions up to ' + earShort(near) + ': '}<span style={{whiteSpace:'nowrap'}}>{okOf(lowA) + ' of ' + lowA.length + ' right.'}</span>{hiA.length ? <> <span style={{whiteSpace:'nowrap'}}>{'Harder ones: ' + okOf(hiA) + ' of ' + hiA.length + '.'}</span></> : null}
      {strong.length ? <><br/>{'Ahead: '}<b style={{color:'var(--navy)'}}>{names(strong)}</b>{'.'}</> : null}{weak.length ? <>{strong.length ? ' ' : <br/>}{'Behind: '}<b style={{color:'#c0431f'}}>{names(weak)}</b>{'.'}</> : null}</div>
    {P && <div data-ear-start-with={P.x.id} style={{textAlign:'center',border:'2px solid var(--navy)',borderRadius:18,padding:'16px 18px 18px',margin:'22px 0 0'}}>
      <div style={{fontFamily:serif,fontSize:26,fontWeight:900,color:'var(--navy)',lineHeight:1.15,textWrap:'balance'}}>{'Start with ' + (shut ? earShort(near) : EAR_WITH[P.x.id])}</div>
      <div data-ear-start-why="" style={{fontSize:16,fontWeight:600,color:'#4a4d86',lineHeight:1.45,margin:'6px 0 14px',textWrap:'balance'}}>{shut ? 'Its first test is open, every step of it.' : 'Learn to ' + EAR_CAN[P.q.d + ':' + P.q.n] + '.'}</div>
      <button type="button" className="primary-btn" data-ear-result-go={shut ? 'grade' : 'step'} style={{width:'100%',minHeight:58,fontSize:19}} onClick={shut ? () => onGrade(exam) : () => onStart(P)}>▶ Start</button>
      {!shut && picks.length > 1 && <div data-ear-then="" style={{fontSize:15.5,fontWeight:700,color:'var(--navy)',lineHeight:1.45,margin:'12px 0 0',textWrap:'balance'}}>{'Then: ' + picks.slice(1).map((c, k) => (k + 2) + '. ' + c.x.en).join('  ·  ')}</div>}
    </div>}
    <h2 style={h2}>Skill by skill</h2>
    <div data-ear-rows="" style={box}>{rows.map((r, k) => { const no = picks.findIndex(p => p.x.id === r.sk.id), later = !r.asked, key = (j) => EAR_CAN[r.st[j].d + ':' + r.st[j].n];
      return <button key={r.sk.id} type="button" data-ear-result-row={r.sk.id} data-at={r.at} data-asked={r.asked ? '1' : '0'} onClick={() => onSkill(r.sk.id)} style={{display:'block',width:'100%',textAlign:'left',padding:'13px 16px',border:'none',borderTop:k ? '1px solid var(--navy-line)' : 'none',background:'#fff',font:'inherit',color:'var(--navy)',cursor:'pointer'}}>
        <span style={{display:'flex',alignItems:'center',gap:8}}>{no >= 0 && !shut && <span data-row-no="" style={{width:23,height:23,borderRadius:'50%',background:'#c0431f',color:'#fff',fontSize:13,fontWeight:900,display:'inline-flex',alignItems:'center',justifyContent:'center',flex:'none'}}>{no + 1}</span>}
          <b style={{fontSize:17,fontWeight:900}}>{r.sk.en}</b><span style={{marginLeft:'auto',fontSize:14.5,fontWeight:900,color:later ? 'var(--muted)' : 'var(--navy)',whiteSpace:'nowrap'}}>{later ? 'from ' + earShort(r.lo) : r.at < 0 ? 'not yet' : earShort(r.at)}</span></span>
        <span aria-hidden="true" style={{display:'grid',gridTemplateColumns:'repeat(9, 1fr)',gap:3,margin:'8px 0 7px'}}>{EAR_GRADES.map((_, g) => <span key={g} style={{height:8,borderRadius:4,background:g < r.lo || g > r.hi ? 'transparent' : g <= r.at ? 'var(--navy)' : 'rgba(38,41,107,0.13)'}}/>)}</span>
        <span style={{display:'block',fontSize:14.5,fontWeight:600,color:'#4a4d86',lineHeight:1.45}}>{r.last >= 0 && r.asked ? <>{'You can ' + key(r.last) + '.'}<br/></> : r.asked ? null : <>Not asked this time.<br/></>}{r.nx < 0 ? 'That is its last step.' : 'Next: ' + key(r.nx) + '.'}</span></button>; })}</div>
    <div data-ear-map-say="" style={{textAlign:'center',fontSize:14,fontWeight:600,color:'var(--muted)',lineHeight:1.45,margin:'10px 0 0',textWrap:'balance'}}>Each bar runs from Prelim to Grade 8 and fills as you practise.<br/>{'A first guess, from ' + A.length + ' questions.'}</div>
    <div style={{display:'flex',gap:8,flexWrap:'wrap',justifyContent:'center',margin:'20px 0 0'}}>
      <button type="button" className="ghost-btn" data-ear-result-grade="" style={{minHeight:48}} onClick={() => onGrade(exam)}>{'For an exam: try ' + earShort(near) + ' ›'}</button>
      <button type="button" className="ghost-btn" style={{minHeight:48}} data-ear-again="" onClick={onAgain}>Find my level again</button></div>
  </div>;
}
