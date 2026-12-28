#!/usr/bin/env python3
"""p80 (28 Dec 2026, her 23:50 on the ear check's result: "그래서 테스트하고 어디서부터 하라는거?"). The result's first words are the answer: "Start with Intervals", the
step, why, and Start; the next two after it; then the map with the same 1, 2, 3 on it. The ear's name is kept only when the check bears it out (it said "an ear for
rhythm" with Rhythm missed). A step passed in practice moves its point even when an easier step is not done yet. Run after p79, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'data-ear-start-with' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
def cut(a, b, put):
    global s
    if s.count(a) != 1: sys.exit('STOP, nothing written: %d of %s' % (s.count(a), a[:90]))
    i = s.index(a); j = s.find(b, i)
    if j < 0: sys.exit('STOP, nothing written: no end %s' % b[:90])
    s = s[:i] + put + s[j:]
# practice counts wherever it was done
sub("let lvl = 0; while (lvl < st.length && (lvl < s0 || earBest(st[lvl].d, st[lvl].n) >= 8)) lvl++;", "const lvl = st.filter((q, k) => k < s0 || earBest(q.d, q.n) >= 8).length;")
sub("hard = !!(ear && ear.start && ear.start[x.id] === 0);", "hard = !!(ear && ear.start && ear.start[x.id] === 0) && !st.some(q => earBest(q.d, q.n) >= 8);")
sub("function EarMap({ rows, mark }) {", "const EAR_WITH = { beat: 'the beat', rhythm: 'rhythm', updown: 'up or down', home: 'the home note', sing: 'singing back', interval: 'intervals', parts: 'two parts', chords: 'chords', cadence: 'endings' };   // the map's own names, in a sentence\nfunction EarMap({ rows, mark }) {")
# the map: 1, 2, 3 where to go first
sub("function EarMap({ rows, mark }) {", "function EarMap({ rows, mark, order = [] }) {")
sub("m = mark.includes(x.sk.id); return <circle key={k} cx={px} cy={py} r={m ? 6.5 : 4.6} fill={m ? C : N} stroke=\"#fff\" strokeWidth=\"1.6\"/>; })}</g>",
    "m = mark.includes(x.sk.id), o = order.indexOf(x.sk.id); return o >= 0 ? <g key={k} data-map-no={o + 1}><circle cx={px} cy={py} r=\"11\" fill=\"#c0431f\" stroke=\"#fff\" strokeWidth=\"1.6\"/><text x={px} y={py + 4.8} textAnchor=\"middle\" fontSize=\"13.5\" fontWeight=\"900\" fill=\"#fff\">{o + 1}</text></g> : <circle key={k} cx={px} cy={py} r={m ? 6.5 : 4.6} fill={m ? C : N} stroke=\"#fff\" strokeWidth=\"1.6\"/>; })}</g>")
sub("c = (px - cx) / R, m = mark.includes(x.sk.id), l = EAR_ABOUT", "c = (px - cx) / R, m = mark.includes(x.sk.id) || order.includes(x.sk.id), l = EAR_ABOUT")
# the result page
sub("  const plan = earPlan({ full, ear, exam: loadExam(), now: Date.now() });\n", """  const args = { full, ear, exam: loadExam(), now: Date.now() }, used = earDoneToday(args.now), picks = [];   // the same choice the Start button makes, and the two after it
  while (picks.length < 3) { const c = earPick({ ...args, used: used.concat(picks) }); if (!c || picks.some(p => p.x.id === c.x.id)) break; picks.push(c); }
  const mark = rows.filter(x => x.lvl === 0).map(x => x.sk.id), P = picks[0], whyOf = (c) => c.why === 'hard' ? t('You missed it in the check.', '진단에서 틀렸어요.') : earWhy(c).replace(/([^.?!])$/, '$1.');
""")
cut("  const name = (k) => best.map(f => EAR_FAM", "  const ready = earReady(ear.start)", """  const sure = best.length < 3 && hi === 1, name = (k) => best.map(f => EAR_FAM[f][0][k]);   // an ear is named only for kinds it got wholly right
  const kind = nGot === N ? t('An all-round ear', '골고루 듣는 귀') : sure ? t('An ear for ' + name(0).join(' and '), name(1).join('과 ') + '에 강한 귀') : t('Your ear map', '나의 귀 지도');
""")
cut("    <div style={{textAlign:'center'}}>\n      <div style={head}>{t('Your ear · '", "    <button type=\"button\" data-ear-result-all=\"\"", """    {P && <div data-ear-start-with={P.x.id} style={{textAlign:'center',maxWidth:460,margin:'0 auto'}}>
      <div style={head}>{t('Your ear · ' + date, '나의 귀 · ' + date)}</div>
      <div style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:'clamp(29px, 8vw, 40px)',fontWeight:900,color:'var(--navy)',lineHeight:1.12,margin:'6px 0 8px',textWrap:'balance'}}>{t('Start with ' + EAR_WITH[P.x.id], P.x.ko + '부터')}</div>
      <div data-ear-start-why="" style={{fontSize:16.5,fontWeight:600,color:'#4a4d86',lineHeight:1.45,textWrap:'balance'}}>{whyOf(P)}<br/>{t('Step ' + (P.j + 1) + ' of ' + P.n + ': ', P.n + '단계 중 ' + (P.j + 1) + ': ')}{P.q.name}</div>
      <button type="button" className="primary-btn" data-ear-result-go="" style={{width:'100%',minHeight:58,fontSize:19,margin:'16px 0 0'}} onClick={onStart}>{t('▶ Start', '▶ 시작')}</button>
      {picks.length > 1 && <div data-ear-then="" style={{fontSize:15.5,fontWeight:700,color:'var(--navy)',lineHeight:1.45,margin:'12px 0 0',textWrap:'balance'}}>{t('Then: ', '그다음: ')}{picks.slice(1).map((c, k) => (k + 2) + '. ' + t(EAR_ABOUT[c.x.id][0][0], EAR_ABOUT[c.x.id][0][1])).join('  ·  ')}</div>}
    </div>}
    <div data-ear-kind="" style={{fontFamily:"'Playfair Display', Georgia, serif",fontSize:24,fontWeight:900,color:'var(--navy)',textAlign:'center',lineHeight:1.2,margin:'34px 0 4px',textWrap:'balance'}}>{kind}</div>
    <div><EarMap rows={rows} mark={mark} order={picks.map(c => c.x.id)}/></div>
    <div data-ear-map-say="" style={{textAlign:'center',fontSize:14.5,fontWeight:600,color:'var(--muted)',lineHeight:1.45,margin:'0 0 22px',textWrap:'balance'}}>{t(nGot + ' of ' + N + ' right in the check. Go in the order 1, 2, 3. Each step you pass moves its point outwards.', '진단에서 ' + N + '개 중 ' + nGot + '개 정답. 1, 2, 3 순서로 해요. 한 단계를 통과하면 점이 바깥으로 자라요.')}</div>
""")
sub("color:x.got ? 'var(--good)' : 'var(--coral)'}}>{x.got ? '✓' : '✗'}</span>", "color:x.lvl ? 'var(--good)' : 'var(--coral)'}}>{x.lvl ? '✓' : '✗'}</span>")
sub("{t(earGradeName(nextG) + ' tests ›', earGradeName(nextG) + ' 문항 ›')}</button>", "{t('For an exam: start with ' + (nextG === 'Prelim' ? 'Prelim' : nextG) + ' ›', '시험 준비라면: ' + earGradeName(nextG) + '부터 ›')}</button>")
# one word for where to go next, on the skills page too
sub("if (mode === 'skills') { const nx = nextStep();", "if (mode === 'skills') { const nx = earPick({ ...pickArgs(), used: earDoneToday(Date.now()) });")
# a done row does not say its name twice
sub("{done ? c.q.name : earWhy(c)}</span></span>", "{done ? (c.q.name.replace(/[?.]$/, '') === t(c.x.en, c.x.ko) ? '' : c.q.name) : earWhy(c)}</span></span>")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p80')
