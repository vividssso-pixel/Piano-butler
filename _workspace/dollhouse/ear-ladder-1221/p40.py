#!/usr/bin/env python3
# p40: her 23 Dec 23:20 "1,2,3ok" (to: the tests and the mock exams as listen-and-choose; only the Prelim beat test stays a
# tap; the home's three). Ear training made simple, part 2. Applies on top of p39 (2197d94).
#   - the clap-back tests (Grades 1-5) and the Prelim echo: hear it, clap it with your own hands, choose the rhythm among three
#     (Grades 3-5: "two or three" first, by ear, before the notation shows it)
#   - the sing-back tests, two notes, the parts, the triads, "Find the note", "the home note": three sounds to hear, "This one"
#   - the same pages in the ladders, the grade pages, the mock exams and the ear check (the house's free practice pads keep theirs)
#   - not changed: the Prelim beat test (a tap, her "2"), the Grade 7-8 memory tests (look, then play from memory)
#   - the ladders lose the steps that are now the same as a test; the home remembers the grade tapped
# Usage: python3 p40.py drills.src.html      (then tools/precompile.js)
import re, sys
P = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(P, encoding='utf-8').read()
n0 = len(s)

def rep(old, new, count=1):
    global s
    c = s.count(old)
    if c != count:
        raise SystemExit('p40: expected %d of %r, found %d' % (count, old[:90], c))
    s = s.replace(old, new)

def infunc(start, end, fn):
    global s
    if s.count(start) != 1:
        raise SystemExit('p40: anchor %r found %d times' % (start[:80], s.count(start)))
    i = s.index(start); j = s.index(end, i + len(start))
    s = s[:i] + fn(s[i:j]) + s[j:]

def after_line(start, prefix, new, end='\nfunction '):
    """inside the function that begins with `start`: put `new` after the one line that begins with `prefix`"""
    def fn(b):
        c = b.count(prefix)
        if c != 1:
            raise SystemExit('p40: in %r, line %r found %d times' % (start[:50], prefix[:60], c))
        j = b.index('\n', b.index(prefix))
        return b[:j + 1] + new + b[j + 1:]
    infunc(start, end, fn)

def drop_line(prefix):
    global s
    c = s.count(prefix)
    if c != 1:
        raise SystemExit('p40: line %r found %d times' % (prefix[:60], c))
    i = s.index(prefix); j = s.index('\n', i)
    s = s[:i] + s[j + 1:]

CX = "  const cx = React.useContext(PbEarCx);\n"

# ───────────────────────── 1. the two answer pages ─────────────────────────
# three sounds: tunes with their rhythm too ([key, beats]), an instruction that comes after the hearing (late), no long list of names
i = s.index("function EarHearPick("); j = s.index("\n}\n", i) + 3
s = s[:i] + r"""const EAR_OWN_T = /^(ikey|d1|d2|tbroken|tbm|tq|dyad|any|sing|two|mid|tri)$/;   // p40: these pages say what to do themselves, so the question has one heading, not two
const earQT = (cx, q, title) => (cx && EAR_OWN_T.test((q && q.kind) || '') ? null : title);
const hpK = (x) => (Array.isArray(x) ? x[0] : x);
const hpEvents = (o) => { let at = 0; return o.map(x => { const b = Array.isArray(x) ? x[1] : 0.9, e = { at, keys: [hpK(x)], len: o.length > 1 ? b * 0.94 : 1.7 }; at += b; return e; }); };
const hpPlayTune = (o, bpm) => spPlay(hpEvents(o), bpm || 90);
const HP_WHITE = [-5, -3, -1, 0, 2, 4, 5, 7, 9, 11, 12, 14, 16], HP_C5 = [0, 2, 4, 5, 7];
// two other tunes for a tune: the same rhythm, one note moved to the next note of the scale, in two different places (never the first note)
const hpTuneOthers = (tune, scale) => { const keys = tune.map(hpK), cand = [];
  for (let j = 1; j < keys.length; j++) for (const d of [-1, 1]) { const s0 = scale.indexOf(keys[j]); if (s0 < 0 || s0 + d < 0 || s0 + d >= scale.length) continue; cand.push([j, tune.map((x, i) => (i !== j ? x : Array.isArray(x) ? [scale[s0 + d], x[1]] : scale[s0 + d]))]); }
  const mix = hpMix(cand), out = []; mix.forEach(c => { if (out.length < 2 && !out.some(y => y[0] === c[0])) out.push(c); }); mix.forEach(c => { if (out.length < 2 && !out.includes(c)) out.push(c); });
  return out.map(y => y[1]); };
function EarHearPick({ title, ask, late, play, opts, oi, show, bpm = 90, onResult }) {
  const T = useSpTimers();
  const [heard, setHeard] = useState(false), [pick1, setPick1] = useState(null), [res, setRes] = useState(null), [on, setOn] = useState(-1);
  const sound = (j) => { const ev = hpEvents(opts[j]), r = spPlay(ev, bpm), last = ev[ev.length - 1]; setOn(j); if (r) T.at(r.ms(last.at + last.len + 0.3), () => setOn(-1)); };
  const ask1 = () => { T.clear(); setOn(-1); setHeard(true); play(); };
  const hear = (j) => { if (!heard) return; T.clear(); sound(j); if (!res) setPick1(j); };
  const sure = () => { if (pick1 == null || res) return; const r = { ok: pick1 === oi }; setRes(r); if (onResult) onResult(r); if (!r.ok) T.at(700, () => sound(oi)); };
  const right = opts[oi].map(hpK), lit = {}, names = {};
  if (res) { (show || []).forEach(k => { lit[k] = 'pale'; names[k] = l4Let(k); }); right.forEach(k => { lit[k] = res.ok ? 'good' : 'cor'; names[k] = l4Let(k); }); }
  const span = (show || []).concat(right), lo = Math.min(-5, ...span), hi = Math.max(16, ...span), said = right.length <= 2 ? right.map(l4Let).join(t(', then ', ', 그다음 ')) : '';
  return <div className="try-box" style={actBox} data-hear-pick={res ? (res.ok ? 'ok' : 'no') : heard ? 'ask' : 'wait'} data-hp-right={oi}>
    <div style={{...actTitle,textAlign:'center'}}>{title}</div>
    {ask && (!late || heard) && <div style={{textAlign:'center',fontSize:16,fontWeight:900,color:BK.coral,margin:'2px 0 0'}}>{ask}</div>}
    <div style={{textAlign:'center',margin:'10px 0'}}><button type="button" data-hp-play className={heard ? 'ghost-btn' : 'primary-btn'} style={{...lwBtn,width:'auto',minWidth:160,minHeight:50,fontSize:16}} onClick={ask1}>{heard ? t('▶ Again', '▶ 다시 듣기') : t('▶ Play', '▶ 듣기')}</button></div>
    {heard && <div style={{display:'grid',gridTemplateColumns:'repeat(' + opts.length + ',minmax(0,1fr))',gap:8}}>{opts.map((o, j) => { const isR = res && j === oi, isW = res && !res.ok && j === pick1, sel = !res && j === pick1;
      return <button key={j} type="button" data-hp-opt={j} data-hp-on={on === j ? '1' : '0'} onClick={() => hear(j)} className="choice-btn"
        style={{padding:'14px 4px',fontSize:18,fontWeight:900,borderWidth:2,borderColor:isR ? BK.green : isW ? BK.coral : sel ? 'var(--navy)' : undefined,background:isR ? '#e3f1ec' : sel ? '#ebebf4' : undefined}}>{'♪ ' + (j + 1) + (isR ? ' ✓' : isW ? ' ✗' : '')}</button>; })}</div>}
    {heard && !res && <button type="button" className="primary-btn" data-hp-sure disabled={pick1 == null} style={{width:'100%',minHeight:50,marginTop:10}} onClick={sure}>{t('This one', '이 소리예요')}</button>}
    {heard && <div style={{marginTop:8}}>{lwMsg(res ? (res.ok ? (said ? t('Yes: ' + said + '.', '맞아요: ' + said + '.') : t('Yes!', '맞아요!')) : t('Not right: it was ♪ ' + (oi + 1) + (said ? ', ' + said : '') + '.', '이번엔 아니에요: ♪ ' + (oi + 1) + (said ? ', ' + said : '') + '였어요.'))
      : pick1 == null ? t('Sing it. Then tap ♪ 1, 2, 3 to hear each.', '불러 봐요. 그다음 ♪ 1, 2, 3을 눌러 들어요.') : '', res ? (res.ok ? BK.green : BK.coral) : undefined)}</div>}
    {res && <div style={{marginTop:8}}><SpKb lo={lo} hi={hi} W={24} H={64} lit={lit} names={names} label={t('Where it is on the keys', '건반에서는 여기')}/></div>}
  </div>;
}
// ─── The rhythm heard, among three, as notation (her 23 Dec 23:20 "1,2,3ok": the tests too are listen-and-choose). The child claps it
// with their own hands, then chooses. With `metre`, "two or three" is asked first, by ear, before the notation shows the time.
const whichPool = (N, it, a) => { const sig = (i) => clapBarsOf(it(i)).map(clapBarKey).join('|'), m = it(a)[0][1], seen = { [sig(a)]: 1 }, same = [];
  shuffle(Array.from({ length: N }, (_, j) => j)).forEach(j => { const sj = sig(j); if (same.length < 2 && it(j)[0][1] === m && !seen[sj]) { seen[sj] = 1; same.push(j); } }); return shuffle([a].concat(same)); };
function EarWhichCore({ title, play, opts, oi, draw, metre, onResult }) {
  const [heard, setHeard] = useState(false), [m, setM] = useState(null), [pick1, setPick1] = useState(null);
  const done = pick1 != null, mOk = metre == null || m === metre, ok = done && pick1 === oi && mOk, showOpts = heard && (metre == null || m != null);
  const choose = (j) => { if (done) return; stopClicks(); setPick1(j); if (onResult) onResult({ ok: j === oi && mOk, clap: j === oi, metre: mOk }); };
  return <div className="try-box" style={actBox} data-which-pad={done ? (ok ? 'ok' : 'no') : heard ? 'ask' : 'wait'} data-wp-right={oi} data-wp-metre={metre == null ? '' : metre}>
    <div style={{...actTitle,textAlign:'center'}}>{title}</div>
    <div style={{textAlign:'center',margin:'10px 0'}}><button type="button" data-wp-play className={heard ? 'ghost-btn' : 'primary-btn'} style={{...lwBtn,width:'auto',minWidth:160,minHeight:50,fontSize:16}} onClick={() => { setHeard(true); play(); }}>{heard ? t('▶ Again', '▶ 다시 듣기') : t('▶ Play', '▶ 듣기')}</button></div>
    {heard && metre != null && <div data-wp-metre-ask="" style={{margin:'0 0 12px'}}>
      <div style={{textAlign:'center',fontSize:15,fontWeight:900,color:'var(--navy)',margin:'0 0 6px'}}>{t('Two or three beats in a bar?', '한 마디에 두 박? 세 박?')}</div>
      <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:8}}>{[2, 3].map(c => <button key={c} type="button" data-wp-m={c} disabled={m != null} className={'choice-btn' + (m == null ? '' : c === metre ? ' good' : m === c ? ' bad' : '')} style={{padding:'11px 4px',fontSize:16,fontWeight:900}} onClick={() => setM(c)}>{c === 2 ? t('Two', '두 박') : t('Three', '세 박')}</button>)}</div></div>}
    {showOpts && <div>
      <div style={{textAlign:'center',fontSize:15,fontWeight:900,color:'var(--navy)',margin:'0 0 6px'}}>{t('Clap it back. Which rhythm was it?', '따라 쳐 봐요. 어떤 리듬이었나요?')}</div>
      <div style={{display:'grid',gap:8}}>{opts.map((o, j) => <button key={j} type="button" data-wp-opt={j} disabled={done} className={'choice-btn' + (!done ? '' : j === oi ? ' good' : pick1 === j ? ' bad' : '')} style={{padding:'6px 4px'}} onClick={() => choose(j)}><div style={{width:'100%',minWidth:0}}>{draw(o)}</div></button>)}</div></div>}
    {done && <div style={{marginTop:8}}>{lwMsg(ok ? t('Yes!', '맞아요!') : !mOk && pick1 === oi ? t('The rhythm, yes. The beats: ' + (metre === 2 ? 'two' : 'three') + ' in a bar.', '리듬은 맞아요. 박은 한 마디에 ' + (metre === 2 ? '두 박' : '세 박') + '.') : t('Not right: the green one was played.', '이번엔 아니에요: 초록색이 들은 리듬이에요.'), ok ? BK.green : BK.coral)}</div>}
  </div>;
}
function EarWhichPad({ title, n, it, i, bpm, metre, playO, onResult }) {
  const [pool] = useState(() => whichPool(n, it, i));
  return <EarWhichCore title={title} play={() => { stopClicks(); rqRunS(it(i), { bpm, ...(playO || {}) }); }} opts={pool} oi={pool.indexOf(i)} draw={(j) => rqStaffEl(it(j), { counts: false, hearts: false })} metre={metre ? it(i)[0][1] : null} onResult={onResult}/>;
}
function EarWhichCells({ cells, onResult }) {
  const [opts] = useState(() => { const key = (c) => c.join(' '), seen = { [key(cells)]: 1 }, others = []; hpMix(LS_ECHO_X).forEach(c => { if (others.length < 2 && !seen[key(c)]) { seen[key(c)] = 1; others.push(c); } }); return hpMix([cells].concat(others)); });
  const half = cells.length / 2;
  return <EarWhichCore title={t('Echo the rhythm', '리듬 메아리')} play={() => { stopClicks(); lsCallRun(cells); }} opts={opts} oi={opts.indexOf(cells)} onResult={onResult}
    draw={(c) => <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:6}}>{[lsBarCard(c.slice(0, half)), lsBarCard(c.slice(half))].map((bc, b) => <RhythmCard key={b} card={bc} compact/>)}</div>}/>;
}
""" + s[j:]

# ───────────────────────── 2. the pads: in the ear ladders, the grade pages, the mock exams and the ear check they ask by choosing ─────────────────────────
# clap it back (Grades 1-5)
after_line("function LwClapPad({ onResult, fixed }) {", "  const C = useClapPad({ items, bpm: LW_CLAP_BPM",
    CX + "  if (cx && fixed != null) return <EarWhichPad title={t('Clap it back', '따라 치기')} n={LW_CLAP_X.length} it={(j) => LW_CLAP_X[j]} i={i} bpm={LW_CLAP_BPM} onResult={onResult}/>;\n")
after_line("function L2ClapPad({ onResult, fixed, askMetre = true }) {", "  const say = (m) => { if (!res || met) return;",
    CX + "  if (cx && fixed != null) return <EarWhichPad title={askMetre ? t('Clap it back: two or three?', '따라 치고, 두 박? 세 박?') : t('Clap it back', '따라 치기')} n={L2_CLAP_X.length} it={(j) => L2_CLAP_X[j]} i={i} bpm={L2_CLAP_BPM} metre={askMetre} onResult={onResult}/>;\n")
after_line("function L4ClapPad({ onResult, fixed, set = L4_CLAP, bpm = L4_CLAP_BPM, note = null }) {", "  const say = (m) => { if (!res || met) return;",
    CX + "  const LX = CLAP_X.get(set) || set;\n  if (cx && fixed != null) return <EarWhichPad title={t('Clap it back: two or three?', '따라 치고, 두 박? 세 박?')} n={LX.length} it={(j) => LX[j].items} i={i} bpm={bpm} metre playO={{ quiet: true, stress: true }} onResult={onResult}/>;\n")
# the Prelim echo
after_line("function LsEchoPad({ onResult, fixed }) {", "  const seeing = stage < 3 || show;",
    CX + "  if (cx && fixed) return <EarWhichCells cells={cells} onResult={onResult}/>;\n")
# sing it back: three notes, five or six notes
after_line("function LsSingPad({ onResult, len0 = 3, fixed }) {", "  const fs = lsFingers(fixed || LS_SING[len][ti]), ds = ",
    "  const cx = React.useContext(PbEarCx), [hp] = useState(() => { const tune = ds.map(hpSemi); return hpPick(tune, hpTuneOthers(tune, HP_C5)); });\n"
    "  if (cx && fixed) return <EarHearPick title={t('Sing it back', '따라 부르기')} play={() => hpPlayTune(hp.opts[hp.oi], 100)} opts={hp.opts} oi={hp.oi} bpm={100} onResult={(r) => onResult && onResult({ ok: r.ok, miss: r.ok ? 0 : 1 })}/>;\n")
# a tune with its rhythm (Grade 1)
after_line("function LwPhrasePad({ onResult, fixed }) {", "  const notes = ph.map(([d, b]) => [hpSemi(d), b]);",
    "  const cx = React.useContext(PbEarCx), [hp] = useState(() => hpPick(notes, hpTuneOthers(notes, HP_C5)));\n"
    "  if (cx && fixed != null) return <EarHearPick title={t('Sing it back', '따라 부르기')} play={() => hpPlayTune(hp.opts[hp.oi], 84)} opts={hp.opts} oi={hp.oi} bpm={84} onResult={(r) => onResult && onResult({ ok: r.ok, miss: r.ok ? 0 : 1 })}/>;\n")
# a longer tune (Grades 2-3)
after_line("function L2SingPad({ onResult, fixed }) {", "  const PH = L2_PH_X[i], cut = l2Half(PH),",
    "  const cx = React.useContext(PbEarCx), [hp] = useState(() => hpPick(PH, hpTuneOthers(PH, HP_WHITE)));\n"
    "  if (cx && fixed != null) return <EarHearPick title={t('Sing it back', '따라 부르기')} play={() => hpPlayTune(hp.opts[hp.oi], 80)} opts={hp.opts} oi={hp.oi} bpm={80} onResult={(r) => onResult && onResult({ ok: r.ok, miss: r.ok ? 0 : 1 })}/>;\n")
# two notes at once (Grades 2-3)
after_line("function L2DyadPad({ any = false, onResult, fixed }) {", "  const [a, b] = x.p, target = x.ask === 'hi' ? b : a;",
    "  const cx = React.useContext(PbEarCx), [hp] = useState(() => hpDyad([a, b], x.ask));\n"
    "  if (cx && fixed) return <EarHearPick title={any ? t('Any two notes', '어떤 두 음이든') : t('Two notes at once', '두 음을 함께')} ask={x.ask === 'hi' ? t('Sing the higher note ↑', '높은 음을 불러요 ↑') : t('Sing the lower note ↓', '낮은 음을 불러요 ↓')} late play={() => l2PlayDyad(a, b)} opts={hp.opts} oi={hp.oi} show={[a, b]} onResult={(r) => onResult && onResult({ ok: r.ok })}/>;\n")
# the home note (the mock's pad; the Grade 1 question uses it too, below)
after_line("function LwHomePad({ onResult, fixed }) {", "  const keys = lwKeysOf(x.pos, LW_HOME[x.i]), tonic = LW_TON[x.pos];",
    "  const cx = React.useContext(PbEarCx), [hp] = useState(() => hpPick([tonic], hpMix([2, 4, 7, -5, -3]).slice(0, 2).map(d => [tonic + d])));\n"
    "  if (cx && fixed) return <EarHearPick title={t('Hum the home note', '집 음을 흥얼거려요')} play={() => lwPlay(keys.map((k, j, a) => [k, j === a.length - 1 ? 2 : 1]), 100)} opts={hp.opts} oi={hp.oi} show={[tonic]} onResult={(r) => onResult && onResult({ ok: r.ok, tries: r.ok ? 0 : 1 })}/>;\n")
# two intervals (the Grade 4 test), three (Grade 5), four, six, with passing notes (Grades 6-8)
after_line("function L4TwoPad({ onResult, fixed, early = false, once = false, allow = 0 }) {", "  const part = x.pr.map(iv => x.ask === 'hi' ? iv[1] : iv[0]), done = got >= 2;",
    "  const cx = React.useContext(PbEarCx), [hp] = useState(() => hpLines(x.pr, x.ask));\n"
    "  if (cx && fixed) return <EarHearPick title={t('Two intervals', '음정 두 개')} ask={x.ask === 'hi' ? t('Sing the higher part ↑', '윗성부 ↑') : t('Sing the lower part ↓', '아랫성부 ↓')} late={!early} play={() => l4PlayTwo(x.pr)} opts={hp.opts} oi={hp.oi} show={x.pr.flat()} onResult={(r) => onResult && onResult({ ok: r.ok })}/>;\n")
after_line("function L5TwoPad({ onResult, fixed }) {", "  const part = x.pr.map(iv => x.ask === 'hi' ? iv[1] : iv[0]), N = part.length, done = got >= N;",
    "  const cx = React.useContext(PbEarCx), [hp] = useState(() => hpLines(x.pr, x.ask));\n"
    "  if (cx && fixed) return <EarHearPick title={t('Three intervals', '음정 세 개')} ask={x.ask === 'hi' ? t('Sing the higher part ↑', '윗성부 ↑') : t('Sing the lower part ↓', '아랫성부 ↓')} late play={() => l5PlayTwo(x.pr)} opts={hp.opts} oi={hp.oi} show={x.pr.flat()} onResult={(r) => onResult && onResult({ ok: r.ok })}/>;\n")
after_line("function PartsPad({ onResult, fixed, set, bpm = 60, rungs, title, note, tag = 'two', only = null }) {", "  const P = set[x.i], part = ptsPart(P, x.ask, rung).map(o => o.k),",
    "  const cx = React.useContext(PbEarCx), [hp] = useState(() => hpTwo(ptsPart(P, 'lo', ptsLen(P)).map(o => o.k), ptsPart(P, 'hi', ptsLen(P)).map(o => o.k), x.ask));\n"
    "  if (cx && fixed) return <EarHearPick title={title} ask={x.ask === 'hi' ? t('Sing the higher part ↑', '윗성부 ↑') : t('Sing the lower part ↓', '아랫성부 ↓')} late={!only} play={() => ptsPlay(P, ptsLen(P), bpm)} opts={hp.opts} oi={hp.oi} show={P.hi.concat(P.lo).map(p => p[0])} onResult={(r) => onResult && onResult({ ok: r.ok })}/>;\n")
# the triad: its middle note (Grade 4), its three notes up or down (Grade 5)
after_line("function L4MidPad({ onResult, fixed }) {", "  const n = l4Tri(x[0], x[1], x[2]), mid = n[1];",
    "  const cx = React.useContext(PbEarCx), [hp] = useState(() => hpTri(x, false));\n"
    "  if (cx && fixed) return <EarHearPick title={t('The triad', '3화음')} ask={t('Hum the middle note', '가운데 음을 흥얼거려요')} play={() => l4PlayTri(n)} opts={hp.opts} oi={hp.oi} show={n} onResult={(r) => onResult && onResult({ ok: r.ok })}/>;\n")
after_line("function L5TriPad({ onResult, fixed }) {", "  const n = l4Tri(x.tri[0], x.tri[1], x.tri[2]), seq = x.dir === 'up' ? n : n.slice().reverse(), done = got >= 3;",
    "  const cx = React.useContext(PbEarCx), [hp] = useState(() => { const way = (a) => (x.dir === 'up' ? a : a.slice().reverse()); return hpPick(seq, [way(l4Tri(x.tri[0], x.tri[1] === 'maj' ? 'min' : 'maj', x.tri[2])), way(l4Tri(x.tri[0], x.tri[1], (x.tri[2] + 1) % 3))]); });\n"
    "  if (cx && fixed) return <EarHearPick title={t('The triad', '3화음')} ask={x.dir === 'up' ? t('Sing its three notes, going up ↑', '세 음을 올라가며 불러요 ↑') : t('Sing its three notes, coming down ↓', '세 음을 내려오며 불러요 ↓')} late play={() => l4PlayTri(n)} opts={hp.opts} oi={hp.oi} show={n} onResult={(r) => onResult && onResult({ ok: r.ok })}/>;\n")
# "Find the note" (the ear-prep question) and "the home note" (the Grade 1 question)
after_line("function LsQuestion({ q, given, locked, onAnswer, pixel }) {", "  const [lit, setLit] = useState(-1);",
    "  const cx = React.useContext(PbEarCx), hpF = useMemo(() => (q.kind === 'find' ? hpPick([hpSemi(q.answer)], hpNear(hpSemi(q.answer))) : null), [q.uid]);\n")
after_line("function LsQuestion({ q, given, locked, onAnswer, pixel }) {", "  const btnPad = pixel ? '14px 4px' : '12px 4px', fs = pixel ? 10 : 16;",
    "  if (q.kind === 'find' && cx && hpF) return <div data-lsq=\"find\"><EarHearPick key={q.uid} title={t('Which note was it?', '어느 음이었을까요?')} play={() => { clear(); spPlay([{ at: 0, keys: [hpSemi(q.answer)], len: 2 }], 84); }} opts={hpF.opts} oi={hpF.oi} onResult={(r) => pick1(r.ok ? q.answer : -1)}/></div>;\n")
rep("""function LwQuestion({ q, given, locked, onAnswer, pixel }) {
  const T = useSpTimers(), done = !!given;""", """function LwQuestion({ q, given, locked, onAnswer, pixel }) {
  const T = useSpTimers(), done = !!given, cx = React.useContext(PbEarCx);""")
rep("""  let title, body;
  if (q.kind === 'home') { title = t('Hum the home note, then tap it.'""", """  if (q.kind === 'home' && cx) return <div data-lwq="home"><LwHomePad key={q.uid} fixed={{ pos: q.pos, i: q.i }} onResult={(r) => pickIt(r.ok ? q.answer : (q.answer + 1) % 12)}/></div>;
  let title, body;
  if (q.kind === 'home') { title = t('Hum the home note, then tap it.'""")
# the mock exams ask the same way
rep("""<div key={k}>{auralPad(cur.id, fx[k], (r) => {""", """<div key={k}><PbEarCx.Provider value={1}>{auralPad(cur.id, fx[k], (r) => {""")
rep("""y[k] = ok; return y; }); })}</div>""", """y[k] = ok; return y; }); })}</PbEarCx.Provider></div>""")
# these pages show their own result
rep("""|ikey|d1|d2|tbroken|tbm|tq)$/.test(q.kind || '')) return null;""", """|ikey|d1|d2|tbroken|tbm|tq|xsing|sing|dyad|any|two|mid|tri)$/.test(q.kind || '')) return null;""")

# ───────────────────────── 3. the ladders: a step that is now the same as a test goes ─────────────────────────
rep("""    steps: [['ear-prep', 2], ['listen-sing', 12, 'Prelim'], ['listen-write', 2], ['listen-write', 4, 'Grade 1'], ['listen-write', 12], ['listen-23', 2, 'Grade 2'], ['listen-3', 4, 'Grade 3'], ['listen-4', 16], ['listen-4', 15, 'Grade 4'], ['listen-write', 15], ['listen-5', 4, 'Grade 5']] },""",
    """    steps: [['ear-prep', 2], ['listen-sing', 12, 'Prelim'], ['listen-write', 4, 'Grade 1'], ['listen-23', 2, 'Grade 2'], ['listen-3', 4, 'Grade 3'], ['listen-4', 15, 'Grade 4'], ['listen-5', 4, 'Grade 5']] },""")
rep("""['listen-23', 1, 'Grade 2'], ['listen-3', 1, 'Grade 3'], ['listen-4', 31], ['listen-4', 32], ['listen-4', 33],""", """['listen-23', 1, 'Grade 2'], ['listen-3', 1, 'Grade 3'], ['listen-4', 33],""")
drop_line("  { n: 16, t: 'clap', kind: 'cwhich'")
drop_line("  { n: 31, t: 'two', kind: 'd1', ask: 'hi'")
drop_line("  { n: 32, t: 'two', kind: 'd1', ask: 'lo'")
rep("""const EAR_STEP_NAME = { 'listen-3:3': ['Two or three beats in a bar?', '한 마디에 두 박? 세 박?'] };""",
    """const EAR_STEP_NAME = { 'listen-3:3': ['Two or three beats in a bar?', '한 마디에 두 박? 세 박?'], 'listen-sing:13': ['Sing three notes back', '세 음 따라 부르기'], 'listen-sing:14': ['Sing five or six notes back', '다섯~여섯 음 따라 부르기'],
  'listen-write:11': ['Sing a tune back with its rhythm', '리듬까지 따라 부르기'], 'listen-23:3': ['Sing a longer tune back', '더 긴 선율 따라 부르기'], 'listen-3:5': ['Sing a longer tune back', '더 긴 선율 따라 부르기'],
  'ear-prep:5': ['Which note was it?', '어느 음이었을까요?'], 'listen-write:1': ['Which note is home?', '어느 음이 집일까요?'], 'listen-4:15': ['Clap it back, then two or three', '따라 치고, 두 박? 세 박?'] };""")
rep("""const earDoes = (q) => /^(xbeat|xecho|clap|clap2|cbeat|cstrong|cshort|tapstrong|find|home|xsing|sing|mem|dyad|any|two|mid|tri|write)$/.test((q && q.lv && q.lv.kind) || '');""",
    """const earDoes = (q) => /^(xbeat|mem|write)$/.test((q && q.lv && q.lv.kind) || '');   // p40: only the beat test (a tap) and the Grade 7-8 memory tests (played from memory)""")

# ───────────────────────── 4. the home's three (her "3") ─────────────────────────
# a grade tapped is remembered as the exam grade; the ring marks that grade only (it used to mark the ear check's suggestion too)
rep("""onClick={() => onGrade(g)}""", """onClick={() => { try { localStorage.setItem(EXAM_KEY, g); } catch (e) {} onGrade(g); }}""")
rep("""border:'1.5px solid ' + (mine || sug ? 'var(--coral)' : 'var(--navy-line)')""", """border:(mine ? '2px' : '1.5px') + ' solid ' + (mine ? 'var(--coral)' : 'var(--navy-line)')""")
rep("""title={mine ? t('My exam', '내 시험') : sug ? t('Suggested', '추천') : earGradeName(g)}""", """data-mine={mine ? '1' : '0'} title={mine ? t('My exam', '내 시험') : earGradeName(g)}""")
# the numbers: the tests are among the steps; figures of one height
rep("""[[nSteps, t('small steps', '작은 단계')], [nTests, t('exam tests, Prelim to Grade 8', '시험 문항, 프렐림~8급')], [EAR_GRADES.length, t('mock exams', '모의시험')]]""",
    """[[nSteps, t('steps', '단계')], [nTests, t('of them are exam tests', '그중 시험 문항')], [EAR_GRADES.length, t('mock exams', '모의시험')]]""")
rep("""fontSize:27,fontWeight:900,color:'var(--navy)',lineHeight:1}}>{n0}</div>""", """fontSize:27,fontWeight:900,color:'var(--navy)',lineHeight:1,fontVariantNumeric:'lining-nums',fontFeatureSettings:'"lnum" 1'}}>{n0}</div>""")

# ───────────────────────── 5. one heading a page (her "아주 단순하게"): where the page says what to do itself, the question's own line goes ─────────────────────────
def own_title(start, old, new):
    def fn(b):
        if b.count(old) != 1:
            raise SystemExit('p40: in %r, %r found %d times' % (start[:40], old[:40], b.count(old)))
        j = b.index('\n') + 1
        return b[:j] + CX + b[j:].replace(old, new)
    infunc(start, '\n}\n', fn)
for f in ['L2Question', 'L4Question', 'L5Question', 'L6Question', 'L7Question', 'L8Question']:
    own_title('function %s({ q, given, locked, onAnswer, pixel }) {' % f, '>{title}</p>', '>{earQT(cx, q, title)}</p>')
own_title('function L4StepQ({ q, given, locked, onAnswer, pixel }) {', '{title && <p style=', '{earQT(cx, q, title) && <p style=')
rep("""<EarHearPick key={q.uid} title={t('The keynote', '으뜸음')} play={""", """<EarHearPick key={q.uid} title={t('The keynote', '으뜸음')} ask={t('Sing it back', '따라 불러요')} play={""")
rep("""ask={q.kind === 'tbm' ? t('The bottom, then the middle', '맨 아래, 그다음 가운데') : t('The middle note', '가운데 음')}""",
    """ask={q.kind === 'tbm' ? t('Hum the bottom note, then the middle', '맨 아래 음, 그다음 가운데 음을 흥얼거려요') : t('Hum the middle note', '가운데 음을 흥얼거려요')}""")
# the mock exam: the page's own result is the result (no second line under it)
rep("""  const [q, setQ] = useState(() => C && C.generate(lv, null)), [given, setGiven] = useState(null);
  if (!C || !q) return null;
  const Q = C.Question;""", """  const [q, setQ] = useState(() => C && C.generate(lv, null)), [given, setGiven] = useState(null), cx = React.useContext(PbEarCx);
  if (!C || !q) return null;
  const Q = C.Question, own = cx && /^(dyad|any|sing|two|mid|tri|clap|clap2)$/.test(q.kind || '');""")
rep("""    {given && <div style={{marginTop:8}}>{lwMsg(given.ok ? t('Right ✓', '맞아요 ✓')""", """    {given && !own && <div style={{marginTop:8}}>{lwMsg(given.ok ? t('Right ✓', '맞아요 ✓')""")

open(P, 'w', encoding='utf-8').write(s)
print('p40 ok: %d -> %d chars' % (n0, len(s)))
