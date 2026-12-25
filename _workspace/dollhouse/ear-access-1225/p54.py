#!/usr/bin/env python3
"""p54: only what is needed (her 25 Dec 2026 20:38 "꼭 필요한것만 남기고 필요없는건 과감히 버리는 일도 중요한 것 같아"). On top of p53.
The test for each line: would a child be stuck without it? Out: the three numbers on the home; the nine skill rows (now one row,
All skills, with its own page) and their bars; the grade page's ready box and its line; "Five questions a step"; the
explanation after a RIGHT answer; "This step is done."; the dots over the mock exam's own ✓ / ✗ list. No step, game or exam is out."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'data-ear-home="5"' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
def cut(a, b, new=''):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    i = s.index(a); j = s.index(b, i); s = s[:i] + new + s[j:]
# the explanation comes only after a wrong answer
rep("function EarScope({ turn, base, children }) {", "function EarScope({ turn, base, ok, children }) {")
rep("""<div data-ep="" data-heard={heard ? '1' : '0'}>""", """<div data-ep="" data-ok={ok ? '1' : '0'} data-heard={heard ? '1' : '0'}>""")
rep("  '[data-ep] .choice-btn{min-height:60px", "  '[data-ep][data-ok=\"1\"] div[style*=\"font-size: 13.5px\"][style*=\"border-radius: 8px\"]{display:none!important}[data-ep] div[style*=\"font-size: 13.5px\"][style*=\"border-radius: 8px\"]{font-size:15.5px!important;text-align:center;padding:4px 0!important}',\n  '[data-ep] .choice-btn{min-height:60px")
rep("    <EarScope turn={turn} base={ep}>", "    <EarScope turn={turn} base={ep} ok={!!(given && given.ok)}>")
# the round's end, the mock exam's end
cut("      <div style={{fontSize:16,fontWeight:600,color:pass ? 'var(--good)' : '#4a4d86',marginTop:7}}>{pass ?", "      {result.unsaved &&", "      {!pass && <div style={{fontSize:16,fontWeight:600,color:'#4a4d86',marginTop:7}}>{t('Four right finishes this step.', '네 개를 맞히면 이 단계를 마쳐요.')}</div>}\n")
rep("      <EarDots marks={res} total={N} big/>\n", "")
cut("        {miss < 0 && <div style={{fontSize:16,fontWeight:600,color:'var(--good)',marginTop:7}}>{t('Every test first time.'", "      </div>\n      <div data-mock-list")
# a list of steps
cut("    <div style={{fontSize:13.5,color:'var(--muted)',lineHeight:1.45,margin:'0 0 8px'}}>{full ? t('Five questions a step.", "    {steps.map((s, j) => {")
# a grade's page
cut("    <div style={{fontSize:15,color:'#4a4d86',margin:'0 0 14px'}}>{t('Small steps up to each test, then a mock exam.'", "    <div style={{border:'1.5px solid var(--navy-line)',borderRadius:14,background:'#fff',overflow:'hidden',marginTop:14}}>\n      {tests.map(")
# the home: next, the exam grade, three rows
rep('  return <div data-ear-home="4">', '  return <div data-ear-home="5">')
cut("    <div data-ear-strip=", "    {H('Skills', '기술')}\n")
i = s.index("    {H('Skills', '기술')}\n"); j = s.index("  </div>;\n}\n", i); tail = s[i:j]
row = """    <button type="button" data-ear-skills onClick={() => { setMode('skills'); top(); }} style={{display:'grid',gridTemplateColumns:'1fr auto',gap:12,alignItems:'center',width:'100%',textAlign:'left',marginTop:12,padding:'13px 16px',borderRadius:14,border:'1.5px solid var(--navy-line)',background:'#fff',cursor:'pointer',font:'inherit',color:'var(--navy)'}}>
      <span><span style={{display:'block',fontSize:12,fontWeight:900,letterSpacing:'0.1em',textTransform:'uppercase',color:'var(--coral)'}}>{t('All skills', '모든 기술')}</span>
        <span style={{display:'block',fontSize:17,fontWeight:900,marginTop:2}}>{t('Choose your own step', '단계를 직접 골라요')}</span></span>
      <span style={{fontSize:22,fontWeight:900}}>›</span>
    </button>
"""
s = s[:i] + row + s[j:]
k1 = tail.index("    <div style={{border:'1.5px solid var(--navy-line)',borderRadius:14,background:'#fff',overflow:'hidden'}}>\n      {EAR_SKILLS.map("); k2 = tail.index("    {(full || ear || !nx) && <div data-ear-check-card")
rows = tail[k1:k2]
bar = "          <span style={{height:6,borderRadius:3,background:'var(--navy-line)',overflow:'hidden'}}><span style={{display:'block',height:'100%',width:(st.length ? done / st.length * 100 : 0) + '%',background:'var(--navy)'}}/></span>\n"
assert rows.count(bar) == 1 and rows.count("'1fr 96px 44px'") == 1
rows = rows.replace(bar, "").replace("'1fr 96px 44px'", "'1fr auto'")
page = """  if (mode === 'skills') { const nx = nextStep(); return <div data-ear-skills-page="">
    <button type="button" className="ghost-btn" style={{margin:'0 0 8px'}} onClick={() => setMode('home')}>{t('← Ear training', '← 청음')}</button>
    <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:26,fontWeight:900,color:'var(--navy)',margin:'0 0 12px'}}>{t('All skills', '모든 기술')}</div>
""" + rows + """    {ear && <button type="button" className="ghost-btn" data-ear-check-see="" style={{display:'block',margin:'16px auto 0',minHeight:46}} onClick={() => setMode('result')}>{t('Your ear check result', '내 청음 진단 결과')}</button>}
  </div>; }
"""
rep("  const order = [ex, sugg].filter(", page + "  const order = [ex, sugg].filter(")
rep("      {!full && !ear && <div style={{marginTop:12,fontSize:14", "      {!ear && <div style={{marginTop:12,fontSize:14")
rep(", nSteps = EAR_SKILLS.reduce((n0, x) => n0 + earSteps(x).length, 0), nTests = byGrade.reduce((n0, T) => n0 + T.length, 0);", ";")
cut("  const H = (en, ko) => <div style={{fontFamily:\"'Playfair Display', Georgia, serif\",fontSize:20", "  return <div data-ear-home=")
rep("    {!pl && <><button type=\"button\" className=\"ghost-btn\" style={{margin:'0 0 8px'}} onClick={() => setSk(null)}>{t('← Ear training', '← 청음')}</button>", "    {!pl && <><button type=\"button\" className=\"ghost-btn\" data-skill-back=\"\" style={{margin:'0 0 8px'}} onClick={() => setSk(null)}>{mode === 'skills' ? t('← All skills', '← 모든 기술') : t('← Ear training', '← 청음')}</button>")
rep("onClick={() => setMode('home')}>{t('← Ear training', '← 청음')}</button>\n    <EarCheckResult", "onClick={() => setMode('home')}>{t('← Ear training', '← 청음')}</button>\n    <EarCheckResult")
cut("    <div style={{fontSize:14,color:'var(--muted)',margin:'0 0 10px'}}>{t('Read the notes, then tap them.'", "    <style>{'[data-rr-start]")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p54 applied to', F)
