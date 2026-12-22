#!/usr/bin/env python3
"""p29 (her 23 Dec 00:00 "이 페이지 디자인 맘에 안들어", A "다음 한 걸음만 크게", 00:08 "가"): the ear training home on one
focus. One big NEXT card (the next step of the first unfinished skill, ▶ Start opens it); the skills as one list with a thin
progress bar each; exam practice as one row of chips; the ear check as a small line at the foot. Navy + coral on white;
Playfair for the page's three headings only, Inter for everything else. The ladder opens on the next step when asked (openNext)."""
import sys
P = 'drills.src.html'
src = open(P, encoding='utf-8').read()

def once(s, a, b, where):
    n = s.count(a)
    if n != 1:
        sys.exit('%s: expected 1, found %d: %r' % (where, n, a[:90]))
    return s.replace(a, b)

if 'data-ear-next' in src:
    sys.exit('already applied')

# SkillLadder: open the next step straight away when asked
src = once(src, "function SkillLadder({ skill, ear }) {\n  const steps = earSteps(skill);\n  const [open, setOpen] = useState(null), [, bump] = useState(0);",
           "function SkillLadder({ skill, ear, openNext }) {\n  const steps = earSteps(skill);\n  const [open, setOpen] = useState(() => { if (!openNext) return null; const c = ear && ear.start && ear.start[skill.id] != null ? ear.start[skill.id] : 0, j = steps.findIndex((s, k) => k >= c && !(earBest(s.d, s.n) >= 8)); return j >= 0 ? j : null; }), [, bump] = useState(0);", 'ladder')

a = src.index('function EarSkillsHome(')
b = src.index('\n}\n', a) + 3
s = src[a:b]
s = once(s, "const [sk, setSk] = useState(null), [mode, setMode]", "const [sk, setSk] = useState(null), [skNext, setSkNext] = useState(false), [mode, setMode]", 'home state')
s = once(s, "<SkillLadder skill={S} ear={ear}/>", "<SkillLadder skill={S} ear={ear} openNext={skNext}/>", 'home ladder')
s = once(s, "onSkill={(id) => { setSk(id); top(); }}", "onSkill={(id) => { setSkNext(false); setSk(id); top(); }}", 'home result skill')
i = s.index("  const order = [ex, sugg]")
NEW = r'''  const order = [ex, sugg].filter((g, j, a) => g && EAR_GRADES.includes(g) && a.indexOf(g) === j);
  const grades = order.concat(EAR_GRADES.filter(g => !order.includes(g)));
  // the next step: the first skill with a step not yet at 8 of 10 (from the ear check's start, if there is one)
  const nx = (() => { for (const x of EAR_SKILLS) { const st = earSteps(x); if (!st.length) continue; const c = ear && ear.start && ear.start[x.id] != null ? ear.start[x.id] : 0, j = st.findIndex((q, k) => k >= c && !(earBest(q.d, q.n) >= 8)); if (j >= 0) return { x, j, q: st[j], n: st.length }; } return null; })();
  const open = (id, next) => { setSkNext(!!next); setSk(id); top(); };
  const H = (en, ko) => <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:20,fontWeight:900,color:'var(--navy)',margin:'22px 0 8px'}}>{t(en, ko)}</div>;
  return <div data-ear-home="2">
    {nx ? <div data-ear-next={nx.x.id + ':' + nx.j} style={{border:'2px solid var(--navy)',borderRadius:18,background:'#fff',padding:'18px 18px 16px'}}>
      <div style={{fontSize:12,fontWeight:900,letterSpacing:'0.1em',textTransform:'uppercase',color:'var(--coral)'}}>{t('Next', '다음')}</div>
      <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:26,fontWeight:900,color:'var(--navy)',lineHeight:1.15,margin:'4px 0 4px'}}>{t(nx.x.en, nx.x.ko)}</div>
      <div style={{fontSize:15,color:'var(--navy)',fontWeight:600,margin:'0 0 14px'}}>{t('Step ' + (nx.j + 1) + ' of ' + nx.n, nx.n + '단계 중 ' + (nx.j + 1) + '단계')} · {nx.q.name}</div>
      <button type="button" className="primary-btn" data-ear-next-go style={{width:'100%',maxWidth:320,minHeight:52,fontSize:17}} onClick={() => open(nx.x.id, true)}>{t('▶ Start', '▶ 시작')}</button>
    </div> : <div data-ear-next="done" style={{border:'2px solid var(--navy)',borderRadius:18,background:'#fff',padding:'18px',fontSize:16,fontWeight:700,color:'var(--navy)'}}>{t('Every step done. Try a mock exam below.', '모든 단계를 마쳤어요. 아래에서 모의시험을 해 봐요.')}</div>}
    {H('Skills', '기술')}
    <div style={{border:'1.5px solid var(--navy-line)',borderRadius:14,background:'#fff',overflow:'hidden'}}>
      {EAR_SKILLS.map((x, k) => { const st = earSteps(x), done = st.filter(q => earBest(q.d, q.n) >= 8).length, here = nx && nx.x.id === x.id;
        return <button key={x.id} type="button" data-ear-skill-card={x.id} onClick={() => open(x.id, false)} style={{display:'grid',gridTemplateColumns:'1fr 96px 44px',gap:12,alignItems:'center',width:'100%',textAlign:'left',padding:'13px 14px',border:'none',borderTop:k ? '1px solid var(--navy-line)' : 'none',background:'#fff',cursor:'pointer',font:'inherit',color:'var(--navy)'}}>
          <span style={{fontSize:16,fontWeight:here ? 900 : 700,minWidth:0}}>{t(x.en, x.ko)}</span>
          <span style={{height:6,borderRadius:3,background:'var(--navy-line)',overflow:'hidden'}}><span style={{display:'block',height:'100%',width:(st.length ? done / st.length * 100 : 0) + '%',background:'var(--navy)'}}/></span>
          <span style={{fontSize:13,fontWeight:800,color:'var(--muted)',textAlign:'right'}}>{done}/{st.length}</span>
        </button>; })}
    </div>
    {H('Exam practice', '시험 연습')}
    <div style={{display:'flex',flexWrap:'wrap',gap:8}}>
      {grades.map(g => { const r = rooms.find(x => ROOM_GRADE[x.id] === g); if (!r) return null; const mine = g === ex, sug = g === sugg;
        return <button key={g} type="button" data-ear-grade={g} title={mine ? t('My exam', '내 시험') : sug ? t('Suggested', '추천') : undefined} onClick={() => onGrade(g)}
          style={{padding:'9px 15px',borderRadius:999,border:'1.5px solid ' + (mine || sug ? 'var(--coral)' : 'var(--navy-line)'),background:'#fff',color:'var(--navy)',fontSize:14.5,fontWeight:800,cursor:'pointer',font:'inherit'}}>{earGradeName(g)}{mine ? ' · ' + t('my exam', '내 시험') : ''}</button>; })}
    </div>
    <div data-ear-check-card={ear ? 'done' : 'new'} style={{marginTop:24,paddingTop:14,borderTop:'1px solid var(--navy-line)',fontSize:14,color:'var(--muted)',display:'flex',gap:10,flexWrap:'wrap',alignItems:'center'}}>
      {ear ? <><span>{t('Your ear check:', '내 청음 진단:')}</span>
        <button type="button" className="ghost-btn" style={{minHeight:36,padding:'4px 12px'}} onClick={() => setMode('result')}>{t('See the result', '결과 보기')}</button>
        <button type="button" className="ghost-btn" style={{minHeight:36,padding:'4px 12px'}} data-ear-check-start onClick={() => setMode('check')}>{t('Do it again', '다시 하기')}</button></>
        : <><span>{t('Not sure where to start?', '어디서 시작할지 모르겠다면?')}</span>
        <button type="button" className="ghost-btn" style={{minHeight:36,padding:'4px 12px'}} data-ear-check-start onClick={() => setMode('check')}>{t('Ear check, 3 minutes ›', '청음 진단, 3분 ›')}</button></>}
    </div>
  </div>;
}
'''
s = s[:i] + NEW
src = src[:a] + s + src[b:]
open(P, 'w', encoding='utf-8').write(src)
print('p29 applied')
