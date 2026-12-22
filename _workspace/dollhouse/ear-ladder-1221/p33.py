# p33 (her 22 Dec 22:54-22:56 "Play with the music"; 23 Dec 08:01 "가줘"): one tune, Ode to Joy, 16 bars over our own backing;
# a caught tap plays that note of the tune; the music stops before the last note: which of three brings it home?
import sys
P = 'drills.src.html'
s = open(P, encoding='utf-8').read()
def once(a, b):
    global s
    c = s.count(a)
    if c != 1: sys.exit('count %d for %r' % (c, a[:90]))
    s = s.replace(a, b)

# 1. useLiveTap.hit returns the note it caught (or null), so a game can play that note
once("""    if (best != null && bd <= W.tol) { caught.current[best] = true; setNm(m => ({ ...m, [best]: '✓' })); flash('ok'); } else flash('no'); };""",
     """    if (best != null && bd <= W.tol) { caught.current[best] = true; setNm(m => ({ ...m, [best]: '✓' })); flash('ok'); return best; } flash('no'); return null; };""")

GAME = r"""// ─── Play with the music (her 22 Dec 22:54-22:56; 23 Dec 08:01 "가줘"). One tune: Ode to Joy, the sung theme of the finale of
// Beethoven's Symphony No. 9 (public domain), 16 bars, written in C here. Checked: Schiller's words give one note a syllable
// (Freu-de schö-ner Göt-ter-fun-ken: bars 1-2 four crotchets each; Toch-ter aus E-ly-si-um: four crotchets, then dotted crotchet,
// quaver, minim), and the published cello line of bars 1-8 has the same pitches and bars 4 and 8 (dotted crotchet, quaver, minim).
// Our arrangement: bar 12's tie into bar 13 ("ge-teilt; Al-le") is smoothed to C D G | E E F G; the backing is ours (the bass on
// beats 1 and 3, the chord on 2 and 4). A caught tap plays that note of the tune, so the player makes the melody; feedback at the
// tap. The music stops before the last note: which of three brings it home? (the Home note ladder's idea, by ear)
const PM_BARS = ['q4 q4 q5 q7', 'q7 q5 q4 q2', 'q0 q0 q2 q4', 'qd4 e2 h2', 'q4 q4 q5 q7', 'q7 q5 q4 q2', 'q0 q0 q2 q4', 'qd2 e0 h0',
  'q2 q2 q4 q0', 'q2 p4,5 q4 q0', 'q2 p4,5 q4 q2', 'q0 q2 h-5', 'q4 q4 q5 q7', 'q7 q5 q4 q2', 'q0 q0 q2 q4', 'qd2 e0 h0'];
const PM_CH = 'CC GG CC GG CC GG CC GC GC GC GG CG CC GG CC GC'.split(' ');   // the chord of each half bar
const PM_CHORD = { C: { bass: -24, keys: [-12, -8, -5] }, G: { bass: -17, keys: [-13, -10, -5] } };
const PM_LEN = { q: 1, qd: 1.5, e: 0.5, h: 2, p: 1 };
const PM = (() => { const bars = [], notes = []; let b = 0;
  PM_BARS.forEach((str, k) => { const items = [], start = notes.length;
    str.split(' ').forEach(tok => { const m = tok.match(/^([a-z]+)(.*)$/), kind = m[1], ps = m[2].split(',').map(Number); items.push([kind]);
      if (kind === 'p') ps.forEach((p, h) => notes.push({ b: b + h * 0.5, d: 0.5, p, bar: k })); else notes.push({ b, d: PM_LEN[kind], p: ps[0], bar: k });
      b += PM_LEN[kind]; });
    bars.push({ items, start, end: notes.length }); });
  return { bars, notes, beats: b, tap: notes.slice(0, -1) }; })();
const PM_RUN = (n) => [['ts', 4]].concat(Array.from({ length: Math.floor(n / 4) }, () => ['w']), n % 4 ? [['h']] : []);   // only its length counts (the run is silent)
const PM_HOME = [0, 2, 7];   // C brings it home; D and G do not
const PM_NAME = { 0: 'C', 2: 'D', 7: 'G' };
const pmBack = (r, upTo) => { const g = r.at[r.lead] - r.lat;
  PM_CH.forEach((hc, k) => [0, 1].forEach(h => { const hb = k * 4 + h * 2; if (hb >= upTo) return; const C = PM_CHORD[hc[h]];
    blip(r.ctx, g + hb * r.spb, spHz(C.bass), r.spb * 1.8, 0.09, 'triangle');
    if (hb + 1 < upTo) C.keys.forEach(x => blip(r.ctx, g + (hb + 1) * r.spb, spHz(x), r.spb * 0.85, 0.045, 'triangle')); })); };
const pmShuffle = () => PM_HOME.slice().sort(() => Math.random() - 0.5);
function PlayMusic() {
  const T = usePlTimers(), live = useLiveTap();
  const [bpm, setBpm] = useState(66), [phase, setPhase] = useState('ready'), [left, setLeft] = useState(0), [pos, setPos] = useState(-1);
  const [res, setRes] = useState(null), [pick, setPick] = useState(null), [home, setHome] = useState(null), [order, setOrder] = useState(pmShuffle);
  const run = useRef(null), taps = useRef([]);
  const stop = () => { T.clear(); stopClicks(); live.clear(); setPos(-1); run.current = null; };
  const busy = phase === 'lcount' || phase === 'listen' || phase === 'count' || phase === 'play';
  const listen = () => { stop(); setRes(null); setHome(null); setPick(null);
    const r = rqRunS(PM_RUN(64), { bpm, silent: true, quiet: true, leadClicks: true, accent: true, leadBars: 2 }); if (!r) return;
    const g = r.at[r.lead], ga = g - r.lat;
    pmBack(r, 64); PM.notes.forEach(n => blip(r.ctx, ga + n.b * r.spb, spHz(n.p), Math.max(0.25, n.d * r.spb * 0.95), 0.2, 'triangle'));
    setPhase('lcount'); setLeft(r.lead); cueCount(T, r, setLeft); T.at(r, g - 0.15, () => setPhase('listen'));
    PM.notes.forEach((n, i) => T.at(r, g + n.b * r.spb, () => setPos(i)));
    T.at(r, g + 64 * r.spb + 0.3, () => { setPhase('ready'); setPos(-1); }); };
  const go = () => { stop(); taps.current = []; setRes(null); setHome(null); setPick(null); setOrder(pmShuffle());
    const r = rqRunS(PM_RUN(62), { bpm, silent: true, quiet: true, leadClicks: true, accent: true, leadBars: 2 }); if (!r) return; run.current = r;
    const g = r.at[r.lead], ws = PM.tap.map((n, j) => [g + n.b * r.spb, j]), tol = clapTol(ws, PL_TOL, r.spb * 0.22);
    r.want = ws.map(x => x[0]); r.tol = tol; live.arm(T, r, ws, tol); pmBack(r, 62);
    setPhase('count'); setLeft(r.lead); cueCount(T, r, setLeft); T.at(r, g - 0.15, () => setPhase('play'));
    PM.tap.forEach((n, i) => T.at(r, g + n.b * r.spb, () => setPos(i)));
    T.at(r, g + 62 * r.spb + 0.05, () => { const mt = live.result(taps.current.filter(tp => tp > g - tol).length); setRes(mt); setPos(PM.notes.length - 1); setPhase('home'); run.current = null; }); };
  const tap = React.useCallback(() => { const r = run.current; if (!r || phase !== 'play') return; const tp = r.now(); taps.current.push(tp);
    const j = live.hit(tp); if (j != null) { const n = PM.tap[j]; blip(r.ctx, r.ctx.currentTime, spHz(n.p), Math.max(0.3, n.d * r.spb * 0.95), 0.22, 'triangle'); } }, [phase]);
  const hear = (p) => { if (home) return; setPick(p); const ctx = getAudio(); if (ctx) { stopClicks(); blip(ctx, ctx.currentTime + 0.02, spHz(p), 1.4, 0.22, 'triangle'); } };
  const bring = () => { if (pick == null || home) return; const ok = pick === 0; setHome({ ok, pick }); setPhase('done');
    const ctx = getAudio(); if (!ctx) return; stopClicks(); const t0 = ctx.currentTime + (ok ? 0.05 : 0.7);
    blip(ctx, t0, spHz(0), 2.4, 0.22, 'triangle'); blip(ctx, t0, spHz(-24), 2.4, 0.1, 'triangle'); PM_CHORD.C.keys.forEach(x => blip(ctx, t0, spHz(x), 2.4, 0.05, 'triangle')); };
  // the bar now and the next one, the note now lit, ✓ / ✗ under the notes
  const k = pos >= 0 ? PM.notes[pos].bar : 0, shown = k < 15 ? [k, k + 1] : [k];
  const items = [].concat(k === 0 ? [['ts', 4]] : [], ...shown.map(bk => PM.bars[bk].items.concat([[bk === 15 ? '||' : '|']])));
  const s0 = PM.bars[k].start, marks = {};
  for (let j = s0; j < PM.bars[shown[shown.length - 1]].end; j++) if (live.nm[j]) marks[j - s0] = live.nm[j];
  const total = PM.tap.length, good = res && res.hits >= total - 3;
  const pad = phase === 'lcount' ? { big: String(left || ''), small: t('Listen in…', '곧 들어요…') }
    : phase === 'listen' ? { big: '♪', small: t('Bar ' + (k + 1) + ' of 16', '16마디 중 ' + (k + 1) + '마디') }
    : phase === 'count' ? { big: String(left || ''), small: t('Your turn in…', '곧 내 차례…') }
    : phase === 'play' ? { big: t('TAP!', 'TAP!'), small: t('Bar ' + (k + 1) + ' of 16', '16마디 중 ' + (k + 1) + '마디'), live: true, hot: true }
    : phase === 'home' ? { big: '?', small: t('Which note brings it home?', '어느 음이 집으로 데려갈까요?') }
    : res ? { big: res.hits + ' / ' + total + (good ? ' ✓' : ''), small: res.extra ? t(res.extra + ' extra', '더 친 것 ' + res.extra) : good ? t('You played the tune', '선율을 연주했어요') : t('✗ marks the ones missed', '✗가 놓친 곳이에요'), tone: good ? 'ok' : 'no' }
    : { big: '👏', small: t('Press 👏 Play: your taps play the tune', '👏 연주하기: 내가 치면 선율이 나와요') };
  const chip = (v, en, ko) => <button key={v} type="button" data-pm-speed={v} disabled={busy} onClick={() => setBpm(v)}
    style={{padding:'7px 16px',borderRadius:999,border:'1.5px solid ' + (bpm === v ? 'var(--navy)' : 'var(--navy-line)'),background:bpm === v ? 'var(--navy)' : '#fff',color:bpm === v ? '#fff' : 'var(--navy)',fontSize:14,fontWeight:800,cursor:busy ? 'default' : 'pointer',font:'inherit'}}>{t(en, ko)}</button>;
  return <div className="try-box" style={actBox} data-pm={phase}>
    <div style={{display:'flex',gap:8,justifyContent:'center',margin:'0 0 8px'}}>{chip(66, 'Slow', '느리게')}{chip(92, 'Faster', '빠르게')}</div>
    <div data-pm-bar={k + 1} style={{minHeight:118}}>{rqStaffEl(items, { hearts: false, counts: false, lit: pos >= 0 && phase !== 'home' && phase !== 'done' ? pos - s0 : -1, marks: Object.keys(marks).length ? marks : null })}</div>
    <PbBigPad {...pad} onTap={tap} onRelease={() => {}} flash={phase === 'play' ? live.fb : null}/>
    {(phase === 'home' || phase === 'done') && <div data-pm-home={home ? (home.ok ? 'ok' : 'no') : 'ask'} style={{marginTop:12}}>
      <div style={{display:'grid',gridTemplateColumns:'repeat(3,minmax(0,1fr))',gap:8}}>{order.map((p, j) => { const right = home && p === 0, wrong = home && !home.ok && p === home.pick;
        return <button key={p} type="button" data-pm-choice={p} onClick={() => hear(p)} className="choice-btn"
          style={{padding:'12px 4px',fontSize:17,fontWeight:900,borderWidth:2,borderColor:right ? BK.green : wrong ? BK.coral : pick === p ? 'var(--navy)' : undefined,background:right ? '#e3f1ec' : pick === p && !home ? '#ebebf4' : undefined}}>
          {home ? PM_NAME[p] + (right ? ' ✓' : wrong ? ' ✗' : '') : '♪ ' + (j + 1)}</button>; })}</div>
      {!home ? <button type="button" className="primary-btn" data-pm-bring disabled={pick == null} style={{width:'100%',minHeight:48,marginTop:10}} onClick={bring}>{t('This one brings it home', '이 음으로 끝내기')}</button>
        : <div style={{textAlign:'center',fontSize:15,fontWeight:800,marginTop:10,color:home.ok ? BK.green : BK.coral}}>{home.ok ? t('Home ✓ C is the home note.', '집에 왔어요 ✓ 으뜸음 C예요.') : t('Not right. Listen: C brings it home.', '이번엔 아니에요. 들어 봐요: C가 집으로 데려가요.')}</div>}
    </div>}
    <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:10,marginTop:12}}>
      <button type="button" data-pm-listen className="ghost-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={listen}>{t('▶ Listen', '▶ 들어 보기')}</button>
      <button type="button" data-pm-go className="primary-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy || phase === 'home'} onClick={go}>{res ? t('👏 Play again', '👏 다시 연주') : t('👏 Play', '👏 연주하기')}</button>
    </div>
  </div>;
}
"""
once("function SkillLadder({ skill, ear, openNext }) {", GAME + "function SkillLadder({ skill, ear, openNext }) {")

# 2. the ear home: a card under NEXT; its own page
once("""  if (mode === 'check') return <EarCheck""",
     """  if (mode === 'play') return <div data-ear-play-page>
    <button type="button" className="ghost-btn" style={{margin:'0 0 8px'}} onClick={() => setMode('home')}>{t('← Ear training', '← 청음')}</button>
    <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:22,fontWeight:900,color:'var(--navy)',margin:'0 0 2px'}}>{t('Ode to Joy', '환희의 송가')}</div>
    <div style={{fontSize:14,color:'var(--muted)',margin:'0 0 10px'}}>{t('Beethoven · tap the rhythm, play the tune', '베토벤 · 리듬을 치면 선율이 나와요')}</div>
    <PlayMusic/>
  </div>;
  if (mode === 'check') return <EarCheck""")
once("""    {H('Skills', '기술')}
    <div style={{border:'1.5px solid var(--navy-line)',borderRadius:14,background:'#fff',overflow:'hidden'}}>""",
     """    <button type="button" data-ear-play onClick={() => { setMode('play'); top(); }} style={{display:'grid',gridTemplateColumns:'1fr auto',gap:12,alignItems:'center',width:'100%',textAlign:'left',marginTop:12,padding:'13px 16px',borderRadius:14,border:'1.5px solid var(--navy-line)',background:'#fff',cursor:'pointer',font:'inherit',color:'var(--navy)'}}>
      <span><span style={{display:'block',fontSize:12,fontWeight:900,letterSpacing:'0.1em',textTransform:'uppercase',color:'var(--coral)'}}>{t('Play with the music', '음악이랑 같이 치기')}</span>
        <span style={{display:'block',fontSize:17,fontWeight:900,marginTop:2}}>{t('Ode to Joy', '환희의 송가')}</span></span>
      <span style={{fontSize:22,fontWeight:900}}>›</span>
    </button>
    {H('Skills', '기술')}
    <div style={{border:'1.5px solid var(--navy-line)',borderRadius:14,background:'#fff',overflow:'hidden'}}>""")
open(P, 'w', encoding='utf-8').write(s)
print('p33 ok')
