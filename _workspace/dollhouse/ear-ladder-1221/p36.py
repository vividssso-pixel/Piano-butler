# p36 (her 23 Dec 14:50): "모든 박을 다 치라는 말이었어?" / "질문들이 눈에 잘 안띄어 크게 잘보이게" / "치면서 음표가 확인되면" /
# "리듬이 너무 어려워 ... 하나의 게임으로 ... 처음에는 크로쳇 크로쳇 레스트로만 ... 점차적으로".
# (1) "Tap the beat" says "Tap every beat"; (2) in the ladder and the ear check the question line is large and navy, the pad
# title larger; (3) Rhythm reading: one game, eight levels from crotchets and crotchet rests up; the notes stay on screen,
# each note lit as it comes and marked ✓ / ✗ at the tap; 4 of 5 opens the next level. On the Rhythm skill page (first) and
# as a card on the ear training home.
import sys
P = 'drills.src.html'
s = open(P, encoding='utf-8').read()
def once(a, b):
    global s
    c = s.count(a)
    if c != 1: sys.exit('count %d for %r' % (c, a[:90]))
    s = s.replace(a, b)
if 'function RhythmRead(' in s: sys.exit('already applied')
# (1)
once("{strong ? t('Tap only on 1', '1에서만 쳐요') : t('Tap the beat', '박을 쳐요')}</div>",
     "{strong ? t('Tap only on 1', '1에서만 쳐요') : t('Tap every beat', '모든 박을 쳐요')}</div>")
once("kind: 'cbeat', en: 'Tap the beat while the passage plays', ko: '리듬을 들으며 박을 쳐요'",
     "kind: 'cbeat', en: 'Tap every beat while the music plays', ko: '음악을 들으며 모든 박을 쳐요'")
# (2) bigger question line and pad title inside EarLean (the ladder) and the ear check
once("const EAR_LEAN_CSS = '", "const EAR_LEAN_CSS = '[data-ear-lean] p[style*=\"font-size: 15px\"][style*=\"text-align: center\"]{font-size:20px!important;font-weight:800!important;color:var(--navy)!important;line-height:1.35!important;margin:4px 0 12px!important}[data-ear-lean] div[style*=\"font-size: 17px\"][style*=\"font-weight: 900\"]{font-size:21px!important}' + '")
once("""      <Q key={q.uid || q.key || String(asked)} q={q} level={step.lv} given={given} locked={!!given} onAnswer={answer}/>""",
     """      <EarLean><Q key={q.uid || q.key || String(asked)} q={q} level={step.lv} given={given} locked={!!given} onAnswer={answer}/></EarLean>""")
# (3) the game
GAME = r"""// ─── Rhythm reading (her 23 Dec 14:50): one game, the note values one at a time. The notes stay on screen; ▶ Listen, then
// 👏 My turn: two bars of count-in, clicks on every beat, each note lit as it comes, ✓ / ✗ under it at the tap; a tap on a rest
// is an extra. Five rhythms a level; 4 of 5 opens the next level (kept on this device).
const RR_LEVELS = [
  { en: 'Crotchets and crotchet rests', ko: '4분음표와 4분쉼표', top: 4, tok: [['q', 4], ['r', 1]] },
  { en: 'Add the minim', ko: '2분음표 더하기', top: 4, tok: [['q', 3], ['r', 1], ['h', 2]] },
  { en: 'Add the minim rest', ko: '2분쉼표 더하기', top: 4, tok: [['q', 3], ['r', 1], ['h', 2], ['hr', 1]] },
  { en: 'Add two quavers', ko: '8분음표 둘 더하기', top: 4, tok: [['q', 3], ['r', 1], ['h', 1], ['hr', 1], ['p', 3]] },
  { en: 'Add the semibreve', ko: '온음표 더하기', top: 4, tok: [['q', 3], ['r', 1], ['h', 2], ['p', 2], ['w', 1]] },
  { en: '3/4 and the dotted minim', ko: '3/4박자와 점2분음표', top: 3, tok: [['q', 3], ['r', 1], ['h', 2], ['p', 2], ['hd', 1]] },
  { en: 'One quaver and a quaver rest', ko: '8분음표 하나와 8분쉼표', top: 4, tok: [['q', 3], ['r', 1], ['h', 1], ['p', 2], ['e+er', 2], ['er+e', 2]] },
  { en: 'The dotted crotchet and quaver', ko: '점4분음표와 8분음표', top: 4, tok: [['q', 3], ['r', 1], ['h', 1], ['p', 2], ['qd+e', 3]] },
];
const RR_KEY = 'pb_rhythm_read_v1', RR_BPM = 72, RR_ROUND = 5;
const rrLoad = () => { try { return JSON.parse(localStorage.getItem(RR_KEY) || '{}') || {}; } catch (e) { return {}; } };
const rrSave = (v) => { try { localStorage.setItem(RR_KEY, JSON.stringify(v)); } catch (e) {} };
const rrItems = (tok) => tok.split('+').map(k => [k]);
const rrLen = (tok) => rrItems(tok).reduce((a, it) => a + srhLen(it), 0);
function rrMake(L, prev) {
  for (let g = 0; g < 60; g++) {
    const bars = [];
    for (let b = 0; b < 2; b++) { let pos = 0, out = [], notes = 0;
      while (pos < L.top) { const ok = L.tok.filter(([k]) => { const n = rrLen(k); return pos + n <= L.top + 1e-9 && !(n === 2 && L.top === 4 && pos % 2) && !(pos === 0 && k[0] === 'r' || pos === 0 && k.startsWith('hr') || pos === 0 && k.startsWith('er')); });
        const sum = ok.reduce((a, x) => a + x[1], 0); let r = Math.random() * sum, pick = ok[0][0]; for (const [k, w] of ok) { r -= w; if (r <= 0) { pick = k; break; } }
        rrItems(pick).forEach(it => { out.push(it); if (!srhRest(it[0])) notes++; }); pos += rrLen(pick); }
      if (notes < 2 && L.top > 3 && !out.some(it => it[0] === 'w')) { b--; continue; }
      bars.push(out); }
    const items = [['ts', L.top], ...bars[0], ['|'], ...bars[1], ['||']], key = JSON.stringify(items);
    if (key !== prev) return { items, key };
  }
  return null;
}
function RhythmRead() {
  const T = usePlTimers(), live = useLiveTap();
  const [st, setSt] = useState(rrLoad), [lv, setLv] = useState(() => Math.min((rrLoad().open || 0), RR_LEVELS.length - 1));
  const [k, setK] = useState(0), [wins, setWins] = useState([]), [pat, setPat] = useState(() => rrMake(RR_LEVELS[Math.min((rrLoad().open || 0), RR_LEVELS.length - 1)], null));
  const [phase, setPhase] = useState('ready'), [left, setLeft] = useState(0), [lit, setLit] = useState(-1), [res, setRes] = useState(null);
  const run = useRef(null), taps = useRef([]);
  const L = RR_LEVELS[lv], items = pat.items, snd = srhSounds(items), notes = snd.map((x, i) => [x, i]).filter(([x]) => !x.rest);
  const busy = phase === 'lcount' || phase === 'listen' || phase === 'count' || phase === 'play';
  const stop = () => { T.clear(); stopClicks(); live.clear(); setLit(-1); run.current = null; };
  const pickLevel = (j) => { if (busy) return; stop(); setLv(j); setK(0); setWins([]); setRes(null); setPhase('ready'); setPat(rrMake(RR_LEVELS[j], null)); };
  const lights = (r) => { const g = r.at[r.lead]; snd.forEach((x, i) => T.at(r, g + x.b * r.spb, () => setLit(i))); T.at(r, g + srhBeats(items) * r.spb, () => setLit(-1)); return g; };
  const listen = () => { stop(); setRes(null); const r = rqRunS(items, { bpm: RR_BPM, leadBars: 2, accent: true }); if (!r) return;
    setPhase('lcount'); setLeft(r.lead); cueCount(T, r, setLeft); const g = lights(r); T.at(r, g - 0.15, () => setPhase('listen')); T.at(r, g + srhBeats(items) * r.spb + 0.2, () => setPhase(res ? 'done' : 'ready')); };
  const go = () => { stop(); setRes(null); taps.current = [];
    const r = rqRunS(items, { bpm: RR_BPM, leadBars: 2, accent: true, silent: true }); if (!r) return; run.current = r;
    setPhase('count'); setLeft(r.lead); cueCount(T, r, setLeft); const g = lights(r);
    const ws = notes.map(([x, i]) => [g + x.b * r.spb, i]), tol = clapTol(ws, PL_TOL, r.spb * 0.3); r.want = ws.map(x => x[0]); r.tol = tol; live.arm(T, r, ws, tol);
    T.at(r, g - 0.15, () => setPhase('play'));
    T.at(r, g + srhBeats(items) * r.spb + 0.15, () => { const mt = live.result(taps.current.filter(x => x > g - tol).length), ok = mt.hits === mt.total && mt.extra === 0;
      setRes({ ...mt, ok }); setPhase('done'); run.current = null;
      const w = wins.slice(); w[k] = w[k] || ok; setWins(w);
      if (w.filter(Boolean).length >= RR_ROUND - 1) { const s2 = { ...st, open: Math.max(st.open || 0, Math.min(lv + 1, RR_LEVELS.length - 1)), done: { ...(st.done || {}), [lv]: true } }; setSt(s2); rrSave(s2); } }); };
  const tap = React.useCallback(() => { const r = run.current; if (!r || phase !== 'play') return; const tp = r.now(); taps.current.push(tp); const ctx = getAudio(); if (ctx) blip(ctx, ctx.currentTime, SRH_HZ, 0.3, 0.22, 'triangle'); live.hit(tp); }, [phase]);
  const next = () => { stop(); setRes(null); setPhase('ready'); if (k + 1 < RR_ROUND) { setK(k + 1); setPat(rrMake(L, pat.key)); } else { setK(0); setWins([]); setPat(rrMake(L, pat.key)); } };
  const nWin = wins.filter(Boolean).length, roundOver = res && k === RR_ROUND - 1, passed = nWin >= RR_ROUND - 1;
  const pad = phase === 'lcount' ? { big: String(left || ''), small: t('Listen in…', '곧 들어요…') }
    : phase === 'listen' ? { big: '♪', small: t('Listen and read', '들으면서 읽어요') }
    : phase === 'count' ? { big: String(left || ''), small: t('Your turn in…', '곧 내 차례…') }
    : phase === 'play' ? { big: t('TAP!', 'TAP!'), small: t('Tap each note, not the rests', '음표만 쳐요, 쉼표는 쉬어요'), live: true, hot: true }
    : res ? { big: res.hits + ' / ' + res.total + (res.ok ? ' ✓' : ''), small: res.extra ? t(res.extra + ' extra (a rest?)', '더 친 것 ' + res.extra + ' (쉼표?)') : res.ok ? t('Every note, on time', '모든 음표를 제때 쳤어요') : t('✗ marks the ones missed', '✗가 놓친 곳이에요'), tone: res.ok ? 'ok' : 'no' }
    : { big: '👏', small: t('Read it, then press 👏 My turn', '읽어 보고 👏 내가 치기') };
  const marks = res ? res.marks : live.nm;
  return <div className="try-box" style={actBox} data-rr={lv + 1} data-rr-phase={phase}>
    <div style={{display:'flex',flexWrap:'wrap',gap:6,justifyContent:'center',margin:'0 0 10px'}}>{RR_LEVELS.map((x, j) => { const on = j === lv, ok = st.done && st.done[j], open = j <= (st.open || 0);
      return <button key={j} type="button" data-rr-level={j + 1} disabled={busy} onClick={() => pickLevel(j)} title={t(x.en, x.ko)}
        style={{width:36,height:36,borderRadius:'50%',border:'1.5px solid ' + (on ? 'var(--coral)' : 'var(--navy)'),background:on ? 'var(--coral)' : ok ? 'var(--navy)' : '#fff',color:on || ok ? '#fff' : 'var(--navy)',opacity:open || on ? 1 : 0.45,fontWeight:900,fontSize:14,cursor:busy ? 'default' : 'pointer',font:'inherit'}}>{ok && !on ? '✓' : j + 1}</button>; })}</div>
    <div style={{textAlign:'center',fontSize:21,fontWeight:900,color:'var(--navy)',lineHeight:1.3}}>{t('Level ' + (lv + 1) + ': ' + L.en, (lv + 1) + '단계: ' + L.ko)}</div>
    <div data-rr-round={k + 1} style={{display:'flex',gap:6,justifyContent:'center',margin:'8px 0 6px'}}>{Array.from({ length: RR_ROUND }, (_, j) => <span key={j} style={{width:12,height:12,borderRadius:'50%',border:'1.5px solid var(--navy)',background:wins[j] ? BK.green : j === k ? 'var(--navy)' : '#fff',borderColor:wins[j] ? BK.green : 'var(--navy)'}}/>)}</div>
    <div data-rr-staff style={{maxWidth:560,margin:'0 auto'}}>{rqStaffEl(items, { hearts: false, counts: true, lit, marks: Object.keys(marks || {}).length ? marks : null })}</div>
    <PbBigPad {...pad} onTap={tap} onRelease={() => {}} flash={phase === 'play' ? live.fb : null}/>
    <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:10,marginTop:12}}>
      <button type="button" data-rr-listen className="ghost-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={listen}>{t('▶ Listen', '▶ 들어 보기')}</button>
      {res ? <button type="button" data-rr-next className="primary-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={res.ok || roundOver ? next : go}>{roundOver ? t('New round ›', '새 라운드 ›') : res.ok ? t('Next rhythm ›', '다음 리듬 ›') : t('👏 Again', '👏 다시 치기')}</button>
        : <button type="button" data-rr-go className="primary-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={go}>{t('👏 My turn', '👏 내가 치기')}</button>}
    </div>
    {res && !res.ok && !roundOver && <div style={{textAlign:'center',marginTop:8}}><button type="button" data-rr-skip className="ghost-btn" style={{minHeight:36,padding:'4px 12px'}} onClick={next}>{t('Next rhythm ›', '다음 리듬 ›')}</button></div>}
    {roundOver && <div data-rr-summary={passed ? 'pass' : 'again'} style={{textAlign:'center',fontSize:16,fontWeight:900,marginTop:10,color:passed ? BK.green : 'var(--navy)'}}>
      {passed ? t(nWin + ' of 5 ✓ ' + (lv + 1 < RR_LEVELS.length ? 'Level ' + (lv + 2) + ' is open.' : 'Every level done!'), '5개 중 ' + nWin + '개 ✓ ' + (lv + 1 < RR_LEVELS.length ? (lv + 2) + '단계가 열렸어요.' : '모든 단계를 마쳤어요!')) : t(nWin + ' of 5. Four opens the next level: one more round?', '5개 중 ' + nWin + '개. 4개면 다음 단계가 열려요: 한 번 더?')}
      {passed && lv + 1 < RR_LEVELS.length && <div style={{marginTop:8}}><button type="button" className="primary-btn" data-rr-up style={{width:'auto',padding:'8px 16px'}} onClick={() => pickLevel(lv + 1)}>{t('Level ' + (lv + 2) + ' ›', (lv + 2) + '단계 ›')}</button></div>}
    </div>}
  </div>;
}
"""
once("function SkillLadder({ skill, ear, openNext }) {", GAME + "function SkillLadder({ skill, ear, openNext }) {")
# on the Rhythm skill page: the game first, the ladder below
once("""    <div style={{fontSize:14,color:'var(--muted)',margin:'0 0 10px'}}>{t(S.line[0], S.line[1])}</div>
    <SkillLadder skill={S} ear={ear} openNext={skNext}/>""",
     """    <div style={{fontSize:14,color:'var(--muted)',margin:'0 0 10px'}}>{t(S.line[0], S.line[1])}</div>
    {S.id === 'rhythm' && <div data-rr-start><div style={{fontSize:12,fontWeight:900,letterSpacing:'0.1em',textTransform:'uppercase',color:'var(--coral)',margin:'4px 0 2px'}}>{t('Start here · Rhythm reading', '여기서 시작 · 리듬 읽기')}</div><RhythmRead/>
      <div style={{fontSize:12,fontWeight:900,letterSpacing:'0.1em',textTransform:'uppercase',color:'var(--muted)',margin:'14px 0 6px'}}>{t('Then: hear it and clap it back', '그다음: 듣고 따라 치기')}</div></div>}
    <SkillLadder skill={S} ear={ear} openNext={skNext}/>""")
# a card on the ear home, beside Play with the music
once("""    <button type="button" data-ear-play onClick={() => { setMode('play'); top(); }}""",
     """    <button type="button" data-ear-read onClick={() => open('rhythm', false)} style={{display:'grid',gridTemplateColumns:'1fr auto',gap:12,alignItems:'center',width:'100%',textAlign:'left',marginTop:12,padding:'13px 16px',borderRadius:14,border:'1.5px solid var(--navy-line)',background:'#fff',cursor:'pointer',font:'inherit',color:'var(--navy)'}}>
      <span><span style={{display:'block',fontSize:12,fontWeight:900,letterSpacing:'0.1em',textTransform:'uppercase',color:'var(--coral)'}}>{t('Rhythm reading', '리듬 읽기')}</span>
        <span style={{display:'block',fontSize:17,fontWeight:900,marginTop:2}}>{t('Read the notes, tap them: 8 levels', '음표를 읽고 쳐요: 8단계')}</span></span>
      <span style={{fontSize:22,fontWeight:900}}>›</span>
    </button>
    <button type="button" data-ear-play onClick={() => { setMode('play'); top(); }}""")
open(P, 'w', encoding='utf-8').write(s)
print('p36 ok')
