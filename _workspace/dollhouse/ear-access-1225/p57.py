#!/usr/bin/env python3
"""p57: ear training, three design points (her 25 Dec 2026 23:04 "디자인은 바꿀게 더 없는거야?", 23:05 "이것도 너 소관이니까"). On p56.
  EarStage   the question stands in the middle of the screen, not at its top edge: the free space of the page is measured once a
             question, and given back when the answers need it (steps, ear check, mock exam)
  EarPic     one small drawing on the Next card: what the skill listens for (nine skills), drawn on a real staff
  grades     on a phone the exam grades are two rows (5 + 4), so each is a thumb wide"""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'function EarStage' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep("function EarDots({ marks, total, big }) {", """// p57: the question in the middle of the screen. The page's free space is measured when a question opens; part of it goes above the
// question, and is given back as soon as the answers need the room.
const EAR_FOOT = 160;   // room for the result line and Next
function EarStage({ turn, children, attr }) {
  const out = useRef(null), inn = useRef(null), [box, setBox] = useState({ pad: 0, min: 0 });
  React.useLayoutEffect(() => { const o = out.current, i = inn.current; if (!o || !i) return;
    // measured from the page's own top row: the site's header is still there when the first question opens, and goes a moment later
    const tp = document.querySelector('[data-ep-top]'), above = tp ? o.getBoundingClientRect().top - tp.getBoundingClientRect().top + 16 : 100;
    const room = Math.max(0, window.innerHeight - above - EAR_FOOT);
    let pad = Math.round(Math.max(0, Math.min(190, (room - i.offsetHeight) * 0.42))); setBox({ pad, min: room });
    const fit = () => { const p = Math.round(Math.max(0, Math.min(pad, room - i.offsetHeight))); if (p < pad) { pad = p; setBox({ pad, min: room }); } };
    if (typeof ResizeObserver === 'undefined') return; const ro = new ResizeObserver(fit); ro.observe(i); return () => ro.disconnect(); }, [turn]);
  return <div ref={out} data-ear-stage={box.pad} {...(attr || {})} style={{boxSizing:'border-box',minHeight:box.min,paddingTop:box.pad}}><div ref={inn} style={{display:'flow-root'}}>{children}</div></div>;
}
// p57: what each skill listens for, on a staff. [x, place] : place 0 = the bottom line, 1 = the space above it, ...; f = the one to listen for (red).
const EAR_PIC = {
  beat: { say: ['Four beats, the first one strong', '네 박, 첫 박이 강한 박'], n: [[20, 4, 'f'], [44, 4], [68, 4], [92, 4]], acc: 20 },
  rhythm: { say: ['Two rhythms, one below the other', '위아래로 놓인 두 리듬'], rows: 1 },
  updown: { say: ['One note, then a higher one', '한 음, 그다음 더 높은 음'], n: [[34, 1], [80, 5, 'f']], arrow: 1 },
  home: { say: ['A scale coming down to its home note', '으뜸음으로 내려오는 음계'], n: [[16, 6], [36, 5], [56, 4], [76, 3], [98, 2, 'f']] },
  sing: { say: ['A short tune', '짧은 선율'], n: [[18, 2], [40, 3], [62, 4], [86, 2, 'f']] },
  interval: { say: ['Two notes, a distance apart', '떨어져 있는 두 음'], n: [[36, 1], [82, 5, 'f']], span: 1 },
  parts: { say: ['Two notes together', '함께 울리는 두 음'], n: [[36, 5, 'f'], [36, 1], [80, 6, 'f'], [80, 2]], whole: 1 },
  chords: { say: ['A chord of three notes', '세 음으로 된 화음'], n: [[58, 1], [58, 3, 'f'], [58, 5]], whole: 1 },
  cadence: { say: ['Two chords, then the end', '화음 두 개, 그리고 끝'], n: [[30, 2], [30, 4], [30, 6], [72, 1, 'f'], [72, 3, 'f'], [72, 5, 'f']], whole: 1, end: 1 },
};
function EarPic({ id }) {
  const P = EAR_PIC[id]; if (!P) return null;
  const N = '#26296b', R = '#e4572e', y = (d) => 48 - d * 4, col = (f) => (f ? R : N);
  const head = (x, d, f, k) => P.whole ? <g key={k}><ellipse cx={x} cy={y(d)} rx="6.4" ry="4.1" fill={col(f)}/><ellipse cx={x} cy={y(d)} rx="2.6" ry="2.1" transform={`rotate(-38 ${x} ${y(d)})`} fill="#fff"/></g>
    : <g key={k}><ellipse cx={x} cy={y(d)} rx="5.2" ry="3.7" transform={`rotate(-20 ${x} ${y(d)})`} fill={col(f)}/><path d={d >= 4 ? `M${x - 4.6} ${y(d) + 1.4}v24` : `M${x + 4.6} ${y(d) - 1.4}v-24`} stroke={col(f)} strokeWidth="1.5" fill="none"/></g>;
  const beat = (x, y0, two, f) => two ? <g key={x + '-' + y0}>{[0, 13].map(k => <g key={k}><ellipse cx={x + k} cy={y0} rx="4.7" ry="3.4" transform={`rotate(-20 ${x + k} ${y0})`} fill={col(f)}/><path d={`M${x + k + 4.1} ${y0 - 1.2}V${y0 - 19}`} stroke={col(f)} strokeWidth="1.4"/></g>)}<path d={`M${x + 3.4} ${y0 - 18}h14.4`} stroke={col(f)} strokeWidth="3.4"/></g>
    : <g key={x + '-' + y0}><ellipse cx={x} cy={y0} rx="4.7" ry="3.4" transform={`rotate(-20 ${x} ${y0})`} fill={col(f)}/><path d={`M${x + 4.1} ${y0 - 1.2}V${y0 - 19}`} stroke={col(f)} strokeWidth="1.4"/></g>;
  return <svg data-ear-pic={id} viewBox="0 0 116 66" role="img" aria-label={t(P.say[0], P.say[1])} style={{width:'100%',maxWidth:132,display:'block'}}>
    {P.rows ? <>{[27, 58].map(v => <path key={v} d={`M6 ${v}h104`} stroke={N} strokeOpacity="0.4" strokeWidth="1"/>)}{beat(14, 27)}{beat(40, 27, 1)}{beat(66, 27)}{beat(92, 27)}{beat(14, 58)}{beat(40, 58, 1)}{beat(66, 58, 1, 1)}{beat(92, 58)}</>
      : <>{[0, 2, 4, 6, 8].map(d => <path key={d} d={`M4 ${y(d)}h108`} stroke={N} strokeOpacity="0.4" strokeWidth="1"/>)}
        {P.n.map(([x, d, f], k) => head(x, d, f, k))}
        {P.acc && <path d={`M${P.acc - 5} 8l10 3.4l-10 3.4`} fill="none" stroke={R} strokeWidth="1.8"/>}
        {P.arrow && <path d="M50 38L64 27m-6.4 0.6l6.4-0.6l-1.4 6.2" fill="none" stroke={N} strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round"/>}
        {P.span && <path d="M36 57v4h46v-4" fill="none" stroke={N} strokeWidth="1.5"/>}
        {P.end && <><path d={`M104 ${y(8)}V${y(0)}`} stroke={N} strokeWidth="1.2"/><path d={`M110 ${y(8)}V${y(0)}`} stroke={N} strokeWidth="3.4"/></>}</>}
  </svg>;
}
function EarDots({ marks, total, big }) {""")
rep("""      <div data-ep-q={turn} style={{minHeight:'min(46vh, 380px)'}}>
        <Q q={q} level={lv} given={given} locked={phase !== 'ask'} onAnswer={answer} pixel={false} stats={{ correct, asked, streak }} />
      </div>""", """      <EarStage turn={turn} attr={{ 'data-ep-q': turn }}>
        <Q q={q} level={lv} given={given} locked={phase !== 'ask'} onAnswer={answer} pixel={false} stats={{ correct, asked, streak }} />
      </EarStage>""")
rep("<div key={k} style={{minHeight:'min(46vh, 380px)'}}><PbEarCx.Provider value={3}>", "<EarStage key={k} turn={k}><PbEarCx.Provider value={3}>")
rep("return y; }); })}</PbEarCx.Provider></div>\n      {got != null && <div data-ep-foot=\"\">", "return y; }); })}</PbEarCx.Provider></EarStage>\n      {got != null && <div data-ep-foot=\"\">")
rep("<div style={{minHeight:'min(46vh, 380px)'}}><EarLean><Q key={q.uid || q.key || String(asked)} q={q} level={step.lv} given={given} locked={!!given} onAnswer={answer}/></EarLean></div>",
    "<EarStage turn={asked + (given ? 0 : 1)}><EarLean><Q key={q.uid || q.key || String(asked)} q={q} level={step.lv} given={given} locked={!!given} onAnswer={answer}/></EarLean></EarStage>")
# the Next card
i = s.index("    {nx ? <div data-ear-next={nx.x.id + ':' + nx.j}"); j = s.index("      <button type=\"button\" className=\"primary-btn\" data-ear-next-go", i)
b = s[i:j]; a = "      <div style={{fontSize:12,fontWeight:900,letterSpacing:'0.1em'"
if b.count(a) != 1: sys.exit('next card')
b = b.replace(a, "      <div style={{display:'grid',gridTemplateColumns:'minmax(0, 1fr) minmax(92px, 34%)',gap:12,alignItems:'center',margin:'0 0 14px'}}><div>\n" + a)
b = b.replace("fontWeight:600,margin:'0 0 14px'}}", "fontWeight:600}}")
s = s[:i] + b + "      </div><EarPic id={nx.x.id}/></div>\n" + s[j:]
rep("      <div style={{display:'grid',gridTemplateColumns:'minmax(56px, 1.9fr) repeat(8, minmax(0, 1fr))',gap:4}}>\n        {EAR_GRADES.map(",
    "      <style>{'.ear-grades{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px 6px}.ear-grades button{height:48px}@media(min-width:560px){.ear-grades{grid-template-columns:minmax(76px,1.7fr) repeat(8,minmax(0,1fr))}}'}</style>\n      <div className=\"ear-grades\">\n        {EAR_GRADES.map(")
rep("style={{font:'inherit',minWidth:0,height:44,padding:0,borderRadius:22,border:(mine", "style={{font:'inherit',minWidth:0,padding:0,borderRadius:24,border:(mine")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p57 applied to', F)
