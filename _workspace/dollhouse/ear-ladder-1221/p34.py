# p34 (her 23 Dec 09:19 "계속 갈거?", the two nightly findings): (1) the music map's ear-training chip wraps at 320 px
# (the nightly patch p-aural-chip.py, 79567cc); (2) Time signatures level 3 "Tap the strong beat" (ear training's first
# step, Beat and metre 1) on the beat step's design: one big pad, ▶ Listen / 👏 My turn, two bars of count-in,
# ✓ / ✗ at the tap under the beat circles; no paragraph, no staff, no TAP! (tap-only-on-1, her 00:01).
import sys
P = 'drills.src.html'
s = open(P, encoding='utf-8').read()
def once(a, b):
    global s
    c = s.count(a)
    if c != 1: sys.exit('count %d for %r' % (c, a[:90]))
    s = s.replace(a, b)
once("data-testid=\"aural-door\" style={{fontSize:13.5,padding:'6px 14px',fontWeight:800}}",
     "data-testid=\"aural-door\" style={{fontSize:13.5,padding:'6px 14px',fontWeight:800,maxWidth:'100%',whiteSpace:'normal',textAlign:'left',lineHeight:1.3}}")
COMP = r"""// her 23 Dec 09:19 (the nightly finding: this step still had the old paragraph, the staff and a "TAP ON EVERY 1" pad): the beat
// step's design. Plain clicks, 1 louder; two bars of count-in; tap only on 1, four bars; ✓ / ✗ at the tap under the circles.
function TsStrongBig({ top, onAnswer, done }) {
  const T = usePlTimers(), live = useLiveTap(), BARS = 4, n = BARS * top;
  const [phase, setPhase] = useState('ready'), [res, setRes] = useState(null), [beat, setBeat] = useState(-1), [left, setLeft] = useState(0);
  const run = useRef(null), taps = useRef([]), sent = useRef(false);
  const want = Array.from({ length: BARS }, (_, k) => k * top);
  const clicks = () => plRun(2 * top + n, { lead: 2 * top, top, bpm: TS_BPM, silentFrom: 0, noVoice: true, extra: (ctx, tm, i) => metroClick(ctx, tm, i % top === 0, i % top === 0 ? 0.42 : 0.24) });
  const listen = () => { T.clear(); stopClicks(); live.clear(); setRes(null); setBeat(-1); const r = clicks(); if (!r) return;
    setPhase('lcount'); setLeft(r.lead); cueCount(T, r, setLeft); const g = r.at[r.lead]; T.at(r, g - 0.15, () => setPhase('listen')); clapBeats(T, r, n, setBeat); T.at(r, g + n * r.spb + 0.2, () => setPhase('ready')); };
  const go = () => { T.clear(); stopClicks(); setRes(null); setBeat(-1); taps.current = []; const r = clicks(); if (!r) return; run.current = r;
    setPhase('count'); setLeft(r.lead); cueCount(T, r, setLeft);
    const g = r.at[r.lead], tol = Math.min(PL_TOL, r.spb * 0.25), ws = want.map(k => [g + k * r.spb, k]); r.want = ws.map(x => x[0]); r.tol = tol; live.arm(T, r, ws, tol);
    T.at(r, g - 0.15, () => setPhase('play')); clapBeats(T, r, n, setBeat);
    T.at(r, g + n * r.spb + 0.3, () => { const mt = live.result(taps.current.filter(x => x > g - tol).length), ok = mt.hits === BARS && mt.extra === 0;
      setRes({ ...mt, ok }); setPhase('done'); run.current = null; if (!sent.current && !done && onAnswer) { sent.current = true; onAnswer({ ok, hits: mt.hits, total: BARS, extra: mt.extra }); } }); };
  const tap = React.useCallback(() => { const r = run.current; if (r && phase === 'play') { const tp = r.now(); taps.current.push(tp); const ctx = getAudio(); if (ctx) blip(ctx, ctx.currentTime, 196, 0.32, 0.24, 'triangle'); live.hit(tp); } }, [phase]);
  const busy = phase === 'lcount' || phase === 'listen' || phase === 'count' || phase === 'play';
  const pad = phase === 'lcount' ? { big: String(left || ''), small: t('Listen in…', '곧 들어요…') }
    : phase === 'listen' ? { big: '♪', small: t('Listen: 1 is louder', '들어요: 1이 더 커요') }
    : phase === 'count' ? { big: String(left || ''), small: t('Your turn in…', '곧 내 차례…') }
    : phase === 'play' ? { big: '♪', small: t('Tap on every 1', '1마다 쳐요'), live: true }
    : res ? { big: res.hits + ' / ' + BARS + (res.ok ? ' ✓' : ''), small: res.extra ? t(res.extra + ' extra', '더 친 것 ' + res.extra) : res.ok ? t('On every 1', '1마다 맞게 쳤어요') : t('✗ marks the ones missed', '✗가 놓친 곳이에요'), tone: res.ok ? 'ok' : 'no' }
    : { big: '👏', small: t('Tap here on every 1', '1마다 여기를 쳐요') };
  return <div className="try-box" style={actBox} data-ts-strong="big">
    <div style={{...actTitle,textAlign:'center'}}>{t('Tap only on 1', '1에서만 쳐요')}</div>
    <ClapBeats n={n} top={top} lit={beat} marks={res ? res.marks : live.nm}/>
    <PbBigPad {...pad} onTap={tap} onRelease={() => {}} flash={phase === 'play' ? live.fb : null}/>
    <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:10,marginTop:12}}>
      <button type="button" data-beat-listen className="ghost-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={listen}>{t('▶ Listen', '▶ 들어 보기')}</button>
      <button type="button" data-beat-go className="primary-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={go}>{res ? t('👏 Again', '👏 다시 치기') : t('👏 My turn', '👏 내가 치기')}</button>
    </div>
  </div>;
}
"""
once("function TsQuestion({ q, given, locked, onAnswer, pixel }) {", COMP + "function TsQuestion({ q, given, locked, onAnswer, pixel }) {")
once("""  if (q.kind === 'tapstrong') {
    const top = q.top, BARS = 4;""",
     """  if (q.kind === 'tapstrong' && !pixel) return <div><BoardTrack b={board} pixel={pixel}/><TsStrongBig key={q.uid} top={q.top} done={done} onAnswer={(a) => { if (!locked) onAnswer(a); }}/></div>;
  if (q.kind === 'tapstrong') {
    const top = q.top, BARS = 4;""")
once("if (!isGame && q && q.answer === 'ok' && /^(clap|clap2|cbeat|cstrong|cshort)$/.test(q.kind || '')) return null;",
     "if (!isGame && q && (q.answer === 'ok' || q.kind === 'tapstrong') && /^(clap|clap2|cbeat|cstrong|cshort|tapstrong)$/.test(q.kind || '')) return null;")
open(P, 'w', encoding='utf-8').write(s)
print('p34 ok')
