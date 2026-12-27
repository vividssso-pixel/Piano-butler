#!/usr/bin/env python3
"""p68: a visitor gets the first test of every grade, whole (her 26 Dec 2026 01:10 "b", claude/decision-access-model-2026-12-21.md).
The place decides: on the first test's own page every step is open; in the skill ladders a visitor still has step 1 only, so
Today (which asks step 1 of a ladder only) never meets a lock. A closed test shows its lock in the grade's list.
Run on drills.src.html (md5 f92e463aa514...), then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'earTestOpen' in s: sys.exit('already applied')
def sub(a, b):
    global s
    if s.count(a) != 1: sys.exit('STOP, nothing written: expected 1, found %d: %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
sub("// Free: the ear check, step 1 of every ladder, Rhythm reading levels 1-2. The rest:",
    "// Free: the ear check, step 1 of every ladder, Rhythm reading levels 1-2, and (her 26 Dec 01:10 \"b\") the first test of\n// every grade with all the steps on its own page. The rest:")
sub("function earWho(sl) {",
    "const earTestOpen = (T, i) => i === 0 || T.path.every(q => earFree(q.d, q.n));   // a later test made only of a ladder's step 1 is free already\nfunction earWho(sl) {")
sub("t('For now, step 1 of every skill and the ear check are free.', '지금은 모든 기술의 1단계와 청음 진단이 무료예요.')",
    "t('Free now: the ear check, the first test of every grade, step 1 of every skill, and Rhythm reading levels 1 and 2.', '지금 무료: 청음 진단, 모든 급수의 첫 번째 시험, 모든 기술의 1단계, 리듬 읽기 1, 2단계.')")
sub("function EarStepList({ id, steps, c0 = 0, fromCheck, openNext, examLast, onDone, doneLabel, capName, after, onPlaying }) {\n  const lastJ = steps.length - 1, full = React.useContext(EarAccessCx),",
    "function EarStepList({ id, steps, c0 = 0, fromCheck, openNext, examLast, onDone, doneLabel, capName, after, onPlaying, allOpen }) {\n  const lastJ = steps.length - 1, cxFull = React.useContext(EarAccessCx), full = cxFull || !!allOpen,")
sub("openNext examLast onDone={() => setOpen(null)}", "openNext examLast allOpen={earTestOpen(T, open)} onDone={() => setOpen(null)}")
sub("[soon, setSoon] = useState(false), [pl, setPl] = useState(false);\n  const [open, setOpen] = useState(null), [mock",
    "[soon, setSoon] = useState(null), [pl, setPl] = useState(false);   // soon: the closed row whose words are open, or 'mock'\n  const [open, setOpen] = useState(null), [mock")
sub("ok = ready[i], L = T.path.length - 1, lastB = bests[L];\n        return <button key={T.x.id} type=\"button\" data-ear-test-row={T.x.id} data-ready={ok ? '1' : '0'} data-steps={T.path.length} onClick={() => setOpen(i)}",
    "no = !full && !earTestOpen(T, i), ok = !no && ready[i], L = T.path.length - 1, lastB = bests[L];\n        return <React.Fragment key={T.x.id}><button type=\"button\" data-ear-test-row={T.x.id} data-ready={ok ? '1' : '0'} data-steps={T.path.length} data-test-shut={no ? '1' : '0'} aria-expanded={no ? soon === T.x.id : undefined} onClick={() => no ? setSoon(v => v === T.x.id ? null : T.x.id) : setOpen(i)}")
sub("fontWeight:900,fontSize:14,background:ok ? 'var(--navy)' : 'var(--coral)',color:'#fff'}}>{ok ? '✓' : i + 1}</span>\n          <span style={{minWidth:0}}>",
    "fontWeight:900,fontSize:14,boxSizing:'border-box',border:no ? '1.5px solid var(--navy-line)' : 'none',background:no ? '#fff' : ok ? 'var(--navy)' : 'var(--coral)',color:no ? 'var(--muted)' : '#fff'}}>{ok ? '✓' : i + 1}</span>\n          <span style={{minWidth:0}}>")
sub("<span style={{display:'flex',gap:4,alignItems:'center',marginTop:6,flexWrap:'wrap'}}>{T.path.map(",
    "{no ? <span style={{display:'block',fontSize:12.5,fontWeight:700,color:'var(--muted)',marginTop:4}}>{L > 0 ? t((L + 1) + ' steps', (L + 1) + '단계') : t('the test', '시험')}</span> : <span style={{display:'flex',gap:4,alignItems:'center',marginTop:6,flexWrap:'wrap'}}>{T.path.map(")
sub(": lastB != null ? earOf5(lastB) + '/5' : t('the test', '시험')}</span></span></span>\n          <span style={{fontSize:22,fontWeight:900}}>›</span>\n        </button>; })}",
    ": lastB != null ? earOf5(lastB) + '/5' : t('the test', '시험')}</span></span>}</span>\n          {no ? <span style={{color:'var(--muted)'}}><EarLock/></span> : <span style={{fontSize:22,fontWeight:900}}>›</span>}\n        </button>{no && soon === T.x.id && <div style={{padding:'0 12px 2px'}}><EarSoon what={'test ' + g + ' ' + (i + 1)}/></div>}</React.Fragment>; })}")
sub("{soon && !full ? <EarSoon what={'mock ' + g}/>", "{soon === 'mock' && !full ? <EarSoon what={'mock ' + g}/>")
sub("onClick={() => full ? setMock(1) : setSoon(true)}", "onClick={() => full ? setMock(1) : setSoon('mock')}")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p68')
