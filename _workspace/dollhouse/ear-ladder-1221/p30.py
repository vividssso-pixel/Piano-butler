#!/usr/bin/env python3
"""p30 (her 23 Dec 00:12 "헤더 이어트레이닝은 확실하게 크고 시원하게 간판처럼", 00:13 "다른 페이지 참고해서 통일감 잃지 않게"):
the ear training pages' top as the site's own pages have it (practise.html, printables.html): the white header bar with the
bow-tie logo and the menu (Find pieces / Learn & Practise / Books & Sheets, Learn & Practise on), then a big Playfair h1
"Ear training" (clamp 38-58 px, as practise.html), a lead line and the double rule. On top of p29."""
import sys
P = 'drills.src.html'
src = open(P, encoding='utf-8').read()
if 'data-ear-sign' in src: sys.exit('already applied')
old_open = "  return <div data-ear-only={g || 'hub'} style={{maxWidth:760,margin:'0 auto',padding:'14px 16px 40px'}}>\n"
old_head = """    <div style={{display:'flex',justifyContent:'space-between',alignItems:'center',gap:10,margin:'0 0 10px'}}>
      <a href="/ear-training/" style={{textDecoration:'none',color:'var(--navy)'}}><div style={{fontSize:12,fontWeight:800,letterSpacing:'0.08em',textTransform:'uppercase',color:'var(--coral)'}}>Piano Butler</div>
        <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:24,fontWeight:900,lineHeight:1.1}}>{t('Ear training', '청음')}</div></a>
    </div>
"""
for x in (old_open, old_head):
    if src.count(x) != 1: sys.exit('not found once: ' + x[:60])
NAV = "{{display:'flex',gap:18,fontSize:15,fontWeight:600,flexWrap:'wrap'}}"
new_open = """  const navA = (href, label, on) => <a href={href} style={{color:on ? 'var(--coral)' : 'var(--navy)',textDecoration:'none'}}>{label}</a>;
  return <div data-ear-only={g || 'hub'}>
    <header data-ear-sign style={{display:'flex',alignItems:'center',gap:22,padding:'14px 24px',borderBottom:'1px solid #e2e1ec',background:'#fff',flexWrap:'wrap'}}>
      <a href="/" style={{fontFamily:"'Playfair Display', Georgia, serif",fontWeight:700,fontSize:20,display:'flex',alignItems:'center',gap:8,textDecoration:'none',color:'var(--navy)'}}><svg viewBox="0 0 40 24" width="34" height="20" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" strokeWidth="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" strokeWidth="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a>
      <nav style=""" + NAV + """>{navA('/', 'Find pieces')}{navA('/practise.html', 'Learn & Practise', true)}{navA('/printables.html', 'Books & Sheets')}</nav>
    </header>
    <div style={{maxWidth:760,margin:'0 auto',padding:'30px 16px 40px'}}>
"""
new_head = """    <a href="/ear-training/" style={{textDecoration:'none',color:'var(--navy)'}}><h1 style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:'clamp(38px, 6vw, 58px)',fontWeight:900,lineHeight:1.04,margin:0}}>{t('Ear training', '청음')}</h1></a>
    <div style={{fontSize:17,color:'#4a4d86',margin:'10px 0 0'}}>{t('Hear it, tap it, sing it: one small step at a time.', '듣고, 치고, 불러요: 한 번에 작은 한 걸음.')}</div>
    <div style={{borderTop:'1.5px solid var(--navy)',margin:'22px 0 22px',position:'relative'}}><div style={{position:'absolute',left:0,right:0,top:3,borderTop:'1px solid var(--navy)'}}/></div>
"""
src = src.replace(old_open, new_open).replace(old_head, new_head)
# close the inner wrapper before the outer one
a = src.index('function EarOnly(')
b = src.index('\n}\n', a) + 3
s = src[a:b]
tail = "    </> : <EarSkillsHome onGrade={setG}/>}\n  </div>;\n}"
if s.count(tail) != 1: sys.exit('tail')
s = s.replace(tail, "    </> : <EarSkillsHome onGrade={setG}/>}\n    </div>\n  </div>;\n}")
src = src[:a] + s + src[b:]
open(P, 'w', encoding='utf-8').write(src)
print('p30 applied')
