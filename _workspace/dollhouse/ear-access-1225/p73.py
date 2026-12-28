#!/usr/bin/env python3
"""p73 (28 Dec 2026, her 20:14 "처음 들어왔을 때 테스트를 할 수있게 단계별로 하나씩 나누는게 낫겠다 ... 질문으로 시작해서 버튼 누르게"): the ear home
is one question and three buttons; what stood under it on one page is now one page each. Run after p72, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'const EarDo = ' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
def cut(a, b):   # from a up to (not with) b
    i = s.index(a); j = s.index(b, i); return i, j
# the parts of the old page
i0, i1 = cut("  return <div data-ear-home=\"5\">\n", "// ─── The ear check (her 21 Dec 21:11-21:13")
old = s[i0:i1]
di = old.index("    {(() => { const p = earPlan(pickArgs()), first"); de = old.index("      </div>; })()}\n") + len("      </div>; })()}\n")
day = old[di:de]
gi = old.index("    <div data-ear-exam>\n"); ge = old.index("    <EarPart id=\"own\""); exam = old[gi:ge]
oi = old.index("    <button type=\"button\" data-ear-read onClick"); oe = old.rindex("  </div>;\n}"); own = old[oi:oe]
fi = day.index("      if (first) return "); fe = day.index("      return <div data-ear-next={over"); day = day[:fi] + day[fe:]
a = "first = !ear && !EAR_SKILLS.some(x => earSteps(x).some(q => earHist(q).length)), "; assert day.count(a) == 1; day = day.replace(a, "")
a = "repeat(5,minmax(0,1fr));gap:8px 6px}.ear-grades button{height:48px}@media(min-width:560px){.ear-grades{grid-template-columns:minmax(76px,1.7fr) repeat(8,minmax(0,1fr))}}"; assert exam.count(a) == 1
exam = exam.replace(a, "repeat(3,minmax(0,1fr));gap:10px}.ear-grades button{height:64px}")
a = "borderRadius:24,"; assert exam.count(a) == 1; exam = exam.replace(a, "borderRadius:16,")
a = "fontSize:14.5,fontWeight:800,cursor:'pointer'}}>{g === 'Prelim' ? t('Prelim', '프렐림') : g.replace('Grade ', '')}"; assert exam.count(a) == 1
exam = exam.replace(a, "fontSize:17,fontWeight:900,cursor:'pointer'}}>{earGradeName(g)}")
new = """  // p73: one question on a screen, buttons for its answers
  const back = <button type="button" className="ghost-btn" data-ear-back="" style={{margin:'0 0 18px'}} onClick={() => { setMode('home'); top(); }}>{t('← Ear training', '← 청음')}</button>;
  if (mode === 'day') return <div data-ear-page="day" style={{maxWidth:520,margin:'0 auto'}}>{back}
""" + day + """  </div>;
  if (mode === 'exam') return <div data-ear-page="exam" style={{maxWidth:520,margin:'0 auto'}}>{back}<EarAsk>{t('Which grade is your exam?', '몇 급 시험이에요?')}</EarAsk>
""" + exam + """  </div>;
  if (mode === 'own') return <div data-ear-page="own" style={{maxWidth:520,margin:'0 auto'}}>{back}<EarAsk>{t('What would you like to practise?', '무엇을 연습할까요?')}</EarAsk>
""" + own + """  </div>;
  const plan = earPlan(pickArgs()), first = !ear && !EAR_SKILLS.some(x => earSteps(x).some(q => earHist(q).length));
  const go = (m) => { setMode(m); top(); };
  return <div data-ear-home="6" style={{maxWidth:520,margin:'0 auto'}}>
    <EarAsk>{t('What would you like to do?', '무엇을 할까요?')}</EarAsk>
    {first ? <EarDo id="test" main attr={{ 'data-ear-check-start': '' }} title={t('Test my ear', '내 귀 테스트하기')} line={t('9 short questions to find your level.', '짧은 아홉 문제로 내 단계를 찾아요.')} go={() => go('check')}/>
      : <EarDo id="day" main title={t('Practise for today', '오늘 연습하기')} line={!plan.next.length ? t('Done for today ✓', '오늘은 끝 ✓') : plan.done.length ? t((EAR_TODAY - plan.done.length) + ' to go', EAR_TODAY - plan.done.length + '개 남았어요') : t('Three short rounds, chosen for you.', '골라 드리는 짧은 세 판.')} go={() => go('day')}/>}
    <EarDo id="exam" title={t('Get ready for an exam', '시험 준비하기')} line={ex ? t('Your grade: ' + (ex === 'Prelim' ? 'Prelim' : ex), '내 급수: ' + earGradeName(ex)) : t('Choose your grade.', '급수를 골라요.')} go={() => go('exam')}/>
    <EarDo id="own" title={t('Choose for myself', '직접 고르기')} line={t('Rhythm reading and all nine skills.', '리듬 읽기와 아홉 가지 기술.')} go={() => go('own')}/>
  </div>;
}
"""
s = s[:i0] + new + s[i1:]
# the pieces
i, j = cut("function EarPart({ id, title, line, first })", "function EarSkillsHome(")
s = s[:i] + """const EarAsk = ({ children }) => <h2 data-ear-ask="" style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:30,fontWeight:900,color:'var(--navy)',lineHeight:1.18,textAlign:'center',textWrap:'balance',margin:'4px 0 22px'}}>{children}</h2>;
const EarDo = ({ id, title, line, main, go, attr }) => <button type="button" data-ear-do={id} {...(attr || {})} onClick={go} style={{display:'grid',gridTemplateColumns:'minmax(0, 1fr) auto',gap:12,alignItems:'center',width:'100%',textAlign:'left',minHeight:84,margin:'0 0 12px',padding:'16px 20px',borderRadius:18,border:(main ? '2px' : '1.5px') + ' solid ' + (main ? 'var(--navy)' : 'var(--navy-line)'),background:main ? 'var(--navy)' : '#fff',color:main ? '#fff' : 'var(--navy)',cursor:'pointer',font:'inherit'}}>
  <span><span style={{display:'block',fontSize:20,fontWeight:900,lineHeight:1.25}}>{title}</span><span style={{display:'block',fontSize:15.5,fontWeight:600,lineHeight:1.4,marginTop:3,color:main ? '#fff' : '#4a4d86'}}>{line}</span></span><span aria-hidden="true" style={{fontSize:24,fontWeight:900}}>›</span></button>;
""" + s[j:]
# back from a daily round goes to the day's page; the words under the big title said the question before it was asked
sub("useEarNav('play', mode === 'today' && !!cur, () => { stopClicks(); setMode('home'); });", "useEarNav('play', mode === 'today' && !!cur, () => { stopClicks(); setMode('day'); });")
sub("back={() => { stopClicks(); setMode('home'); }} next={nextOf}/>; }", "back={() => { stopClicks(); setMode('day'); }} next={nextOf}/>; }")
i = s.index("    <div style={{fontSize:17,color:'#4a4d86',margin:'10px 0 0'}}>{t('A little every day, or get ready for an exam.'"); j = s.index("\n", i) + 1; s = s[:i] + s[j:]
sub("t('Choose ' + at + ' under “For your exam”.', '“시험 준비”에서 ' + at + '을(를) 골라요.')", "t('Choose “Get ready for an exam”, then ' + at + '.', '“시험 준비하기”에서 ' + at + '을(를) 골라요.')")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p73')
