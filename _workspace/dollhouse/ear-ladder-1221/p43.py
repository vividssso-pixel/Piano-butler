#!/usr/bin/env python3
# p43 (own check after 1c06b1e, and the fresh reviewer's points): on top of p42.
#   1. Grade 3 "Clap it back, then two or three": the passage was played with a click on every beat and a counted bar in
#      front, so the count-in (two clicks or three) gave the answer to "Two or three beats in a bar?" away. Now it is
#      played as Grades 4 and 5 are, as an examiner plays: no clicks, the first beat of each bar a little stronger.
#      The same on the step "Two or three beats in a bar?" of the Beat ladder (listen-3 level 3).
#   2. The two other tunes of a sing-back test were both the right tune with one note moved, so the right tune was always
#      the one "between" the other two. Now, two times in three, the second wrong tune is the first wrong tune with
#      another note moved: the tune "between" is the right one a third of the time, as chance.
#   3-9. The fresh reviewer's points (review-p40.md): see the numbered parts below.
# Usage: python3 p43.py drills.src.html      (then tools/precompile.js)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(P, encoding='utf-8').read()
n0 = len(s)
def rep(old, new, count=1):
    global s
    c = s.count(old)
    if c != count:
        raise SystemExit('p43: expected %d of %r, found %d' % (count, old[:90], c))
    s = s.replace(old, new)

# 1. Grade 3: no count-in clicks when the metre is asked
rep("""it={(j) => L2_CLAP_X[j]} i={i} bpm={L2_CLAP_BPM} metre={askMetre} onResult={onResult}/>;""",
    """it={(j) => L2_CLAP_X[j]} i={i} bpm={L2_CLAP_BPM} metre={askMetre} playO={askMetre ? { quiet: true, stress: true } : undefined} onResult={onResult}/>;""")

# 1b. the same giveaway on the step "Two or three beats in a bar?" (listen-3 level 3, in the Beat ladder): played with a click on
#     every beat after a counted bar of two or three clicks. Now no clicks, the first beat of each bar a little stronger (as its Grade 4 twin).
rep("""else if (q.kind === 'metre') rqRunS(L2_CLAP_X[q.i], { bpm: L2_CLAP_BPM }); };""", """else if (q.kind === 'metre') rqRunS(L2_CLAP_X[q.i], { bpm: L2_CLAP_BPM, quiet: true, stress: true }); };""")

# 2. the other tunes: a star (both from the right tune) one time in three, a chain two times in three
i = s.index("const hpTuneOthers = (tune, scale) => {"); j = s.index("\nfunction EarHearPick(", i)
s = s[:i] + r"""const hpMoves = (tune, scale, skip) => { const out = []; tune.forEach((x, j) => { if (j === 0 || j === skip) return; const s0 = scale.indexOf(hpK(x)); [-1, 1].forEach(d => { if (s0 < 0 || s0 + d < 0 || s0 + d >= scale.length) return; out.push([j, tune.map((y, i) => (i !== j ? y : Array.isArray(y) ? [scale[s0 + d], y[1]] : scale[s0 + d]))]); }); }); return hpMix(out); };
// p43: one wrong tune has one note moved. The other is, one time in three, the right tune with a different note moved; two times in three it is the first wrong tune with a second note moved (so the right tune is not always the one between the other two)
const hpTuneOthers = (tune, scale) => { const a = hpMoves(tune, scale, -1); if (!a.length) return [];
  const b = a[0], from = Math.random() < 1 / 3 ? tune : b[1], c = hpMoves(from, scale, b[0])[0] || a.find(y => y !== b);
  return c ? [b[1], c[1]] : [b[1]]; };""" + s[j:]

# ───────────── the fresh reviewer's points (24 Dec, review-p40.md; its items 1, 7 and 8 are above or in p42) ─────────────
def cut(a, b, new):
    """replace the text from the one place `a` starts to the next `b` (b stays)"""
    global s
    if s.count(a) != 1:
        raise SystemExit('p43: anchor %r found %d times' % (a[:60], s.count(a)))
    i = s.index(a); j = s.index(b, i + len(a)); s = s[:i] + new + s[j:]

# 3. how long a played passage lasts, so the page can wait for its end
rep("""  return { ctx, t0, spb, ms: (beat) => (0.15 + (clicks + beat) * spb) * 1000 };
}
function useSpTimers() {""", """  return { ctx, t0, spb, ms: (beat) => (0.15 + (clicks + beat) * spb) * 1000, end: (0.15 + (clicks + events.reduce((m, e) => Math.max(m, e.at + (e.len || 1)), 0)) * spb) * 1000 };
}
function useSpTimers() {""")
rep("""function lsCallRun(cells) {
  const n = cells.length;
  return plRun(8 + n, { lead: 8, top: 4, bpm: LS_BPM, silentFrom: 8, extra: (ctx, tm, i, spb) => { if (i < 8) return; const b = i - 8; metroClick(ctx, tm, false, 0.09);""",
    """function lsCallRun(cells, lead = 8) {   // p43: the choosing page counts one bar in, not two
  const n = cells.length;
  return plRun(lead + n, { lead, top: 4, bpm: LS_BPM, silentFrom: lead, extra: (ctx, tm, i, spb) => { if (i < lead) return; const b = i - lead; metroClick(ctx, tm, false, 0.09);""")

# 4. two notes and parts: no wrong sound that is the right one in another octave; a part keeps its rhythm; where the two parts'
#    rhythms differ, one wrong sound has the asked part's rhythm (or the rhythm alone would answer)
rep("""const hpMove = (line, d) => line.map(k => k + d);""",
    """const hpMove = (line, d) => line.map(x => (Array.isArray(x) ? [x[0] + d, x[1]] : x + d));
const hpKey = (x) => (Array.isArray(x) ? x[0] : x);
const hpTwin = (x, y) => x.length === y.length && x.every((k, i) => ((hpKey(k) - hpKey(y[i])) % 12 + 12) % 12 === 0);   // the same notes in another octave
const hpSameRhythm = (x, y) => x.length === y.length && x.every((k, i) => !Array.isArray(k) || k[1] === y[i][1]);""")
cut("""const hpTwo = (lo, hi, ask) => {""", """const hpDyad = (iv, ask) =>""",
    """const hpTwo = (lo, hi, ask) => { const right = ask === 'hi' ? hi : lo, other = ask === 'hi' ? lo : hi, sr = hpSameRhythm(lo, hi);   // lo, hi: the lower and the higher note (or line) that sounded
  for (let g = 0; ; g++) { const w = rnd(3), a = pick([3, 4]), b = pick([7, 8]);
    const others = ask === 'hi' ? (w === 2 ? [lo, hpMove(lo, -a)] : w === 1 ? [lo, hpMove(hi, a)] : [hpMove(hi, a), hpMove(hi, b)]) : (w === 0 ? [hi, hpMove(hi, a)] : w === 1 ? [hi, hpMove(lo, -a)] : [hpMove(lo, -a), hpMove(lo, -b)]);
    const twin = others.some((o, j) => hpTwin(o, right) || others.some((o2, j2) => j2 > j && hpTwin(o, o2))), bare = !sr && !others.some(o => o !== other && hpSameRhythm(o, right));
    if (g > 40 || !(twin || bare)) return hpPick(right, others); } };
""")
rep("""const pool = kind === 'any' ? L2_G3 : L2_G2; let p, ask, g = 0;""", """const pool = kind === 'any' ? L2_G3.filter(([a, b]) => (b - a) % 12 !== 0) /* p43: no octave pair: its two notes have one name */ : L2_G2; let p, ask, g = 0;""")
rep("""hpTwo(ptsPart(P, 'lo', ptsLen(P)).map(o => o.k), ptsPart(P, 'hi', ptsLen(P)).map(o => o.k), x.ask));""", """hpTwo(ptsPart(P, 'lo', ptsLen(P)).map(o => [o.k, o.d]), ptsPart(P, 'hi', ptsLen(P)).map(o => [o.k, o.d]), x.ask));""")
rep("""play={() => ptsPlay(P, ptsLen(P), bpm)} opts={hp.opts} oi={hp.oi} show=""", """play={() => ptsPlay(P, ptsLen(P), bpm)} bpm={bpm} opts={hp.opts} oi={hp.oi} show=""")
# the Grade 5 triad: the other inversion sits above or below (it always started highest)
rep("""way(l4Tri(x.tri[0], x.tri[1], (x.tri[2] + 1) % 3))]); });""", """way(hpMove(l4Tri(x.tri[0], x.tri[1], (x.tri[2] + 1 + rnd(2)) % 3), Math.random() < 0.5 ? 0 : -12))]); });""")

# 5. the three-sounds page: the question and the answers come when the playing ends ("told after you hear it" was told at once);
#    the instruction above the sounds; "This one" pale until a sound is chosen; no "TRY IT" tag
rep("""    .try-box::before { content: 'TRY IT';""", """    .try-box.no-tag::before { display: none; }
    .try-box::before { content: 'TRY IT';""")
cut("""function EarHearPick(""", """// ─── The rhythm heard, among three, as notation""", r"""function EarHearPick({ title, ask, late, play, opts, oi, show, bpm = 90, doIt, onResult }) {
  const T = useSpTimers();
  const [st, setSt] = useState('wait'), [pick1, setPick1] = useState(null), [res, setRes] = useState(null), [on, setOn] = useState(-1);   // wait, listen (the question is sounding), ask
  const heard = st === 'ask', dis = pick1 == null;
  const sound = (j) => { const ev = hpEvents(opts[j]), r = spPlay(ev, bpm), last = ev[ev.length - 1]; setOn(j); if (r) T.at(r.ms(last.at + last.len + 0.3), () => setOn(-1)); };
  const ask1 = () => { T.clear(); setOn(-1); const r = play(), d = r && r.end ? r.end : typeof r === 'number' ? r : 1200; if (st === 'wait') setSt('listen'); T.at(d + 150, () => setSt('ask')); };
  const hear = (j) => { if (!heard) return; T.clear(); sound(j); if (!res) setPick1(j); };
  const sure = () => { if (pick1 == null || res) return; const r = { ok: pick1 === oi }; setRes(r); if (onResult) onResult(r); if (!r.ok) T.at(700, () => sound(oi)); };
  const right = opts[oi].map(hpK), lit = {}, names = {};
  if (res) { (show || []).forEach(k => { lit[k] = 'pale'; names[k] = l4Let(k); }); right.forEach(k => { lit[k] = res.ok ? 'good' : 'cor'; names[k] = l4Let(k); }); }
  const span = (show || []).concat(right), lo = Math.min(-5, ...span), hi = Math.max(16, ...span), said = right.length <= 2 ? right.map(l4Let).join(t(', then ', ', 그다음 ')) : '';
  return <div className="try-box no-tag" style={actBox} data-hear-pick={res ? (res.ok ? 'ok' : 'no') : st} data-hp-right={oi}>
    <div style={{...actTitle,textAlign:'center'}}>{title}</div>
    {ask && (!late || heard) && <div data-hp-ask="" style={{textAlign:'center',fontSize:16,fontWeight:900,color:BK.coral,margin:'2px 0 0'}}>{ask}</div>}
    <div style={{textAlign:'center',margin:'10px 0'}}><button type="button" data-hp-play className={st === 'wait' ? 'primary-btn' : 'ghost-btn'} style={{...lwBtn,width:'auto',minWidth:160,minHeight:50,fontSize:16}} onClick={ask1}>{st === 'wait' ? t('▶ Play', '▶ 듣기') : t('▶ Again', '▶ 다시 듣기')}</button></div>
    {st === 'listen' && <div data-hp-listening="" style={{textAlign:'center',fontSize:15,fontWeight:800,color:'var(--muted)',margin:'4px 0 2px'}}>{t('Listen…', '들어 봐요…')}</div>}
    {heard && !res && <div data-hp-do="" style={{textAlign:'center',fontSize:15,fontWeight:800,color:'var(--navy)',margin:'0 0 8px'}}>{(doIt || t('Sing it.', '불러 봐요.')) + ' ' + t('Then tap ♪ 1, 2, 3 to hear each.', '그다음 ♪ 1, 2, 3을 눌러 들어요.')}</div>}
    {heard && <div style={{display:'grid',gridTemplateColumns:'repeat(' + opts.length + ',minmax(0,1fr))',gap:8}}>{opts.map((o, j) => { const isR = res && j === oi, isW = res && !res.ok && j === pick1, sel = !res && j === pick1;
      return <button key={j} type="button" data-hp-opt={j} data-hp-on={on === j ? '1' : '0'} onClick={() => hear(j)} className="choice-btn"
        style={{padding:'14px 4px',fontSize:18,fontWeight:900,borderWidth:2,borderColor:isR ? BK.green : isW ? BK.coral : sel ? 'var(--navy)' : undefined,background:isR ? '#e3f1ec' : sel ? '#ebebf4' : undefined}}>{'♪ ' + (j + 1) + (isR ? ' ✓' : isW ? ' ✗' : '')}</button>; })}</div>}
    {heard && !res && <button type="button" className="primary-btn" data-hp-sure disabled={dis} style={{width:'100%',minHeight:50,marginTop:10,opacity:dis ? 0.35 : 1,cursor:dis ? 'default' : 'pointer'}} onClick={sure}>{t('This one', '이 소리예요')}</button>}
    {res && <div style={{marginTop:8}}>{lwMsg(res.ok ? (said ? t('Yes: ' + said + '.', '맞아요: ' + said + '.') : t('Yes!', '맞아요!')) : t('Not right: it was ♪ ' + (oi + 1) + (said ? ', ' + said : '') + '.', '이번엔 아니에요. 답: ♪ ' + (oi + 1) + (said ? ', ' + said : '') + '.'), res.ok ? BK.green : BK.coral)}</div>}
    {res && <div style={{marginTop:8}}><SpKb lo={lo} hi={hi} W={24} H={64} lit={lit} names={names} label={t('Where it is on the keys', '건반에서는 여기')}/></div>}
  </div>;
}
""")
# the three-rhythms page the same way: listen first, then the question and the rhythms
cut("""function EarWhichCore(""", """function EarWhichPad(""", r"""function EarWhichCore({ title, play, opts, oi, draw, metre, onResult }) {
  const T = useSpTimers();
  const [st, setSt] = useState('wait'), [m, setM] = useState(null), [pick1, setPick1] = useState(null);   // wait, listen (the rhythm is sounding), ask
  const heard = st === 'ask', done = pick1 != null, mOk = metre == null || m === metre, ok = done && pick1 === oi && mOk, showOpts = heard && (metre == null || m != null);
  const go = () => { T.clear(); const d = play(); if (st === 'wait') setSt('listen'); T.at((typeof d === 'number' && d > 0 ? d : 1500) + 150, () => setSt('ask')); };
  const choose = (j) => { if (done) return; T.clear(); stopClicks(); setPick1(j); if (onResult) onResult({ ok: j === oi && mOk, clap: j === oi, metre: mOk }); };
  return <div className="try-box no-tag" style={actBox} data-which-pad={done ? (ok ? 'ok' : 'no') : st} data-wp-right={oi} data-wp-metre={metre == null ? '' : metre}>
    <div style={{...actTitle,textAlign:'center'}}>{title}</div>
    <div style={{textAlign:'center',margin:'10px 0'}}><button type="button" data-wp-play className={st === 'wait' ? 'primary-btn' : 'ghost-btn'} style={{...lwBtn,width:'auto',minWidth:160,minHeight:50,fontSize:16}} onClick={go}>{st === 'wait' ? t('▶ Play', '▶ 듣기') : t('▶ Again', '▶ 다시 듣기')}</button></div>
    {st === 'listen' && <div data-wp-listening="" style={{textAlign:'center',fontSize:15,fontWeight:800,color:'var(--muted)',margin:'4px 0 2px'}}>{t('Listen…', '들어 봐요…')}</div>}
    {heard && metre != null && <div data-wp-metre-ask="" style={{margin:'0 0 12px'}}>
      <div style={{textAlign:'center',fontSize:15,fontWeight:900,color:'var(--navy)',margin:'0 0 6px'}}>{t('Two or three beats in a bar?', '한 마디에 두 박? 세 박?')}</div>
      <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:8}}>{[2, 3].map(c => <button key={c} type="button" data-wp-m={c} disabled={m != null} className={'choice-btn' + (m == null ? '' : c === metre ? ' good' : m === c ? ' bad' : '')} style={{padding:'11px 4px',fontSize:16,fontWeight:900}} onClick={() => setM(c)}>{c === 2 ? t('Two', '두 박') : t('Three', '세 박')}</button>)}</div></div>}
    {showOpts && <div>
      <div style={{textAlign:'center',fontSize:15,fontWeight:900,color:'var(--navy)',margin:'0 0 6px'}}>{t('Clap it back. Which rhythm was it?', '따라 쳐 봐요. 어떤 리듬이었나요?')}</div>
      <div style={{display:'grid',gap:8}}>{opts.map((o, j) => <button key={j} type="button" data-wp-opt={j} disabled={done} className={'choice-btn' + (!done ? '' : j === oi ? ' good' : pick1 === j ? ' bad' : '')} style={{padding:'6px 4px'}} onClick={() => choose(j)}><div style={{width:'100%',minWidth:0}}>{draw(o)}</div></button>)}</div></div>}
    {done && <div style={{marginTop:8}}>{lwMsg(ok ? t('Yes!', '맞아요!') : !mOk && pick1 === oi ? t('The rhythm, yes. The beats: ' + (metre === 2 ? 'two' : 'three') + ' in a bar.', '리듬은 맞아요. 박은 한 마디에 ' + (metre === 2 ? '두 박' : '세 박') + '.') : t('Not right: the green one was played.', '이번엔 아니에요: 초록색이 들은 리듬이에요.'), ok ? BK.green : BK.coral)}</div>}
  </div>;
}
""")
rep("""play={() => { stopClicks(); rqRunS(it(i), { bpm, ...(playO || {}) }); }} opts={pool}""", """play={() => { stopClicks(); const r = rqRunS(it(i), { bpm, ...(playO || {}) }); return r ? (r.lead + Math.ceil(srhBeats(it(i)) - 1e-6)) * r.spb * 1000 + 250 : 1500; }} opts={pool}""")
rep("""play={() => { stopClicks(); lsCallRun(cells); }} opts={opts}""", """play={() => { stopClicks(); const r = lsCallRun(cells, 4); return r ? (4 + cells.length) * r.spb * 1000 + 250 : 1500; }} opts={opts}""")
# plays that must say how long they last
rep("""play={() => { clear(); spPlay([{ at: 0, keys: [hpSemi(q.answer)], len: 2 }], 84); }} opts={hpF.opts}""", """play={() => { clear(); return spPlay([{ at: 0, keys: [hpSemi(q.answer)], len: 2 }], 84); }} opts={hpF.opts}""")
rep("""title={t('Hum the home note', '집 음을 흥얼거려요')} play={() => lwPlay(keys.map((k, j, a) => [k, j === a.length - 1 ? 2 : 1]), 100)} opts={hp.opts}""",
    """title={t('Hum the home note', '집 음을 흥얼거려요')} doIt={t('Hum the home note.', '집 음을 흥얼거려요.')} play={() => (lwPlay(keys.map((k, j, a) => [k, j === a.length - 1 ? 2 : 1]), 100) * 0.6 + 0.3) * 1000} opts={hp.opts}""")
rep("""ask={t('Hum the middle note', '가운데 음을 흥얼거려요')} play={() => l4PlayTri(n)} opts={hp.opts}""", """ask={t('Hum the middle note', '가운데 음을 흥얼거려요')} doIt={t('Hum the middle note.', '가운데 음을 흥얼거려요.')} play={() => l4PlayTri(n)} opts={hp.opts}""")

# 6. the Prelim sing test as the exam gives it: the notes, then again slowly, waiting on each note while the child sings
rep("""play={() => hpPlayTune(hp.opts[hp.oi], 100)} opts={hp.opts} oi={hp.oi} bpm={100} onResult={(r) => onResult && onResult({ ok: r.ok, miss: r.ok ? 0 : 1 })}/>;""",
    """play={() => { const tu = hp.opts[hp.oi], ev = []; let at = 0; tu.forEach(k => { ev.push({ at, keys: [k], len: 0.85 }); at += 0.9; }); at += 1.6; tu.forEach(k => { ev.push({ at, keys: [k], len: 1.5 }); at += 2.5; }); return spPlay(ev, 100); }}
      doIt={t('Sing each note as it waits for you.', '음마다 기다려 줄 때 따라 불러요.')} opts={hp.opts} oi={hp.oi} bpm={100} onResult={(r) => onResult && onResult({ ok: r.ok, miss: r.ok ? 0 : 1 })}/>;""")

# 7. a step that opens comes to the top of the screen (Next's "Start" landed 1,040 px above its step)
rep("""data-exam={exam ? '1' : '0'} onClick={() => setOpen(on ? null : j)}
          style={{display:'grid',gridTemplateColumns:'30px 1fr auto',gap:10,alignItems:'center',width:'100%',textAlign:'left',padding:'9px 10px',margin:'0 0 6px',borderRadius:12,cursor:'pointer',font:'inherit',
            border:'1.5px solid ' + (on || here ? 'var(--coral)' : 'var(--navy-line)'),background:on ? '#fbe3da' : '#fff',color:'var(--navy)'}}>""", """data-exam={exam ? '1' : '0'} onClick={() => setOpen(on ? null : j)}
          style={{display:'grid',gridTemplateColumns:'30px 1fr auto',gap:10,alignItems:'center',width:'100%',textAlign:'left',padding:'9px 10px',margin:'0 0 6px',borderRadius:12,cursor:'pointer',font:'inherit',scrollMarginTop:10,
            border:'1.5px solid ' + (on || here ? 'var(--coral)' : 'var(--navy-line)'),background:on ? '#fbe3da' : '#fff',color:'var(--navy)'}}>""")
rep("""  useEffect(() => { const iv = setInterval(() => bump(x => x + 1), 1500); return () => clearInterval(iv); }, []);
  const best = steps.map(s => earBest(s.d, s.n)), next = steps.findIndex((s, j) => j >= c0 && !(best[j] >= 8));""",
    """  useEffect(() => { const iv = setInterval(() => bump(x => x + 1), 1500); return () => clearInterval(iv); }, []);
  useEffect(() => { if (open == null || !steps[open]) return; const go = (again) => { try { const el = document.querySelector('[data-skill-ladder="' + id + '"] [data-step="' + steps[open].d + ':' + steps[open].n + '"]'); if (!el) return; const y = el.getBoundingClientRect().top; if (!again || y > 48 || y < -8) el.scrollIntoView({ block: 'start', behavior: 'smooth' }); } catch (e) {} };
    const t1 = setTimeout(() => go(false), 80), t2 = setTimeout(() => go(true), 900); return () => { clearTimeout(t1); clearTimeout(t2); }; }, [open]);   // p43: the step that opens comes to the top of the screen (again once the page above it has settled)
  const best = steps.map(s => earBest(s.d, s.n)), next = steps.findIndex((s, j) => j >= c0 && !(best[j] >= 8));""")

# 8. one name for the Grades 3 to 5 clap test, in the order the page asks it
rep("""'listen-4:15': ['Clap it back, then two or three', '따라 치고, 두 박? 세 박?'] };""", """'listen-3:4': ['Two or three? Then clap it back', '두 박? 세 박? 그다음 따라 치기'], 'listen-4:15': ['Two or three? Then clap it back', '두 박? 세 박? 그다음 따라 치기'], 'listen-5:4': ['Two or three? Then clap it back', '두 박? 세 박? 그다음 따라 치기'] };""")
rep("""<EarWhichPad title={askMetre ? t('Clap it back: two or three?', '따라 치고, 두 박? 세 박?') : t('Clap it back', '따라 치기')} n={L2_CLAP_X.length}""", """<EarWhichPad title={askMetre ? t('Two or three? Then clap it back', '두 박? 세 박? 그다음 따라 치기') : t('Clap it back', '따라 치기')} n={L2_CLAP_X.length}""")
rep("""<EarWhichPad title={t('Clap it back: two or three?', '따라 치고, 두 박? 세 박?')} n={LX.length}""", """<EarWhichPad title={t('Two or three? Then clap it back', '두 박? 세 박? 그다음 따라 치기')} n={LX.length}""")
rep('''"en": "Clap it back, then two or three?", "ko": "리듬 치고, 2박자? 3박자?",''', '''"en": "Two or three? Then clap it back", "ko": "두 박? 세 박? 그다음 따라 치기",''', 3)
rep("""line: ['Low or high, up or down, and find the note.', '낮은지 높은지, 위인지 아래인지, 그리고 그 음 찾기.'],""", """line: ['Low or high, up or down, and which note it was.', '낮은지 높은지, 위인지 아래인지, 그리고 어느 음이었는지.'],""")
rep("""시험관이 가온 다에서 한 옥타브 안의 두 음을 함께 쳐요.""", """시험관이 가운데 도에서 한 옥타브 안의 두 음을 함께 쳐요.""")

# 9. the mock exam: "Higher or lower?" once, as the others; which tests slipped; one result line; buttons a finger can hit
rep("""  phl: [(cb) => <LsUpDownPad onResult={cb}/>, (cb) => <LsUpDownPad onResult={cb}/>, () => null],""", """  phl: [(cb) => <LsUpDownPad onResult={cb}/>, (cb, x) => <AuralQuiz key={'phl' + x} drill="listen-sing" level={1} once onResult={cb}/>, () => Math.random()],""")
rep("""const Q = C.Question, own = cx && /^(dyad|any|sing|two|mid|tri|clap|clap2)$/.test(q.kind || '');""", """const Q = C.Question, own = cx && q.answer === 'ok';   // these pages show their own result""")
rep("""{s === tests.length ? t('All of them first time. Ready for the examiner.', '모두 한 번에. 시험관 앞에서도 준비됐어요.') : t('Practise the ones that slipped, then try again tomorrow.', '놓친 것을 연습하고, 내일 다시 해 봐요.')}</div>""",
    """{s === tests.length ? t('All of them first time.', '모두 한 번에 맞혔어요.') : t('Practise the ones marked ✗, then try again tomorrow.', '✗ 표시된 것을 연습하고, 내일 다시 해 봐요.')}</div>
      <div data-mock-list="" style={{display:'inline-block',textAlign:'left',margin:'0 0 12px'}}>{tests.map((x, i) => <div key={x.id} style={{fontSize:14.5,fontWeight:800,color:res[i] ? 'var(--navy)' : 'var(--coral)',lineHeight:1.6}}>{res[i] ? '✓' : '✗'} {t(x.en, x.ko)}</div>)}</div><br/>""")
rep("""<button className="ghost-btn" style={{padding:'4px 10px',fontSize:12.5}} onClick={onDone}>{t('Stop', '그만')}</button>""", """<button className="ghost-btn" style={{padding:'4px 14px',fontSize:12.5,minHeight:44}} onClick={onDone}>{t('Stop', '그만')}</button>""")
rep("""style={{font:'inherit',minWidth:0,height:36,padding:0,borderRadius:18,border:(mine ? '2px' : '1.5px')""", """style={{font:'inherit',minWidth:0,height:44,padding:0,borderRadius:22,border:(mine ? '2px' : '1.5px')""")

open(P, 'w', encoding='utf-8').write(s)
print('p43 ok: %d -> %d chars' % (n0, len(s)))
