#!/usr/bin/env python3
"""p31 (her 23 Dec 00:24 "이거 카운트 다운이랑 버튼들 디자인 다른 곳에도 다 적용해주고", "테스트는 쉬운것부터 … 4마디 처음에 점음표까지라서
좀 어렵게", 00:25 "1, 2 레벨들도 가려서 잡는다라고 생각하면 … 지금 너무 광범위해"):
1. Every clap-back pad (LwClapPad Grade 1, L2ClapPad Grades 2-3, L4ClapPad Grades 4-5) and Echo the rhythm on the beat step's
   design: one big pad (count, ♪, TAP!, ✓ / ✗ at each tap, the result), ▶ Listen and 👏 My turn under it, two bars of count-in,
   no paragraph, no Bluetooth line. Shared hook useClapPad.
2. The ear check asks each skill's step 2 (the easy end of the ladder): right starts the ladder at step 3, wrong at step 1.
On top of p30."""
import sys
P = 'drills.src.html'
src = open(P, encoding='utf-8').read()

def once(s, a, b, where):
    n = s.count(a)
    if n != 1:
        sys.exit('%s: expected 1, found %d: %r' % (where, n, a[:90]))
    return s.replace(a, b)

def span(s, name):
    a = s.index('function ' + name + '(')
    b = s.index('\n}\n', a) + 3
    return a, b

if 'function useClapPad(' in src:
    sys.exit('already applied')
if 'leadBars' not in src or 'function PbBigPad(' not in src:
    sys.exit('p26-p30 first')

# ── 2. the ear check: step 2 of each ladder ──
src = once(src, "const first = (n) => ({ cur: Math.floor((n - 1) / 2), stride: 1, n, probes: 0, k: 0, passed: -1, back: true });",
           "const first = (n) => ({ cur: Math.min(1, n - 1), stride: 1, n, probes: 0, k: 0, passed: -1, back: true });   // her 23 Dec 00:25: the easy end only, step 2 of each ladder: right starts at step 3, wrong at step 1", 'ear check first')

# ecMiss counts ✗ too
src = once(src, "if (res.marks[j] === '?') out.add(", "if (res.marks[j] === '?' || res.marks[j] === '✗') out.add(", 'ecMiss')

# ── 1. the shared clap pad hook, before LwClapPad ──
HOOK = r'''// her 23 Dec 00:24: every clap-back pad on the beat step's design. One big pad: the count (two bars), ♪ while it plays,
// TAP! with a ✓ or ✗ at each tap, then the result; ▶ Listen and 👏 My turn under it; My turn after one listen.
const clapTol = (ws, a, b) => { const g = ws.slice(1).map((x, k) => x[0] - ws[k][0]).filter(d => d > 1e-6); return Math.min(a, b, 0.45 * Math.min(...g, 10)); };
function useClapPad({ items, bpm, notes, n, E, tolK, listenO = {}, beats = false, onFinish }) {
  const T = usePlTimers(), live = useLiveTap();
  const [phase, setPhase] = useState('ready'), [heard, setHeard] = useState(0), [res, setRes] = useState(null), [left, setLeft] = useState(0), [beat, setBeat] = useState(-1);
  const run = useRef(null), taps = useRef([]);
  const reset = () => { T.clear(); stopClicks(); setBeat(-1); setPhase('ready'); setHeard(0); setRes(null); live.clear(); };
  const play1 = (lb, then) => { const r = rqRunS(items, { bpm, leadBars: lb, ...listenO }); if (!r) { setPhase('ready'); return; } const g = r.at[r.lead];
    setPhase('lcount'); setLeft(r.lead); cueCount(T, r, setLeft); T.at(r, g - 0.15, () => setPhase('listen')); if (beats) clapBeats(T, r, n, setBeat); T.at(r, g + n * r.spb + 0.15, then); };
  const listen = () => { T.clear(); stopClicks(); setRes(null); live.clear(); setBeat(-1);
    play1(2, () => { setHeard(h => Math.max(h, 1)); if (!E.full) { setHeard(2); setPhase('ready'); return; } play1(1, () => { setHeard(2); setPhase('ready'); }); }); };
  const go = () => { T.clear(); stopClicks(); setRes(null); setBeat(-1); taps.current = [];
    const r = rqRunS(items, { bpm, silent: true, leadBars: 2 }); if (!r) return; run.current = r; setPhase('count'); setLeft(r.lead); cueCount(T, r, setLeft);
    const g = r.at[r.lead], ws = notes.map(([s, j]) => [g + s.b * r.spb, j]), tol = clapTol(ws, PL_TOL, r.spb * tolK); r.want = ws.map(x => x[0]); r.tol = tol; live.arm(T, r, ws, tol);
    T.at(r, g - 0.15, () => setPhase('tap')); if (beats) clapBeats(T, r, n, setBeat);
    T.at(r, g + n * r.spb + 0.1, () => { const mt = live.result(taps.current.filter(tp => tp > g - tol).length);
      const out = { hits: mt.hits, total: notes.length, extra: mt.extra, marks: mt.marks, ok: E.full ? mt.hits >= notes.length - 1 && mt.extra <= 1 : mt.hits === notes.length && mt.extra === 0 };
      setRes(out); setPhase('done'); if (onFinish) onFinish(out); }); };
  const tap = React.useCallback(() => { const r = run.current; if (r && phase === 'tap') { const tp = r.now(); taps.current.push(tp); lwHoldOn(); live.hit(tp); } }, [phase]);
  const busy = phase === 'lcount' || phase === 'listen' || phase === 'count' || phase === 'tap';
  const pad = phase === 'lcount' ? { big: String(left || ''), small: t('Listen in…', '곧 들어요…') }
    : phase === 'listen' ? { big: '♪', small: t('Listen', '들어요') }
    : phase === 'count' ? { big: String(left || ''), small: t('Your turn in…', '곧 내 차례…') }
    : phase === 'tap' ? { big: t('TAP!', 'TAP!'), small: t('Tap it back', '똑같이 쳐요'), live: true, hot: true }
    : res ? { big: res.hits + ' / ' + res.total + (res.ok ? ' ✓' : ''), small: res.extra ? t(res.extra + ' extra', '더 친 것 ' + res.extra) : res.ok ? t('On time', '제때 쳤어요') : t('✗ marks the ones missed', '✗가 놓친 곳이에요'), tone: res.ok ? 'ok' : 'no' }
    : heard ? { big: '👏', small: t('Ready? Press 👏 My turn', '준비되면 👏 내가 치기') }
    : { big: '♪', small: t('Press ▶ Listen first', '먼저 ▶ 들어 보기') };
  const padEl = <PbBigPad {...pad} onTap={tap} onRelease={lwHoldOff} flash={phase === 'tap' ? live.fb : null}/>;
  const btns = <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:10,marginTop:12}}>
    <button type="button" data-clap-listen className="ghost-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={listen}>{t('▶ Listen', '▶ 들어 보기')}</button>
    <button type="button" data-clap-go className="primary-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy || !heard} onClick={go}>{res ? t('👏 Again', '👏 다시 치기') : t('👏 My turn', '👏 내가 치기')}</button>
  </div>;
  return { phase, heard, res, beat, reset, padEl, btns, busy };
}
const clapNext = (E, res, C, extra) => { const x = ecNext(E, res, (f) => { C.reset(); if (extra) extra(); f(); }); return x ? <div style={{display:'flex',gap:8,justifyContent:'center',flexWrap:'wrap',marginTop:10}}>{x}</div> : null; };
const clapTitle = (en, ko) => <div style={{...actTitle,textAlign:'center'}}>{t(en, ko)}</div>;
'''
src = once(src, "function LwClapPad({ onResult, fixed }) {", HOOK + "function LwClapPad({ onResult, fixed }) {", 'hook')

LW = r'''function LwClapPad({ onResult, fixed }) {
  const [i, setI] = useState(fixed != null ? fixed : 0);
  const E = useEcho(LW_CLAP[i], fixed == null), items = E.sub, snd = srhSounds(items), notes = snd.map((s, j) => [s, j]).filter(([s]) => !s.rest), top = srhTop(items), n = srhBeats(items);
  const C = useClapPad({ items, bpm: LW_CLAP_BPM, notes, n, E, tolK: 0.22, beats: true, onFinish: (out) => { if (onResult && E.full) onResult(out); } });
  return (
    <div className="try-box" style={actBox} data-lw="clap">
      {clapTitle('Clap it back', '따라 치기')}
      {fixed == null && spChips(LW_CLAP.map((_, j) => [j, t('Passage ' + (j + 1), (j + 1) + '번')]), i, (j) => { C.reset(); setI(j); E.set(E.rung === E.nb ? E.nb : 1, 0, E.rung !== E.nb); })}
      {ecRow(E, (f) => { C.reset(); f(); })}
      {C.res ? rqStaffEl(items, { marks: C.res.marks, hearts: false, ...ecWords(E) }) : E.see && !E.full ? rqStaffEl(items, { hearts: false, ...ecWords(E) }) : null}
      <ClapBeats n={n} top={top} lit={C.beat}/>
      {C.padEl}{C.btns}
      {clapNext(E, C.res, C)}
    </div>
  );
}
'''
a, b = span(src, 'LwClapPad'); src = src[:a] + LW + src[b:]

L2 = r'''function L2ClapPad({ onResult, fixed, askMetre = true }) {   // Build CC: askMetre false for Grade 2 (clap it back only)
  const [i, setI] = useState(fixed != null ? fixed : 0), [met, setMet] = useState(null);
  const E = useEcho(L2_CLAP[i], fixed == null), items = E.sub, snd = srhSounds(items), notes = snd.map((s, j) => [s, j]).filter(([s]) => !s.rest), top = srhTop(items), n = srhBeats(items);
  const C = useClapPad({ items, bpm: L2_CLAP_BPM, notes, n, E, tolK: 0.22, beats: true, onFinish: (out) => { setMet(null); if (!askMetre && E.full && onResult) onResult({ ok: out.ok, clap: out.ok }); } });
  const res = C.res, ask = res && !met && E.full && askMetre;
  const say = (m) => { if (!res || met) return; setMet(m); if (onResult) onResult({ ok: res.ok && m === top, clap: res.ok, metre: m === top }); };
  return (
    <div className="try-box" style={actBox} data-l2="clap">
      {clapTitle(askMetre ? 'Clap it back: two or three?' : 'Clap it back', askMetre ? '따라 치고, 두 박? 세 박?' : '따라 치기')}
      {fixed == null && spChips(L2_CLAP.map((_, j) => [j, t('Passage ' + (j + 1), (j + 1) + '번')]), i, (j) => { C.reset(); setMet(null); setI(j); E.set(E.rung === E.nb ? E.nb : 1, 0, E.rung !== E.nb); })}
      {ecRow(E, (f) => { C.reset(); setMet(null); f(); })}
      {met || (res && (!E.full || !askMetre)) ? rqStaffEl(items, { marks: res.marks, hearts: false, ...ecWords(E) }) : E.see && !E.full ? rqStaffEl(items, { hearts: false, ...ecWords(E) }) : null}
      <ClapBeats n={n} top={top} lit={C.beat}/>
      {C.padEl}
      {ask && <div data-clap-metre style={{display:'grid',gridTemplateColumns:'repeat(2,minmax(0,1fr))',gap:8,marginTop:12}}>{[[2, t('Two beats', '두 박')], [3, t('Three beats', '세 박')]].map(([m, lab]) => <button key={m} className="choice-btn" onClick={() => say(m)} style={{padding:'12px 4px',fontSize:16,fontWeight:900}}>{lab}</button>)}</div>}
      {met && lwMsg(met === top ? t(top === 2 ? 'Two ✓' : 'Three ✓', top === 2 ? '두 박 ✓' : '세 박 ✓') : t('It was ' + (top === 2 ? 'two.' : 'three.'), top === 2 ? '두 박이었어요.' : '세 박이었어요.'), met === top ? BK.green : BK.coral)}
      {C.btns}
      {(E.full && askMetre ? met : res) && clapNext(E, res, C, () => setMet(null))}
    </div>
  );
}
'''
a, b = span(src, 'L2ClapPad'); src = src[:a] + L2 + src[b:]

L4 = r'''function L4ClapPad({ onResult, fixed, set = L4_CLAP, bpm = L4_CLAP_BPM, note = null }) {
  const [i, setI] = useState(fixed != null ? fixed : 0), [met, setMet] = useState(null);
  const P = set[i], E = useEcho(P.items, fixed == null), items = E.sub, snd = srhSounds(items), notes = snd.map((s, j) => [s, j]).filter(([s]) => !s.rest), top = P.m, n = srhBeats(items);
  const C = useClapPad({ items, bpm, notes, n, E, tolK: 0.18, listenO: { quiet: true, stress: true }, onFinish: () => setMet(null) });
  const res = C.res, ask = res && !met && E.full;
  const say = (m) => { if (!res || met) return; setMet(m); if (onResult) onResult({ ok: res.ok && m === top, clap: res.ok, metre: m === top }); };
  return (
    <div className="try-box" style={actBox} data-l4="clap">
      {clapTitle('Clap it back: two or three?', '따라 치고, 두 박? 세 박?')}
      {fixed == null && spChips(set.map((_, j) => [j, t('Passage ' + (j + 1), (j + 1) + '번')]), i, (j) => { C.reset(); setMet(null); setI(j); E.set(E.rung === E.nb ? E.nb : 1, 0, E.rung !== E.nb); })}
      {ecRow(E, (f) => { C.reset(); setMet(null); f(); })}
      {met || (res && !E.full) ? rqStaffEl(items, { marks: res.marks, hearts: false, ...ecWords(E) }) : E.see && !E.full ? rqStaffEl(items, { hearts: false, ...ecWords(E) }) : null}
      {C.padEl}
      {ask && <div data-clap-metre style={{display:'grid',gridTemplateColumns:'repeat(2,minmax(0,1fr))',gap:8,marginTop:12}}>{[[2, t('Two beats', '두 박')], [3, t('Three beats', '세 박')]].map(([m, lab]) => <button key={m} className="choice-btn" onClick={() => say(m)} style={{padding:'12px 4px',fontSize:16,fontWeight:900}}>{lab}</button>)}</div>}
      {met && lwMsg(met === top ? t(top === 2 ? 'Two ✓' : 'Three ✓', top === 2 ? '두 박 ✓' : '세 박 ✓') : t('It was ' + (top === 2 ? 'two.' : 'three.'), top === 2 ? '두 박이었어요.' : '세 박이었어요.'), met === top ? BK.green : BK.coral)}
      {C.btns}
      {(E.full ? met : res) && clapNext(E, res, C, () => setMet(null))}
    </div>
  );
}
'''
a, b = span(src, 'L4ClapPad'); src = src[:a] + L4 + src[b:]

# ── Echo the rhythm: two bars of count-in, the big pad and the two buttons ──
src = once(src, "  return plRun(4 + n, { lead: 4, top: 4, bpm: LS_BPM, silentFrom: 4, extra: (ctx, tm, i, spb) => { if (i < 4) return; const b = i - 4; metroClick(ctx, tm, false, 0.09);",
           "  return plRun(8 + n, { lead: 8, top: 4, bpm: LS_BPM, silentFrom: 8, extra: (ctx, tm, i, spb) => { if (i < 8) return; const b = i - 8; metroClick(ctx, tm, false, 0.09);", 'lsCallRun')
src = once(src, "const lsTurnRun = (cells) => plRun(4 + cells.length, { lead: 4, top: 4, bpm: LS_BPM, silentFrom: 4, extra: (ctx, tm, i) => { if (i >= 4) metroClick(ctx, tm, false, 0.09); } });",
           "const lsTurnRun = (cells) => plRun(8 + cells.length, { lead: 8, top: 4, bpm: LS_BPM, silentFrom: 8, extra: (ctx, tm, i) => { if (i >= 8) metroClick(ctx, tm, false, 0.09); } });", 'lsTurnRun')
a, b = span(src, 'LsEchoPad'); e = src[a:b]
for x, y in [("r.at[4]", "r.at[8]"), ("r.at[3 + n]", "r.at[7 + n]"), ("if (i < 4) {", "if (i < 8) {"), ("setLeft(4 - i)", "setLeft(8 - i)"), ("setLit(i - 4)", "setLit(i - 8)"), ("setLeft(4);", "setLeft(8);")]:
    if x not in e: sys.exit('echo: ' + x)
    e = e.replace(x, y)
# the cue box, the old pad and the old buttons → the big pad and two buttons
c0 = e.index("      <div data-ls-cue=")
c1 = e.index("      </div>\n", c0) + len("      </div>\n")
e = e[:c0] + e[c1:]
p0 = e.index("      <PlPad on={phase === 'echo'}")
p1 = e.index("      {res && lsMsg(", p0)
NEWB = r'''      <PbBigPad {...(phase === 'count' ? { big: String(left), small: t('Listen in…', '곧 들어요…') } : phase === 'call' ? { big: '♪', small: t('Listen', '들어요') }
        : phase === 'gap' ? { big: String(left), small: t('Your turn in…', '곧 내 차례…') } : phase === 'echo' ? { big: t('TAP!', 'TAP!'), small: stage === 3 ? t('Tap what you heard', '들은 리듬을 쳐요') : t('Tap every note', '음표마다 쳐요'), live: true, hot: true }
        : res ? { big: res.hits + ' / ' + res.total + (res.ok ? ' ✓' : ''), small: res.extra ? t(res.extra + ' extra', '더 친 것 ' + res.extra) : res.ok ? t('On time', '제때 쳤어요') : t('✗ marks the ones missed', '✗가 놓친 곳이에요'), tone: res.ok ? 'ok' : 'no' }
        : heard || stage === 1 ? { big: '👏', small: t('Ready? Press 👏 My turn', '준비되면 👏 내가 치기') } : { big: '♪', small: t('Press ▶ Listen first', '먼저 ▶ 들어 보기') })} onTap={tap} flash={phase === 'echo' ? fb : null}/>
      <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:10,marginTop:12}}>
        <button type="button" data-clap-listen className="ghost-btn" style={{...lsBtn,width:'100%',minHeight:50}} disabled={busy} onClick={listen}>{t('▶ Listen', '▶ 들어 보기')}</button>
        <button type="button" data-clap-go className="primary-btn" style={{...lsBtn,width:'100%',minHeight:50}} disabled={busy || (stage > 1 && !heard)} onClick={myTurn}>{res ? t('👏 Again', '👏 다시 치기') : t('👏 My turn', '👏 내가 치기')}</button>
      </div>
      {!busy && stage === 3 && !show && <div style={{textAlign:'center',marginTop:8}}><button className="ghost-btn" style={lsBtn} onClick={() => setShow(true)}>{t('Show the rhythm', '리듬 보기')}</button></div>}
'''
e = e[:p0] + NEWB + e[p1:]
# the result line under the pad goes (the pad shows it); the Bluetooth line goes; the stage line stays short
r0 = e.index("      {res && lsMsg(")
r1 = e.index("\n", r0) + 1
e = e[:r0] + e[r1:]
e = e.replace("      {plHint()}\n", "", 1)
if "      <div style={actNote}>{note}</div>\n" not in e: sys.exit('echo note')
e = e.replace("      <div style={actNote}>{note}</div>\n", "", 1)
src = src[:a] + e + src[b:]
open(P, 'w', encoding='utf-8').write(src)
print('p31 applied')
