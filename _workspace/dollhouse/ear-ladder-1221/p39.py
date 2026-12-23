#!/usr/bin/env python3
# p39: her 23 Dec 21:21-21:38, ear training made simple (part 1).
#   "탭치는 곳 마이턴이랑 탭치는곳을 따로할 이유가있나"      the tap pad itself is My turn
#   "10개너무 많은거 같기도 해 각각"                         a round is 5 questions (4 right: next step)
#   "2,4번이 겹치는거 아닌가", "56도 그렇고"                 one step per idea in Beat and metre
#   "탭하는건 ... 보기처럼 되어있는거 위주로"                small steps are listen-and-choose; taps only where the test is a tap
#   "기준음이 되는게 들려줘야 찾지", "듣고 선택하는쪽"       notes are chosen by ear (three sounds), not found on the keys
#   "문제가 랜덤으로 ... 매일 연습한다고"                    a question does not come back until the others were asked
#   "아주단순하게 헷갈일 없게 전체적으로"
# Usage: python3 p39.py drills.src.html      (then tools/precompile.js)
import re, sys
P = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(P, encoding='utf-8').read()
n0 = len(s)

def rep(old, new, count=1):
    global s
    c = s.count(old)
    if c != count:
        raise SystemExit('p39: expected %d of %r, found %d' % (count, old[:90], c))
    s = s.replace(old, new)

def between(a, b, new):
    """replace the text from the one place a starts up to (not including) the next b after it"""
    global s
    if s.count(a) != 1:
        raise SystemExit('p39: anchor %r found %d times' % (a[:80], s.count(a)))
    i = s.index(a); j = s.index(b, i + len(a))
    s = s[:i] + new + s[j:]

# ───────────────────────── 1. rounds of five, fresh questions (DrillEngine) ─────────────────────────
rep("const LESSON_TOTAL = 10;\n", r"""// ─── Ear training's rounds (her 23 Dec 21:21 "10개너무 많은거 같기도 해 각각"; 21:32 "문제가 랜덤으로 ... 한 학생이 매일
// 연습한다고 생각해봐"). Inside the ear ladders a round is 5 questions; 4 right and the next step is ready. The record keeps
// its 0-10 scale (4 of 5 is saved as 8), so rounds of ten and of five, old records and every device agree. A question does
// not come back until the others of its step have been asked (the last 200 of a step are kept on the device); a step with
// fewer than 8 different questions is left to plain chance, or its answers could be told from the order.
const PbEarCx = React.createContext(null);
const EAR_ROUND = 5, EAR_SEEN_KEY = 'pb_ear_seen_v1', EAR_SEEN_MAX = 200;
const earOf5 = (b) => Math.floor((b || 0) * EAR_ROUND / 10);
function earSig(q) {
  try { const str = JSON.stringify(q, (k, v) => (k === 'uid' || k === 'key' || k === 'opts' || k === 'oi' || k === 'pool' || k === 'choices' || typeof v === 'function' ? undefined : v));
    let h = 5381; for (let i = 0; i < str.length; i++) h = ((h << 5) + h + str.charCodeAt(i)) | 0; return (h >>> 0).toString(36); } catch (e) { return null; }
}
function earFreshQ(drill, lv, prev) {
  const first = drill.generate(lv, prev);
  let all = {}; try { all = JSON.parse(localStorage.getItem(EAR_SEEN_KEY)) || {}; } catch (e) { return first; }
  const k = drill.id + '|' + lv.n; if (all[k] === 0) return first;
  let seen = Array.isArray(all[k]) ? all[k] : [], q = first, sg = earSig(q); if (!sg) return first;
  const draw = () => { let g = 0; while (seen.includes(sg) && g++ < 40) { q = drill.generate(lv, prev); sg = earSig(q); } };
  draw();
  if (seen.includes(sg)) {   // every draw was an old one: the step has been through its questions
    if (seen.length < 8) { all[k] = 0; try { localStorage.setItem(EAR_SEEN_KEY, JSON.stringify(all)); } catch (e) {} return first; }
    seen = seen.slice(-Math.floor(seen.length / 2)); q = first; sg = earSig(first); draw();
  }
  all[k] = seen.filter(x => x !== sg).concat([sg]).slice(-EAR_SEEN_MAX);
  try { localStorage.setItem(EAR_SEEN_KEY, JSON.stringify(all)); } catch (e) {}
  return q;
}
const LESSON_TOTAL = 10;
""")
rep("""  const isGame = mode === 'game';
  const [phase, setPhase] = useState(isGame ? 'title' : 'ask'); // title | ask | feedback | over
  const [q, setQ] = useState(() => drill.generate(lv, null));""",
"""  const isGame = mode === 'game';
  const earCx = React.useContext(PbEarCx), ear = !!earCx && !isGame, TOTAL = ear ? EAR_ROUND : LESSON_TOTAL;
  const gen = (prev) => (ear ? earFreshQ(drill, lv, prev) : drill.generate(lv, prev));
  const [phase, setPhase] = useState(isGame ? 'title' : 'ask'); // title | ask | feedback | over
  const [q, setQ] = useState(() => gen(null));""")
rep("""    setQ(drill.generate(lv, null)); setGiven(null); setAsked(0); setCorrect(0); setScore(0);""",
    """    setQ(gen(null)); setGiven(null); setAsked(0); setCorrect(0); setScore(0);""")
rep("""    if (!isGame && s.asked >= LESSON_TOTAL) return finish(s.correct, s.correct, s.asked);
    if (isGame && s.lives <= 0) return finish(s.score, s.correct, s.asked);
    setQ(prev => drill.generate(lv, prev));""",
"""    if (!isGame && s.asked >= TOTAL) return finish(ear ? Math.round(10 * s.correct / TOTAL) : s.correct, s.correct, s.asked);
    if (isGame && s.lives <= 0) return finish(s.score, s.correct, s.asked);
    if (ear) setQ(gen(q)); else setQ(prev => drill.generate(lv, prev));""")
rep("""t('Best on this device: ', '이 기기 최고 기록: ') + result.best + ' / ' + LESSON_TOTAL}""",
    """t('Best on this device: ', '이 기기 최고 기록: ') + (ear ? earOf5(result.best) : result.best) + ' / ' + TOTAL}""")
rep("""<span>{t('Question ', '문제 ')}{Math.min(asked + (phase === 'ask' ? 1 : 0), LESSON_TOTAL)} / {LESSON_TOTAL}</span>""",
    """<span>{t('Question ', '문제 ')}{Math.min(asked + (phase === 'ask' ? 1 : 0), TOTAL)} / {TOTAL}</span>""")


def infunc(start, end, fn):
    """apply fn to the text from the one place `start` begins up to the next `end`"""
    global s
    if s.count(start) != 1:
        raise SystemExit('p39: anchor %r found %d times' % (start[:80], s.count(start)))
    i = s.index(start); j = s.index(end, i + len(start))
    s = s[:i] + fn(s[i:j]) + s[j:]

def sub1(text, old, new, count=1):
    c = text.count(old)
    if c != count:
        raise SystemExit('p39: in block, expected %d of %r, found %d' % (count, old[:90], c))
    return text.replace(old, new)

# ───────────────────────── 2. the ear ladders run their steps inside the ear context ─────────────────────────
infunc("function EarLean({ children }) {", "\n}\n", lambda b: sub1(b, "    {children}\n  </div>;", "    <PbEarCx.Provider value={1}>{children}</PbEarCx.Provider>\n  </div>;"))
rep("""          <ConceptView key={s.n} concept={conc} tab="drill" level={s.n} mode="lesson" locked={true} drillOnly={true} onChange={() => {}}/>
        </div>}""", """          <PbEarCx.Provider value={1}><ConceptView key={s.n} concept={conc} tab="drill" level={s.n} mode="lesson" locked={true} drillOnly={true} onChange={() => {}}/></PbEarCx.Provider>
        </div>}""")

# ───────────────────────── 3. "8 of 10" -> "4 of 5" where the ladders speak ─────────────────────────
rep("""{t('Small steps up to the exam. Get 8 of 10 right and the next step is ready. You can open any step at any time.', '시험까지 작은 단계로 올라가요. 열 문제 중 8개를 맞히면 다음 단계로 가요. 어느 단계든 언제나 열 수 있어요.')}""",
    """{t('Five questions a step. Get 4 right and the next step is ready.', '한 단계에 다섯 문제. 4개를 맞히면 다음 단계로 가요.')}""")
rep("""{t('Small steps, easy to hard. Get 8 of 10 right and the next step is ready. You can open any step at any time.', '쉬운 것부터 어려운 것까지 작은 단계로 가요. 10개 중 8개를 맞히면 다음 단계로 가요. 어느 단계든 언제나 열 수 있어요.')}""",
    """{t('Five questions a step. Get 4 right and the next step is ready.', '한 단계에 다섯 문제. 4개를 맞히면 다음 단계로 가요.')}""")
rep("""{b != null ? b + '/10' : ''}""", """{b != null ? earOf5(b) + '/5' : ''}""", 2)
rep("""t(b + ' of 10: ready for step ' + (j + 2) + '.', '10개 중 ' + b + '개: ' + (j + 2) + '단계로 갈 수 있어요.')""",
    """t(earOf5(b) + ' of 5: ready for step ' + (j + 2) + '.', '5개 중 ' + earOf5(b) + '개: ' + (j + 2) + '단계로 갈 수 있어요.')""", 2)
rep("""t(b + ' of 10: this test is ready.', '10개 중 ' + b + '개: 이 시험은 준비됐어요.')""",
    """t(earOf5(b) + ' of 5: this test is ready.', '5개 중 ' + earOf5(b) + '개: 이 시험은 준비됐어요.')""")
rep("""{t('A test is ready at 8 of 10.', '10개 중 8개면 준비된 거예요.')}""", """{t('A test is ready at 4 of 5.', '5개 중 4개면 준비된 거예요.')}""")
rep("""lastB + '/10'""", """earOf5(lastB) + '/5'""", 2)

# ───────────────────────── 4. the tap pad is My turn ─────────────────────────
between("function PbBigPad({ big, small, live, hot, tone, press, onTap, onRelease, flash }) {", "function L4BeatPad(", r"""// her 23 Dec 21:21 "마이턴이랑 탭치는곳을 따로할 이유가있나": the pad is the button. Ready: tap it to start (My turn / Again, as a
// pill on the pad); count-in; then the same pad takes the taps. ▶ Listen stays its own button under it. A tap that was begun
// while the turn was on, or within 0.45 s of its end, never starts the next turn. Again is offered after a turn that was not right.
const padCta = (res) => (res ? t('Again', '다시 치기') : t('My turn', '내 차례'));
function PbBigPad({ big, small, live, hot, tone, press, cta, goAttr, onTap, onRelease, flash }) {
  const off = useRef(0), was = useRef(false), held = useRef(false);
  if (was.current && !live) off.current = Date.now();
  was.current = !!live;
  useEffect(() => { if (!live) return;
    const k = (e) => { if ((e.code === 'Space' || e.key === ' ') && !e.repeat) { e.preventDefault(); held.current = true; onTap(); } };
    const u = (e) => { if ((e.code === 'Space' || e.key === ' ') && onRelease) onRelease(); };
    window.addEventListener('keydown', k); window.addEventListener('keyup', u); return () => { window.removeEventListener('keydown', k); window.removeEventListener('keyup', u); }; }, [live, onTap, onRelease]);
  const up = () => { if (onRelease) onRelease(); }, go = !!press && !live;
  const fg = hot ? '#fff' : tone === 'ok' ? BK.green : tone === 'no' ? BK.coral : BK.ink, long = String(big || '').length > 7;
  return <button type="button" data-pl-pad data-big-pad={live ? 'tap' : go ? 'press' : 'wait'}
    onPointerDown={(e) => { held.current = !!live; if (live) { e.preventDefault(); onTap(); } }} onPointerUp={up} onPointerLeave={up} onPointerCancel={up}
    onClick={() => { if (held.current) { held.current = false; return; } if (go && Date.now() - off.current > 450) press(); }}
    style={{position:'relative',display:'flex',flexDirection:'column',alignItems:'center',justifyContent:'center',gap:4,width:'100%',minHeight:132,margin:'10px 0 0',padding:'10px 44px',boxSizing:'border-box',borderRadius:18,
      border:'2.5px solid ' + (hot ? BK.coral : go || live ? BK.ink : BK.line),background:hot ? BK.coral : '#fff',color:fg,touchAction:'manipulation',cursor:go || live ? 'pointer' : 'default',userSelect:'none',font:'inherit'}}>
    <span style={{fontSize:long ? 24 : 46,fontWeight:900,lineHeight:1.1}}>{big}</span>
    {small && <span style={{fontSize:14,fontWeight:800,color:hot ? '#fff' : BK.muted}}>{small}</span>}
    {go && cta && <span data-pad-go="" {...(goAttr || {})} style={{marginTop:6,padding:'9px 26px',borderRadius:999,background:BK.ink,color:'#fff',fontSize:16,fontWeight:900,lineHeight:1.2}}>{cta}</span>}
    {flash && <span data-flash={flash} style={{position:'absolute',right:16,top:10,fontSize:34,fontWeight:900,color:hot ? '#fff' : flash === 'ok' ? BK.green : BK.coral}}>{flash === 'ok' ? '✓' : '✗'}</span>}
  </button>;
}
""")
# the rows under the pads: ▶ Listen alone (six pads), My turn / Again on the pad
row = re.compile(r"<div style=\{\{display:'grid',gridTemplateColumns:'1fr 1fr',gap:10,marginTop:12\}\}>(\s*<button type=\"button\" data-(?:clap|beat|pm)-listen [^\n]*</button>)\s*<button type=\"button\" data-(?:clap|beat|pm)-go [^\n]*</button>(\s*)</div>")
s, k = row.subn(lambda m: "<div style={{marginTop:12}}>" + m.group(1) + m.group(2) + "</div>", s)
if k != 6: raise SystemExit('p39: Listen rows, expected 6, found %d' % k)
# Echo the rhythm
rep("""        : heard || stage === 1 ? { big: '👏', small: t('Ready? Press 👏 My turn', '준비되면 👏 내가 치기') } : { big: '♪', small: t('Press ▶ Listen first', '먼저 ▶ 들어 보기') })} onTap={tap} flash={phase === 'echo' ? fb : null}/>""",
    """        : heard || stage === 1 ? { big: '👏', small: '' } : { big: '♪', small: t('Press ▶ Listen first', '먼저 ▶ 들어 보기') })} press={busy || (res && res.ok) || (stage > 1 && !heard) ? null : myTurn} cta={padCta(res)} goAttr={{ 'data-clap-go': '' }} onTap={tap} flash={phase === 'echo' ? fb : null}/>""")
# the clap-back pads (Grades 1-5)
rep("""    : heard ? { big: '👏', small: t('Ready? Press 👏 My turn', '준비되면 👏 내가 치기') }
    : { big: '♪', small: t('Press ▶ Listen first', '먼저 ▶ 들어 보기') };
  const padEl = <PbBigPad {...pad} onTap={tap} onRelease={lwHoldOff} flash={phase === 'tap' ? live.fb : null}/>;""",
    """    : heard ? { big: '👏', small: '' }
    : { big: '♪', small: t('Press ▶ Listen first', '먼저 ▶ 들어 보기') };
  const padEl = <PbBigPad {...pad} press={busy || !heard || (res && res.ok) ? null : go} cta={padCta(res)} goAttr={{ 'data-clap-go': '' }} onTap={tap} onRelease={lwHoldOff} flash={phase === 'tap' ? live.fb : null}/>;""")
# the beat pads
rep("""    <PbBigPad {...pad} onTap={tap} onRelease={lwHoldOff} flash={phase === 'play' ? live.fb : null}/>""",
    """    <PbBigPad {...pad} press={busy || (res && res.ok) ? null : go} cta={padCta(res)} goAttr={{ 'data-beat-go': '' }} onTap={tap} onRelease={lwHoldOff} flash={phase === 'play' ? live.fb : null}/>""")
BEAT = """    <PbBigPad {...pad} onTap={tap} onRelease={() => {}} flash={phase === 'play' ? live.fb : null}/>"""
BEAT2 = """    <PbBigPad {...pad} press={busy || (res && res.ok) ? null : go} cta={padCta(res)} goAttr={{ 'data-beat-go': '' }} onTap={tap} onRelease={() => {}} flash={phase === 'play' ? live.fb : null}/>"""
infunc("function EarBeatKeep({ m = 2, sp = 'moderate', onResult }) {", "\nfunction EarXQ(", lambda b: sub1(b, BEAT, BEAT2))
infunc("function TsStrongBig({ top, onAnswer, done }) {", "\nfunction TsQuestion(", lambda b: sub1(b, BEAT, BEAT2))
# Play with the music
def pm(b):
    b = sub1(b, BEAT, """    <PbBigPad {...pad} press={busy || phase === 'home' ? null : go} cta={res ? t('Play again', '다시 연주') : t('Play', '연주하기')} goAttr={{ 'data-pm-go': '' }} onTap={tap} onRelease={() => {}} flash={phase === 'play' ? live.fb : null}/>""")
    return sub1(b, """    : { big: '👏', small: t('Press 👏 Play: your taps play the tune', '👏 연주하기: 내가 치면 선율이 나와요') };""", """    : { big: '👏', small: t('Your taps play the tune', '내가 치면 선율이 나와요') };""")
infunc("function PlayMusic() {", "\nconst EAR_LEAN_CSS", pm)
# Rhythm reading
def rr(b):
    b = sub1(b, BEAT, """    <PbBigPad {...pad} press={busy || (res && (res.ok || roundOver)) ? null : go} cta={padCta(res)} goAttr={{ 'data-rr-go': '' }} onTap={tap} onRelease={() => {}} flash={phase === 'play' ? live.fb : null}/>""")
    b = sub1(b, """    : { big: '👏', small: t('Read it, then press 👏 My turn', '읽어 보고 👏 내가 치기') };""", """    : { big: '👏', small: t('Read it first', '먼저 읽어 봐요') };""")
    return sub1(b, """    <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:10,marginTop:12}}>
      <button type="button" data-rr-listen className="ghost-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={listen}>{t('▶ Listen', '▶ 들어 보기')}</button>
      {res ? <button type="button" data-rr-next className="primary-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={res.ok || roundOver ? next : go}>{roundOver ? t('New round ›', '새 라운드 ›') : res.ok ? t('Next rhythm ›', '다음 리듬 ›') : t('👏 Again', '👏 다시 치기')}</button>
        : <button type="button" data-rr-go className="primary-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={go}>{t('👏 My turn', '👏 내가 치기')}</button>}
    </div>""", """    <div style={{display:'grid',gridTemplateColumns:res && (res.ok || roundOver) ? '1fr 1fr' : '1fr',gap:10,marginTop:12}}>
      <button type="button" data-rr-listen className="ghost-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={listen}>{t('▶ Listen', '▶ 들어 보기')}</button>
      {res && (res.ok || roundOver) && <button type="button" data-rr-next className="primary-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={next}>{roundOver ? t('New round ›', '새 라운드 ›') : t('Next rhythm ›', '다음 리듬 ›')}</button>}
    </div>""")
infunc("function RhythmRead() {", "\nfunction EarStepList(", rr)


# ───────────────────────── 5. notes are chosen by ear: three sounds, not the keys ─────────────────────────
rep("""const l4KeyName = (k) => l4Let(k);
""", r"""const l4KeyName = (k) => l4Let(k);
// ─── Hear it, then choose (her 23 Dec 21:31 "기준음이 되는게 들려줘야 찾지", 21:38 "내가 치다가 더 헷갈리는게 많아서 듣고 선택하는쪽이
// 나을 것 같아"). The answers are three sounds: ▶ Play the question and sing it; tap ♪ 1, 2, 3 to hear each; "This one". Nothing is
// found on the keys: the keyboard comes after the answer, with the notes named. Wrong: the right sound again, at once.
// The right answer is not always the lowest, the middle or the highest of the three, so it cannot be told from the answers alone.
const hpMix = (a) => { const o = a.slice(); for (let i = o.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [o[i], o[j]] = [o[j], o[i]]; } return o; };
const hpPick = (right, others) => { const all = hpMix([right].concat(others).map((o, j) => [o, j])); return { opts: all.map(x => x[0]), oi: all.findIndex(x => x[1] === 0) }; };
// where the right one sits among the three (lowest, middle, highest) is drawn first, each as likely as the others
const hpNear = (k) => { const w = rnd(3), a = pick([3, 4]), b = a + pick([2, 3]), c = pick([3, 4, 5]); return w === 0 ? [[k + a], [k + b]] : w === 2 ? [[k - a], [k - b]] : [[k - c], [k + pick([3, 4, 5])]]; };
const hpMove = (line, d) => line.map(k => k + d);
const hpTwo = (lo, hi, ask) => { const w = rnd(3), a = pick([3, 4]), b = pick([7, 8]);   // lo, hi: the lower and the higher note (or line) that sounded
  return ask === 'hi' ? hpPick(hi, w === 2 ? [lo, hpMove(lo, -a)] : w === 1 ? [lo, hpMove(hi, a)] : [hpMove(hi, a), hpMove(hi, b)])
    : hpPick(lo, w === 0 ? [hi, hpMove(hi, a)] : w === 1 ? [hi, hpMove(lo, -a)] : [hpMove(lo, -a), hpMove(lo, -b)]); };
const hpDyad = (iv, ask) => hpTwo([iv[0]], [iv[1]], ask);
const hpLines = (pr, ask) => hpTwo(pr.map(iv => iv[0]), pr.map(iv => iv[1]), ask);
const hpTri = (tri, pair) => { const [b, m, tp] = l4Tri(tri[0], tri[1], tri[2]);
  return pair ? hpPick([b, m], pick([[[tp - 12, b], [m, tp]], [[m, tp], [tp, b + 12]], [[m - 12, tp - 12], [tp - 12, b]]]))
    : hpPick([m], pick([[[b], [tp]], [[tp], [b + 12]], [[tp - 12], [b]]])); };
function EarHearPick({ title, ask, play, opts, oi, show, onResult }) {
  const T = useSpTimers();
  const [heard, setHeard] = useState(false), [pick1, setPick1] = useState(null), [res, setRes] = useState(null), [on, setOn] = useState(-1);
  const sound = (j) => { const o = opts[j], r = spPlay(o.map((k, i) => ({ at: i * 0.9, keys: [k], len: o.length > 1 ? 0.85 : 1.7 })), 90); setOn(j); if (r) T.at(r.ms((o.length - 1) * 0.9 + 1.5), () => setOn(-1)); };
  const ask1 = () => { T.clear(); setOn(-1); setHeard(true); play(); };
  const hear = (j) => { if (!heard) return; T.clear(); sound(j); if (!res) setPick1(j); };
  const sure = () => { if (pick1 == null || res) return; const r = { ok: pick1 === oi }; setRes(r); if (onResult) onResult(r); if (!r.ok) T.at(700, () => sound(oi)); };
  const right = opts[oi], lit = {}, names = {};
  if (res) { (show || []).forEach(k => { lit[k] = 'pale'; names[k] = l4Let(k); }); right.forEach(k => { lit[k] = res.ok ? 'good' : 'cor'; names[k] = l4Let(k); }); }
  const span = (show || []).concat(right), lo = Math.min(-5, ...span), hi = Math.max(16, ...span), said = right.map(l4Let).join(t(', then ', ', 그다음 '));
  return <div className="try-box" style={actBox} data-hear-pick={res ? (res.ok ? 'ok' : 'no') : heard ? 'ask' : 'wait'} data-hp-right={oi}>
    <div style={{...actTitle,textAlign:'center'}}>{title}</div>
    {ask && <div style={{textAlign:'center',fontSize:16,fontWeight:900,color:BK.coral,margin:'2px 0 0'}}>{ask}</div>}
    <div style={{textAlign:'center',margin:'10px 0'}}><button type="button" data-hp-play className={heard ? 'ghost-btn' : 'primary-btn'} style={{...lwBtn,width:'auto',minWidth:160,minHeight:50,fontSize:16}} onClick={ask1}>{heard ? t('▶ Again', '▶ 다시 듣기') : t('▶ Play', '▶ 듣기')}</button></div>
    {heard && <div style={{display:'grid',gridTemplateColumns:'repeat(' + opts.length + ',minmax(0,1fr))',gap:8}}>{opts.map((o, j) => { const isR = res && j === oi, isW = res && !res.ok && j === pick1, sel = !res && j === pick1;
      return <button key={j} type="button" data-hp-opt={j} data-hp-on={on === j ? '1' : '0'} onClick={() => hear(j)} className="choice-btn"
        style={{padding:'14px 4px',fontSize:18,fontWeight:900,borderWidth:2,borderColor:isR ? BK.green : isW ? BK.coral : sel ? 'var(--navy)' : undefined,background:isR ? '#e3f1ec' : sel ? '#ebebf4' : undefined}}>{'♪ ' + (j + 1) + (isR ? ' ✓' : isW ? ' ✗' : '')}</button>; })}</div>}
    {heard && !res && <button type="button" className="primary-btn" data-hp-sure disabled={pick1 == null} style={{width:'100%',minHeight:50,marginTop:10}} onClick={sure}>{t('This one', '이 소리예요')}</button>}
    {heard && <div style={{marginTop:8}}>{lwMsg(res ? (res.ok ? t('Yes: ' + said + '.', '맞아요: ' + said + '.') : t('Not right: it was ♪ ' + (oi + 1) + ', ' + said + '.', '이번엔 아니에요: ♪ ' + (oi + 1) + ', ' + said + '였어요.'))
      : pick1 == null ? t('Sing it. Then tap ♪ 1, 2, 3 to hear each.', '불러 봐요. 그다음 ♪ 1, 2, 3을 눌러 들어요.') : '', res ? (res.ok ? BK.green : BK.coral) : undefined)}</div>}
    {res && <div style={{marginTop:8}}><SpKb lo={lo} hi={hi} W={24} H={64} lit={lit} names={names} label={t('Where it is on the keys', '건반에서는 여기')}/></div>}
  </div>;
}
""")
# the questions carry their three sounds
rep("""  if (lv.kind === 'ikey') { const { x, key } = fresh(() => pick(L4_KEYS)); return { ...base, k: x, answer: 'ok', choices: [], key }; }""",
    """  if (lv.kind === 'ikey') { const { x, key } = fresh(() => pick(L4_KEYNOTES)); return { ...base, k: x, ...hpPick([x], hpNear(x)), answer: 'ok', choices: [], key }; }""")
rep("""const L4_KEYS = [0, 2, 5, 7, -1, -3];""", """const L4_KEYNOTES = [-3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9];   // "sing the keynote back": every note from the A below middle C to the A above (13)
const L4_KEYS = [0, 2, 5, 7, -1, -3];""")
rep("""return { ...base, iv: x, ask: lv.ask, answer: 'ok', choices: [], key }; }""", """return { ...base, iv: x, ask: lv.ask, ...hpDyad(x, lv.ask), answer: 'ok', choices: [], key }; }""")
rep("""return { ...base, pr: x, ask: lv.ask, answer: 'ok', choices: [], key }; }""", """return { ...base, pr: x, ask: lv.ask, ...hpLines(x, lv.ask), answer: 'ok', choices: [], key }; }""")
rep("""fresh(() => [pick([0, 2, 4, 5, 7, 9, 3, -2]), 'maj', 0]); return { ...base, tri: x, answer: 'ok', choices: [], key }; }
  const { x, key } = fresh(() => pick(lv.set)); return { ...base, tri: x, answer: 'ok', choices: [], key };""",
    """fresh(() => [pick([0, 2, 4, 5, 7, 9, 3, -2]), 'maj', 0]); return { ...base, tri: x, ...hpTri(x, lv.kind === 'tbm'), answer: 'ok', choices: [], key }; }
  const { x, key } = fresh(() => pick(lv.set)); return { ...base, tri: x, ...hpTri(x, false), answer: 'ok', choices: [], key };""")
# the step pages
rep("""  else if (q.kind === 'ikey') { title = t('Hear the keynote. Sing it back, then find it.', '으뜸음을 들어요. 따라 부르고, 찾아요.'); body = <L4FindPad key={q.uid} title={t('The keynote', '으뜸음')} play={() => spPlay([{ at: 0, keys: [q.k], len: 2 }], 84)} targets={[q.k]} onResult={okNo}/>; }
  else if (q.kind === 'd1') { const tg = q.ask === 'hi' ? q.iv[1] : q.iv[0]; title = q.ask === 'hi' ? t('Two notes together: sing the higher one, then find it.', '두 음이 함께: 위의 음을 부르고 찾아요.') : t('Two notes together: sing the lower one, then find it.', '두 음이 함께: 아래 음을 부르고 찾아요.');
    body = <L4FindPad key={q.uid} title={t('One interval', '음정 하나')} ask={q.ask === 'hi' ? t('Sing the higher note ↑', '위의 음 ↑') : t('Sing the lower note ↓', '아래 음 ↓')} play={() => spPlay([{ at: 0, keys: q.iv, len: 2, vol: 0.13 }], 72)} targets={[tg]} show={q.iv} lo={-2} hi={14} onResult={okNo}/>; }
  else if (q.kind === 'd2') { title = q.ask === 'hi' ? t('Two intervals: sing the higher part, then find its two notes.', '음정 두 개: 윗성부를 부르고 두 음을 찾아요.') : t('Two intervals: sing the lower part, then find its two notes.', '음정 두 개: 아랫성부를 부르고 두 음을 찾아요.');
    body = <L4TwoPad key={q.uid} fixed={{ pr: q.pr, ask: q.ask }} early once allow={2} onResult={okNo}/>; }""",
"""  else if (q.kind === 'ikey') { title = t('Hear the keynote and sing it back. Which sound is it?', '으뜸음을 듣고 따라 불러요. 어느 소리일까요?'); body = <EarHearPick key={q.uid} title={t('The keynote', '으뜸음')} play={() => spPlay([{ at: 0, keys: [q.k], len: 2 }], 84)} opts={q.opts} oi={q.oi} onResult={okNo}/>; }
  else if (q.kind === 'd1') { title = q.ask === 'hi' ? t('Two notes together. Sing the higher one. Which sound is it?', '두 음이 함께 울려요. 위의 음을 불러요. 어느 소리일까요?') : t('Two notes together. Sing the lower one. Which sound is it?', '두 음이 함께 울려요. 아래 음을 불러요. 어느 소리일까요?');
    body = <EarHearPick key={q.uid} title={t('One interval', '음정 하나')} ask={q.ask === 'hi' ? t('Sing the higher note ↑', '위의 음 ↑') : t('Sing the lower note ↓', '아래 음 ↓')} play={() => spPlay([{ at: 0, keys: q.iv, len: 2, vol: 0.13 }], 72)} opts={q.opts} oi={q.oi} show={q.iv} onResult={okNo}/>; }
  else if (q.kind === 'd2') { title = q.ask === 'hi' ? t('Two intervals. Sing the higher part. Which one is it?', '음정 두 개. 윗성부를 불러요. 어느 것일까요?') : t('Two intervals. Sing the lower part. Which one is it?', '음정 두 개. 아랫성부를 불러요. 어느 것일까요?');
    body = <EarHearPick key={q.uid} title={t('Two intervals', '음정 두 개')} ask={q.ask === 'hi' ? t('Sing the higher part ↑', '윗성부 ↑') : t('Sing the lower part ↓', '아랫성부 ↓')} play={() => spPlay([{ at: 0, keys: q.pr[0], len: 1.4, vol: 0.13 }, { at: 1.6, keys: q.pr[1], len: 1.8, vol: 0.13 }], 72)} opts={q.opts} oi={q.oi} show={q.pr.flat()} onResult={okNo}/>; }""")
rep("""    const tg = q.kind === 'tbm' ? [n[0], n[1]] : [n[1]];
""", "")
rep("""    title = q.kind === 'tbroken' ? t('A major triad, one note at a time, then together. Sing along, then find the middle note.', '장3화음을 한 음씩, 그다음 함께. 따라 부르고 가운데 음을 찾아요.') : q.kind === 'tbm' ? t('A major triad. Hum the bottom note, then the middle one, and find them in that order.', '장3화음. 맨 아래 음, 그다음 가운데 음을 흥얼거리고 차례로 찾아요.') : t('A triad. Hum the middle note, then find it.', '3화음. 가운데 음을 흥얼거리고 찾아요.');
    body = <L4FindPad key={q.uid} title={t('The triad', '3화음')} ask={q.kind === 'tbm' ? t('The bottom, then the middle', '맨 아래, 그다음 가운데') : t('The middle note', '가운데 음')} play={pl} targets={tg} show={n} onResult={okNo}/>; }""",
"""    title = q.kind === 'tbroken' ? t('A major triad, one note at a time, then together. Sing the middle note. Which sound is it?', '장3화음을 한 음씩, 그다음 함께. 가운데 음을 불러요. 어느 소리일까요?') : q.kind === 'tbm' ? t('A major triad. Hum the bottom note, then the middle one. Which pair is it?', '장3화음. 맨 아래 음, 그다음 가운데 음을 흥얼거려요. 어느 짝일까요?') : t('A triad. Hum the middle note. Which sound is it?', '3화음. 가운데 음을 흥얼거려요. 어느 소리일까요?');
    body = <EarHearPick key={q.uid} title={t('The triad', '3화음')} ask={q.kind === 'tbm' ? t('The bottom, then the middle', '맨 아래, 그다음 가운데') : t('The middle note', '가운데 음')} play={pl} opts={q.opts} oi={q.oi} show={n} onResult={okNo}/>; }""")
rep("""{ n: 21, t: 'iv', kind: 'ikey', en: 'Sing the keynote back, then find it', ko: '으뜸음을 따라 부르고 찾아요', time: 60 },""",
    """{ n: 21, t: 'iv', kind: 'ikey', en: 'Sing the keynote back: which sound is it?', ko: '으뜸음을 따라 불러요: 어느 소리일까요?', time: 60 },""")
# these pads show their own result
rep("""/^(clap|clap2|cbeat|cstrong|cshort|tapstrong|xbeat|xecho)$/.test(q.kind || '')) return null;""",
    """/^(clap|clap2|cbeat|cstrong|cshort|tapstrong|xbeat|xecho|ikey|d1|d2|tbroken|tbm|tq)$/.test(q.kind || '')) return null;""")

# ───────────────────────── 6. "Which rhythm did you hear?" for every grade's rhythms ─────────────────────────
rep("""function genEarX(lv, prev) {""", r"""// her 23 Dec 21:27 (the "Listen: which rhythm was it?" page): "이렇게 보기처럼 되어있는거 위주로". The same page for the rhythms of
// Grades 2-3, 4 and 5: the one played and two others in the same time, as notation. It is the step before each clap-back test.
const WHICH = { L2: { n: () => L2_CLAP_X.length, it: (i) => L2_CLAP_X[i], bpm: () => L2_CLAP_BPM }, L4: { n: () => L4_CLAP_X.length, it: (i) => L4_CLAP_X[i].items, bpm: () => L4_CLAP_BPM }, L5: { n: () => L5_CLAP_X.length, it: (i) => L5_CLAP_X[i].items, bpm: () => L5_CLAP_BPM } };
function genWhich(g, mine) {
  const W = WHICH[g], N = W.n(), sig = (i) => clapBarsOf(W.it(i)).map(clapBarKey).join('|'); let a, k = 0; do { a = rnd(N); } while (mine && mine.answer === a && k++ < 10);
  const m = W.it(a)[0][1], sa = sig(a), seen = { [sa]: 1 }, same = [];
  shuffle(Array.from({ length: N }, (_, j) => j)).forEach(j => { const sj = sig(j); if (same.length < 2 && W.it(j)[0][1] === m && !seen[sj]) { seen[sj] = 1; same.push(j); } });
  const pool = shuffle([a].concat(same)); return { wg: g, pool, answer: a, choices: pool, key: 'w' + g + a };
}
function EarWhichQ({ q, given, locked, onAnswer }) {
  const T = useSpTimers(), done = !!given, W = WHICH[q.wg];
  useEffect(() => () => { T.clear(); }, [q.uid]);
  const play = () => { T.clear(); stopClicks(); rqRunS(W.it(q.answer), { bpm: W.bpm() }); };
  const cls = (c) => 'choice-btn' + (!done ? '' : c === q.answer ? ' good' : given.ans === c ? ' bad' : '');
  return <div data-which={q.wg}>
    <p style={{fontSize:15,fontWeight:700,textAlign:'center',margin:'0 0 8px',color:'var(--muted)',textWrap:'balance'}}>{t('Listen: which rhythm was it?', '들어 봐요: 어떤 리듬이었나요?')}</p>
    <div style={{textAlign:'center',marginBottom:10}}><button type="button" data-which-play className="ghost-btn" style={{minHeight:44}} onClick={play}>{t('▶ Play', '▶ 듣기')}</button></div>
    <div style={{display:'grid',gap:8}}>{q.pool.map(c => <button key={c} type="button" data-which-opt={c} disabled={locked} className={cls(c)} style={{padding:'6px 4px'}} onClick={() => { if (locked || done) return; T.clear(); stopClicks(); onAnswer(c); }}><div style={{width:'100%',minWidth:0}}>{rqStaffEl(W.it(c), { counts: false, hearts: false })}</div></button>)}</div>
  </div>;
}
const whichLabel = (q) => t('rhythm ' + (q.pool.indexOf(q.answer) + 1), (q.pool.indexOf(q.answer) + 1) + '번 리듬');
function genEarX(lv, prev) {""")
rep("""  'listen-write': [{ n: 11, x: 'phrase', kind: 'xsing', en: 'Sing a tune back with its rhythm, then play it', ko: '리듬까지 따라 부르고 치기', time: 60 }],""",
    """  'listen-write': [{ n: 11, x: 'phrase', kind: 'xsing', en: 'Sing a tune back with its rhythm, then play it', ko: '리듬까지 따라 부르고 치기', time: 60 },
    { n: 12, x: 'which2', kind: 'xwhich', wg: 'L2', en: 'Which rhythm did you hear?', ko: '어떤 리듬을 들었나요?', time: 60 },
    { n: 15, x: 'which5', kind: 'xwhich', wg: 'L5', en: 'Which rhythm did you hear?', ko: '어떤 리듬을 들었나요?', time: 60 }],""")
rep("""  if (lv.x === 'pbeat') return { ...base, ...fresh(() => ({ m: pick([2, 3]), sp: pick(['slow', 'moderate', 'quick']) })) };""",
    """  if (lv.kind === 'xwhich') return { ...base, ...genWhich(lv.wg, mine) };
  if (lv.x === 'pbeat') return { ...base, ...fresh(() => ({ m: pick([2, 3]), sp: pick(['slow', 'moderate', 'quick']) })) };""")
rep("""  return q.x === 'pbeat' ? <EarBeatKeep""", """  if (q.kind === 'xwhich') return <EarWhichQ q={q} given={given} locked={locked} onAnswer={onAnswer}/>;
  return q.x === 'pbeat' ? <EarBeatKeep""")
rep("""answerLabel: (q) => (q && q.x ? t('done', '완료') : lab0(q)), Question: (p) => (p.q && p.q.x ? <EarXQ {...p}/> : <Q0 {...p}/>) }); });""",
    """answerLabel: (q) => (q && q.kind === 'xwhich' ? whichLabel(q) : q && q.x ? t('done', '완료') : lab0(q)), Question: (p) => (p.q && p.q.x ? <EarXQ {...p}/> : <Q0 {...p}/>) }); });""")
# Grade 4: the same step in its ladder (13 two or three, 16 which rhythm, 15 the test); the tap-along steps 11, 12, 14 leave it
rep("""  { n: 11, t: 'clap', kind: 'cbeat', en: 'Tap every beat while the music plays', ko: '음악을 들으며 모든 박을 쳐요', time: 60 },
  { n: 12, t: 'clap', kind: 'cstrong', en: 'Tap only beat 1 of every bar', ko: '마디마다 첫 박만 쳐요', time: 60 },
  { n: 13, t: 'clap', kind: 'cmetre', en: 'Listen twice: two or three beats in a bar?', ko: '두 번 듣고: 두 박? 세 박?', time: 60 },
  { n: 14, t: 'clap', kind: 'cshort', en: 'Clap back two bars, then two or three', ko: '두 마디 따라 치고, 두 박? 세 박?', time: 60 },
""", """  { n: 13, t: 'clap', kind: 'cmetre', en: 'Listen twice: two or three beats in a bar?', ko: '두 번 듣고: 두 박? 세 박?', time: 60 },
  { n: 16, t: 'clap', kind: 'cwhich', en: 'Which rhythm did you hear?', ko: '어떤 리듬을 들었나요?', time: 60 },
""")
rep("""  if (lv.kind === 'cmetre') { const { x, key } = fresh(() => pick(onBeat)); return { ...base, i: x, answer: L4_CLAP_X[x].m, choices: [2, 3], key }; }""",
    """  if (lv.kind === 'cmetre') { const { x, key } = fresh(() => pick(onBeat)); return { ...base, i: x, answer: L4_CLAP_X[x].m, choices: [2, 3], key }; }
  if (lv.kind === 'cwhich') return { ...base, ...genWhich('L4', mine) };""")
rep("""  if (q.kind === 'cmetre') return q.answer === 2 ? t('two beats in a bar', '두 박') : t('three beats in a bar', '세 박');
  if (q.kind === 'icount') return l4Deg(q.answer - 1);""", """  if (q.kind === 'cmetre') return q.answer === 2 ? t('two beats in a bar', '두 박') : t('three beats in a bar', '세 박');
  if (q.kind === 'cwhich') return whichLabel(q);
  if (q.kind === 'icount') return l4Deg(q.answer - 1);""")
rep("""  let title, body;
  if (q.kind === 'cbeat' || q.kind === 'cstrong') { title = null; body = <L4BeatPad key={q.uid} i={q.i} strong={q.kind === 'cstrong'} onResult={okNo}/>; }""",
    """  let title, body;
  if (q.kind === 'cwhich') return <EarWhichQ q={q} given={given} locked={locked} onAnswer={onAnswer}/>;
  if (q.kind === 'cbeat' || q.kind === 'cstrong') { title = null; body = <L4BeatPad key={q.uid} i={q.i} strong={q.kind === 'cstrong'} onResult={okNo}/>; }""")

# ───────────────────────── 7. the ladders: one step per idea, choices first ─────────────────────────
rep("""  { id: 'beat', en: 'Beat and metre', ko: '박과 박자', line: ['Feel the beat, find beat 1, hear two or three.', '박을 느끼고, 첫 박을 찾고, 두 박인지 세 박인지 들어요.'],
    steps: [['listen-sing', 11, 'Prelim'], ['time-signatures', 3, null, 'Grade 1'], ['listen-4', 11, null, 'Grade 2'], ['listen-4', 12, null, 'Grade 2'], ['listen-3', 3, null, 'Grade 3'], ['listen-4', 13, null, 'Grade 3'], ['listen-4', 51, null, 'Grade 4']] },""",
    """  { id: 'beat', en: 'Beat and metre', ko: '박과 박자', line: ['Keep the beat, and hear two, three or four in a bar.', '박을 지키고, 한 마디가 두 박인지 세 박인지 네 박인지 들어요.'],
    steps: [['listen-sing', 11, 'Prelim'], ['listen-3', 3, null, 'Grade 3'], ['listen-4', 51, null, 'Grade 4']] },""")
rep("""    steps: [['ear-prep', 2], ['listen-sing', 12, 'Prelim'], ['listen-write', 2], ['listen-write', 4, 'Grade 1'], ['listen-23', 2, 'Grade 2'], ['listen-4', 14], ['listen-3', 4, 'Grade 3'], ['listen-4', 15, 'Grade 4'], ['listen-5', 4, 'Grade 5']] },""",
    """    steps: [['ear-prep', 2], ['listen-sing', 12, 'Prelim'], ['listen-write', 2], ['listen-write', 4, 'Grade 1'], ['listen-write', 12], ['listen-23', 2, 'Grade 2'], ['listen-3', 4, 'Grade 3'], ['listen-4', 16], ['listen-4', 15, 'Grade 4'], ['listen-write', 15], ['listen-5', 4, 'Grade 5']] },""")
# a step's plain name (her "56도 그렇고": "Duple or triple?" and "two or three beats in a bar?" were one question under two names)
rep("""  return { d, n, g: g || null, lv, conc: (C.levels || []).includes(lv) ? C : { ...C, levels: [lv] }, name: lvName(lv.label || lv.en || '') };
}""", """  const nm = EAR_STEP_NAME[d + ':' + n];
  return { d, n, g: g || null, lv, conc: (C.levels || []).includes(lv) ? C : { ...C, levels: [lv] }, name: nm ? t(nm[0], nm[1]) : lvName(lv.label || lv.en || '') };
}
const EAR_STEP_NAME = { 'listen-3:3': ['Two or three beats in a bar?', '한 마디에 두 박? 세 박?'] };
// a step answered by doing (tapping a rhythm, or playing on the keys) and not by choosing
const earDoes = (q) => /^(xbeat|xecho|clap|clap2|cbeat|cstrong|cshort|tapstrong|find|home|xsing|sing|mem|dyad|any|two|mid|tri|write)$/.test((q && q.lv && q.lv.kind) || '');""")
# names: no "· harder"; the ladder says each step's level instead
rep("""return { ...s, name: nm + (k === 2 ? t(' · harder', ' · 더 어렵게') : k > 2 ? t(' · harder still', ' · 더욱 어렵게') : '') }; });""",
    """return { ...s, name: nm }; });""")
rep("""  return <EarStepList id={skill.id} steps={earSteps(skill)} c""",
    """  const steps = earSteps(skill).map(q => ({ ...q, tag: q.g ? t(earGradeName(q.g) + ' test', earGradeName(q.g) + ' 시험') : q.stage ? earGradeName(q.stage) : null }));
  return <EarStepList id={skill.id} steps={steps} c""")
# Next: of the steps of the same level, one answered by choosing comes first
rep("""const rank = EAR_GRADES.indexOf(st[j].stage), key = (rank < 0 ? 99 : rank) * 100 + k;""",
    """const rank = EAR_GRADES.indexOf(st[j].stage), key = (rank < 0 ? 99 : rank) * 100 + (earDoes(st[j]) ? 50 : 0) + k;""")
# the ear check asks a step that is answered by choosing (the first one after step 1)
rep("""  const first = (n) => ({ cur: Math.min(1, n - 1), stride: 1, n, probes: 0, k: 0, passed: -1, back: true });""",
    """  const first = (st) => { const n = st.length, j = st.findIndex((x, i) => i >= 1 && !earDoes(x)); return { cur: j >= 0 ? j : Math.min(1, n - 1), stride: 1, n, probes: 0, k: 0, passed: -1, back: true }; };""")
rep("""first(skills[0].st.length)""", """first(skills[0].st)""")
rep("""p = first(nx.st.length)""", """p = first(nx.st)""")
rep("""{t('Hear it, tap it, sing it: one small step at a time.', '듣고, 치고, 불러요: 한 번에 작은 한 걸음.')}""",
    """{t('Listen, sing, choose: one small step at a time.', '듣고, 부르고, 골라요: 한 번에 작은 한 걸음.')}""")


# ───────────────────────── 8. more to ask (her 21:32 "매일 연습한다고 생각해봐") ─────────────────────────
# every clap passage the hand-written bars allow (Grade 4: 126 -> 651, Grade 5: 126 -> 210; Grades 1-3 already had all of theirs)
rep("const CLAP_MORE = 120;", "const CLAP_MORE = 700;")
# one interval: every pair of white keys within the octave that is a 3rd, 4th, 5th, 6th or an octave (17), not only the 12 written pairs' halves
rep("""const l4PlayTwo = (pr) =>""", """const L4_DYADS = (() => { const w = [0, 2, 4, 5, 7, 9, 11, 12], out = []; w.forEach((a, i) => w.slice(i + 1).forEach(b => { if ([3, 4, 5, 7, 8, 9, 12].includes(b - a)) out.push([a, b]); })); return out; })();
const l4PlayTwo = (pr) =>""")
rep("""fresh(() => pick(L4_TWO.flat().filter(iv => iv[1] - iv[0] !== 6)));""", """fresh(() => pick(L4_DYADS));""")
# triads on every root
rep("""fresh(() => [pick([0, 2, 4, 5, 7, 9, 3, -2]), 'maj', 0]);""", """fresh(() => [rnd(12), 'maj', 0]);""")
rep("""set: [[2, 'min', 0], [4, 'min', 0], [9, 'min', 0], [0, 'min', 0], [7, 'min', 0], [5, 'min', 0]], en:""", """set: Array.from({ length: 12 }, (_, r) => [r, 'min', 0]), en:""")
rep("""set: [[0, 'maj', 1], [0, 'maj', 2], [5, 'maj', 1], [5, 'maj', 2], [7, 'maj', 1], [7, 'maj', 2], [2, 'maj', 1], [9, 'maj', 2]], en:""", """set: Array.from({ length: 24 }, (_, j) => [j % 12, 'maj', 1 + Math.floor(j / 12)]), en:""")

open(P, 'w', encoding='utf-8').write(s)
print('p39 ok: %d -> %d chars' % (n0, len(s)))
