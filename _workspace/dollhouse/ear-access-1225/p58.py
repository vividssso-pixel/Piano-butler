#!/usr/bin/env python3
"""p58: ear training (her 25 Dec 2026 23:19 "단순하게 눈이 한곳을 바라볼 수 있도록", "맞춰줘"). On p57.
  Beat 1     one round pad in the middle, and nothing else to read: My turn, the count-in, the tapping and the result are all in it.
             The three rows of numbered circles, "In two . Slow" and the emoji are gone; what went wrong is said in one line.
  Play       the first button of the Grade 5-8 pads is the dark one, as on every other step; the line that repeated it is gone (ear pages only)"""
import io, re, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'data-pad-drum' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
# ── the round pad ──
rep("function PbBigPad({ big, small, live, hot, tone, press, cta, goAttr, onTap, onRelease, flash }) {", "function PbBigPad({ big, small, live, hot, tone, press, cta, goAttr, onTap, onRelease, flash, drum }) {   // drum (p58): a round pad, the one thing on its page")
rep("  return <button type=\"button\" data-pl-pad data-big-pad={live ? 'tap' : go ? 'press' : 'wait'}\n", """  const ev = { onPointerDown: (e) => { held.current = !!live; if (live) { e.preventDefault(); onTap(); } }, onPointerUp: up, onPointerLeave: up, onPointerCancel: up,
    onClick: () => { if (held.current) { held.current = false; return; } if (go && Date.now() - off.current > 450) press(); } };
  if (drum) { const first = go && !tone;
    return <button type="button" data-pl-pad data-pad-drum="" data-big-pad={live ? 'tap' : go ? 'press' : 'wait'} {...(go ? goAttr || {} : {})} {...ev}
      style={{position:'relative',display:'flex',flexDirection:'column',alignItems:'center',justifyContent:'center',gap:8,width:244,height:244,margin:'0 auto',padding:'16px 26px',boxSizing:'border-box',borderRadius:'50%',
        border:(live ? 6 : 2.5) + 'px solid ' + (flash === 'ok' ? BK.green : flash === 'no' ? BK.coral : tone === 'ok' ? BK.green : go || live ? BK.ink : BK.line),background:first ? BK.ink : '#fff',color:first ? '#fff' : fg,touchAction:'manipulation',cursor:go || live ? 'pointer' : 'default',userSelect:'none',WebkitUserSelect:'none',font:'inherit',transition:'border-color 0.12s'}}>
      {first ? <span style={{fontSize:28,fontWeight:900}}>{cta}</span> : <><span style={{fontSize:long ? 26 : 54,fontWeight:900,lineHeight:1.05}}>{big}</span>
        {small && <span style={{fontSize:16,fontWeight:800,lineHeight:1.3,textAlign:'center',textWrap:'balance',color:BK.ink}}>{small}</span>}
        {go && cta && <span style={{marginTop:4,padding:'8px 22px',borderRadius:999,background:BK.ink,color:'#fff',fontSize:16,fontWeight:900}}>{cta}</span>}</>}
    </button>; }
  return <button type="button" data-pl-pad data-big-pad={live ? 'tap' : go ? 'press' : 'wait'}
""")
# ── Beat 1 ──
i = s.index("function EarBeatKeep({"); j = s.index("function EarXQ({", i); b = s[i:j]
def br(a, c):
    global b
    if b.count(a) != 1: sys.exit('beat: expected 1, found %d: %r' % (b.count(a), a[:80]))
    b = b.replace(a, c)
br("small: res.extra > 1 ? t(res.extra + ' extra', '더 친 것 ' + res.extra) : res.ok ? t('With the beat, all the way', '끝까지 박에 맞았어요') : t('✗ marks the beats missed', '✗가 놓친 박이에요'),",
   "small: res.ok ? t('With the beat, all the way', '끝까지 박에 맞았어요') : res.extra > 1 ? t(res.extra + ' taps too many', res.extra + '번 더 쳤어요') : res.quiet < nQuiet - 1 ? t('Keep going when the music stops', '음악이 멈춰도 계속 쳐요') : t('Some taps were off the beat', '박에서 벗어난 때가 있었어요'),")
br(": { big: '👏', small: t('Tap here on every beat', '박마다 여기를 쳐요') };", ": {};")
br("  const marks = res ? res.marks : live.nm;\n", "  const onEar = !!React.useContext(EarPlayCx);   // there Next is the way on, so the pad offers no second go\n")
x = b.index("    <div style={{...actTitle,textAlign:'center'}}>"); y = b.index("  </div>;\n}", x)
b = b[:x] + """    <div style={{...actTitle,textAlign:'center'}}>{t('Tap every beat', '모든 박을 쳐요')}</div>
    <div style={{textAlign:'center',fontSize:16,fontWeight:700,color:'var(--muted)',margin:'0 0 20px'}}>{t('The music stops. You keep going.', '음악이 멈춰도 계속 쳐요.')}</div>
    <PbBigPad {...pad} drum press={busy || (res && (res.ok || onEar)) ? null : go} cta={padCta(res)} goAttr={{ 'data-beat-go': '' }} onTap={tap} onRelease={() => {}} flash={phase === 'play' ? live.fb : null}/>
    <div style={{textAlign:'center',marginTop:18,visibility:busy || res ? 'hidden' : 'visible'}}>
      <button type="button" data-beat-listen="" disabled={busy || !!res} onClick={listen} style={{border:'none',background:'none',font:'inherit',fontSize:16,fontWeight:800,color:'var(--navy)',minHeight:48,padding:'8px 18px',cursor:'pointer',textDecoration:'underline',textUnderlineOffset:4}}>{t('Listen first', '먼저 들어 보기')}</button>
    </div>
""" + b[y:]
s = s[:i] + b + s[j:]
# ── the first button of the pads, dark on an ear page; the line that says the same thing, gone there ──
s, n = re.subn(r'(<button className="ghost-btn")( style=\{l[w2]Btn\} onClick=\{heard && !fixed \? fresh : play\}>\{!heard)', r"\1 data-first={!heard ? '1' : undefined}\2", s)
print('first buttons', n)
if n < 5: sys.exit('first buttons')
rep("""<button className="ghost-btn" style={spBtn} onClick={look}>""", """<button className="ghost-btn" data-first="1" style={spBtn} onClick={look}>""")
rep("  '[data-ep] .choice-btn{min-height:60px;justify-content:center}',", "  '[data-ep] .try-box .ghost-btn[data-first]{background:var(--navy);color:#fff}',\n  '[data-ep] .choice-btn{min-height:60px;justify-content:center}',")
rep("function EarPressFirst() {", "function EarNot({ children }) { return React.useContext(EarPlayCx) ? null : children; }   // p58: a line the ear pages do not need\nfunction EarPressFirst() {")
for a in ("t('Tap ▶ to hear the keynote and the note.', '▶를 누르면 으뜸음과 음이 나와요.')", "t('Tap ▶ to hear the triad.', '▶를 누르면 3화음이 나와요.')", "t('Tap ▶: home first, then the piece.', '▶를 눌러요: 먼저 집, 그다음 곡.')"):
    k = s.count('(!heard ? ' + a); print(a[:26], k)
    if not k: sys.exit('line')
    s = s.replace('(!heard ? ' + a, '(!heard ? <EarNot>{' + a + '}</EarNot>')
rep("phase === 'ready' ? t('▶ The keynote sounds, then the phrase appears.', '▶ 으뜸음이 울리고, 프레이즈가 나타나요.')", "phase === 'ready' ? <EarNot>{t('▶ The keynote sounds, then the phrase appears.', '▶ 으뜸음이 울리고, 프레이즈가 나타나요.')}</EarNot>")
rep("{ans ? <CadChart x={x} end={end}/> : <div ", "{ans ? <CadChart x={x} end={end}/> : <EarNot><div "); rep("t('the tonic chord, then four bars', '으뜸화음, 그다음 네 마디')}</div>}", "t('the tonic chord, then four bars', '으뜸화음, 그다음 네 마디')}</div></EarNot>}")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p58 applied to', F)
