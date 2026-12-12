// her 12 Dec 18:58 (Director's note 18:59): the site's metronome (?tool=metronome&site=1) redesigned: modern, simple,
// refined; the tempo as the hero; settings as three small pills that open a menu (a popover on a computer, a sheet on a
// phone) instead of rows of buttons. Only the site view: the app's own metronome keeps its look (MetronomeDial below MT_SOLO).
const MT_CSS = `
.mt{max-width:460px;margin:0 auto;text-align:center;color:#26296b}
.mt-hero{display:flex;align-items:center;justify-content:center;gap:18px;margin:6px 0 0}
.mt-step{width:52px;height:52px;border-radius:50%;border:1.5px solid rgba(38,41,107,.18);background:#fff;color:#26296b;font:500 28px/1 Inter,system-ui,sans-serif;cursor:pointer;display:flex;align-items:center;justify-content:center;touch-action:manipulation;user-select:none;-webkit-user-select:none;transition:border-color .15s,background .15s}
.mt-step:hover{border-color:#26296b}.mt-step:active{background:#f1f1f8}
.mt-num{min-width:150px}
.mt-bpm{font:800 76px/1 Inter,system-ui,sans-serif;letter-spacing:-0.04em;font-variant-numeric:tabular-nums}
.mt-unit{font:700 12px/1 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#8a8cb3;margin-top:6px}
.mt-term{font:italic 700 19px/1.2 'Playfair Display',Georgia,serif;color:#4a4d86;min-height:24px;margin:10px 0 4px}
.mt-range{-webkit-appearance:none;appearance:none;width:100%;height:24px;background:transparent;margin:8px 0 4px;cursor:pointer}
.mt-range::-webkit-slider-runnable-track{height:3px;border-radius:2px;background:linear-gradient(to right,#26296b var(--p),rgba(38,41,107,.14) var(--p))}
.mt-range::-moz-range-track{height:3px;border-radius:2px;background:rgba(38,41,107,.14)}
.mt-range::-moz-range-progress{height:3px;border-radius:2px;background:#26296b}
.mt-range::-webkit-slider-thumb{-webkit-appearance:none;width:20px;height:20px;border-radius:50%;background:#fff;border:2px solid #26296b;margin-top:-8.5px;box-shadow:0 1px 4px rgba(38,41,107,.2)}
.mt-range::-moz-range-thumb{width:16px;height:16px;border-radius:50%;background:#fff;border:2px solid #26296b}
.mt-range:focus-visible{outline:2px solid #e4572e;outline-offset:4px;border-radius:8px}
.mt-pills{display:flex;justify-content:center;gap:8px;flex-wrap:wrap;margin:14px 0 4px}
.mt-pill{display:inline-flex;align-items:center;gap:6px;border:1.5px solid rgba(38,41,107,.16);background:#fff;border-radius:999px;padding:8px 14px;font:600 14px/1 Inter,system-ui,sans-serif;color:#6d6f9c;cursor:pointer;min-height:40px;transition:border-color .15s}
.mt-pill b{color:#26296b;font-weight:800}.mt-pill b.g{font-family:'Noto Music','Segoe UI Symbol',serif;font-size:18px;font-weight:400;line-height:14px}.mt-pill .mt-car{font-size:10px;color:#8a8cb3}
.mt-pill:hover,.mt-pill.on{border-color:#26296b}
.mt-dots{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 0;margin:22px 0 22px;min-height:44px}
.mt-dot{border-radius:50%;background:rgba(38,41,107,.12);transition:transform .06s,background .06s}
.mt-dl{font:700 11px/1 Inter,system-ui,sans-serif;color:#a5a7c8;margin-top:6px;white-space:nowrap}
.mt-go{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-width:200px;height:56px;border:0;border-radius:999px;background:#26296b;color:#fff;font:800 18px/1 Inter,system-ui,sans-serif;cursor:pointer;padding:0 28px}
.mt-go.on{background:#e4572e}
.mt-go:focus-visible,.mt-tap:focus-visible,.mt-pill:focus-visible,.mt-step:focus-visible,.mt-opt:focus-visible{outline:2px solid #e4572e;outline-offset:3px}
.mt-tap{margin-top:12px;border:0;background:transparent;color:#6d6f9c;font:700 14px/1 Inter,system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;padding:12px 22px;border-radius:999px;cursor:pointer}
.mt-tap:hover{background:#f1f1f8;color:#26296b}
.mt-scrim{position:fixed;inset:0;z-index:999;background:rgba(20,22,60,.28)}
.mt-menu{z-index:1000;background:#fff;border:1px solid rgba(38,41,107,.14);border-radius:18px;box-shadow:0 14px 40px rgba(38,41,107,.18);padding:14px;color:#26296b;text-align:left;font-family:Inter,system-ui,sans-serif}
.mt-menu h3{font:800 11px/1 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#8a8cb3;margin:4px 4px 10px}
.mt-menu h3+.mt-grid{margin-bottom:12px}.mt-menu .mt-grid:last-child{margin-bottom:0}
.mt-grid{display:grid;gap:6px}
.mt-opt{display:flex;align-items:center;gap:10px;width:100%;border:1.5px solid transparent;background:#f6f6fa;border-radius:12px;padding:11px 12px;font:600 15px/1.1 Inter,system-ui,sans-serif;color:#26296b;cursor:pointer;text-align:left;min-height:44px}
.mt-opt:hover{border-color:rgba(38,41,107,.25)}
.mt-opt.on{background:#26296b;color:#fff}
.mt-opt .g{font-family:'Noto Music','Segoe UI Symbol',serif;font-size:20px;min-width:44px;text-align:center;line-height:1}
.mt-opt.ts{justify-content:center;font-weight:800;font-size:16px;padding:11px 0}
.mt-voice{margin-top:22px;padding-top:18px;border-top:1px solid rgba(38,41,107,.12);text-align:left}
.mt-voice h3{font:800 11px/1 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#8a8cb3;margin:0 0 10px}
@media (max-width:440px){.mt-pills{gap:6px;flex-wrap:nowrap}.mt-pill{padding:7px 10px;font-size:13px;gap:5px}.mt-pill .mt-car{display:none}}
@media (max-width:600px){.mt-bpm{font-size:64px}.mt-num{min-width:120px}.mt-hero{gap:14px}
 .mt-menu.sheet{position:fixed;left:0;right:0;bottom:0;border-radius:22px 22px 0 0;padding:18px 16px calc(18px + env(safe-area-inset-bottom));max-height:75vh;overflow:auto}}
`;
const MT_SUB_GLYPH = { 'Beats only': '♩', 'Quavers': '♫', 'Triplets': '♪♪♪', 'Semiquavers': '♬', 'Dotted crotchets': '♩.' };
const MT_SUB_GLYPH_C = { 3: '♪♪♪', 6: '♬♬♬' };   // compound time, counted in dotted crotchets: the beat split in 3 or 6
function mtSoundApply(p, patch) {   // the same as SoundSettings' set(): store, then let the visitor hear the choice
  const np = { ...p, ...patch }; saveSoundPrefs(np);
  const ctx = getAudio(); if (!ctx) return np;
  if (patch.voice === 'myvoice') loadMyVoiceBufs(ctx);
  else if (patch.voice) { reloadCount(); setTimeout(() => { stopClicks(); const c = getAudio(); [0, 1, 2, 3].forEach(i => sayCount(c, c.currentTime + 0.1 + i * 0.6, String(i + 1))); }, 600); }
  else if (patch.click) { stopClicks(); [0, 1, 2, 3].forEach(i => metroClick(ctx, ctx.currentTime + 0.1 + i * 0.5, i === 0, 0.3)); }
  return np;
}
function MtMenu({ id, label, value, glyph, open, setOpen, children }) {
  const btn = useRef(null), box = useRef(null), isOpen = open === id;
  const [pos, setPos] = useState(null);
  const phone = () => { try { return matchMedia('(max-width: 600px)').matches; } catch (e) { return false; } };
  useEffect(() => {
    if (!isOpen) return;
    const r = btn.current.getBoundingClientRect(), W = 300;
    const cx = Math.max(W / 2 + 8, Math.min(innerWidth - W / 2 - 8, r.left + r.width / 2));
    setPos(phone() ? null : { position: 'absolute', top: r.bottom + scrollY + 8, left: cx - W / 2 + scrollX, width: W });
    const close = (back) => { setOpen(null); if (back && btn.current) btn.current.focus(); };
    const onKey = e => { if (e.key === 'Escape') { e.preventDefault(); close(true); } };
    const onDown = e => { if (box.current && box.current.contains(e.target)) return; if (btn.current && btn.current.contains(e.target)) return; close(false); };
    const onResize = () => close(false);
    document.addEventListener('keydown', onKey); document.addEventListener('pointerdown', onDown); addEventListener('resize', onResize);
    const f = setTimeout(() => { const b = box.current && (box.current.querySelector('.mt-opt.on') || box.current.querySelector('button')); if (b) b.focus(); }, 0);
    return () => { clearTimeout(f); document.removeEventListener('keydown', onKey); document.removeEventListener('pointerdown', onDown); removeEventListener('resize', onResize); };
  }, [isOpen]);
  const sheet = isOpen && !pos;
  return (
    <>
      <button ref={btn} type="button" className={'mt-pill' + (isOpen ? ' on' : '')} data-testid={'mt-pill-' + id} aria-haspopup="dialog" aria-expanded={isOpen} aria-controls={'mt-menu-' + id} onClick={() => setOpen(isOpen ? null : id)}>
        <span>{label}</span><b className={glyph ? 'g' : undefined}>{value}</b><span className="mt-car" aria-hidden="true">▾</span>
      </button>
      {isOpen && ReactDOM.createPortal(<>
        {sheet && <div className="mt-scrim" aria-hidden="true"/>}
        <div ref={box} id={'mt-menu-' + id} data-testid={'mt-menu-' + id} role="dialog" aria-label={label} className={'mt-menu' + (sheet ? ' sheet' : '')} style={pos || undefined}>{children}</div>
      </>, document.body)}
    </>
  );
}
function MetroSiteView({ bpm, setBpm, run, setRun, m, k, grp, setGrp, cmode, subOpts, grid, cur, qMode, tmo, beatName, beatNameKo, tap, pickMeter, pickCmode, setSub }) {
  const [open, setOpen] = useState(null);
  const [snd, setSnd] = useState(SOUND);
  const stepT = useRef(null), stepI = useRef(null), byPointer = useRef(false);
  const step = d => setBpm(b => Math.max(30, Math.min(240, b + d)));
  const stopHold = () => { clearTimeout(stepT.current); clearInterval(stepI.current); };
  useEffect(() => stopHold, []);
  const hold = d => ({
    onPointerDown: e => { if (e.pointerType === 'mouse' && e.button !== 0) return; byPointer.current = true; stopHold(); step(d); stepT.current = setTimeout(() => { stepI.current = setInterval(() => step(d), 70); }, 420); },
    onPointerUp: stopHold, onPointerLeave: stopHold, onPointerCancel: stopHold, onContextMenu: e => e.preventDefault(),
    onClick: () => { if (byPointer.current) { byPointer.current = false; return; } step(d); },   // keyboard: Enter or Space = one step
  });
  const choose = (fn) => () => { fn(); setOpen(null); };
  const soundPick = (patch) => () => { setSnd(mtSoundApply(snd, patch)); setOpen(null); };
  const clickNames = [['wood', t('Woodblock', '우드블록')], ['tick', t('Tick', '틱')], ['beep', t('Beep', '삐')]];
  const voiceNames = [['heart', t('Female (US)', '여성 (US)')], ['emma', t('Female (UK)', '여성 (UK)')], ['michael', t('Male', '남성')], ['myvoice', t('My voice', '내 목소리')]];
  const isVoice = snd.count === 'voice', myVoice = isVoice && snd.voice === 'myvoice';
  const sndVal = isVoice ? (voiceNames.find(x => x[0] === (snd.voice || 'heart')) || voiceNames[0])[1] : (clickNames.find(x => x[0] === (snd.click || 'wood')) || clickNames[0])[1];
  const subWord = l => LANG === 'ko' ? SUB_KO[l] || l : l;
  const subGlyph = (v, l) => m.kind === 'compound' && !qMode ? (v === 1 ? '♩.' : MT_SUB_GLYPH_C[v]) : qMode ? (v === 1 ? '♪' : '♬') : MT_SUB_GLYPH[l];
  const cur1 = subOpts.find(x => x[0] === k);
  const beatVal = m.kind === 'odd' ? m.groups[grp].join('+') : cur1 ? subGlyph(cur1[0], cur1[1]) : '♩';
  const showTerm = m.kind !== 'odd' && !qMode;
  const unit = beatName === 'crotchets' ? '' : ' · ' + t(beatName, beatNameKo);
  const pct = ((bpm - 30) / 210 * 100).toFixed(1) + '%';
  return (
    <div className="mt" data-testid="metro-site">
      <style>{MT_CSS}</style>
      <div className="mt-hero">
        <button type="button" className="mt-step" data-testid="mt-minus" aria-label={t('Slower (hold to keep going)', '느리게 (누르고 있으면 계속)')} {...hold(-1)}>−</button>
        <div className="mt-num"><div className="mt-bpm" data-testid="mt-bpm">{bpm}</div><div className="mt-unit">{t('bpm', 'BPM')}{unit}</div></div>
        <button type="button" className="mt-step" data-testid="mt-plus" aria-label={t('Faster (hold to keep going)', '빠르게 (누르고 있으면 계속)')} {...hold(1)}>+</button>
      </div>
      <div className="mt-term" title={showTerm ? tmo.meaning : undefined}>{showTerm ? tmo.term : ''}</div>
      <input type="range" className="mt-range" min="30" max="240" value={bpm} style={{'--p': pct}} aria-label={t('Tempo in beats per minute', '빠르기 (1분에 몇 박)')} onChange={e => setBpm(+e.target.value)}/>
      <div className="mt-pills">
        <MtMenu id="time" label={t('Time', '박자')} value={m.id} open={open} setOpen={setOpen}>
          <h3>{t('Time signature', '박자표')}</h3>
          <div className="mt-grid" style={{gridTemplateColumns:'repeat(4,1fr)'}}>
            {METERS.map(x => <button key={x.id} type="button" className={'mt-opt ts' + (x.id === m.id ? ' on' : '')} aria-pressed={x.id === m.id} onClick={choose(() => pickMeter(x))}>{x.id}</button>)}
          </div>
          {m.kind === 'compound' && <>
            <h3>{t('Count', '세는 법')}</h3>
            <div className="mt-grid">{[['q', t('Every quaver, 1 to ' + m.beats * 3, '8분음표마다, 1부터 ' + m.beats * 3 + '까지')], ['dc', t('In dotted crotchets (fast)', '점4분음표로 (빠를 때)')]].map(([v, l]) =>
              <button key={v} type="button" className={'mt-opt' + (cmode === v ? ' on' : '')} aria-pressed={cmode === v} onClick={choose(() => pickCmode(v))}>{l}</button>)}</div>
          </>}
        </MtMenu>
        <MtMenu id="beat" label={m.kind === 'odd' ? t('Groups', '묶음') : t('Beat', '한 박')} value={beatVal} glyph={m.kind !== 'odd'} open={open} setOpen={setOpen}>
          <h3>{m.kind === 'odd' ? t('Group the quavers', '8분음표 묶기') : t('Split each beat into', '한 박을 나누기')}</h3>
          <div className="mt-grid">
            {m.kind === 'odd'
              ? m.groups.map((g, i) => <button key={i} type="button" className={'mt-opt' + (i === grp ? ' on' : '')} aria-pressed={i === grp} onClick={choose(() => setGrp(i))}><span className="g" style={{fontFamily:'Inter,system-ui,sans-serif',fontSize:16,fontWeight:800}}>{g.join('+')}</span>{t('quavers', '8분음표')}</button>)
              : subOpts.map(([v, l]) => <button key={v} type="button" className={'mt-opt' + (v === k ? ' on' : '')} aria-pressed={v === k} onClick={choose(() => setSub(v))}><span className="g" aria-hidden="true">{subGlyph(v, l)}</span>{subWord(l)}</button>)}
          </div>
        </MtMenu>
        <MtMenu id="sound" label={t('Sound', '소리')} value={sndVal} open={open} setOpen={setOpen}>
          <h3>{t('Click', '클릭')}</h3>
          <div className="mt-grid" style={{gridTemplateColumns:'repeat(3,1fr)'}}>{clickNames.map(([c, l]) => { const on = !isVoice && (snd.click || 'wood') === c; return <button key={c} type="button" className={'mt-opt' + (on ? ' on' : '')} style={{justifyContent:'center'}} aria-pressed={on} onClick={soundPick({ count: 'click', click: c })}>{l}</button>; })}</div>
          <h3>{t('Voice counts 1 2 3 4', '목소리로 1 2 3 4')}</h3>
          <div className="mt-grid" style={{gridTemplateColumns:'repeat(2,1fr)'}}>{voiceNames.map(([v, l]) => { const on = isVoice && (snd.voice || 'heart') === v; return <button key={v} type="button" className={'mt-opt' + (on ? ' on' : '')} style={{justifyContent:'center'}} aria-pressed={on} onClick={soundPick({ count: 'voice', voice: v })}>{l}</button>; })}</div>
        </MtMenu>
      </div>
      <div className="mt-dots" aria-hidden="true">
        {grid.events.map((e, i) => {
          const on = i === cur, big = qMode ? e.big : e.level > 0, n = grid.events.length;
          const sz = big ? (e.level === 2 ? 20 : 15) : 9;
          const newBeat = i > 0 && e.level > 0 && (!qMode || e.at % 3 === 0);
          return (
            <div key={i} style={{display:'flex',flexDirection:'column',alignItems:'center',justifyContent:'flex-end',width:n > 16 ? 17 : n > 9 ? 22 : 34,marginLeft:newBeat ? 6 : 0}}>
              <div style={{height:20,display:'flex',alignItems:'center'}}><div className="mt-dot" style={{width:sz,height:sz,background:on ? (e.level === 2 ? '#e4572e' : big ? '#26296b' : '#8a8cb3') : undefined,transform:on ? 'scale(1.3)' : 'none'}}/></div>
              <div className="mt-dl" style={{fontWeight:big ? 800 : 600,color:on ? '#26296b' : undefined}}>{e.label}</div>
            </div>
          );
        })}
      </div>
      <button type="button" className={'mt-go' + (run ? ' on' : '')} data-testid="mt-go" aria-pressed={run} onClick={() => setRun(r => !r)}>
        {run ? <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><rect x="2" y="2" width="12" height="12" rx="2" fill="#fff"/></svg> : <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 1.8 L14 8 L3 14.2 Z" fill="#fff"/></svg>}
        {run ? t('Stop', '멈춤') : t('Start', '시작')}
      </button>
      <div><button type="button" className="mt-tap" data-testid="mt-tap" onClick={tap} aria-label={t('Tap the beat to set the tempo', '박에 맞춰 눌러 빠르기 정하기')}>{t('Tap tempo', '탭 템포')}</button></div>
      {myVoice && <div className="mt-voice" data-testid="mt-myvoice">
        <h3>{t('My voice', '내 목소리')}</h3>
        <MyVoiceRecorder/>
        <div data-testid="metro-private" style={{fontSize:12.5,fontWeight:600,color:'#6d6f9c',lineHeight:1.5,marginTop:8}}>{t('Your recordings stay on this device only and are never uploaded. The browser asks for the microphone the first time you record.', '녹음은 이 기기에만 저장되고 어디에도 올라가지 않아요. 처음 녹음할 때 브라우저가 마이크 사용을 물어봐요.')}</div>
      </div>}
    </div>
  );
}
