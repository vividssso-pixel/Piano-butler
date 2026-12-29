#!/usr/bin/env python3
"""p84 (29 Dec 2026, her 16:49 "고칠거 고쳐줘"): a grade's page says what to do next. How many tests are ready, one test in red, and, once she has begun, one big button that goes on
with it; "See the exam first" is the big one only before that. Run after p83, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'data-ear-ready-line' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
sub("  const back = (label, fn) => <button type=\"button\" className=\"ghost-btn\" style={{margin:'0 0 8px'}} onClick={fn}>{label}</button>;\n  const cap = (txt)",
"""  const may = (i) => full || earTestOpen(tests[i], i), nextT = tests.findIndex((T, i) => may(i) && !ready[i]), begun = tests.some((T, i) => may(i) && T.path.some(q => earBest(q.d, q.n) != null));   // p84
  const nextStepNo = nextT >= 0 ? tests[nextT].path.findIndex(q => !(earBest(q.d, q.n) >= 8)) + 1 : 0;
  const back = (label, fn) => <button type="button" className="ghost-btn" style={{margin:'0 0 8px'}} onClick={fn}>{label}</button>;
  const cap = (txt)""")
a = "    {guides.every(Boolean) ? <div style={{margin:'14px 0 18px'}}><EarDo id=\"show\" main title="
sub(a, """    {begun && <div data-ear-ready-line={nReady} style={{fontSize:16,fontWeight:700,color:'#4a4d86',margin:'0 0 4px'}}>{nReady === N ? t('All ' + num.toLowerCase() + ' are ready.', N + '가지 모두 준비됐어요.') : t(nReady + ' of ' + N + ' ready.', N + '가지 중 ' + nReady + '가지 준비됨.')}</div>}
    {begun && nextT >= 0 ? <div style={{margin:'14px 0 0'}}><EarDo id="go-on" main title={t('Go on: ' + earKind(g, nextT), '이어서: ' + earKind(g, nextT))} line={t('Test ' + (nextT + 1) + (tests[nextT].path.length > 1 ? ', step ' + nextStepNo + ' of ' + tests[nextT].path.length : ''), '시험 ' + (nextT + 1) + (tests[nextT].path.length > 1 ? ', ' + tests[nextT].path.length + '단계 중 ' + nextStepNo : ''))} go={() => setOpen(nextT)}/></div> : null}
    {guides.every(Boolean) ? <div style={{margin:begun && nextT >= 0 ? '0 0 18px' : '14px 0 18px'}}><EarDo id="show" main={!begun} title=""")
sub("border:no ? '1.5px solid var(--navy-line)' : 'none',background:no ? '#fff' : ok ? 'var(--navy)' : 'var(--coral)',color:no ? 'var(--muted)' : '#fff'}}>{ok ? '✓' : i + 1}</span>",
    "border:no ? '1.5px solid var(--navy-line)' : ok || i === nextT ? 'none' : '1.5px solid var(--navy)',background:ok ? 'var(--navy)' : i === nextT ? 'var(--coral)' : '#fff',color:no ? 'var(--muted)' : ok || i === nextT ? '#fff' : 'var(--navy)'}}>{ok ? '✓' : i + 1}</span>")
sub("border:(j === nxt ? '2.5px solid var(--coral)' : '1.5px solid var(--navy)')", "border:(j === nxt ? '2.5px solid ' + (i === nextT ? 'var(--coral)' : 'var(--navy)') : '1.5px solid var(--navy)')")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p84')
