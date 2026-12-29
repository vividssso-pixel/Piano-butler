#!/usr/bin/env python3
"""p83 (29 Dec 2026, her 16:24 to 16:27): (1) Find my level in colour; (2) the clap and beat passages start at once (a silent bar was left where the count-in had been);
(3) a test's page has the other tests on top ("다른 피치 이런건 어디서 봐?"); the ring in the grade's list is the step to do next; (4) the guide opens by itself once, the very first
time; after that a new kind of question only offers it ("한번만 보면 어느정도 아니까"). Run after p82, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'earGuideNew' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
# 1
sub("style={{minHeight:48,padding:'8px 24px',fontSize:16}} onClick={() => go(known ?", "style={{minHeight:50,padding:'8px 26px',fontSize:17,fontWeight:900,background:'#c0431f',borderColor:'#c0431f',color:'#fff'}} onClick={() => go(known ?")
# 2
sub("cl = top * (o.leadBars || 1), lead = cl + from, n = Math.ceil(srhBeats(items) / u - 1e-6), snd", "cl = top * (o.leadBars || (o.quiet && !o.leadClicks ? 0 : 1)), lead = cl + from, n = Math.ceil(srhBeats(items) / u - 1e-6), snd")   # no clicks: no empty bar either
sub("const l4Dur = (items) => (srhTop(items) + srhBeats(items)) * 60 / L4_CLAP_BPM;   // the quiet lead + the passage, in seconds", "const l4Dur = (items) => srhBeats(items) * 60 / L4_CLAP_BPM;   // the passage, in seconds")
# 3
sub("""      {cap(gn + ' · ' + t('test ' + (open + 1) + ' of ' + N, N + '개 중 ' + (open + 1) + '번째') + ' · ' + earKind(g, open))}
""", """      <div data-ear-tabs="" role="group" aria-label={t(gn + ' tests', gn + ' 시험')} style={{display:'grid',gridTemplateColumns:'repeat(' + N + ', minmax(0, 1fr))',gap:6,margin:'2px 0 16px'}}>{tests.map((X, i) => { const no = !full && !earTestOpen(X, i), me = i === open;
        return <button key={X.x.id} type="button" data-ear-tab={i + 1} aria-current={me ? 'true' : undefined} onClick={() => { if (me) return; if (no) { setSoon(X.x.id); setOpen(null); } else setOpen(i); }} style={{minHeight:54,padding:'6px 2px',borderRadius:12,border:'1.5px solid ' + (me ? 'var(--navy)' : 'var(--navy-line)'),background:me ? 'var(--navy)' : '#fff',color:me ? '#fff' : no ? 'var(--muted)' : 'var(--navy)',font:'inherit',cursor:me ? 'default' : 'pointer',lineHeight:1.25}}>
          <span style={{display:'flex',alignItems:'center',justifyContent:'center',gap:4,height:17,fontSize:13,fontWeight:900}}>{i + 1}{ready[i] && !no ? ' ✓' : ''}{no ? <EarLock/> : null}</span><span style={{display:'block',fontSize:13.5,fontWeight:800}}>{earKind(g, i)}</span></button>; })}</div>
      {cap(gn)}
""")
sub("style={{width:j === L ? 11 : 8,height:j === L ? 11 : 8,borderRadius:'50%',boxSizing:'border-box',border:'1.5px solid ' + (j === L ? 'var(--coral)' : 'var(--navy)'),background:bests[j] >= 8 ? (j === L ? 'var(--coral)' : 'var(--navy)') : '#fff'}}",
    "style={{width:j === nxt ? 12 : 9,height:j === nxt ? 12 : 9,borderRadius:'50%',boxSizing:'border-box',border:(j === nxt ? '2.5px solid var(--coral)' : '1.5px solid var(--navy)'),background:bests[j] >= 8 ? 'var(--navy)' : '#fff'}}")
sub("background:ok ? 'var(--navy)' : exam ? 'var(--coral)' : '#fff',color:ok || exam ? '#fff' : 'var(--navy)',border:'1.5px solid ' + (exam && !ok ? 'var(--coral)' : 'var(--navy)')", "background:ok ? 'var(--navy)' : here ? 'var(--coral)' : '#fff',color:ok || here ? '#fff' : 'var(--navy)',border:'1.5px solid ' + (here && !ok ? 'var(--coral)' : 'var(--navy)')")   # red is the step to do next, one of them
# 4
sub("const guideMark = (id) =>", "const earGuideNew = () => { try { if (Object.keys(JSON.parse(localStorage.getItem(EAR_GUIDE_KEY) || '{}')).length) return false; } catch (e) {} return !Object.keys(EAR_GUIDE_OF).some(k => earBest(k.split(':')[0], +k.split(':')[1]) != null); };   // nothing seen and nothing played: the one time a guide opens by itself\nconst guideMark = (id) =>")
sub("useState(() => !!gid && !guideSeen(gid));", "useState(() => !!gid && earGuideNew());")
sub("const out = (fn) => () => { stopClicks(); fn(); };", "const out = (fn) => () => { guideMark(id); stopClicks(); fn(); };")
sub("onDone={() => { guideMark(id); out(onStart)(); }}/>", "onDone={out(onStart)}/>")
sub("const EarHelp = ({ onClick }) =>", "const EarHelpFirst = ({ id, onClick }) => id && !guideSeen(id) ? <div style={{textAlign:'center',margin:'0 0 4px'}}><button type=\"button\" data-ep-help-first={id} onClick={onClick} style={{minHeight:44,padding:'6px 14px',border:'none',background:'none',font:'inherit',fontSize:15.5,fontWeight:800,color:'#c0431f',textDecoration:'underline',textUnderlineOffset:3,cursor:'pointer'}}>New to this? See how it goes</button></div> : null;\nconst EarHelp = ({ onClick }) =>")
a = "setQ(gen(q)); setTurn(x => x + 1); setHelp(true); }}/> } : ep}><EarDots marks={marks} total={TOTAL}/><EarCount k={Math.min(TOTAL, marks.length + (pendingNext ? 0 : 1))} n={TOTAL}/></EarTop>\n"
sub(a, a + "      {gid && !pendingNext && !marks.length && <EarHelpFirst id={gid} onClick={() => { stopClicks(); setQ(gen(q)); setTurn(x => x + 1); setHelp(true); }}/>}\n")
sub("    <EarScope turn={no}>\n      <EarStage turn={no}><EarLean noHow", "    {!given && <EarHelpFirst id={gid} onClick={() => { stopClicks(); setQ(earFreshQ(step.conc, step.lv, q)); setHelp(true); }}/>}\n    <EarScope turn={no}>\n      <EarStage turn={no}><EarLean noHow")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p83')
