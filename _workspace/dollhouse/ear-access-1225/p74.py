#!/usr/bin/env python3
"""p74 (28 Dec 2026, her 20:38 "시험을 봐본 아이가 아니거나 시험을 잘 모르는 선생님이라던지 등등 보여주는 것만으로도 아이디어가 잡힐거란 말이야"):
SAMPLE on Grade 3: watch the exam's ear tests, one by one: what the examiner plays, what you clap, sing and say. Every line follows the 2026 Manual of
Syllabuses, section 21. Run after p73, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'EAR_SHOWS' in s: sys.exit('already applied')
def sub(a, b):
    global s
    if s.count(a) != 1: sys.exit('STOP, nothing written: expected 1, found %d: %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
sub("function EarGrade({ g, r, onBack }) {", r"""// ── Watch the exam (p74): each test as it goes in the exam room. who: ex = the examiner, you = the candidate. n: [semitones from middle C, beats];
// chord: all together; how: play, clap, sing, say. x2: played twice (every grade but Preliminary; Manual of Syllabuses 2026, section 21)
const EAR_SHOW_NAMES = { 'Grade 3': [['Clap the rhythm', '리듬을 손뼉으로 치기'], ['Sing the tune back', '선율을 따라 부르기'], ['Sing one of two notes', '두 음 중 하나 부르기'], ['Sing it, then name it', '부르고 이름 말하기']] };   // in the exam's own order
const EAR_SHOWS = {
  'Grade 3': [
    [{ who: 'ex', how: 'play', x2: 1, bpm: 132, n: [[0, 1], [4, 1], [7, 0.5], [5, 0.5], [4, 1], [2, 2], [0, 1], [2, 1], [4, 0.5], [2, 0.5], [0, 3]], beat: 3, en: 'The examiner plays a short passage, twice.', ko: '시험관이 짧은 곡을 두 번 쳐요.' },
      { who: 'you', how: 'clap', bpm: 132, same: 1, en: 'You clap its rhythm: one clap for each note.', ko: '그 리듬을 손뼉으로 쳐요. 음 하나에 한 번.' },
      { who: 'you', how: 'say', say: ['Triple time.', '3박자예요.'], en: 'Then you say it: duple time (in twos) or triple time (in threes).', ko: '그다음 말해요: 2박자인지 3박자인지.' }],
    [{ who: 'ex', how: 'play', x2: 1, bpm: 96, n: [[4, 1], [5, 1], [7, 0.5], [5, 0.5], [4, 1], [2, 1], [4, 1], [0, 2]], en: 'The examiner plays a short tune, twice.', ko: '시험관이 짧은 선율을 두 번 쳐요.' },
      { who: 'you', how: 'sing', bpm: 96, same: 1, en: 'You sing it back. “La” or a hum is fine.', ko: '따라 불러요. “라”도, 허밍도 괜찮아요.' }],
    [{ who: 'ex', how: 'play', x2: 1, bpm: 60, chord: 1, n: [[4, 2], [9, 2]], ask: ['The lower note.', '낮은 음이요.'], en: 'The examiner plays two notes together, twice, and asks for one of them.', ko: '시험관이 두 음을 함께, 두 번 치고 그중 하나를 물어요.' },
      { who: 'you', how: 'sing', bpm: 60, n: [[4, 2]], ghost: [[9, 2]], en: 'You sing that note only.', ko: '그 음만 불러요.' }],
    [{ who: 'ex', how: 'play', x2: 1, bpm: 66, n: [[0, 1.5], [5, 1.5]], tags: [['keynote', '으뜸음']], en: 'The examiner plays the keynote, then a second note. Twice.', ko: '시험관이 으뜸음을 치고, 다음 음을 쳐요. 두 번.' },
      { who: 'you', how: 'sing', bpm: 66, same: 1, en: 'You sing what you heard.', ko: '들은 것을 불러요.' },
      { who: 'you', how: 'say', say: ['A fourth.', '4도예요.'], en: 'Then you name it: a second, third, fourth or fifth.', ko: '그다음 이름을 말해요: 2도, 3도, 4도, 5도.' }],
  ],
};
// a hum: a soft voice-like tone, so that singing does not sound like the piano; and a clap
function earHum(ctx, t, midi, len) { const f = 440 * Math.pow(2, (midi - 69) / 12), o = ctx.createOscillator(), v = ctx.createOscillator(), vg = ctx.createGain(), lp = ctx.createBiquadFilter(), g = ctx.createGain();
  o.type = 'triangle'; o.frequency.value = f; v.frequency.value = 5.2; vg.gain.value = f * 0.006; v.connect(vg); vg.connect(o.frequency); lp.type = 'lowpass'; lp.frequency.value = 1100; lp.Q.value = 0.6;
  g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(0.32, t + 0.07); g.gain.setValueAtTime(0.32, t + Math.max(0.08, len - 0.09)); g.gain.linearRampToValueAtTime(0.0001, t + len);
  o.connect(lp); lp.connect(g); g.connect(pbOut(ctx)); o.start(t); v.start(t); o.stop(t + len + 0.03); v.stop(t + len + 0.03); _clickNodes.push(o, v); }
function earClap(ctx, t) { [0, 0.012, 0.024].forEach((d, i) => { const n = ctx.createBufferSource(), b = ctx.createBiquadFilter(), g = ctx.createGain(); n.buffer = noiseBuf(ctx); b.type = 'bandpass'; b.frequency.value = 1500; b.Q.value = 0.9;
  g.gain.setValueAtTime(i === 2 ? 0.9 : 0.45, t + d); g.gain.exponentialRampToValueAtTime(0.001, t + d + (i === 2 ? 0.075 : 0.011)); n.connect(b); b.connect(g); g.connect(pbOut(ctx)); n.start(t + d); _clickNodes.push(n); }); }
// one lane: the notes as bars in time, high notes high; a clap is a dot. upTo: how many are out yet
function EarLane({ who, sc, notes, upTo, on, turn, talk }) {
  const W = 340, H = 86, col = who === 'ex' ? '#26296b' : '#e4572e', clap = sc && sc.how === 'clap', all = notes || [];
  const ghost = (sc && sc.ghost) || [], ms = all.concat(ghost).map(x => x[0]), lo = Math.min(0, ...ms), hi = Math.max(9, ...ms), tot = sc && sc.chord || ghost.length ? 3 : Math.max(3, all.reduce((a, x) => a + x[1], 0));
  const y = (m) => clap ? H / 2 : H - 16 - (m - lo) / Math.max(1, hi - lo) * (H - 32), u = (W - 24) / tot; let at = 0;
  const pos = all.map(x => { const p = { x: 12 + (sc.chord || ghost.length ? 0.5 : at) * u, w: x[1] * u - 5, y: y(x[0]) }; at += x[1]; return p; });
  return <div data-lane={who} data-on={on ? '1' : '0'} style={{border:'2px solid ' + (on ? col : 'var(--navy-line)'),borderRadius:16,background:'#fff',padding:'10px 12px 8px',transition:'border-color .2s'}}>
    <div style={{display:'flex',alignItems:'center',gap:9,minHeight:32,color:who === 'ex' ? 'var(--navy)' : '#c0431f'}}>
      <svg width="26" height="22" viewBox="0 0 26 22" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinejoin="round">{who === 'ex' ? <><rect x="2" y="3" width="22" height="16" rx="1.5"/><path d="M7.5 19V13M13 19V13M18.5 19V13"/><path d="M6 3h3v9H6zM11.5 3h3v9h-3zM17 3h3v9h-3z" fill="currentColor"/></> : <><circle cx="13" cy="7" r="4.2"/><path d="M4 20c1-5 4.500-7 9-7s8 2 9 7"/></>}</svg>
      <b style={{fontSize:15,fontWeight:900}}>{who === 'ex' ? t('Examiner', '시험관') : t('You', '나')}</b>
      {talk ? <span data-lane-say="" style={{marginLeft:'auto',background:who === 'ex' ? 'var(--navy)' : '#c0431f',color:'#fff',borderRadius:'13px 13px 13px 3px',padding:'5px 12px',fontSize:15.5,fontWeight:900,lineHeight:1.25}}>“{talk}”</span>
        : turn ? <span style={{fontSize:13.5,fontWeight:800,color:'var(--muted)',marginLeft:'auto'}}>{turn}</span> : null}</div>
    <div style={{position:'relative'}}>
      <svg viewBox={`0 0 ${W} ${H}`} style={{width:'100%',display:'block'}} aria-hidden="true">
        {ghost.length > 0 && upTo > 0 && ghost.map((g, i) => <rect key={'g' + i} x={pos[0].x} y={y(g[0]) - 6} width={pos[0].w} height="12" rx="6" fill="none" stroke="rgba(38,41,107,0.35)" strokeWidth="1.5" strokeDasharray="4 4"/>)}
        {pos.slice(0, sc && sc.chord ? (upTo > 0 ? pos.length : 0) : upTo).map((p, i) => clap ? <circle key={i} cx={p.x + 8} cy={p.y} r="6.5" fill={col}/> : <rect key={i} x={p.x} y={p.y - 6} width={Math.max(10, p.w)} height="12" rx="6" fill={col}/>)}
        {sc && sc.tags && upTo > 0 && pos[0] ? <text x={pos[0].x} y={Math.min(H - 1, pos[0].y + 0) - 11} fontSize="13" fontWeight="800" fill="#4a4d86">{t(sc.tags[0][0], sc.tags[0][1])}</text> : null}
      </svg>
    </div></div>;
}
function EarShow({ g, tests, onBack, onTry }) {
  const S = EAR_SHOWS[g], N = S.length, T = useSpTimers();
  const [k, setK] = useState(0), [i, setI] = useState(-1), [n, setN] = useState({ ex: 0, you: 0 }), [turn, setTurn] = useState(''), [talk, setTalk] = useState({}), [end, setEnd] = useState(false);
  const sc = S[k], ex = sc[0], cur = sc[i], yous = sc.filter(x => x.who === 'you' && x.how !== 'say')[0], notesOf = (x) => x.same ? ex.n : x.n;
  useEarNav('play', true, () => { T.clear(); onBack(); });   // the page alone, without the site's header
  const go = (kk) => {
    T.clear(); const ctx = getAudio(), P = S[kk]; setK(kk); setEnd(false); setN({ ex: 0, you: 0 }); setTalk({}); setTurn(''); setI(0); earSend('ear_show', { what: g + ' ' + (kk + 1) }); try { window.scrollTo(0, 0); } catch (e) {}
    let at = 0.5; const t0 = ctx ? ctx.currentTime : 0, ms = (s1) => s1 * 1000;   // seconds from now
    P.forEach((x, j) => { T.at(ms(at), () => { setI(j); setTurn(''); }); at += j ? 1.1 : 0.7;   // time to read the line
      if (x.how === 'say') { T.at(ms(at), () => setTalk(v => ({ ...v, you: t(x.say[0], x.say[1]) }))); at += 1.6; return; }
      const nn = x.same ? P[0].n : x.n, spb = 60 / x.bpm;
      for (let rep = 0; rep < (x.x2 ? 2 : 1); rep++) { const a0 = at; if (x.x2) T.at(ms(a0 - 0.15), () => { setN(v => ({ ...v, ex: 0 })); setTurn(rep ? t('second time', '두 번째') : t('first time', '첫 번째')); });
        let b = 0; nn.forEach(([m, d], q) => { const s1 = a0 + (x.chord ? 0 : b) * spb, len = d * spb * 0.92;
          if (ctx) { if (x.how === 'clap') earClap(ctx, t0 + s1); else if (x.how === 'sing') earHum(ctx, t0 + s1, 60 + m, len); else blip(ctx, t0 + s1, spHz(m), len, x.beat && Math.abs(b % x.beat) < 1e-6 ? 0.24 : 0.15, 'triangle'); }
          T.at(ms(s1), () => setN(v => ({ ...v, [x.who]: q + 1 }))); b += d; });
        at = a0 + (x.chord ? nn[0][1] : b) * spb + 0.55; }
      if (x.ask) { T.at(ms(at - 0.2), () => setTalk(v => ({ ...v, ex: t(x.ask[0], x.ask[1]) }))); at += 1.5; } });
    T.at(ms(at + 0.3), () => { setEnd(true); setTurn(''); });
  };
  const nm = t(EAR_SHOW_NAMES[g][k][0], EAR_SHOW_NAMES[g][k][1]);
  return <div data-ear-show={k + 1} data-show-at={i} data-show-end={end ? '1' : '0'} style={{maxWidth:460,margin:'0 auto'}}>
    <button type="button" className="ghost-btn" data-show-back="" style={{margin:'0 0 12px'}} onClick={() => { T.clear(); onBack(); }}>{'← ' + earGradeName(g)}</button>
    <div style={{textAlign:'center',margin:'0 0 14px'}}><div style={{fontSize:14,fontWeight:800,color:'var(--muted)'}}>{t('Test ' + (k + 1) + ' of ' + N, N + '개 중 ' + (k + 1) + '번째 시험')}</div>
      <div style={{fontSize:23,fontWeight:900,color:'var(--navy)',lineHeight:1.2,marginTop:3,textWrap:'balance'}}>{nm}</div></div>
    <EarLane who="ex" sc={ex} notes={ex.n} upTo={n.ex} on={!end && !!cur && cur.who === 'ex'} turn={turn} talk={talk.ex}/>
    <div style={{height:10}}/>
    <EarLane who="you" sc={yous} notes={notesOf(yous)} upTo={n.you} on={!end && !!cur && cur.who === 'you'} talk={talk.you}/>
    <div data-show-line="" aria-live="polite" style={{minHeight:58,display:'flex',alignItems:'center',justifyContent:'center',textAlign:'center',fontSize:18,fontWeight:800,lineHeight:1.35,color:'var(--navy)',margin:'12px 4px',textWrap:'balance'}}>{i < 0 ? t('See what happens in the exam room.', '시험장에서 어떤 일이 있는지 봐요.') : end ? t('That is the whole test.', '이게 시험의 전부예요.') : t(cur.en, cur.ko)}</div>
    {i < 0 ? <button type="button" className="primary-btn" data-show-play="" style={{width:'100%',minHeight:56,fontSize:18}} onClick={() => go(0)}>{t('▶ Watch', '▶ 보기')}</button>
      : end ? <>{k < N - 1 ? <button type="button" className="primary-btn" data-show-next="" style={{width:'100%',minHeight:56,fontSize:18}} onClick={() => go(k + 1)}>{t('Watch test ' + (k + 2) + ' ›', (k + 2) + '번째 시험 보기 ›')}</button>
          : <button type="button" className="primary-btn" data-show-done="" style={{width:'100%',minHeight:56,fontSize:18}} onClick={() => { T.clear(); onBack(); }}>{t('Now practise ›', '이제 연습하기 ›')}</button>}
        <div style={{display:'flex',gap:10,justifyContent:'center',marginTop:10}}><button type="button" className="ghost-btn" data-show-again="" style={{minHeight:46,padding:'6px 18px'}} onClick={() => go(k)}>{t('↻ Again', '↻ 다시')}</button>
          {onTry(k) ? <button type="button" className="ghost-btn" data-show-try="" style={{minHeight:46,padding:'6px 18px'}} onClick={() => { T.clear(); onTry(k)(); }}>{t('Try this test', '이 시험 해 보기')}</button> : null}</div></>
      : <button type="button" className="ghost-btn" data-show-skip="" style={{display:'block',margin:'0 auto',minHeight:46,padding:'6px 20px'}} onClick={() => k < N - 1 ? go(k + 1) : (T.clear(), onBack())}>{t('Skip ›', '넘기기 ›')}</button>}
  </div>;
}
function EarGrade({ g, r, onBack }) {""")
sub("  const [open, setOpen] = useState(null), [mock, setMock] = useState(0), [, bump] = useState(0);   // mock: 0 closed, else which sitting\n",
    "  const [open, setOpen] = useState(null), [mock, setMock] = useState(0), [, bump] = useState(0), [show, setShow] = useState(false);   // mock: 0 closed, else which sitting\n")
sub("  if (mock) return <div data-ear-grade-page={g} data-ear-grade-mode=\"mock\">", "  if (show) return <div data-ear-grade-page={g} data-ear-grade-mode=\"show\"><EarShow g={g} tests={tests} onBack={() => setShow(false)} onTry={(j) => full || earTestOpen(tests[j], j) ? () => { setShow(false); setOpen(j); } : null}/></div>;\n  if (mock) return <div data-ear-grade-page={g} data-ear-grade-mode=\"mock\">")
sub("    <div style={{fontSize:15.5,fontWeight:600,color:'#4a4d86',lineHeight:1.4}}>{t('Tap a test to practise it, one small step at a time.'",
    "    {EAR_SHOWS[g] ? <div style={{margin:'14px 0 18px'}}><EarDo id=\"show\" main title={t('See the exam first', '시험 먼저 보기')} line={t('What you hear, and what you do.', '무엇을 듣고, 무엇을 하는지.')} go={() => { setShow(true); try { window.scrollTo(0, 0); } catch (e) {} }}/></div> : null}\n"
    "    <div style={{fontSize:15.5,fontWeight:600,color:'#4a4d86',lineHeight:1.4}}>{t('Tap a test to practise it, one small step at a time.'")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p74')
