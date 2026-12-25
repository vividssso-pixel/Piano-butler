#!/usr/bin/env python3
"""p53: the mock exam on the one page (her 25 Dec 2026 20:36 "맞춰줘 너가 생각할때 더 단순하고 업글버젼이라면"). On top of p52.
Back, a dot a test, the question, Next at the foot; the examiner's words behind the ⓘ. The end: the dots, the tests with ✓ / ✗,
and one big button that goes to practise the first test missed. The music, the playing twice and the marking are untouched.
The house's rooms (no `page`) keep their look."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'function EarMockPage' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep("""marginTop:7}}>{cx.cap}</div></div><span/>
  </div>;""", """marginTop:7}}>{cx.cap}</div></div>{cx.right || <span/>}
  </div>;""")
rep("// one step on its own page\n", """// ─── The mock exam on the same page (her 25 Dec 20:36): one test at a time, then where to go next ───
function EarMockPage({ g, tests, onBack, onAgain, onPractise }) {
  const gn = earGradeName(g), N = tests.length, [k, setK] = useState(0), [res, setRes] = useState([]), [info, setInfo] = useState(false), [fx] = useState(() => tests.map(x => auralFixed(x.id)));
  useEarNav('play', true, onBack);
  useEffect(() => { try { window.scrollTo(0, 0); } catch (e) {} }, [k]);
  const cur = tests[k], got = res[k], back = () => { stopClicks(); onBack(); };
  const next = () => { stopClicks(); if (k + 1 >= N) { const n = res.filter(Boolean).length; auralMock(g, n, N); earSend('ear_mock', { grade: g, right: n, of: N }); } setInfo(false); setK(k + 1); };
  if (k >= N) { const n = res.filter(Boolean).length, miss = tests.findIndex((x, i) => !res[i]), num = ['', 'one', 'two', 'three', 'four', 'five'][N] || String(N);
    return <div data-ep="" data-aural="mock-done" data-ear-end={miss < 0 ? 'pass' : 'again'} style={{maxWidth:460,margin:'0 auto'}}><style>{EAR_PLAY_CSS}</style>
      <EarTop cx={{ back, cap: t(gn + ' mock exam', gn + ' 모의시험') }}/>
      <EarDots marks={res} total={N} big/>
      <div style={{textAlign:'center',margin:'18px 0 18px'}}>
        <div data-mock-score={n + '/' + N} style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:34,fontWeight:900,color:'var(--navy)',lineHeight:1.15}}>{miss < 0 ? t('All ' + num + '!', N + '개 모두!') : t(n + ' of ' + N, N + '개 중 ' + n + '개')}</div>
        {miss < 0 && <div style={{fontSize:16,fontWeight:600,color:'var(--good)',marginTop:7}}>{t('Every test first time.', '모든 시험을 한 번에 맞혔어요.')}</div>}
      </div>
      <div data-mock-list="" style={{border:'1.5px solid var(--navy-line)',borderRadius:16,background:'#fff',overflow:'hidden',margin:'0 0 20px'}}>{tests.map((x, i) => <div key={x.id} style={{display:'grid',gridTemplateColumns:'26px 1fr',gap:10,padding:'12px 16px',borderTop:i ? '1px solid var(--navy-line)' : 'none',fontSize:16,fontWeight:800,lineHeight:1.35,color:'var(--navy)'}}><span style={{fontWeight:900,color:res[i] ? 'var(--good)' : 'var(--coral)'}}>{res[i] ? '✓' : '✗'}</span><span>{t(x.en, x.ko)}</span></div>)}</div>
      <button type="button" className="primary-btn" data-mock-go="" style={{width:'100%',minHeight:58,fontSize:18,lineHeight:1.25,padding:'10px 16px'}} onClick={() => (miss < 0 ? back() : onPractise(miss))}>{miss < 0 ? t(gn + ' tests ›', gn + ' 시험 ›') : t('Practise: ' + tests[miss].en.replace(/[.]$/, '') + ' ›', '연습하기: ' + tests[miss].ko.replace(/[.]$/, '') + ' ›')}</button>
      <button type="button" className="ghost-btn" data-mock-again="" style={{display:'block',margin:'10px auto 0',minHeight:46,padding:'8px 20px',fontSize:15}} onClick={onAgain}>{t('Go again', '다시 하기')}</button>
    </div>; }
  const ib = <button type="button" data-mock-info="" aria-label={t('What the examiner does', '시험관이 하는 것')} onClick={() => setInfo(v => !v)} style={{border:'none',background:'none',width:48,height:48,padding:0,font:'inherit',fontSize:22,fontWeight:800,color:'var(--muted)',cursor:'pointer'}}>{info ? '✕' : 'ⓘ'}</button>;
  return <div data-aural="mock" data-mock-test={cur.id} style={{maxWidth:560,margin:'0 auto'}}>
    <EarTop cx={{ back, cap: t(gn + ' mock exam · test ' + (k + 1) + ' of ' + N, gn + ' 모의시험 · ' + N + '개 중 ' + (k + 1)), right: ib }}><EarDots marks={res} total={N}/></EarTop>
    {info && <div data-mock-exam="" style={{border:'1.5px solid var(--navy-line)',borderRadius:14,padding:'11px 14px',margin:'-8px 0 16px',fontSize:15,lineHeight:1.5,color:'#4a4d86'}}><b style={{color:'var(--navy)'}}>{t('In the exam: ', '시험에서: ')}</b>{t(cur.exam, cur.examko)}</div>}
    <EarScope turn={k}>
      <div key={k} style={{minHeight:'min(46vh, 380px)'}}><PbEarCx.Provider value={3}>{auralPad(cur.id, fx[k], (r) => { if (res[k] != null) return; const ok = !!r.ok; auralLog(g, cur.id, ok); setRes(x => { const y = x.slice(); y[k] = ok; return y; }); })}</PbEarCx.Provider></div>
      {got != null && <div data-ep-foot=""><button type="button" className="primary-btn" data-mock-next="" style={{minHeight:56,fontSize:18}} onClick={next}>{k + 1 < N ? t('Next test →', '다음 시험 →') : t('See your result →', '결과 보기 →')}</button></div>}
    </EarScope>
  </div>;
}
// one step on its own page
""")
rep("[open, setOpen] = useState(null), [mock, setMock] = useState(false), [, bump] = useState(0);\n  useEffect(() => { try { window.scrollTo(0, 0); } catch (e) {} }, [open, mock]);", "[open, setOpen] = useState(null), [mock, setMock] = useState(0), [, bump] = useState(0);   // mock: 0 closed, else which sitting\n  useEffect(() => { try { window.scrollTo(0, 0); } catch (e) {} }, [open, mock]);")
rep("useEarNav('inner', open != null || mock, () => { setOpen(null); setMock(false); });", "useEarNav('inner', open != null || !!mock, () => { setOpen(null); setMock(0); });")
a = s.index("  if (mock) return <div data-ear-grade-page={g} data-ear-grade-mode=\"mock\">"); b = s.index("  if (open != null && tests[open]) {", a)
s = s[:a] + """  if (mock) return <div data-ear-grade-page={g} data-ear-grade-mode="mock"><EarLean>
    <EarMockPage key={mock} g={g} tests={cfg.tests} onBack={() => { setMock(0); bump(n => n + 1); }} onAgain={() => setMock(m => m + 1)} onPractise={(i) => { setMock(0); setOpen(i); }}/></EarLean></div>;
""" + s[b:]
rep("onClick={() => full ? setMock(true) : setSoon(true)}", "onClick={() => full ? setMock(1) : setSoon(true)}")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p53 applied to', F)
