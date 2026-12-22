#!/usr/bin/env python3
"""p26 (her 22 Dec 23:40 "글자가 너무 많고 뭘해야할지 어디에다 눈을 둬야할지 아직도 산만해", 23:41 "시작이 노래듣기 시작이라는건지
탭하라는건지 그것도 헷갈려", 23:42 "응 정리 부터"): ONE place to look. A big pad is the button, the count, TAP!, the ✓ / ✗ at
each tap and the result; buttons say what they do; no paragraph. Sample: the tap-the-beat / tap-only-on-1 step (L4BeatPad),
and the ear check without its second result line. Exact-once replacements; run in the repo root."""
import sys
P = 'drills.src.html'
src = open(P, encoding='utf-8').read()

def once(s, a, b, where):
    n = s.count(a)
    if n != 1:
        sys.exit('%s: expected 1, found %d: %r' % (where, n, a[:90]))
    return s.replace(a, b)

if 'function PbBigPad(' in src:
    sys.exit('already applied')

def fn_span(s, name):
    a = s.index('function ' + name + '(')
    b = s.index('\n}\n', a) + 3
    return a, b

NEW = r'''// her 22 Dec 23:40-23:42: one place to look. The big pad is the button ("👏 …" says what happens), then the count,
// then TAP! with a ✓ or ✗ at each tap, then the result; tap it again to go again.
function useLiveTap() {   // a caught note: ✓ at the tap; a missed one: ✗ once its time has passed; a tap on nothing: ✗
  const [nm, setNm] = useState({}), [fb, setFb] = useState(null);
  const caught = useRef({}), fbT = useRef(null), want = useRef(null);
  const flash = (f) => { clearTimeout(fbT.current); setFb(f); fbT.current = setTimeout(() => setFb(null), 420); };
  const clear = () => { setNm({}); setFb(null); caught.current = {}; want.current = null; };
  const arm = (T, r, ws, tol) => { clear(); want.current = { ws, tol }; ws.forEach(([w, j]) => T.at(r, w + tol + 0.02, () => { if (!caught.current[j]) { setNm(m => ({ ...m, [j]: '✗' })); flash('no'); } })); };
  const hit = (tp) => { const W = want.current; if (!W) return; let best = null, bd = 1e9; W.ws.forEach(([w, j]) => { const d = Math.abs(tp - w); if (!caught.current[j] && d < bd) { bd = d; best = j; } });
    if (best != null && bd <= W.tol) { caught.current[best] = true; setNm(m => ({ ...m, [best]: '✓' })); flash('ok'); } else flash('no'); };
  const result = (nTaps) => { const W = want.current || { ws: [] }, marks = {}; let hits = 0; W.ws.forEach(([, j]) => { if (caught.current[j]) hits++; marks[j] = caught.current[j] ? '✓' : '✗'; }); return { hits, total: W.ws.length, extra: Math.max(0, nTaps - hits), marks }; };
  return { nm, fb, arm, hit, result, clear };
}
function PbBigPad({ big, small, live, hot, tone, press, onTap, onRelease, flash }) {
  useEffect(() => { if (!live) return;
    const k = (e) => { if ((e.code === 'Space' || e.key === ' ') && !e.repeat) { e.preventDefault(); onTap(); } };
    const u = (e) => { if ((e.code === 'Space' || e.key === ' ') && onRelease) onRelease(); };
    window.addEventListener('keydown', k); window.addEventListener('keyup', u); return () => { window.removeEventListener('keydown', k); window.removeEventListener('keyup', u); }; }, [live, onTap, onRelease]);
  const up = () => { if (onRelease) onRelease(); }, go = !!press && !live;
  const fg = hot ? '#fff' : tone === 'ok' ? BK.green : tone === 'no' ? BK.coral : BK.ink, long = String(big || '').length > 7;
  return <button type="button" data-pl-pad data-big-pad={live ? 'tap' : go ? 'press' : 'wait'}
    onPointerDown={(e) => { if (live) { e.preventDefault(); onTap(); } }} onPointerUp={up} onPointerLeave={up} onPointerCancel={up} onClick={() => { if (go) press(); }}
    style={{position:'relative',display:'flex',flexDirection:'column',alignItems:'center',justifyContent:'center',gap:4,width:'100%',minHeight:132,margin:'10px 0 0',padding:'10px 44px',boxSizing:'border-box',borderRadius:18,
      border:'2.5px solid ' + (hot ? BK.coral : go || live ? BK.ink : BK.line),background:hot ? BK.coral : '#fff',color:fg,touchAction:'manipulation',cursor:go || live ? 'pointer' : 'default',userSelect:'none',font:'inherit'}}>
    <span style={{fontSize:long ? 24 : 46,fontWeight:900,lineHeight:1.1}}>{big}</span>
    {small && <span style={{fontSize:14,fontWeight:800,color:hot ? '#fff' : BK.muted}}>{small}</span>}
    {flash && <span data-flash={flash} style={{position:'absolute',right:16,top:10,fontSize:34,fontWeight:900,color:hot ? '#fff' : flash === 'ok' ? BK.green : BK.coral}}>{flash === 'ok' ? '✓' : '✗'}</span>}
  </button>;
}
// tap the beat (or only beat 1) while two bars play; a bar of clicks counts in; the first note of each bar a little stronger
function L4BeatPad({ i, strong, onResult }) {
  const T = usePlTimers(), live = useLiveTap();
  const P = L4_CLAP[i], items = l4Bars(P.items, 2), top = P.m, n = srhBeats(items);
  const [phase, setPhase] = useState('ready'), [res, setRes] = useState(null), [beat, setBeat] = useState(-1), [left, setLeft] = useState(0);
  const run = useRef(null), taps = useRef([]);
  const want = Array.from({ length: n }, (_, k) => k).filter(k => !strong || k % top === 0);
  const show = () => { T.clear(); stopClicks(); setPhase('show'); const r = rqRunS(items, { bpm: L4_CLAP_BPM, accent: true }); if (!r) { setPhase('ready'); return; } clapBeats(T, r, n, setBeat); T.at(r, r.at[r.lead] + n * r.spb + 0.2, () => setPhase(res ? 'done' : 'ready')); };
  const go = () => { T.clear(); stopClicks(); setRes(null); setBeat(-1); taps.current = [];
    const r = rqRunS(items, { bpm: L4_CLAP_BPM, quiet: true, stress: true, leadClicks: true, accent: true }); if (!r) return; run.current = r; setPhase('count'); setLeft(r.lead); cueCount(T, r, setLeft);
    const g = r.at[r.lead], tol = Math.min(PL_TOL, r.spb * 0.25), ws = want.map(k => [g + k * r.spb, k]); r.want = ws.map(x => x[0]); r.tol = tol; live.arm(T, r, ws, tol);
    T.at(r, g - 0.15, () => setPhase('play')); clapBeats(T, r, n, setBeat);
    T.at(r, g + n * r.spb + 0.3, () => { const mt = live.result(taps.current.filter(x => x > g - tol).length);
      const ok = mt.hits >= want.length - (want.length > 4 ? 1 : 0) && mt.extra <= 1; setRes({ ...mt, ok }); setPhase('done'); if (onResult) onResult({ ok }); }); };
  const tap = React.useCallback(() => { const r = run.current; if (r && phase === 'play') { const tp = r.now(); taps.current.push(tp); lwHoldOn(); live.hit(tp); } }, [phase]);
  const b1 = Math.max(beat, 0) % top === 0;
  const pad = phase === 'count' ? { big: String(left || ''), small: t('Get ready', '준비') }
    : phase === 'play' ? (strong && !b1 ? { big: String(beat % top + 1), small: t('Wait for 1', '1을 기다려요'), live: true } : { big: t('TAP!', 'TAP!'), small: strong ? t('on 1', '1에서') : '', live: true, hot: true })
    : phase === 'show' ? { big: '♪', small: t('Listen with the beat', '박과 함께 들어요') }
    : res ? { big: res.hits + ' / ' + res.total + (res.ok ? ' ✓' : ''), small: t('👏 Tap again', '👏 다시 치기'), tone: res.ok ? 'ok' : 'no', press: go }
    : { big: t('👏 Tap with the music', '👏 음악에 맞춰 치기'), small: t('Four clicks, then go', '클릭 넷 다음에 시작'), press: go };
  return <div className="try-box" style={actBox} data-l4step="beat">
    <div style={{...actTitle,textAlign:'center'}}>{strong ? t('Tap only on 1', '1에서만 쳐요') : t('Tap the beat', '박을 쳐요')}</div>
    <ClapBeats n={n} top={top} lit={beat} marks={res ? res.marks : live.nm}/>
    <PbBigPad {...pad} onTap={tap} onRelease={lwHoldOff} flash={phase === 'play' ? live.fb : null}/>
    {res && !res.ok && phase === 'done' && <div style={{textAlign:'center',marginTop:10}}><button type="button" className="ghost-btn" style={lwBtn} onClick={show}>{t('♪ Hear it with the beat', '♪ 박과 함께 듣기')}</button></div>}
  </div>;
}
'''

a, b = fn_span(src, 'L4BeatPad')
old = src[a:b]
# keep the comment line just above the function out of the replaced text (it stays as it is)
src = src[:a] + NEW.split('// tap the beat (or only beat 1) while two bars play')[0] + 'function L4BeatPad(' + NEW.split('function L4BeatPad(')[1] + src[b:]

# ClapBeats takes marks (✓ / ✗ under each circle)
src = once(src, "function ClapBeats({ n, top, lit }) { return <div data-clap-beats={n} data-lit={lit} style={{margin:'4px 0 10px'}}><PlCircles n={n} group={top} r={13} gap={34} lit={lit} kind={(i) => (i % top === 0 ? 'play' : 'beat')} label={(i) => String(i % top + 1)}/></div>; }",
           "function ClapBeats({ n, top, lit, marks }) { return <div data-clap-beats={n} data-lit={lit} style={{margin:'4px 0 10px'}}><PlCircles n={n} group={top} r={13} gap={34} lit={lit} kind={(i) => (i % top === 0 ? 'play' : 'beat')} label={(i) => String(i % top + 1)} mark={(i) => (marks && marks[i]) || null}/></div>; }", 'ClapBeats')

# the step's own question line goes: the pad has its title
a, b = fn_span(src, 'L4StepQ')
s = src[a:b]
s = once(s, "title = q.kind === 'cbeat' ? t('Tap the steady beat while the passage plays.', '리듬이 나오는 동안 일정한 박을 쳐요.') : t('Tap only the first beat of every bar.', '마디마다 첫 박만 쳐요.');", "title = null;", 'L4StepQ title')
p = "<p style={pixel ? {fontSize:11.5,textAlign:'center'} : {fontSize:15,fontWeight:700,textAlign:'center',margin:'0 0 8px',color:'var(--muted)',textWrap:'balance'}}>{title}</p>"
s = once(s, p, "{title && " + p + "}", 'L4StepQ p')
src = src[:a] + s + src[b:]

# the ear check: no second result line under the question (the question shows its own)
src = once(src, "{given ? <div style={{marginTop:8}}>{lwMsg(given.ok ? t('Right ✓', '맞아요 ✓') : t('Not right. That is fine: the check finds where to start.', '틀렸어요. 괜찮아요: 진단은 시작할 곳을 찾는 거예요.'), given.ok ? BK.green : BK.coral)}",
           "{given ? <div style={{marginTop:8}}>", 'ear check line')
open(P, 'w', encoding='utf-8').write(src)
print('p26 applied')
