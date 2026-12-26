#!/usr/bin/env python3
"""p65: Sing one note, and see it (her 26 Dec 2026 21:01 "Sing은 듣고 피치도 알려주나", 21:05 "음정 불러도 자신이 맞는지를 모르니 그것도 트레이닝
단계로 ... 한 음씩이라도"). On p64. A TRIAL: a row on the ear home for the teacher's device and student links only, not in Today, no record.
A note plays; the microphone listens; a line shows the voice against the note while it is sung (too low, too high, on it); held on the
note for 0.7 s it is right. Any octave counts. The sound is read in the page (YIN, 2048 samples) and thrown away: never kept, never sent."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'function EarSingOne' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
i = s.index("// ─── Today: what to practise, decided here (p64) ───")
s = s[:i] + r"""// ─── Sing one note, and see it (p65, a trial) ───
const SING_BAND = 50, SING_HOLD = 0.7, SING_NOTES = [0, 2, 4, 5, 7, 9];   // cents either side; seconds on the note; semitones from Middle C
// the pitch of a voice in Hz, or 0 (YIN: de Cheveigne and Kawahara, 2002)
function singPitch(b, sr) {
  const W = b.length >> 1, lo = Math.max(2, Math.floor(sr / 1100)), hi = Math.min(W - 2, Math.ceil(sr / 75)); let e = 0; for (let i = 0; i < b.length; i++) e += b[i] * b[i];
  if (Math.sqrt(e / b.length) < 0.006) return 0;
  const d = new Float32Array(hi + 2); let sum = 0; d[0] = 1;
  for (let tau = 1; tau <= hi + 1; tau++) { let x = 0; for (let i = 0; i < W; i++) { const y = b[i] - b[i + tau]; x += y * y; } sum += x; d[tau] = sum > 0 ? x * tau / sum : 1; }
  let k = -1; for (let tau = lo; tau <= hi; tau++) if (d[tau] < 0.15) { while (tau + 1 <= hi && d[tau + 1] < d[tau]) tau++; k = tau; break; }
  if (k < 1) return 0;
  const a = d[k - 1], c = d[k + 1], m = a + c - 2 * d[k]; return sr / (k + (m > 0 ? (a - c) / (2 * m) : 0));
}
// how far from the note, in cents, whatever the octave: -600 to 600
const singOff = (f, note) => { const c = 1200 * Math.log2(f / spHz(note)); return ((c % 1200) + 1800) % 1200 - 600; };
function EarSingOne({ onHome, onChoose }) {
  const [mic, setMic] = useState('ask'), [k, setK] = useState(0), [marks, setMarks] = useState([]), [end, setEnd] = useState(false);   // mic: ask, wait, on, no
  const [phase, setPhase] = useState('ready'), [note, setNote] = useState(() => pick(SING_NOTES)), [view, setView] = useState({ pts: [], c: null, hold: 0 }), [res, setRes] = useState(null);   // ready, play, sing, done
  const M = useRef({}), tm = useRef([]);
  const quiet = () => { tm.current.forEach(clearTimeout); tm.current = []; cancelAnimationFrame(M.current.raf); stopClicks(); };
  const off = () => { quiet(); const m = M.current; if (m.stream) m.stream.getTracks().forEach(x => x.stop()); if (m.src) try { m.src.disconnect(); } catch (e) {} M.current = {}; try { if (navigator.audioSession) navigator.audioSession.type = 'auto'; } catch (e) {} };
  useEffect(() => { const h = () => { if (document.hidden) { off(); setMic('ask'); setPhase('ready'); } }; document.addEventListener('visibilitychange', h); return () => { document.removeEventListener('visibilitychange', h); off(); }; }, []);
  const back = () => { off(); onHome(); }; useEarNav('play', true, back);
  const turnOn = async () => { setMic('wait'); const ctx = getAudio();
    try { try { if (navigator.audioSession) navigator.audioSession.type = 'play-and-record'; } catch (e) {}
      const stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false } });
      const src = ctx.createMediaStreamSource(stream), an = ctx.createAnalyser(); an.fftSize = 2048;
      const f1 = ctx.createBiquadFilter(), f2 = ctx.createBiquadFilter(), f3 = ctx.createBiquadFilter(); f1.type = 'highpass'; f1.frequency.value = 80; f2.type = f3.type = 'lowpass'; f2.frequency.value = f3.frequency.value = 900; src.connect(f1); f1.connect(f2); f2.connect(f3); f3.connect(an); /* room rumble and hiss out */ M.current = { stream, src, an, ctx, buf: new Float32Array(2048) }; setMic('on'); setTimeout(play, 350); }
    catch (e) { off(); setMic('no'); } };
  function play() { const m = M.current; if (!m.an) return; quiet(); setRes(null); setView({ pts: [], c: null, hold: 0 }); setPhase('play');
    const r = spPlay([{ at: 0, keys: [noteRef.current], len: 1.7, vol: 0.2 }], 60); tm.current.push(setTimeout(sing, r ? r.end + 250 : 2100)); }
  const noteRef = useRef(note); noteRef.current = note; const kRef = useRef(k); kRef.current = k;
  function sing() { setPhase('sing'); const m = M.current, t0 = performance.now(), pts = [], last = []; let on = 0, first = 0, seen = 0, prev = t0; const all = [];
    const step = (now) => { if (!m.an) return; const dt = Math.min(0.1, (now - prev) / 1000); prev = now; m.an.getFloatTimeDomainData(m.buf);
      const f = singPitch(m.buf, m.ctx.sampleRate), T = (now - t0) / 1000;
      if (f) { last.push(singOff(f, noteRef.current)); if (last.length > 5) last.shift(); const c = last.slice().sort((a, b) => a - b)[last.length >> 1]; if (!first) first = T; seen = T; all.push(c); pts.push([T, c]); on = Math.abs(c) <= SING_BAND ? on + dt : Math.max(0, on - dt * 2); setView({ pts: pts.slice(-170), c, hold: Math.min(1, on / SING_HOLD), T }); }
      else if (T - seen > 0.25) { last.length = 0; on = Math.max(0, on - dt); if (pts.length && pts[pts.length - 1]) pts.push(null); setView({ pts: pts.slice(-170), c: null, hold: Math.min(1, on / SING_HOLD), T }); }
      if (on >= SING_HOLD) return finish(true, all); if (T > (first ? first + 9 : 9)) return finish(false, all); m.raf = requestAnimationFrame(step); };
    m.raf = requestAnimationFrame(step); }
  function finish(ok, all) { const s = all.slice().sort((a, b) => a - b), mid = s.length ? s[s.length >> 1] : null; setRes({ ok, mid }); setPhase('done'); setMarks(w => { const x = w.slice(); x[kRef.current] = x[kRef.current] || ok; return x; }); }
  const next = () => { quiet(); if (k + 1 >= EAR_ROUND) { off(); setMic('ask'); setEnd(true); return; } let n = note; while (n === note) n = pick(SING_NOTES); setNote(n); noteRef.current = n; setK(k + 1); setTimeout(play, 60); };
  const again = () => { setEnd(false); setK(0); setMarks([]); setPhase('ready'); setRes(null); };
  const cap = t('Sing one note · trial', '한 음 부르기 · 시험판');
  if (end) return <EarRoundEnd marks={Array.from({ length: EAR_ROUND }, (_, n) => !!marks[n])} result={{}} qs={[]} onAgain={again} cx={{ auto: true, noBack: true, key: 'sing-one', cap, back, reward: null, next: () => ({ label: t('Ear training ›', '청음 ›'), go: back }) }}/>;
  const N = '#26296b', C = '#e4572e', G = '#2e8a6e', W = 340, H = 190, mid = H / 2, y = (c) => mid - Math.max(-300, Math.min(300, c)) * (H / 2 - 12) / 300, T1 = Math.max(5, view.T || 0), x = (T) => 14 + (T - (T1 - 5)) / 5 * (W - 40);
  const good = view.c != null && Math.abs(view.c) <= SING_BAND, segs = []; let cur = []; view.pts.forEach(p => { if (p) { if (p[0] >= T1 - 5) cur.push(p); } else if (cur.length) { segs.push(cur); cur = []; } }); if (cur.length) segs.push(cur);
  const lastP = cur.length ? cur[cur.length - 1] : null;
  const say = phase === 'play' ? t('Listen', '들어요') : phase === 'sing' ? (view.c == null ? t('Now sing it: “la”', '이제 “라” 하고 불러요') : good ? t('That is it. Hold it…', '그 음이에요. 그대로…') : view.c < 0 ? t('Too low. Go up ↑', '낮아요. 위로 ↑') : t('Too high. Come down ↓', '높아요. 아래로 ↓'))
    : res ? (res.ok ? t('On the note ✓', '맞았어요 ✓') : res.mid == null ? t('I could not hear you. A little louder', '소리가 안 들려요. 조금 더 크게') : res.mid < -SING_BAND ? t('Not yet: mostly too low', '아직이에요: 대체로 낮았어요') : res.mid > SING_BAND ? t('Not yet: mostly too high', '아직이에요: 대체로 높았어요') : t('Close. Hold it a little longer', '가까워요. 조금 더 길게 붙들어요')) : '';
  const tone = phase === 'sing' && view.c != null ? (good ? G : '#c0431f') : res ? (res.ok ? G : '#c0431f') : N;
  return <div data-ep="" data-sing={phase} data-sing-mic={mic} data-sing-note={note} style={{maxWidth:560,margin:'0 auto'}}><style>{EAR_PLAY_CSS}</style>
    <EarTop cx={{ back, cap }}><EarDots marks={marks.slice(0, k).map(Boolean).concat(res ? [!!marks[k]] : [])} total={EAR_ROUND}/><EarCount k={k + 1} n={EAR_ROUND} what={['Note', '음']}/></EarTop>
    <EarStage turn={mic === 'on' ? 'on' : 'ask'}><div style={{textAlign:'center'}}>
      {mic !== 'on' ? <>
        <div style={{fontSize:25,fontWeight:900,color:N,lineHeight:1.25,textWrap:'balance'}}>{t('Sing one note, and see if you are on it', '한 음을 부르고, 맞는지 눈으로 봐요')}</div>
        {mic === 'no' ? <><div data-sing-no="" style={{fontSize:16,fontWeight:600,color:'#4a4d86',lineHeight:1.5,margin:'12px auto 18px',maxWidth:400}}>{t('The microphone is off. Allow it for this page in your browser, or choose by ear instead.', '마이크가 꺼져 있어요. 브라우저에서 이 페이지의 마이크를 허락하거나, 듣고 고르기로 해 봐요.')}</div>
          <button type="button" className="primary-btn" style={{minHeight:54,padding:'8px 30px',fontSize:18}} onClick={() => { off(); onChoose(); }}>{t('Choose by ear ›', '듣고 고르기 ›')}</button>
          <div><button type="button" className="ghost-btn" data-sing-on="" style={{marginTop:10,minHeight:46,padding:'8px 20px'}} onClick={turnOn}>{t('Try the microphone again', '마이크 다시 켜기')}</button></div></>
        : <><div style={{fontSize:16,fontWeight:600,color:'#4a4d86',lineHeight:1.5,margin:'12px auto 18px',maxWidth:400,textWrap:'balance'}}>{t('The microphone only listens for the note. Your voice is not recorded or sent.', '마이크는 음만 들어요. 목소리는 녹음하거나 보내지 않아요.')}</div>
          <button type="button" className="primary-btn" data-sing-on="" disabled={mic === 'wait'} style={{minHeight:56,padding:'8px 30px',fontSize:18}} onClick={turnOn}>{mic === 'wait' ? t('Waiting…', '기다리는 중…') : t('Turn on the microphone', '마이크 켜기')}</button></>}
      </> : <>
        <div data-sing-say="" aria-live="polite" style={{fontSize:24,fontWeight:900,color:tone,lineHeight:1.25,minHeight:62,display:'flex',alignItems:'center',justifyContent:'center',textWrap:'balance'}}>{say}</div>
        <svg viewBox={'0 0 ' + W + ' ' + H} role="img" aria-label={t('Your voice against the note', '목소리와 목표 음')} style={{width:'100%',maxWidth:460,display:'block',margin:'0 auto'}}>
          <rect x="6" y="6" width={W - 12} height={H - 12} rx="14" fill="#fff" stroke={N} strokeOpacity="0.18"/>
          <rect x="6" y={y(SING_BAND)} width={W - 12} height={y(-SING_BAND) - y(SING_BAND)} fill={G} fillOpacity={0.12 + 0.3 * (res && res.ok ? 1 : view.hold)}/>
          <path d={`M6 ${mid}H${W - 6}`} stroke={G} strokeWidth="2.4"/>
          {segs.map((g, n) => <polyline key={n} points={g.map(p => x(p[0]).toFixed(1) + ',' + y(p[1]).toFixed(1)).join(' ')} fill="none" stroke={N} strokeWidth="3.2" strokeLinecap="round" strokeLinejoin="round"/>)}
          {lastP && phase === 'sing' && <circle cx={x(lastP[0])} cy={y(lastP[1])} r="9" fill={good ? G : C} stroke="#fff" strokeWidth="2.4"/>}
        </svg>
        <div style={{visibility:phase === 'play' || (res && res.ok) ? 'hidden' : 'visible',marginTop:8}}><button type="button" className="ghost-btn" data-sing-play="" style={{minHeight:50,minWidth:170}} onClick={play}>{phase === 'done' ? t('▶ Try again', '▶ 다시 해 보기') : t('▶ Hear it again', '▶ 다시 듣기')}</button></div>
      </>}
    </div></EarStage>
    {res && <div data-ep-foot=""><button type="button" className="primary-btn" data-sing-next="" style={{minHeight:56,fontSize:18}} onClick={next}>{k + 1 >= EAR_ROUND ? t('See how you did →', '결과 보기 →') : t('Next →', '다음 →')}</button></div>}
  </div>;
}
""" + s[i:]
rep("cx.auto ? t('It will come back next time.', '다음에 다시 나와요.')", "cx.noBack ? t('A little every day. The line shows you the way.', '매일 조금씩. 선이 길을 보여 줘요.') : cx.auto ? t('It will come back next time.', '다음에 다시 나와요.')")
rep("  if (mode === 'read') return <div data-rr-start>", "  if (mode === 'singone') return <EarSingOne onHome={() => { setMode('home'); top(); }} onChoose={() => { setMode('home'); open('sing', true); }}/>;\n  if (mode === 'read') return <div data-rr-start>")
i = s.index("    <button type=\"button\" data-ear-read onClick="); j = s.index("</button>\n", i) + len("</button>\n"); row = s[i:j]
r2 = row.replace("data-ear-read", 'data-ear-singone=""').replace("setMode('read')", "setMode('singone')")
a = r2.index("{t('Rhythm reading'"); b = r2.index("}", a) + 1; r2 = r2[:a] + "{t('Sing one note · trial', '한 음 부르기 · 시험판')}" + r2[b:]
a = r2.index("{t('Read the notes"); b = r2.index("}", a) + 1; r2 = r2[:a] + "{t('See if your voice is on the note', '내 목소리가 맞는지 눈으로 봐요')}" + r2[b:]
s = s[:i] + "    {full && " + r2.strip() + "}\n" + s[i:]
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p65 applied to', F)
