#!/usr/bin/env python3
"""p66: Sing and see, four levels (her 26 Dec 2026 21:17 "아직 해보지는 않았는데 늘려줘"). On p65; still a TRIAL (her device, student links).
One note, two, three, then five notes that come home to C. The page is p65's: each note is a green step at its own height, the voice is a
line, and the next step waits until this one is held (one note 0.7 s, in a tune 0.4 s) or 7 s of singing have missed it. The child's own speed: rhythm is
not judged. The tunes are made here by rule (white keys C to A, steps and small skips, no note twice in a row). Four of five opens the next level
(pb_sing_v1 keeps the levels passed; never a voice)."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'SING_LEVELS' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep("const SING_BAND = 50, SING_HOLD = 0.7, SING_NOTES = [0, 2, 4, 5, 7, 9];   // cents either side; seconds on the note; semitones from Middle C",
    "const SING_BAND = 50, SING_NOTES = [0, 2, 4, 5, 7, 9];   // cents either side; semitones from Middle C")
i = s.index("function EarSingOne({ onHome, onChoose }) {"); j = s.index("// ─── Today: what to practise, decided here (p64) ───", i)
s = s[:i] + r"""const SING_LEVELS = [{ n: 1, en: 'One note', ko: '한 음' }, { n: 2, en: 'Two notes', ko: '두 음' }, { n: 3, en: 'Three notes', ko: '세 음' }, { n: 5, en: 'A short tune, home to C', ko: '짧은 선율, C로 끝나요' }];
const singLoad = () => { try { return JSON.parse(localStorage.getItem('pb_sing_v1') || '{}') || {}; } catch (e) { return {}; } };
// a new tune for a level: places on SING_NOTES; steps mostly, a skip now and then; the five-note one ends D C or E C
const singSeen = [];   // the last tunes of any level: none of them comes back for a while
function singMake(n) {
  for (let g = 0; g < 80; g++) { const a = [Math.floor(Math.random() * SING_NOTES.length)];
    while (a.length < n) { const l = a[a.length - 1], o = [-1, 1, -1, 1, -2, 2].map(d => l + d).filter(x => x >= 0 && x < SING_NOTES.length); a.push(pick(o)); }
    if (n === 5 && a[4] !== 0) continue; if (n > 2 && a.every((x, k) => k < 2 || x === a[k % 2])) continue;   // not only to and fro
    const T = a.map(x => SING_NOTES[x]); if (g > 50 ? T.join() !== singSeen[0] : !singSeen.includes(T.join())) { singSeen.unshift(T.join()); singSeen.length = Math.min(singSeen.length, n === 1 ? 4 : 8); return T; } }
  return n === 5 ? [0, 2, 4, 2, 0] : [4, 2, 0].slice(0, n);
}
function EarSing({ onHome, onChoose }) {
  const [st, setSt] = useState(singLoad), [lv, setLv] = useState(() => Math.min(singLoad().open || 0, SING_LEVELS.length - 1)), [page, setPage] = useState('play');   // play, list, end
  const [mic, setMic] = useState('ask'), [k, setK] = useState(0), [marks, setMarks] = useState([]);   // mic: ask, wait, on, no
  const [phase, setPhase] = useState('ready'), [tune, setTune] = useState(() => singMake(SING_LEVELS[Math.min(singLoad().open || 0, SING_LEVELS.length - 1)].n)), [view, setView] = useState({ at: 0, tr: [], c: null, hold: 0, T: 0, got: [] }), [res, setRes] = useState(null);   // ready, play, sing, done
  const M = useRef({}), tm = useRef([]), tr = useRef(tune), kr = useRef(0), lvr = useRef(lv); tr.current = tune; kr.current = k; lvr.current = lv;
  const quiet = () => { tm.current.forEach(clearTimeout); tm.current = []; cancelAnimationFrame(M.current.raf); stopClicks(); };
  const off = () => { quiet(); const m = M.current; if (m.stream) m.stream.getTracks().forEach(x => x.stop()); if (m.src) try { m.src.disconnect(); } catch (e) {} M.current = {}; try { if (navigator.audioSession) navigator.audioSession.type = 'auto'; } catch (e) {} };
  useEffect(() => { const h = () => { if (document.hidden) { off(); setMic('ask'); setPhase('ready'); setRes(null); } }; document.addEventListener('visibilitychange', h); return () => { document.removeEventListener('visibilitychange', h); off(); }; }, []);
  const top = () => { try { window.scrollTo(0, 0); } catch (e) {} };
  const toList = () => { off(); setMic('ask'); setPhase('ready'); setRes(null); setPage('list'); top(); }, home = () => { off(); onHome(); };
  useEarNav('play', page !== 'list', toList);
  const level = (n) => { setLv(n); lvr.current = n; const x = singMake(SING_LEVELS[n].n); setTune(x); tr.current = x; setK(0); kr.current = 0; setMarks([]); setRes(null); setPhase('ready'); setPage('play'); top(); if (M.current.an) setTimeout(play, 300); };
  const turnOn = async () => { setMic('wait'); const ctx = getAudio();
    try { try { if (navigator.audioSession) navigator.audioSession.type = 'play-and-record'; } catch (e) {}
      const stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false } });
      const src = ctx.createMediaStreamSource(stream), an = ctx.createAnalyser(); an.fftSize = 2048;
      const f1 = ctx.createBiquadFilter(), f2 = ctx.createBiquadFilter(), f3 = ctx.createBiquadFilter(); f1.type = 'highpass'; f1.frequency.value = 80; f2.type = f3.type = 'lowpass'; f2.frequency.value = f3.frequency.value = 900;   // room rumble and hiss out
      src.connect(f1); f1.connect(f2); f2.connect(f3); f3.connect(an);
      M.current = { stream, src, an, ctx, buf: new Float32Array(2048) }; setMic('on'); setTimeout(play, 350); }
    catch (e) { off(); setMic('no'); } };
  const blank = { at: 0, tr: [], c: null, hold: 0, T: 0, got: [] };
  function play() { const m = M.current, T = tr.current; if (!m.an) return; quiet(); setRes(null); setView(blank); setPhase('play');
    const one = T.length === 1, r = spPlay(T.map((x, n) => ({ at: n * 0.95, keys: [x], len: one ? 1.7 : n === T.length - 1 ? 1.5 : 0.92, vol: 0.2 })), 60);
    if (r && !one) T.forEach((x, n) => tm.current.push(setTimeout(() => setView({ ...blank, at: n }), r.ms(n * 0.95)))); tm.current.push(setTimeout(sing, r ? r.end + 250 : 2100)); }
  // one note after another: each is held, or missed after 7 s of trying
  function sing() { setPhase('sing'); const m = M.current, T = tr.current, need = T.length === 1 ? 0.7 : 0.4, lines = T.map(() => []), got = [], mids = []; let at = 0, on = 0, prev = performance.now(), t0 = prev, first = 0, seen = 0, last = [], all = [], heard = false;
    const show = (now, c) => setView({ at, tr: lines.map(l => l.slice(-170)), c, hold: Math.min(1, on / need), T: (now - t0) / 1000, got: got.slice() });
    const go = (now, ok) => { got.push(ok); const s = all.slice().sort((a, b) => a - b); mids.push(s.length ? s[s.length >> 1] : null); at++; on = 0; first = 0; seen = 0; last = []; all = []; t0 = now;
      if (at < T.length) return false; at = T.length - 1; show(now, null); const good = got.every(Boolean); setRes({ ok: good, got, mids, heard }); setPhase('done'); setMarks(w => { const x = w.slice(); x[kr.current] = x[kr.current] || good; return x; }); return true; };
    const step = (now) => { if (!m.an) return; const dt = Math.min(0.1, (now - prev) / 1000); prev = now; m.an.getFloatTimeDomainData(m.buf);
      const f = singPitch(m.buf, m.ctx.sampleRate), X = (now - t0) / 1000; let c = null;
      if (f) { heard = true; last.push(singOff(f, T[at])); if (last.length > 5) last.shift(); c = last.slice().sort((a, b) => a - b)[last.length >> 1]; if (!first) first = X; seen = X; all.push(c); lines[at].push([X, c]); on = Math.abs(c) <= SING_BAND ? on + dt : Math.max(0, on - dt * 2); }
      else if (X - seen > 0.25) { last = []; on = Math.max(0, on - dt); const l = lines[at]; if (l.length && l[l.length - 1]) l.push(null); }
      show(now, c);
      if (on >= need) { if (go(now, true)) return; } else if (!heard && X > 9) { while (!go(now, false)); return; } else if (X > (first ? first + 7 : 8)) { if (go(now, false)) return; }
      m.raf = requestAnimationFrame(step); };
    m.raf = requestAnimationFrame(step); }
  const next = () => { quiet(); if (k + 1 >= EAR_ROUND) { const n = marks.filter(Boolean).length; if (n >= EAR_ROUND - 1) { const s2 = { open: Math.max(st.open || 0, Math.min(lv + 1, SING_LEVELS.length - 1)), done: { ...(st.done || {}), [lv]: true } }; setSt(s2); try { localStorage.setItem('pb_sing_v1', JSON.stringify(s2)); } catch (e) {} } setPage('end'); return; }
    const x = singMake(SING_LEVELS[lv].n); setTune(x); tr.current = x; setK(k + 1); setTimeout(play, 60); };
  const L = SING_LEVELS[lv], cap = t('Sing and see · level ' + (lv + 1) + ' of ' + SING_LEVELS.length + ' · trial', '부르고 보기 · ' + SING_LEVELS.length + '단계 중 ' + (lv + 1) + ' · 시험판');
  const N = '#26296b', C = '#e4572e', G = '#2e8a6e';
  if (page === 'list') { const here = Math.min(st.open || 0, SING_LEVELS.length - 1);
    return <div data-sing-list=""><button type="button" className="ghost-btn" style={{margin:'0 0 8px'}} onClick={home}>{t('← Ear training', '← 청음')}</button>
      <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:26,fontWeight:900,color:'var(--navy)',margin:'0 0 2px'}}>{t('Sing and see', '부르고 보기')}</div>
      <div style={{fontSize:15,color:'var(--muted)',margin:'0 0 12px'}}>{t('Sing it back, and see if your voice is on the note. A trial.', '따라 부르고, 내 목소리가 맞는지 눈으로 봐요. 시험판이에요.')}</div>
      {SING_LEVELS.map((x, n) => { const ok = st.done && st.done[n], on = n === here && !ok;
        return <button key={n} type="button" data-sing-level={n + 1} onClick={() => level(n)} style={{display:'grid',gridTemplateColumns:'30px minmax(0, 1fr) auto',gap:10,alignItems:'center',width:'100%',minHeight:52,textAlign:'left',padding:'9px 12px',margin:'0 0 6px',borderRadius:12,cursor:'pointer',font:'inherit',border:'1.5px solid ' + (on ? 'var(--coral)' : 'var(--navy-line)'),background:'#fff',color:'var(--navy)'}}>
          <span style={{width:28,height:28,borderRadius:'50%',boxSizing:'border-box',display:'flex',alignItems:'center',justifyContent:'center',fontWeight:900,fontSize:14,background:ok ? 'var(--navy)' : '#fff',color:ok ? '#fff' : 'var(--navy)',border:'1.5px solid var(--navy)'}}>{ok ? '✓' : n + 1}</span>
          <span style={{fontSize:16,fontWeight:800,lineHeight:1.3}}>{t(x.en, x.ko)}</span><span style={{fontSize:12.5,fontWeight:900,color:'var(--coral)'}}>{on ? t('next', '다음') : ''}</span></button>; })}
    </div>; }
  if (page === 'end') return <div data-sing="end"><EarRoundEnd marks={Array.from({ length: EAR_ROUND }, (_, n) => !!marks[n])} result={{}} qs={[]} onAgain={() => level(lv)} cx={{ key: 'sing-see:' + (lv + 1), cap, back: toList, reward: null, noBack: true,
    next: () => (lv + 1 < SING_LEVELS.length ? { label: t('Next: ' + SING_LEVELS[lv + 1].en + ' ›', '다음: ' + SING_LEVELS[lv + 1].ko + ' ›'), go: () => level(lv + 1) } : { label: t('Ear training ›', '청음 ›'), go: home }) }}/></div>;
  // the picture: a green step for each note, the voice as a line
  const n = tune.length, W = 340, H = 190, lo = Math.min(...tune) - 3, hi = Math.max(...tune) + 3, y = (v) => H - 12 - (Math.max(lo, Math.min(hi, v)) - lo) / (hi - lo) * (H - 24), sw = (W - 12) / n, band = SING_BAND / 100, span = n === 1 ? 5 : 3;
  const good = view.c != null && Math.abs(view.c) <= SING_BAND, live = phase === 'sing', ord = [t('first', '첫째'), t('second', '둘째'), t('third', '셋째'), t('fourth', '넷째'), t('fifth', '다섯째')];
  const lines = view.tr.map((l, q) => { const T1 = Math.max(span, q === view.at && live ? view.T : l.reduce((a, p) => p ? Math.max(a, p[0]) : a, 0)), x0 = 6 + q * sw + 5, w = sw - (q === view.at && live ? 20 : 12), segs = []; let cur = []; l.forEach(p => { if (p) { if (p[0] >= T1 - span) cur.push([x0 + (p[0] - (T1 - span)) / span * w, y(tune[q] + p[1] / 100)]); } else if (cur.length) { segs.push(cur); cur = []; } }); if (cur.length) segs.push(cur); return { segs, last: cur[cur.length - 1] }; });
  const miss = res && !res.ok && res.heard ? res.got.findIndex(x => !x) : -1, off1 = miss >= 0 ? res.mids[miss] : null;
  const say = phase === 'play' ? t('Listen', '들어요') : live ? (view.c == null ? (n > 1 ? t('Sing the ' + ord[view.at] + ' note', ord[view.at] + ' 음을 불러요') : t('Now sing it: “la”', '이제 “라” 하고 불러요')) : good ? (n > 1 ? t('That is it', '그 음이에요') : t('That is it. Hold it…', '그 음이에요. 그대로…')) : view.c < 0 ? t('Too low. Go up ↑', '낮아요. 위로 ↑') : t('Too high. Come down ↓', '높아요. 아래로 ↓'))
    : res ? (res.ok ? (n > 1 ? t('Every note ✓', '모든 음이 맞았어요 ✓') : t('On the note ✓', '맞았어요 ✓')) : !res.heard ? t('I could not hear you. A little louder', '소리가 안 들려요. 조금 더 크게')
      : off1 == null || Math.abs(off1) <= SING_BAND ? t('Close. Hold it a little longer', '가까워요. 조금 더 길게 붙들어요') : n > 1 ? t('The ' + ord[miss] + ' note was too ' + (off1 < 0 ? 'low' : 'high'), ord[miss] + ' 음이 ' + (off1 < 0 ? '낮았어요' : '높았어요')) : off1 < 0 ? t('Not yet: mostly too low', '아직이에요: 대체로 낮았어요') : t('Not yet: mostly too high', '아직이에요: 대체로 높았어요')) : '';
  const tone = live && view.c != null ? (good ? G : '#c0431f') : res ? (res.ok ? G : '#c0431f') : N;
  return <div data-ep="" data-sing={phase} data-sing-mic={mic} data-sing-level-now={lv + 1} data-sing-note={tune[Math.min(view.at, n - 1)]} data-sing-tune={tune.join()} data-sing-at={view.at} style={{maxWidth:560,margin:'0 auto'}}><style>{EAR_PLAY_CSS}</style>
    <EarTop cx={{ back: toList, cap }}><EarDots marks={marks.slice(0, k).map(Boolean).concat(res ? [!!marks[k]] : [])} total={EAR_ROUND}/><EarCount k={k + 1} n={EAR_ROUND}/></EarTop>
    <EarStage turn={mic === 'on' ? 'on' : 'ask'}><div style={{textAlign:'center'}}>
      {mic !== 'on' ? <>
        <div style={{fontSize:25,fontWeight:900,color:N,lineHeight:1.25,textWrap:'balance'}}>{t('Sing, and see if you are on the note', '부르고, 맞는지 눈으로 봐요')}</div>
        {mic === 'no' ? <><div data-sing-no="" style={{fontSize:16,fontWeight:600,color:'#4a4d86',lineHeight:1.5,margin:'12px auto 18px',maxWidth:400}}>{t('The microphone is off. Allow it for this page in your browser, or choose by ear instead.', '마이크가 꺼져 있어요. 브라우저에서 이 페이지의 마이크를 허락하거나, 듣고 고르기로 해 봐요.')}</div>
          <button type="button" className="primary-btn" style={{minHeight:54,padding:'8px 30px',fontSize:18}} onClick={() => { off(); onChoose(); }}>{t('Choose by ear ›', '듣고 고르기 ›')}</button>
          <div><button type="button" className="ghost-btn" data-sing-on="" style={{marginTop:10,minHeight:46,padding:'8px 20px'}} onClick={turnOn}>{t('Try the microphone again', '마이크 다시 켜기')}</button></div></>
        : <><div style={{fontSize:16,fontWeight:600,color:'#4a4d86',lineHeight:1.5,margin:'12px auto 18px',maxWidth:400,textWrap:'balance'}}>{t('The microphone only listens for the note. Your voice is not recorded or sent.', '마이크는 음만 들어요. 목소리는 녹음하거나 보내지 않아요.')}</div>
          <button type="button" className="primary-btn" data-sing-on="" disabled={mic === 'wait'} style={{minHeight:56,padding:'8px 30px',fontSize:18}} onClick={turnOn}>{mic === 'wait' ? t('Waiting…', '기다리는 중…') : t('Turn on the microphone', '마이크 켜기')}</button></>}
      </> : <>
        <div data-sing-say="" aria-live="polite" style={{fontSize:24,fontWeight:900,color:tone,lineHeight:1.25,minHeight:62,display:'flex',alignItems:'center',justifyContent:'center',textWrap:'balance'}}>{say}</div>
        <svg viewBox={'0 0 ' + W + ' ' + H} role="img" aria-label={t('Your voice against the notes', '목소리와 목표 음')} style={{width:'100%',maxWidth:460,display:'block',margin:'0 auto'}}>
          <rect x="6" y="6" width={W - 12} height={H - 12} rx="14" fill="#fff" stroke={N} strokeOpacity="0.18"/>
          {tune.map((v, q) => { const g = res ? res.got[q] : view.got[q], here = q === view.at && phase !== 'done', x0 = 6 + q * sw + (n > 1 ? 3 : 0), w = sw - (n > 1 ? 6 : 0), col = g === false ? C : G;
            return <g key={q} data-sing-step={g == null ? (here ? 'here' : '') : g ? 'ok' : 'no'} opacity={g != null || here || phase === 'done' ? 1 : 0.45}><rect x={x0} y={y(v + band)} width={w} height={y(v - band) - y(v + band)} rx={n > 1 ? 4 : 0} fill={col} fillOpacity={g ? 0.42 : g === false ? 0.2 : 0.12 + (here && live ? 0.3 * view.hold : here && phase === 'play' ? 0.3 : 0)}/><path d={`M${x0} ${y(v)}h${w}`} stroke={col} strokeWidth="2.4"/></g>; })}
          {lines.map((l, q) => l.segs.map((g, z) => <polyline key={q + '-' + z} points={g.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')} fill="none" stroke={N} strokeWidth="3.2" strokeLinecap="round" strokeLinejoin="round"/>))}
          {live && view.c != null && lines[view.at] && lines[view.at].last && <circle cx={lines[view.at].last[0]} cy={lines[view.at].last[1]} r="9" fill={good ? G : C} stroke="#fff" strokeWidth="2.4"/>}
        </svg>
        <div style={{visibility:phase === 'play' || (res && res.ok) ? 'hidden' : 'visible',marginTop:8}}><button type="button" className="ghost-btn" data-sing-play="" style={{minHeight:50,minWidth:170}} onClick={play}>{phase === 'done' ? t('▶ Try again', '▶ 다시 해 보기') : t('▶ Hear it again', '▶ 다시 듣기')}</button></div>
      </>}
    </div></EarStage>
    {res && <div data-ep-foot=""><button type="button" className="primary-btn" data-sing-next="" style={{minHeight:56,fontSize:18}} onClick={next}>{k + 1 >= EAR_ROUND ? t('See how you did →', '결과 보기 →') : t('Next →', '다음 →')}</button></div>}
  </div>;
}
""" + s[j:]
rep("<EarSingOne onHome=", "<EarSing onHome=")
rep("t('Sing one note · trial', '한 음 부르기 · 시험판')", "t('Sing and see · trial', '부르고 보기 · 시험판')")
rep("t('See if your voice is on the note', '내 목소리가 맞는지 눈으로 봐요')", "t('One note, two, three, a short tune', '한 음, 두 음, 세 음, 짧은 선율')")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p66 applied to', F)
