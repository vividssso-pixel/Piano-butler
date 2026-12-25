#!/usr/bin/env python3
"""p62: Rhythm reading on the same page as every other ear step (her 26 Dec 2026 01:39: "동그라미 안에 있는 숫자가 뭘 의미하는지 이게 얼마나
나오는건지 내가 지금 어디있는건지 너무 헷갈려"). On p61. It had two rows of circles that meant different things: the eight levels and the
five rhythms of a round. Now the five dots are the only circles, the line under them says "Rhythm reading . level 1 of 8 . rhythm 2 of 5", the levels are a
list behind Back, and after five comes the same result page. The rhythms, the timing and the saved levels (pb_rhythm_read_v1) are unchanged."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'data-rr-new' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
i = s.index("function RhythmRead() {"); j = s.index("// ─── What a visitor may use", i); b = s[i:j]
def br(a, c):
    global b
    if b.count(a) != 1: sys.exit('rr: expected 1, found %d: %r' % (b.count(a), a[:80]))
    b = b.replace(a, c)
br("function RhythmRead() {", "function RhythmRead({ onHome }) {")
br("  const [k, setK] = useState(0), [wins,", "  const [page, setPage] = useState('play');   // play (one rhythm), end (after five), list (the eight levels, behind Back)\n  const [k, setK] = useState(0), [wins,")
br("const pickLevel = (j) => { if (busy) return; if (j > topLv) { setSoon(j); return; } setSoon(null); stop();", "const pickLevel = (j) => { if (j > topLv) { setSoon(j); return; } setSoon(null); stop(); setPage('play'); try { window.scrollTo(0, 0); } catch (e) {}")
br("else { setK(0); setWins([]); setPat(rrMake(L, pat.key)); } };", "else setPage('end'); };\n  const toList = () => { stop(); setRes(null); setPhase('ready'); setPage('list'); try { window.scrollTo(0, 0); } catch (e) {} };\n  useEarNav('play', page !== 'list', toList);")
br("const nWin = wins.filter(Boolean).length, roundOver = res && k === RR_ROUND - 1, passed = nWin >= RR_ROUND - 1;", "const last = k === RR_ROUND - 1;")
br(": phase === 'play' ? { big: t('TAP!', 'TAP!'), small: t('Tap each note, not the rests', '음표만 쳐요, 쉼표는 쉬어요'), live: true, hot: true }", ": phase === 'play' ? { big: '♪', small: t('Tap each note', '음표마다 쳐요'), live: true }")
br("small: res.extra ? t(res.extra + ' extra (a rest?)', '더 친 것 ' + res.extra + ' (쉼표?)') : res.ok ? t('Every note, on time', '모든 음표를 제때 쳤어요') : t('✗ marks the ones missed', '✗가 놓친 곳이에요')", "small: res.ok ? t('Every note, on time', '모든 음표를 제때 쳤어요') : res.extra ? t('Too many taps', '더 많이 쳤어요') : t('See the ✗', '✗를 봐요')")
br("    : { big: '👏', small: t('Read it first', '먼저 읽어 봐요') };", "    : {};")
x = b.index("  return <div className=\"try-box\" style={actBox} data-rr={lv + 1}")
b = b[:x] + r"""  if (page === 'list') { const here = Math.min(st.open || 0, topLv);
    return <div data-rr-list="">
      <button type="button" className="ghost-btn" style={{margin:'0 0 8px'}} onClick={onHome}>{t('← Ear training', '← 청음')}</button>
      <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:26,fontWeight:900,color:'var(--navy)',margin:'0 0 2px'}}>{t('Rhythm reading', '리듬 읽기')}</div>
      <div style={{fontSize:15,color:'var(--muted)',margin:'0 0 12px'}}>{t('Eight levels, five rhythms each.', '여덟 단계, 한 단계에 리듬 다섯 개.')}</div>
      {RR_LEVELS.map((x, n) => { const ok = st.done && st.done[n], no = n > topLv, on = n === here && !ok;
        return <React.Fragment key={n}><button type="button" data-rr-level={n + 1} data-shut={no ? '1' : '0'} onClick={() => (soon === n ? setSoon(null) : pickLevel(n))}
          style={{display:'grid',gridTemplateColumns:'30px minmax(0, 1fr) auto',gap:10,alignItems:'center',width:'100%',minHeight:52,textAlign:'left',padding:'9px 12px',margin:'0 0 6px',borderRadius:12,cursor:'pointer',font:'inherit',border:'1.5px solid ' + (on ? 'var(--coral)' : 'var(--navy-line)'),background:'#fff',color:'var(--navy)'}}>
          <span style={{width:28,height:28,borderRadius:'50%',boxSizing:'border-box',display:'flex',alignItems:'center',justifyContent:'center',fontWeight:900,fontSize:14,background:ok ? 'var(--navy)' : '#fff',color:ok ? '#fff' : 'var(--navy)',border:'1.5px solid var(--navy)'}}>{ok ? '✓' : n + 1}</span>
          <span style={{fontSize:15,fontWeight:800,lineHeight:1.3}}>{t(x.en, x.ko)}</span>
          <span style={{fontSize:12.5,fontWeight:900,color:'var(--coral)'}}>{no ? <span style={{color:'var(--muted)'}}><EarLock/></span> : on ? t('next', '다음') : ''}</span></button>
          {soon === n && <EarSoon what={'rhythm ' + (n + 1)}/>}</React.Fragment>; })}
    </div>; }
  const cap = t('Rhythm reading · level ' + (lv + 1) + ' of ' + RR_LEVELS.length, '리듬 읽기 · ' + RR_LEVELS.length + '단계 중 ' + (lv + 1) + '단계');
  if (page === 'end') return <div data-rr={lv + 1} data-rr-phase="end"><EarRoundEnd marks={Array.from({ length: RR_ROUND }, (_, n) => !!wins[n])} result={{}} qs={[]} onAgain={() => pickLevel(lv)}
    cx={{ key: 'rhythm-reading:' + (lv + 1), cap, back: toList, reward: null, next: () => (lv + 1 <= topLv ? { label: t('Next: level ' + (lv + 2) + ' ›', '다음: ' + (lv + 2) + '단계 ›'), go: () => pickLevel(lv + 1) } : { label: t('All the levels ›', '단계 목록 ›'), go: toList }) }}/></div>;
  const dots = wins.slice(0, k).map(Boolean).concat(res ? [!!wins[k]] : []); while (dots.length < k) dots.splice(dots.length, 0, false);
  return <div data-ep="" data-rr={lv + 1} data-rr-phase={phase} style={{maxWidth:560,margin:'0 auto'}}><style>{EAR_PLAY_CSS}</style>
    <EarTop cx={{ back: toList, cap }}><EarDots marks={dots} total={RR_ROUND}/><EarCount k={k + 1} n={RR_ROUND} what={['Rhythm', '리듬']}/></EarTop>
    <EarStage turn={lv + ':' + k}><div style={{textAlign:'center'}}>
      <div style={{fontSize:23,fontWeight:900,color:'var(--navy)',lineHeight:1.25}}>{t('Read it, then tap it', '읽고, 쳐 봐요')}</div>
      <div data-rr-new="" style={{fontSize:15,fontWeight:700,color:'var(--muted)',margin:'4px 0 6px'}}>{t(L.en, L.ko)}</div>
      <div data-rr-staff style={{maxWidth:560,margin:'0 auto'}}>{rqStaffEl(items, { hearts: false, counts: true, lit, marks: { ...(marks || {}), none: ' ' } })}</div>
      <div style={{height:8}}/>
      <PbBigPad {...pad} drum size={176} press={busy || (res && res.ok) ? null : go} cta={padCta(res)} goAttr={{ 'data-rr-go': '' }} onTap={tap} onRelease={() => {}} flash={phase === 'play' ? live.fb : null}/>
      <div style={{visibility:busy || (res && res.ok) ? 'hidden' : 'visible',marginTop:8}}><button type="button" data-rr-listen="" disabled={busy} onClick={listen} style={{border:'none',background:'none',font:'inherit',fontSize:16,fontWeight:800,color:'var(--navy)',minHeight:48,padding:'8px 18px',cursor:'pointer',textDecoration:'underline',textUnderlineOffset:4}}>{res ? t('Hear it', '들어 보기') : t('Listen first', '먼저 들어 보기')}</button></div>
    </div></EarStage>
    {res && <div data-ep-foot=""><button type="button" className="primary-btn" data-rr-next="" disabled={busy} style={{minHeight:56,fontSize:18}} onClick={next}>{last ? t('See how you did →', '결과 보기 →') : t('Next →', '다음 →')}</button></div>}
  </div>;
}
""" + b[b.rindex("}\n") + 2:]
s = s[:i] + b + s[j:]
# listening after a wrong answer must not take the result away
rep("  const listen = () => { stop(); setRes(null); const r = rqRunS(items, { bpm: RR_BPM, leadBars: 2, accent: true }); if (!r) return;", "  const listen = () => { stop(); const r = rqRunS(items, { bpm: RR_BPM, leadBars: 2, accent: true }); if (!r) return;")
# the round pad may be smaller
rep("onRelease, flash, drum }) {", "onRelease, flash, drum, size = 244 }) {"); rep("gap:8,width:244,height:244,margin:'0 auto',padding:'16px 26px'", "gap:size < 200 ? 4 : 8,width:size,height:size,margin:'0 auto',padding:size < 200 ? '10px 16px' : '16px 26px'")
rep("<span style={{fontSize:long ? 26 : 54,fontWeight:900,lineHeight:1.05}}>{big}</span>", "<span style={{fontSize:(long ? 26 : 54) * (size < 200 ? 0.8 : 1),fontWeight:900,lineHeight:1.05}}>{big}</span>")
# plain words for a wrong answer (walk and run-ning are said at lessons only)
rep("Different: listen for where the walks and run-nings change.', q.answer === 'same' ? '같은 리듬이 두 번.' : '달라요: 타와 티-티가 어디서 바뀌는지 들어 봐요.'", "Tap Again, and listen for the place where they differ.', q.answer === 'same' ? '같은 리듬이 두 번.' : '다시 듣기를 누르고, 어디가 다른지 들어 봐요.'")
# "Question 2 of 5" under the dots, on every step
rep("function EarDots({ marks, total, big }) {", """function EarCount({ k, n, what }) {   // p62: where I am, in words (her "내가 지금 어디있는건지")
  return <div data-ep-count={k} style={{textAlign:'center',fontSize:14.5,fontWeight:900,color:'var(--navy)',marginTop:8,lineHeight:1.2}}>{t((what ? what[0] : 'Question') + ' ' + k + ' of ' + n, n + (what ? '개 리듬 중 ' : '문제 중 ') + k + '번째')}</div>;
}
function EarDots({ marks, total, big }) {""")
rep("<EarTop cx={ep}><EarDots marks={marks} total={TOTAL}/></EarTop>", "<EarTop cx={ep}><EarDots marks={marks} total={TOTAL}/><EarCount k={Math.min(TOTAL, marks.length + (pendingNext ? 0 : 1))} n={TOTAL}/></EarTop>")
rep("color:'var(--muted)',marginTop:7}}>{cx.cap}</div>", "color:'var(--muted)',marginTop:4}}>{cx.cap}</div>")
# the ear home: no page around it, it brings its own
i = s.index("  if (mode === 'read') return <div data-rr-start>"); j = s.index("  </div>;\n", i) + len("  </div>;\n")
s = s[:i] + "  if (mode === 'read') return <div data-rr-start><RhythmRead onHome={() => setMode('home')}/></div>;\n" + s[j:]
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p62 applied to', F)
