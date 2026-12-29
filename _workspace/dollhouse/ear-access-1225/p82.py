#!/usr/bin/env python3
"""p82 (29 Dec 2026, her 16:17 "find my level은 다른 디자인 버튼으로 따로 해야할 듯. 3개 카테고리에 넣기엔 좀 일회성이라"): once somebody has begun, Find my level is no fourth
card: a small button by itself under the three. With a level found it says the level and opens it (Find my level again is there). Run after p81, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'data-ear-level-pill' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
sub("""    {!first && <EarDo id="test" attr={{ 'data-ear-check-start': '' }} title={t('Find my level', '내 단계 찾기')} line={t('Not sure? 14 questions at most.', '잘 모르겠다면, 많아야 14문제.')} go={() => go('check')}/>}
""", """    {!first && (() => { const known = !!ear && ear.v === 2; return <div style={{textAlign:'center',margin:'34px 0 0'}}>
      {!known && <div style={{fontSize:15,fontWeight:600,color:'var(--muted)',margin:'0 0 8px'}}>{t('Not sure where you are?', '어느 단계인지 모르겠다면')}</div>}
      <button type="button" className="ghost-btn" data-ear-level-pill={known ? 'known' : 'new'} data-ear-do={known ? 'level' : 'test'} {...(known ? {} : { 'data-ear-check-start': '' })} style={{minHeight:48,padding:'8px 24px',fontSize:16}} onClick={() => go(known ? 'result' : 'check')}>
        {!known ? t('Find my level', '내 단계 찾기') : ear.lvl < 0 ? t('My level: the start', '내 단계: 시작') : t('My level: about ' + EAR_GRADES[ear.lvl], '내 단계: ' + earGradeName(EAR_GRADES[ear.lvl]) + '쯤')} ›</button></div>; })()}
""")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p82')
