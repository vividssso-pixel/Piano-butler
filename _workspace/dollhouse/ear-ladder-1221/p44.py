#!/usr/bin/env python3
# p44 (her 24 Dec 22:22 "추천대로" to four calls; on top of 11010e5):
#   2. In a mock exam a passage the exam plays twice is played twice by itself, and there is no "Again" on the choosing
#      pages (clap tests Grades 1 to 5 and the sing-back tunes of Grades 1 to 3 play twice; the tests that already play
#      twice, or once by the exam's own form, only lose "Again"). Practice keeps one playing a press, with Again.
#   3. The big "Ear training" sign is on the home only; inner pages (a skill, a grade, a test, a mock exam, the ear
#      check, Rhythm reading, Ode to Joy) start with their own back button. A grade page opened by its own address keeps a small title.
#   1 and 4 (keep two-or-three first at Grades 3 to 5; the Grade 7-8 memory tests stay played from memory): nothing to build.
# Usage: python3 p44.py drills.src.html      (then tools/precompile.js)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(P, encoding='utf-8').read()
n0 = len(s)
def rep(old, new, count=1):
    global s
    c = s.count(old)
    if c != count:
        raise SystemExit('p44: expected %d of %r, found %d' % (count, old[:90], c))
    s = s.replace(old, new)

# ── 2. the mock exam: twice by itself, no Again ──
rep("""<div key={k}><PbEarCx.Provider value={1}>{auralPad(cur.id, fx[k], (r) => {""", """<div key={k}><PbEarCx.Provider value={3}>{auralPad(cur.id, fx[k], (r) => {""")   # 3 = a mock exam
rep("""function EarHearPick({ title, ask, late, play, opts, oi, show, bpm = 90, doIt, onResult }) {
  const T = useSpTimers();""", """function EarHearPick({ title, ask, late, play, opts, oi, show, bpm = 90, doIt, twice, onResult }) {
  const T = useSpTimers(), mock = React.useContext(PbEarCx) === 3;   // in a mock exam: played twice by itself where the exam does, and no Again""")
rep("""  const ask1 = () => { T.clear(); setOn(-1); const r = play(), d = r && r.end ? r.end : typeof r === 'number' ? r : 1200; if (st === 'wait') setSt('listen'); T.at(d + 150, () => setSt('ask')); };""",
    """  const ask1 = () => { T.clear(); setOn(-1); const dur = (r) => (r && r.end ? r.end : typeof r === 'number' ? r : 1200), d = dur(play()); if (st === 'wait') setSt('listen');
    if (mock && twice) T.at(d + 900, () => { const d2 = dur(play()); T.at(d2 + 150, () => setSt('ask')); }); else T.at(d + 150, () => setSt('ask')); };""")
rep("""    <div style={{textAlign:'center',margin:'10px 0'}}><button type="button" data-hp-play className={st === 'wait' ? 'primary-btn' : 'ghost-btn'} style={{...lwBtn,width:'auto',minWidth:160,minHeight:50,fontSize:16}} onClick={ask1}>{st === 'wait' ? t('▶ Play', '▶ 듣기') : t('▶ Again', '▶ 다시 듣기')}</button></div>
    {st === 'listen' && <div data-hp-listening="" style={{textAlign:'center',fontSize:15,fontWeight:800,color:'var(--muted)',margin:'4px 0 2px'}}>{t('Listen…', '들어 봐요…')}</div>}""",
    """    {!(mock && st !== 'wait') && <div style={{textAlign:'center',margin:'10px 0'}}><button type="button" data-hp-play className={st === 'wait' ? 'primary-btn' : 'ghost-btn'} style={{...lwBtn,width:'auto',minWidth:160,minHeight:50,fontSize:16}} onClick={ask1}>{st === 'wait' ? t('▶ Play', '▶ 듣기') : t('▶ Again', '▶ 다시 듣기')}</button></div>}
    {st === 'listen' && <div data-hp-listening="" style={{textAlign:'center',fontSize:15,fontWeight:800,color:'var(--muted)',margin:mock ? '14px 0 10px' : '4px 0 2px'}}>{mock && twice ? t('Listen: it is played twice.', '들어 봐요: 두 번 들려줘요.') : t('Listen…', '들어 봐요…')}</div>}""")
rep("""function EarWhichCore({ title, play, opts, oi, draw, metre, onResult }) {
  const T = useSpTimers();""", """function EarWhichCore({ title, play, opts, oi, draw, metre, twice, onResult }) {
  const T = useSpTimers(), mock = React.useContext(PbEarCx) === 3;""")
rep("""  const go = () => { T.clear(); const d = play(); if (st === 'wait') setSt('listen'); T.at((typeof d === 'number' && d > 0 ? d : 1500) + 150, () => setSt('ask')); };""",
    """  const go = () => { T.clear(); const dur = (d) => (typeof d === 'number' && d > 0 ? d : 1500), d = dur(play()); if (st === 'wait') setSt('listen');
    if (mock && twice) T.at(d + 900, () => { const d2 = dur(play()); T.at(d2 + 150, () => setSt('ask')); }); else T.at(d + 150, () => setSt('ask')); };""")
rep("""    <div style={{textAlign:'center',margin:'10px 0'}}><button type="button" data-wp-play className={st === 'wait' ? 'primary-btn' : 'ghost-btn'} style={{...lwBtn,width:'auto',minWidth:160,minHeight:50,fontSize:16}} onClick={go}>{st === 'wait' ? t('▶ Play', '▶ 듣기') : t('▶ Again', '▶ 다시 듣기')}</button></div>
    {st === 'listen' && <div data-wp-listening="" style={{textAlign:'center',fontSize:15,fontWeight:800,color:'var(--muted)',margin:'4px 0 2px'}}>{t('Listen…', '들어 봐요…')}</div>}""",
    """    {!(mock && st !== 'wait') && <div style={{textAlign:'center',margin:'10px 0'}}><button type="button" data-wp-play className={st === 'wait' ? 'primary-btn' : 'ghost-btn'} style={{...lwBtn,width:'auto',minWidth:160,minHeight:50,fontSize:16}} onClick={go}>{st === 'wait' ? t('▶ Play', '▶ 듣기') : t('▶ Again', '▶ 다시 듣기')}</button></div>}
    {st === 'listen' && <div data-wp-listening="" style={{textAlign:'center',fontSize:15,fontWeight:800,color:'var(--muted)',margin:mock ? '14px 0 10px' : '4px 0 2px'}}>{mock && twice ? t('Listen: it is played twice.', '들어 봐요: 두 번 들려줘요.') : t('Listen…', '들어 봐요…')}</div>}""")
rep("""  return <EarWhichCore title={title} play={() => { stopClicks(); const r = rqRunS(it(i),""", """  return <EarWhichCore twice title={title} play={() => { stopClicks(); const r = rqRunS(it(i),""")   # the clap tests are played twice in the exam; the Prelim echo once
rep("""return <EarHearPick title={t('Sing it back', '따라 부르기')} play={() => hpPlayTune(hp.opts[hp.oi], 84)}""", """return <EarHearPick twice title={t('Sing it back', '따라 부르기')} play={() => hpPlayTune(hp.opts[hp.oi], 84)}""")
rep("""return <EarHearPick title={t('Sing it back', '따라 부르기')} play={() => hpPlayTune(hp.opts[hp.oi], 80)}""", """return <EarHearPick twice title={t('Sing it back', '따라 부르기')} play={() => hpPlayTune(hp.opts[hp.oi], 80)}""")

# ── 3. the big sign on the home only ──
rep("""function EarSkillsHome({ onGrade }) {
  const [sk, setSk] = useState(null), [skNext, setSkNext] = useState(false), [mode, setMode] = useState('home'), [ear, setEar] = useState(() => loadEarCheck());""",
    """function EarSkillsHome({ onGrade, onInner }) {
  const [sk, setSk] = useState(null), [skNext, setSkNext] = useState(false), [mode, setMode] = useState('home'), [ear, setEar] = useState(() => loadEarCheck());
  useEffect(() => { if (onInner) onInner(!!sk || mode !== 'home'); }, [sk, mode]);   // p44: the big sign is for the home; an inner page starts with its own back button""")
rep("""  const [g, setG] = useState(cfg.grade || null);
  const r = g && rooms.find(x => ROOM_GRADE[x.id] === g);""", """  const [g, setG] = useState(cfg.grade || null), [inner, setInner] = useState(false);
  const r = g && rooms.find(x => ROOM_GRADE[x.id] === g), small = !!r || inner;""")
rep("""    <div style={{maxWidth:760,margin:'0 auto',padding:'30px 16px 40px'}}>
    <a href="/ear-training/" style={{textDecoration:'none',color:'var(--navy)'}}><h1 style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:'clamp(38px, 6vw, 58px)',fontWeight:900,lineHeight:1.04,margin:0}}>{t('Ear training', '청음')}</h1></a>
    <div style={{fontSize:17,color:'#4a4d86',margin:'10px 0 0'}}>{t('Listen, sing, choose: one small step at a time.', '듣고, 부르고, 골라요: 한 번에 작은 한 걸음.')}</div>
    <div style={{borderTop:'1.5px solid var(--navy)',margin:'22px 0 22px',position:'relative'}}><div style={{position:'absolute',left:0,right:0,top:3,borderTop:'1px solid var(--navy)'}}/></div>""",
    """    <div data-ear-sign-size={small ? 'small' : 'big'} style={{maxWidth:760,margin:'0 auto',padding:(small ? '14px' : '30px') + ' 16px 40px'}}>
    {!small && <>
    <a href="/ear-training/" style={{textDecoration:'none',color:'var(--navy)'}}><h1 style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:'clamp(38px, 6vw, 58px)',fontWeight:900,lineHeight:1.04,margin:0}}>{t('Ear training', '청음')}</h1></a>
    <div style={{fontSize:17,color:'#4a4d86',margin:'10px 0 0'}}>{t('Listen, sing, choose: one small step at a time.', '듣고, 부르고, 골라요: 한 번에 작은 한 걸음.')}</div>
    <div style={{borderTop:'1.5px solid var(--navy)',margin:'22px 0 22px',position:'relative'}}><div style={{position:'absolute',left:0,right:0,top:3,borderTop:'1px solid var(--navy)'}}/></div></>}
    {small && cfg.grade ? <a href="/ear-training/" data-ear-sign-small="" style={{display:'inline-block',textDecoration:'none',color:'var(--navy)',fontFamily:"'Playfair Display', Georgia, serif",fontSize:20,fontWeight:900,margin:'0 0 10px'}}>{t('← Ear training', '← 청음')}</a> : null}""")
rep("""{r ? <EarGrade key={r.id} g={g} r={r} onBack={cfg.grade ? null : () => setG(null)}/> : <EarSkillsHome onGrade={setG}/>}""",
    """{r ? <EarGrade key={r.id} g={g} r={r} onBack={cfg.grade ? null : () => setG(null)}/> : <EarSkillsHome onGrade={setG} onInner={setInner}/>}""")

open(P, 'w', encoding='utf-8').write(s)
print('p44 ok: %d -> %d chars' % (n0, len(s)))
