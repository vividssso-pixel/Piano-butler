# Night 23 Dec 2026 (nightly rooms run, Dollhouse): the "Ear training: the aural tests, Beginner to Grade 8" chip on the
# music map is 374 px wide at a 320 px phone, so the whole page scrolls sideways (since d8aa2f1, 18 Nov). Let the chip wrap.
# Run from the repo root: python3 _workspace/night-1223/nightly/p-aural-chip.py && node tools/precompile.js
import sys
p = 'drills.src.html'
s = open(p, encoding='utf-8').read()
old = "data-testid=\"aural-door\" style={{fontSize:13.5,padding:'6px 14px',fontWeight:800}}"
new = "data-testid=\"aural-door\" style={{fontSize:13.5,padding:'6px 14px',fontWeight:800,maxWidth:'100%',whiteSpace:'normal',textAlign:'left',lineHeight:1.3}}"
if s.count(old) != 1: sys.exit('stop: expected the aural-door chip exactly once (count %d); drills.src.html changed' % s.count(old))
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print('ok: aural-door chip wraps')
