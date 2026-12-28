#!/usr/bin/env python3
"""p75 (28 Dec 2026, her 20:53 "바로 9스킬을 보여주자 이 3가지를 먼저 거칠 이유가 없는 듯"): Choose for myself opens the nine skills at once, each with
what it is in a few words; Rhythm reading and the Sing and see trial are two rows under them. 
The test for people who do not know their level is always on the first screen (her 20:54 "내가 어딘지 모르느 사람들 테스트용은 어디갔지"). Run after p74, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'EAR_SAYS' in s: sys.exit('already applied')
def sub(a, b):
    global s
    if s.count(a) != 1: sys.exit('STOP, nothing written: expected 1, found %d: %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
i = s.index("  if (mode === 'own') return <div data-ear-page=\"own\""); j = s.index("  const plan = earPlan(pickArgs()), first = !ear", i); s = s[:i] + s[j:]
i = s.index("  if (mode === 'skills') { const nx = nextStep(); return"); j = s.index("  const order = [ex, sugg]", i)
s = s[:i] + """  if (mode === 'skills') { const nx = nextStep();
    const row = (key, attr, name, line, side, go, k) => <button key={key} type="button" {...attr} onClick={go} style={{display:'grid',gridTemplateColumns:'minmax(0, 1fr) auto auto',gap:10,alignItems:'center',width:'100%',textAlign:'left',minHeight:64,padding:'10px 16px',border:'none',borderTop:k ? '1px solid var(--navy-line)' : 'none',background:'#fff',cursor:'pointer',font:'inherit',color:'var(--navy)'}}>
      <span style={{minWidth:0}}><span style={{display:'block',fontSize:17,fontWeight:900,lineHeight:1.25}}>{name}</span><span style={{display:'block',fontSize:14.5,fontWeight:600,color:'#4a4d86',lineHeight:1.35,marginTop:1}}>{line}</span></span>
      <span>{side}</span><span aria-hidden="true" style={{fontSize:22,fontWeight:900}}>›</span></button>;
    const box = { border:'1.5px solid var(--navy-line)', borderRadius:16, background:'#fff', overflow:'hidden' };
    return <div data-ear-skills-page="" data-ear-page="own" style={{maxWidth:520,margin:'0 auto'}}>
      <button type="button" className="ghost-btn" data-ear-back="" style={{margin:'0 0 18px'}} onClick={() => { setMode('home'); top(); }}>{t('← Ear training', '← 청음')}</button>
      <EarAsk>{t('What would you like to practise?', '무엇을 연습할까요?')}</EarAsk>
      <div style={box}>{EAR_SKILLS.map((x, k) => { const st = earSteps(x), done = st.filter(q => earBest(q.d, q.n) >= 8).length, here = nx && nx.x.id === x.id, say = EAR_SAYS[x.id];
        return row(x.id, { 'data-ear-skill-card': x.id, 'data-here': here ? '1' : '0' }, t(x.en, x.ko), t(say[0], say[1]), here ? <span style={{fontSize:13,fontWeight:900,color:'#c0431f'}}>{t('Next', '다음')}</span> : done ? <span style={{fontSize:13,fontWeight:800,color:'var(--muted)',whiteSpace:'nowrap'}}>{done === st.length ? '✓' : t(done + ' of ' + st.length, st.length + '개 중 ' + done)}</span> : null, () => open(x.id, false), k); })}</div>
      <div style={{fontSize:15.5,fontWeight:800,color:'#4a4d86',margin:'22px 2px 9px'}}>{t('More practice', '더 연습하기')}</div>
      <div style={box}>{row('read', { 'data-ear-read': '' }, t('Rhythm reading', '리듬 읽기'), t('See a rhythm, tap it.', '리듬을 보고 쳐요.'), null, () => { setMode('read'); top(); }, 0)}
        {full && row('singone', { 'data-ear-singone': '' }, t('Sing and see (trial)', '부르고 보기 (시험판)'), t('Sing a note and see if you are on it.', '음을 부르고 맞는지 눈으로 봐요.'), null, () => { setMode('singone'); top(); }, 1)}</div>
    </div>; }
""" + s[j:]
sub("function EarSkillsHome({ onGrade, onInner }) {", """// what each skill is, in a few words, for the list
const EAR_SAYS = { beat: ['Two or three beats in a bar?', '한 마디에 두 박일까, 세 박일까?'], rhythm: ['Hear a rhythm, clap it back.', '리듬을 듣고 따라 쳐요.'], updown: ['Which note is higher?', '어느 음이 더 높을까?'], home: ['Where does the tune want to end?', '선율이 끝나고 싶은 음은?'], sing: ['Hear a tune, sing it.', '선율을 듣고 불러요.'],
  interval: ['How far apart are two notes?', '두 음이 얼마나 떨어져 있을까?'], parts: ['Two notes at once: hear each one.', '두 음이 함께: 하나씩 들어요.'], chords: ['Three notes at once: hear each one.', '세 음이 함께: 하나씩 들어요.'], cadence: ['How does the music end?', '음악이 어떻게 끝날까?'] };
function EarSkillsHome({ onGrade, onInner }) {""")
sub("onClick={() => setSk(null)}>{mode === 'skills' ? t('← All skills', '← 모든 기술')", "onClick={() => { setSk(null); if (mode === 'skills') top(); }}>{mode === 'skills' ? t('← All skills', '← 모든 기술')")
sub("() => { if (sk) setSk(null); else setMode('home'); });", "() => { if (sk) setSk(null); else setMode(mode === 'read' || mode === 'singone' ? 'skills' : 'home'); });")
sub("<EarSing onHome={() => { setMode('home'); top(); }} onChoose={() => { setMode('home'); open('sing', true); }}/>", "<EarSing onHome={() => { setMode('skills'); top(); }} onChoose={() => { setMode('skills'); open('sing', true); }}/>")
sub("<RhythmRead onHome={() => setMode('home')}/>", "<RhythmRead onHome={() => { setMode('skills'); top(); }}/>")
sub("""<button type="button" className="ghost-btn" style={{margin:'0 0 8px'}} onClick={onHome}>{t('← Ear training', '← 청음')}</button>""", """<button type="button" className="ghost-btn" data-rr-home="" style={{margin:'0 0 8px'}} onClick={onHome}>{t('← All skills', '← 모든 기술')}</button>""")
sub("line={t('Rhythm reading and all nine skills.', '리듬 읽기와 아홉 가지 기술.')} go={() => go('own')}/>", "line={t('Nine skills, easy to hard.', '아홉 가지 기술, 쉬운 것부터.')} go={() => go('skills')}/>")
sub("onClick={home}>{t('← Ear training', '← 청음')}</button>", "onClick={home}>{t('← All skills', '← 모든 기술')}</button>")
sub("{ label: t('Ear training ›', '청음 ›'), go: home })", "{ label: t('All skills ›', '모든 기술 ›'), go: home })")
sub("title={t('Test my ear', '내 귀 테스트하기')} line={t('9 short questions to find your level.', '짧은 아홉 문제로 내 단계를 찾아요.')}", "title={t('Find my level', '내 단계 찾기')} line={t('Not sure? 9 short questions.', '잘 모르겠다면, 짧은 아홉 문제.')}")
sub("go={() => go('skills')}/>\n", "go={() => go('skills')}/>\n    {!first && <EarDo id=\"test\" attr={{ 'data-ear-check-start': '' }} title={t('Find my level', '내 단계 찾기')} line={t('Not sure? 9 short questions.', '잘 모르겠다면, 짧은 아홉 문제.')} go={() => go('check')}/>}\n")
sub("minHeight:84,margin:'0 0 12px',padding:'16px 20px'", "minHeight:78,margin:'0 0 10px',padding:'12px 20px'")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p75')
