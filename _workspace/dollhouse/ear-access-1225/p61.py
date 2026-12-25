#!/usr/bin/env python3
"""p61: the ear check's result, as a picture of the child's ear (her 26 Dec 2026 01:23 "그래프적으로 상세하게 뭘 공부해야할지 ... 성격테스트
받는것 처럼"). On p60. What the check knows is nine answers, so the page says only that, and grows with practice:
  what kind of ear   one line from the three families (rhythm, tunes, harmony): the ones with the most right answers
  the ear map        nine skills round a circle. Inner ring: start here; middle: right in the check; the rim: every step practised.
                     Steps passed in practice since then move a point outwards, so the map is worth coming back to
  practise next      two skills: the missed ones first, then the lowest next step; why it helps, and Start
  all nine           folded. The old page called a skill "Dig in here" for having a long ladder, even when its answer was right."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'EAR_FAMILY' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
i = s.index("function EarCheckResult({"); j = s.index("function EarOnly() {", i)
s = s[:i] + r"""const EAR_FAMILY = { beat: 'r', rhythm: 'r', updown: 't', home: 't', sing: 't', interval: 't', parts: 'h', chords: 'h', cadence: 'h' };
const EAR_FAM = { r: [['rhythm', '리듬'], ['You feel the beat and remember its patterns.', '박을 느끼고 리듬을 기억해요.']],
  t: [['tunes', '선율'], ['You follow a tune and know where it is going.', '선율을 따라가고 어디로 가는지 알아요.']],
  h: [['harmony', '화음'], ['You hear more than one note at a time.', '한 번에 여러 음을 들어요.']] };
const EAR_ABOUT = {   // [on the map, why it helps at the piano]
  beat: [['Beat', '박'], ['It keeps your playing steady.', '연주가 흔들리지 않아요.']],
  rhythm: [['Rhythm', '리듬'], ['It helps you play a rhythm you have only heard.', '듣기만 한 리듬도 칠 수 있게 도와줘요.']],
  updown: [['Up or down', '위, 아래'], ['It helps you notice a wrong note yourself.', '틀린 음을 스스로 알아채게 도와줘요.']],
  home: [['Home note', '집 음'], ['It helps you hear the key of a piece.', '곡의 조를 듣는 데 도움이 돼요.']],
  sing: [['Sing back', '따라 부르기'], ['It helps you remember your pieces.', '곡을 기억하는 데 도움이 돼요.']],
  interval: [['Intervals', '음정'], ['It helps you hear a note before you play it.', '치기 전에 음을 떠올리게 도와줘요.']],
  parts: [['Two parts', '두 성부'], ['It helps you hear both hands as you play.', '치면서 두 손을 모두 듣게 도와줘요.']],
  chords: [['Chords', '화음'], ['It helps you hear every note inside a chord.', '화음 속의 음을 하나하나 듣게 도와줘요.']],
  cadence: [['Endings', '끝맺음'], ['It helps you hear where a phrase ends.', '프레이즈가 끝나는 곳을 듣게 도와줘요.']],
};
// how far each skill has come: the check's start, and every step passed in practice since
function earMapRows(start) {
  return EAR_SKILLS.map(sk => { const st = earSteps(sk), s0 = (start && start[sk.id]) || 0; if (!st.length) return null;
    let lvl = 0; while (lvl < st.length && (lvl < s0 || earBest(st[lvl].d, st[lvl].n) >= 8)) lvl++;
    const n = st.length, done = st.every(q => earBest(q.d, q.n) >= 8), got = s0 > 0, deep = st.filter((q, k) => k >= s0 && earBest(q.d, q.n) >= 8).length;
    const v = done ? 1 : lvl === 0 ? 0.3 : got ? Math.min(0.94, 0.62 + 0.34 * deep / Math.max(1, n - s0)) : Math.min(0.94, 0.3 + 0.64 * lvl / n);
    const nextJ = st.findIndex((q, k) => k >= Math.min(s0, n - 1) && !(earBest(q.d, q.n) >= 8));
    return { sk, st, s0, got, lvl, done, v, next: nextJ }; }).filter(Boolean);
}
function EarMap({ rows, mark }) {
  const cx = 190, cy = 158, R = 104, n = rows.length, pt = (k, r) => { const a = -Math.PI / 2 + k * 2 * Math.PI / n; return [cx + Math.cos(a) * R * r, cy + Math.sin(a) * R * r]; };
  const ring = (r) => rows.map((_, k) => pt(k, r).map(x => x.toFixed(1)).join(',')).join(' '), N = '#26296b', C = '#e4572e';
  return <svg data-ear-map={rows.map(x => x.v.toFixed(2)).join(' ')} viewBox="-12 14 404 284" role="img" aria-label={t('Your ear map: ' + rows.map(x => x.sk.en + (x.done ? ', every step done' : x.lvl ? ', started' : ', start here')).join('; '), '나의 귀 지도')} style={{width:'100%',maxWidth:460,display:'block',margin:'0 auto'}}>
    <style>{'@keyframes earMap{from{transform:scale(0.15);opacity:0}to{transform:none;opacity:1}}@media (prefers-reduced-motion:reduce){[data-ear-map] g{animation:none!important}}'}</style>
    {[0.3, 0.62, 1].map(r => <polygon key={r} points={ring(r)} fill="none" stroke={N} strokeOpacity={r === 1 ? 0.4 : 0.2} strokeWidth="1.2"/>)}
    {rows.map((_, k) => { const [x, y] = pt(k, 1); return <line key={k} x1={cx} y1={cy} x2={x} y2={y} stroke={N} strokeOpacity="0.13" strokeWidth="1"/>; })}
    <g style={{transformOrigin:cx + 'px ' + cy + 'px',animation:'earMap 0.7s ease-out both'}}>
      <polygon points={rows.map((x, k) => pt(k, x.v).map(z => z.toFixed(1)).join(',')).join(' ')} fill={N} fillOpacity="0.16" stroke={N} strokeWidth="2.4" strokeLinejoin="round"/>
      {rows.map((x, k) => { const [px, py] = pt(k, x.v), m = mark.includes(x.sk.id); return <circle key={k} cx={px} cy={py} r={m ? 6.5 : 4.6} fill={m ? C : N} stroke="#fff" strokeWidth="1.6"/>; })}</g>
    {rows.map((x, k) => { const [px, py] = pt(k, 1.13), c = (px - cx) / R, m = mark.includes(x.sk.id), l = EAR_ABOUT[x.sk.id][0];
      return <text key={k} x={px} y={py + (py < cy - 90 ? 0 : py > cy + 90 ? 9 : 5)} textAnchor={c > 0.25 ? 'start' : c < -0.25 ? 'end' : 'middle'} fontSize="14" fontWeight={m ? 900 : 700} fill={m ? '#c0431f' : N}>{t(l[0], l[1])}</text>; })}
  </svg>;
}
function EarCheckResult({ ear, onGrade, onSkill, onStart, onAgain }) {
  const full = React.useContext(EarAccessCx), [all, setAll] = useState(false);
  const rows = earMapRows(ear.start), nGot = rows.filter(x => x.got).length, N = rows.length;
  const rank = (x) => { const g = EAR_GRADES.indexOf((x.st[x.next] || {}).stage); return (x.lvl === 0 ? 0 : 1000) + (g < 0 ? 99 : g) * 10; };
  const next = rows.filter(x => !x.done && x.next >= 0).map((x, k) => ({ x, r: rank(x) + k / 10 })).sort((a, b) => a.r - b.r).slice(0, 2).map(y => y.x);
  const fam = ['r', 't', 'h'].map(f => { const r = rows.filter(x => EAR_FAMILY[x.sk.id] === f); return { f, q: r.filter(x => x.got).length / Math.max(1, r.length) }; }), hi = Math.max(...fam.map(x => x.q)), best = fam.filter(x => x.q === hi).map(x => x.f);
  const name = (k) => best.map(f => EAR_FAM[f][0][k]);
  const kind = nGot === N ? t('An all-round ear', '골고루 듣는 귀') : nGot === 0 ? t('An ear ready to begin', '이제 시작하는 귀') : best.length === 3 ? t('A balanced ear', '고르게 자라는 귀') : t('An ear for ' + name(0).join(' and '), name(1).join('과 ') + '에 강한 귀');
  const say = nGot === N ? t('You got one of every kind. Now each one goes further.', '아홉 가지를 모두 맞혔어요. 이제 하나씩 더 깊이 가요.') : nGot === 0 ? t('Everyone starts here. Begin with step 1.', '모두 여기서 시작해요. 1단계부터 해 봐요.') : best.length === 3 ? t('Rhythm, tunes and harmony are growing together.', '리듬, 선율, 화음이 함께 자라고 있어요.') : best.map(f => t(EAR_FAM[f][1][0], EAR_FAM[f][1][1])).join(' ');
  const ready = earReady(ear.start), nextG = ready || EAR_GRADES[0];
  const date = new Date(ear.at).toLocaleDateString(LANG === 'ko' ? 'ko-KR' : 'en-AU', { day: 'numeric', month: 'short' });
  const head = { fontSize: 12, fontWeight: 900, letterSpacing: '0.1em', textTransform: 'uppercase', color: 'var(--coral)' };
  return <div data-ear-result={ready || 'none'} data-ear-got={nGot}>
    <div style={{textAlign:'center'}}>
      <div style={head}>{t('Your ear · ' + date, '나의 귀 · ' + date)}</div>
      <div data-ear-kind="" style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:'clamp(28px, 8vw, 40px)',fontWeight:900,color:'var(--navy)',lineHeight:1.12,margin:'6px 0 8px',textWrap:'balance'}}>{kind}</div>
      <div style={{fontSize:16.5,fontWeight:600,color:'#4a4d86',lineHeight:1.45,textWrap:'balance'}}>{say}</div>
    </div>
    <div style={{margin:'14px 0 2px'}}><EarMap rows={rows} mark={rows.filter(x => !x.got && x.lvl === 0).map(x => x.sk.id)}/></div>
    <div data-ear-map-say="" style={{textAlign:'center',fontSize:14,fontWeight:600,color:'var(--muted)',lineHeight:1.45,margin:'0 0 22px',textWrap:'balance'}}>{t(nGot + ' of ' + N + ' right in the check. Practise a step, and its point moves outwards.', '진단에서 ' + N + '개 중 ' + nGot + '개 정답. 한 단계를 연습하면 점이 바깥으로 자라요.')}</div>
    {next.length > 0 && <><div style={{...head,margin:'0 2px 8px'}}>{t('Practise next', '다음에 연습할 것')}</div>
    {next.map((x, k) => <div key={x.sk.id} data-ear-result-skill={x.sk.id} data-start={x.next} data-dig="1" style={{border:(k ? '1.5px solid var(--navy-line)' : '2px solid var(--navy)'),borderRadius:18,background:'#fff',padding:'16px 18px',margin:'0 0 12px'}}>
      <div style={{display:'grid',gridTemplateColumns:'minmax(0, 1fr) minmax(84px, 30%)',gap:12,alignItems:'center'}}><div>
        <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:23,fontWeight:900,color:'var(--navy)',lineHeight:1.15}}>{t(x.sk.en, x.sk.ko)}</div>
        <div style={{fontSize:15,fontWeight:600,color:'var(--navy)',lineHeight:1.4,margin:'4px 0 0'}}>{t(EAR_ABOUT[x.sk.id][1][0], EAR_ABOUT[x.sk.id][1][1])}</div></div><EarPic id={x.sk.id}/></div>
      <div style={{fontSize:14,fontWeight:600,color:'var(--muted)',lineHeight:1.4,margin:'10px 0 12px'}}>{t('Step ' + (x.next + 1) + ' of ' + x.st.length, x.st.length + '단계 중 ' + (x.next + 1) + '단계')} · {x.st[x.next].name}</div>
      {full || earFree(x.st[x.next].d, x.st[x.next].n) ? <button type="button" className={k ? 'ghost-btn' : 'primary-btn'} data-ear-result-go={x.sk.id} style={{width:'100%',minHeight:50,fontSize:16.5}} onClick={() => onStart(x.sk.id)}>{t('▶ Start', '▶ 시작')}</button>
        : <button type="button" className="ghost-btn" data-ear-result-go={x.sk.id} data-shut="1" style={{width:'100%',minHeight:50,fontSize:16.5}} onClick={() => onSkill(x.sk.id)}>{t('See the steps ›', '단계 보기 ›')}</button>}
    </div>)}</>}
    <button type="button" data-ear-result-all="" aria-expanded={all} onClick={() => setAll(v => !v)} style={{display:'grid',gridTemplateColumns:'1fr auto',width:'100%',textAlign:'left',padding:'14px 16px',border:'1.5px solid var(--navy-line)',borderRadius:14,background:'#fff',font:'inherit',fontSize:16,fontWeight:800,color:'var(--navy)',cursor:'pointer'}}><span>{t('All nine skills', '아홉 가지 모두')}</span><span>{all ? '–' : '+'}</span></button>
    {all && <div style={{border:'1.5px solid var(--navy-line)',borderRadius:14,background:'#fff',overflow:'hidden',marginTop:8}}>{rows.map((x, k) => <button key={x.sk.id} type="button" data-ear-result-row={x.sk.id} data-got={x.got ? '1' : '0'} onClick={() => onSkill(x.sk.id)} style={{display:'grid',gridTemplateColumns:'24px 1fr',gap:10,width:'100%',textAlign:'left',padding:'12px 14px',border:'none',borderTop:k ? '1px solid var(--navy-line)' : 'none',background:'#fff',font:'inherit',color:'var(--navy)',cursor:'pointer'}}>
      <span style={{fontSize:16,fontWeight:900,color:x.got ? 'var(--good)' : 'var(--coral)'}}>{x.got ? '✓' : '✗'}</span>
      <span><span style={{display:'block',fontSize:16,fontWeight:800}}>{t(x.sk.en, x.sk.ko)}</span><span style={{display:'block',fontSize:13.5,color:'var(--muted)',lineHeight:1.4}}>{x.done || x.next < 0 ? t('Every step done', '모든 단계 통과') : t('Next, step ' + (x.next + 1) + ': ' + x.st[x.next].name, '다음 ' + (x.next + 1) + '단계: ' + x.st[x.next].name)}</span></span></button>)}</div>}
    <div style={{display:'flex',gap:8,flexWrap:'wrap',justifyContent:'center',margin:'18px 0 0'}}>
      <button type="button" className="ghost-btn" data-ear-result-grade="" style={{minHeight:46}} onClick={() => onGrade(nextG)}>{t(earGradeName(nextG) + ' tests ›', earGradeName(nextG) + ' 문항 ›')}</button>
      <button type="button" className="ghost-btn" style={{minHeight:46}} onClick={onAgain}>{t('Do the check again', '진단 다시 하기')}</button></div>
  </div>;
}
""" + s[j:]
rep("onSkill={(id) => { setSkNext(false); setSk(id); top(); }} onAgain=", "onSkill={(id) => open(id, false)} onStart={(id) => open(id, true)} onAgain=")
rep("{mode === 'skills' ? t('← All skills', '← 모든 기술') :", "{mode === 'skills' ? t('← All skills', '← 모든 기술') : mode === 'result' ? t('← Your ear', '← 나의 귀') :")
rep("    {ear && <button type=\"button\" className=\"ghost-btn\" data-ear-check-see=\"\" style={{display:'block',margin:'16px auto 0',minHeight:46}} onClick={() => setMode('result')}>{t('Your ear check result', '내 청음 진단 결과')}</button>}\n", "")
rep("onClick={() => setMode('check')}>{t('Ear check, 3 minutes ›', '청음 진단, 3분 ›')}</button></div>}", "onClick={() => setMode('check')}>{t('Ear check, 3 minutes ›', '청음 진단, 3분 ›')}</button></div>}\n      {ear && <button type=\"button\" className=\"ghost-btn\" data-ear-check-see=\"\" style={{marginTop:10,minHeight:46,padding:'6px 18px'}} onClick={() => { setMode('result'); top(); }}>{t('Your ear map ›', '나의 귀 지도 ›')}</button>}")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p61 applied to', F)
