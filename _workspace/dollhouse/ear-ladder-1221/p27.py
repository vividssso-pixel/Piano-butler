#!/usr/bin/env python3
"""p27 (her 22 Dec 23:53 "듣기 버튼따로 준비되면 탭버튼 따로 그리고 준비 박이 너무짧아. 바 두개는 기본으로 해야할 듯"):
the tap-the-beat / tap-only-on-1 step gets two buttons, ▶ Listen and 👏 My turn, under the pad; the pad only shows
(count, TAP!, ✓ / ✗, result). The count-in is two bars, for listening and for tapping (rqRunS leadBars). On top of p26."""
import sys
P = 'drills.src.html'
src = open(P, encoding='utf-8').read()

def once(s, a, b, where):
    n = s.count(a)
    if n != 1:
        sys.exit('%s: expected 1, found %d: %r' % (where, n, a[:90]))
    return s.replace(a, b)

if 'leadBars' in src:
    sys.exit('already applied')
if 'function PbBigPad(' not in src:
    sys.exit('p26 first')

# rqRunS: o.leadBars bars of clicks before the music (default 1, as before)
src = once(src, "const u = o.unit || 1, top = o.clicks || srhTop(items), from = Math.round(o.from || 0), lead = top + from,",
           "const u = o.unit || 1, top = o.clicks || srhTop(items), from = Math.round(o.from || 0), cl = top * (o.leadBars || 1), lead = cl + from,", 'rqRunS lead')
ra = src.index('function rqRunS('); rb = src.index('\n}\n', ra) + 3
src = src[:ra] + once(src[ra:rb], "const pos = i < top ? i : i < lead ? i - top : (i - lead + from) % top;",
           "const pos = i < cl ? i % top : i < lead ? i - cl : (i - lead + from) % top;", 'rqRunS pos') + src[rb:]

a = src.index('function L4BeatPad(')
b = src.index('\n}\n', a) + 3
NEW = r'''function L4BeatPad({ i, strong, onResult }) {
  const T = usePlTimers(), live = useLiveTap();
  const P = L4_CLAP[i], items = l4Bars(P.items, 2), top = P.m, n = srhBeats(items);
  const [phase, setPhase] = useState('ready'), [res, setRes] = useState(null), [beat, setBeat] = useState(-1), [left, setLeft] = useState(0);
  const run = useRef(null), taps = useRef([]);
  const want = Array.from({ length: n }, (_, k) => k).filter(k => !strong || k % top === 0);
  // her 23:53: a separate ▶ Listen; two bars of clicks before the music, to listen and to tap
  const listen = () => { T.clear(); stopClicks(); live.clear(); setRes(null); setBeat(-1); const r = rqRunS(items, { bpm: L4_CLAP_BPM, accent: true, leadBars: 2 }); if (!r) return;
    setPhase('lcount'); setLeft(r.lead); cueCount(T, r, setLeft); const g = r.at[r.lead]; T.at(r, g - 0.15, () => setPhase('listen')); clapBeats(T, r, n, setBeat); T.at(r, g + n * r.spb + 0.2, () => setPhase('ready')); };
  const go = () => { T.clear(); stopClicks(); setRes(null); setBeat(-1); taps.current = [];
    const r = rqRunS(items, { bpm: L4_CLAP_BPM, quiet: true, stress: true, leadClicks: true, accent: true, leadBars: 2 }); if (!r) return; run.current = r; setPhase('count'); setLeft(r.lead); cueCount(T, r, setLeft);
    const g = r.at[r.lead], tol = Math.min(PL_TOL, r.spb * 0.25), ws = want.map(k => [g + k * r.spb, k]); r.want = ws.map(x => x[0]); r.tol = tol; live.arm(T, r, ws, tol);
    T.at(r, g - 0.15, () => setPhase('play')); clapBeats(T, r, n, setBeat);
    T.at(r, g + n * r.spb + 0.3, () => { const mt = live.result(taps.current.filter(x => x > g - tol).length);
      const ok = mt.hits >= want.length - (want.length > 4 ? 1 : 0) && mt.extra <= 1; setRes({ ...mt, ok }); setPhase('done'); if (onResult) onResult({ ok }); }); };
  const tap = React.useCallback(() => { const r = run.current; if (r && phase === 'play') { const tp = r.now(); taps.current.push(tp); lwHoldOn(); live.hit(tp); } }, [phase]);
  const busy = phase === 'lcount' || phase === 'listen' || phase === 'count' || phase === 'play';
  const b1 = Math.max(beat, 0) % top === 0;
  const pad = phase === 'lcount' ? { big: String(left || ''), small: t('Listen in…', '곧 들어요…') }
    : phase === 'listen' ? { big: '♪', small: t('Listen: beat ' + (Math.max(beat, 0) % top + 1), '들어요: ' + (Math.max(beat, 0) % top + 1) + '박') }
    : phase === 'count' ? { big: String(left || ''), small: t('Your turn in…', '곧 내 차례…') }
    : phase === 'play' ? (strong && !b1 ? { big: String(beat % top + 1), small: t('Wait for 1', '1을 기다려요'), live: true } : { big: t('TAP!', 'TAP!'), small: strong ? t('on 1', '1에서') : '', live: true, hot: true })
    : res ? { big: res.hits + ' / ' + res.total + (res.ok ? ' ✓' : ''), small: res.ok ? t('On the beat', '박에 맞았어요') : t('✗ marks the ones missed', '✗가 놓친 곳이에요'), tone: res.ok ? 'ok' : 'no' }
    : { big: '👏', small: t('Tap here when it says TAP!', 'TAP!이 뜨면 여기를 쳐요') };
  return <div className="try-box" style={actBox} data-l4step="beat">
    <div style={{...actTitle,textAlign:'center'}}>{strong ? t('Tap only on 1', '1에서만 쳐요') : t('Tap the beat', '박을 쳐요')}</div>
    <ClapBeats n={n} top={top} lit={beat} marks={res ? res.marks : live.nm}/>
    <PbBigPad {...pad} onTap={tap} onRelease={lwHoldOff} flash={phase === 'play' ? live.fb : null}/>
    <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:10,marginTop:12}}>
      <button type="button" data-beat-listen className="ghost-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={listen}>{t('▶ Listen', '▶ 들어 보기')}</button>
      <button type="button" data-beat-go className="primary-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={go}>{res ? t('👏 Again', '👏 다시 치기') : t('👏 My turn', '👏 내가 치기')}</button>
    </div>
  </div>;
}
'''
src = src[:a] + NEW + src[b:]
open(P, 'w', encoding='utf-8').write(src)
print('p27 applied')
