#!/usr/bin/env python3
"""p87 (29 Dec 2026, her 18:16 to 18:19): the home as three upright cards (the site's own first page), always a direction under them (Next, Work on, My level), the level on every skill of
the list, tomorrow's three on the last page; the level itself weighed again (a player with Grade 2 and 3 answers right was told "at the start"); Sing and see says which microphone it
hears and shows that it hears you. Run after p86, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'EarDeck' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:110]))
    s = s.replace(a, b)

# 1. the level: a slip now and then is allowed for, and the level is the middle of what is likely, not its one highest point; it moves with practice, as the skills' bars do
sub("p = c + (0.97 - c) / (1 + Math.exp(-1.7 * (g - a.g + 0.5)));", "p = c + (0.92 - c) / (1 + Math.exp(-1.7 * (g - a.g + 0.5)));")
sub("return { mean: w.reduce((a, x, i) => a + x * (i - 1), 0) / sum, best: lp.indexOf(top) - 1 };", "const mean = w.reduce((a, x, i) => a + x * (i - 1), 0) / sum; return { mean, best: Math.max(-1, Math.min(8, Math.round(mean))) };")
sub("return { v: 2, at: Date.now(), lvl: all.best,", "return { v: 2, w: 2, at: Date.now(), lvl: all.best,")
sub("const loadEarCheck = () => { const p = loadPlace(); return p && p.ear && typeof p.ear === 'object' && p.ear.start ? p.ear : null; };",
    "const loadEarCheck = () => { const p = loadPlace(), e = p && p.ear && typeof p.ear === 'object' && p.ear.start ? p.ear : null;\n"
    "  if (!e || e.v !== 2 || e.w === 2 || !Array.isArray(e.ans) || !e.ans.length) return e;   // p87: a level found before is weighed again from its own answers\n"
    "  try { return { ...earCheckSum(e.ans.map(a => { const q = earSteps(EAR_SKILLS.find(x => x.id === a.id))[a.j]; return { ...a, ok: !!a.ok, two: !!EAR_TWO[q.d + ':' + q.n] }; })), at: e.at }; } catch (x) { return e; } };")
sub("const earShort = (g) =>", "// the level now: the middle of the skills met so far, each at what the check or practice since shows; a short ladder at its top says nothing about more\n"
    "function earLevelNow(ear, rows) { const R = (rows || earLevelRows(ear)).filter(r => r.asked).map(r => ({ hi: r.hi, e: Math.max(r.at, ear.sk && ear.sk[r.sk.id] != null ? ear.sk[r.sk.id] : -1) })), mid = (l) => l.reduce((a, r) => a + r.e, 0) / l.length; if (!R.length) return ear.lvl;\n"
    "  const m = mid(R), l = R.filter(r => !(r.e >= r.hi && r.hi < m)); return Math.max(-1, Math.min(8, Math.round(l.length ? mid(l) : m))); }\n"
    "// what to work on: missed in its last round, or behind the level; at most two, and not the one that comes next anyway\n"
    "function earWorkOn(ear, not) { const L = ear && ear.v === 2 ? earLevelNow(ear) : null, rows = earLevelRows(ear && ear.v === 2 ? ear : { start: {}, ans: [] });\n"
    "  return rows.map(r => { let t = 0; r.st.forEach(q => { const h = earHist(q), z = h[h.length - 1]; if (z && z.score < 8) t = Math.max(t, z.at); }); const behind = L != null && r.asked && r.nx >= 0 && r.lo <= Math.max(0, L) && r.at < Math.min(L, r.hi); return { sk: r.sk, w: (t ? 10 : 0) + (behind ? 1 + L - r.at : 0) }; })\n"
    "    .filter(r => r.w && r.sk.id !== not).sort((a, b) => b.w - a.w).slice(0, 2).map(r => r.sk); }\n"
    "const earShort = (g) =>")
sub("rows = earLevelRows(ear), L = ear.lvl, A = ear.ans,", "rows = earLevelRows(ear), L = earLevelNow(ear, rows), A = ear.ans,")
sub("  const lowA = A.filter(a => a.g <= near), hiA = A.filter(a => a.g > near), okOf = (l) => l.filter(a => a.ok).length;", "  const okOf = (l) => l.filter(a => a.ok).length;")
i = s.index("      {'Questions up to ' + earShort(near)"); j = s.index("\n", i)
s = s[:i] + "      {okOf(A) + ' of ' + A.length + ' right. '}<span style={{whiteSpace:'nowrap'}}>{L < 0 ? 'Everyone begins here.' : 'Each right answer brought a harder one.'}</span>" + s[j:]

sub("{'Ahead: '}<b style={{color:'var(--navy)'}}>", "{'Strong: '}<b style={{color:'var(--navy)'}}>"); sub("{'Behind: '}<b style={{color:'#c0431f'}}>", "{'Work on: '}<b style={{color:'#c0431f'}}>")
# 2. the home: three upright cards, as on the site's first page
card = r'''// p87: three upright cards side by side, the site's own first page; on a phone each card has its name and a word
const EAR_DECK_CSS = ".ear-deck{display:flex;justify-content:center;gap:24px;margin:0 auto}.ear-card{position:relative;flex:0 1 224px;min-width:0;aspect-ratio:5/7;border-radius:14px;background:#fffdf8;border:1px solid #d9d5c7;box-shadow:0 1px 2px rgba(38,41,107,.1),0 10px 22px rgba(38,41,107,.13);color:#26296b;cursor:pointer;padding:0;font:inherit;text-align:center;container-type:inline-size;transition:transform .18s,box-shadow .18s}.ear-card:before{content:'';position:absolute;inset:9px;border:1.5px solid currentColor;border-radius:8px;opacity:.85}.ear-card:after{content:'';position:absolute;inset:13px;border:.75px solid currentColor;border-radius:6px;opacity:.35}.ear-card[data-main='1']{background:#26296b;border-color:#26296b;color:#fff}.ear-card:hover,.ear-card:focus-visible{transform:translateY(-6px)}.ear-card .ix{position:absolute;left:9%;top:6.5%;font-family:'Playfair Display',Georgia,serif;font-size:max(13px,9.5cqw);font-weight:900;line-height:1;font-variant-numeric:lining-nums}.ear-card .ix.r{left:auto;top:auto;right:9%;bottom:6.5%;transform:rotate(180deg)}.ear-card svg{position:absolute;left:26%;top:15%;width:48%;height:auto}.ear-card .nm{position:absolute;left:9%;right:9%;top:53%;height:18%;display:flex;align-items:center;justify-content:center;font-family:'Playfair Display',Georgia,serif;font-size:10.6cqw;font-weight:900;line-height:1.12;text-wrap:balance}.ear-card .ds{position:absolute;left:14%;right:14%;top:74%;font-size:max(14px,6.6cqw);line-height:1.3;font-weight:600;opacity:.86;text-wrap:balance}.ear-card .sm{display:none}@container (max-width:180px){.ear-card .nm{left:10%;right:10%;top:44%;height:30%;font-size:15px}.ear-card .ds{left:4%;right:4%;top:79%;font-size:13px;font-weight:700}.ear-card .lg{display:none}.ear-card .sm{display:inline}.ear-card .ix{left:14%;top:9%}.ear-card .ix.r{display:none}.ear-card svg{top:15%;left:27%;width:46%}}@container (max-width:104px){.ear-card .nm{left:7%;right:7%;font-size:13px}.ear-card .ds{font-size:12.5px}}@media(max-width:760px){.ear-deck{gap:8px}.ear-card{flex:1 1 0;max-width:210px;aspect-ratio:5/8}.ear-card:before{inset:5px}.ear-card:after{inset:8px}}@media(prefers-reduced-motion:reduce){.ear-card{transition:none}.ear-card:hover,.ear-card:focus-visible{transform:none}}";
// the pictures: today's three rounds (a note each, ticked when done), a paper with its tests, the nine skills with one picked, one note up a ladder of grades
function EarCardPic({ id, done = 0 }) {
  const C = '#e4572e', note = (x, on) => <g key={x}><path d={`M${x + 7.6} 58V20`} stroke="currentColor" strokeWidth="3.4" strokeLinecap="round"/><path d={`M${x + 7.6} 20c1 9 11 10 9 21`} fill="none" stroke="currentColor" strokeWidth="3.4" strokeLinecap="round"/><ellipse cx={x} cy="60" rx="9" ry="6.8" transform={`rotate(-20 ${x} 60)`} fill={on ? C : 'currentColor'}/></g>;
  return <svg viewBox="0 0 100 84" aria-hidden="true" focusable="false">
    {id === 'day' ? [0, 1, 2].map(k => note(17 + k * 30, k < done))
      : id === 'exam' ? <><rect x="23" y="6" width="54" height="72" rx="6" fill="none" stroke="currentColor" strokeWidth="3.4"/>{[0, 1, 2].map(k => <g key={k}><path d={`M32 ${25 + k * 18}l4.5 4.5 7.5-9`} fill="none" stroke={C} strokeWidth="3.8" strokeLinecap="round" strokeLinejoin="round"/><path d={`M52 ${25 + k * 18}h15`} stroke="currentColor" strokeWidth="3.4" strokeLinecap="round"/></g>)}</>
      : id === 'own' ? [0, 1, 2, 3, 4, 5, 6, 7, 8].map(k => <circle key={k} cx={24 + (k % 3) * 26} cy={16 + Math.floor(k / 3) * 26} r="8.6" fill={k === 4 ? C : 'none'} stroke={k === 4 ? C : 'currentColor'} strokeWidth="3.4"/>)
      : <>{[0, 1, 2, 3].map(k => <path key={k} d={`M${10 + k * 22} ${72 - k * 17}h20`} stroke="currentColor" strokeWidth="4" strokeLinecap="round"/>)}<circle cx="42" cy="42" r="8.6" fill={C}/></>}
  </svg>;
}
const EarDeck = ({ cards }) => <div className="ear-deck"><style>{EAR_DECK_CSS}</style>{cards.map((c, k) => <button key={c.id} type="button" className="ear-card" data-ear-do={c.id} data-main={c.main ? '1' : '0'} {...(c.attr || {})} onClick={c.go}>
  <span className="ix" aria-hidden="true">{k + 1}</span><EarCardPic id={c.id} done={c.done}/><span className="nm">{c.title}</span><span className="ds"><span className="lg">{c.line}</span><span className="sm">{c.word}</span></span><span className="ix r" aria-hidden="true">{k + 1}</span></button>)}</div>;
'''
sub("const EarDo = ({ id, title, line, main, go, attr }) =>", card + "const EarDo = ({ id, title, line, main, go, attr }) =>")
i = s.index("  return <div data-ear-home=\"6\""); j = s.index("\n  </div>;\n", i) + len("\n  </div>;\n")
home = r'''  const known = !!ear && ear.v === 2, L0 = known ? earLevelNow(ear) : null, nxt = plan.next[0] || earPick({ ...pickArgs(), used: plan.done }), work = first ? [] : earWorkOn(ear, nxt && nxt.x.id), then = plan.next.slice(1, 3).map(c => c.x), tmr = plan.next.length ? [] : earPlan({ ...pickArgs(), now: Date.now() + EAR_DAY }).next.map(c => c.x), left = EAR_TODAY - plan.done.length;
  const line = (id, w, l) => <div data-ear-way-line={id} data-skills={l.map(x => x.id).join()} style={{fontSize:17,fontWeight:600,color:'#4a4d86',lineHeight:1.5,textWrap:'balance'}}>{w}{l.map((x, k) => <b key={x.id} style={{color:'var(--navy)',fontWeight:900,whiteSpace:'nowrap'}}>{t(x.en, x.ko)}{k < l.length - 1 ? ', ' : ''}</b>).reduce((a, b) => a.concat(a.length ? [' ', b] : [b]), [])}</div>;
  return <div data-ear-home="7" style={{maxWidth:760,margin:'0 auto'}}>
    <EarAsk>{t('What would you like to do?', '무엇을 할까요?')}</EarAsk>
    <EarDeck cards={[
      first ? { id: 'test', main: true, attr: { 'data-ear-check-start': '' }, title: t('Find my level', '내 단계 찾기'), line: t('Not sure? 14 questions at most.', '잘 모르겠다면, 많아야 14문제.'), word: t('Not sure?', '잘 모르겠다면'), go: () => go('check') }
        : { id: 'day', main: true, done: Math.min(3, plan.done.length), title: t('Practise for today', '오늘 연습하기'), line: !plan.next.length ? t('Done for today ✓', '오늘은 끝 ✓') : plan.done.length ? t(left + ' to go', left + '개 남았어요') : t('Three short rounds, chosen for you.', '골라 드리는 짧은 세 판.'), word: !plan.next.length ? t('Done ✓', '끝 ✓') : plan.done.length ? t(left + ' to go', left + '개 남음') : t('3 rounds', '세 판'), go: () => go('day') },
      { id: 'exam', title: t('Get ready for an exam', '시험 준비하기'), line: ex ? t('Your grade: ' + ex, '내 급수: ' + earGradeName(ex)) : t('Choose your grade.', '급수를 골라요.'), word: ex ? earGradeName(ex) : t('All grades', '모든 급수'), go: () => go('exam') },
      { id: 'own', title: t('Choose for myself', '직접 고르기'), line: t('Nine skills, easy to hard.', '아홉 가지 기술, 쉬운 것부터.'), word: t('9 skills', '아홉 기술'), go: () => go('skills') }]}/>
    {!first && <div data-ear-way="" style={{textAlign:'center',margin:'28px auto 0',maxWidth:520}}>
      {tmr.length ? line('tomorrow', t('Tomorrow: ', '내일: '), tmr) : nxt ? line('next', t('Next: ', '다음: '), [nxt.x]) : null}
      {tmr.length ? null : work.length ? line('work', t('Work on: ', '보충할 것: '), work) : then.length ? line('then', t('Then: ', '그다음: '), then) : null}
      {!known && <div style={{fontSize:15,fontWeight:600,color:'var(--muted)',margin:'12px 0 0'}}>{t('Not sure where you are?', '어느 단계인지 모르겠다면')}</div>}
      <button type="button" className="ghost-btn" data-ear-level-pill={known ? 'known' : 'new'} data-ear-do={known ? 'level' : 'test'} {...(known ? {} : { 'data-ear-check-start': '' })} style={{minHeight:50,padding:'8px 26px',marginTop:known ? 14 : 8,fontSize:17,fontWeight:900,background:'#c0431f',borderColor:'#c0431f',color:'#fff'}} onClick={() => go(known ? 'result' : 'check')}>
        {!known ? t('Find my level', '내 단계 찾기') : L0 < 0 ? t('My level: the start', '내 단계: 시작') : t('My level: about ' + EAR_GRADES[L0], '내 단계: ' + earGradeName(EAR_GRADES[L0]) + '쯤')} ›</button></div>}
  </div>;
'''
s = s[:i] + home + s[j:]
sub("ready = ear && ear.v === 2 && ear.lvl >= 0 ? EAR_GRADES[ear.lvl] : null;", "lvNow = ear && ear.v === 2 ? earLevelNow(ear) : -1, ready = lvNow >= 0 ? EAR_GRADES[lvNow] : null;")

sub("fontSize:30,fontWeight:900,color:'var(--navy)',lineHeight:1.18,textAlign:'center'", "fontSize:'clamp(24px, 6.7vw, 30px)',fontWeight:900,color:'var(--navy)',lineHeight:1.18,textAlign:'center'")
# 3. the list of nine: the level of each, always there
sub("  if (mode === 'skills') { const nx = earPick({ ...pickArgs(), used: earDoneToday(Date.now()) });", "  if (mode === 'skills') { const nx = earPick({ ...pickArgs(), used: earDoneToday(Date.now()) }), at = {}; earLevelRows(ear && ear.v === 2 ? ear : { start: {}, ans: [] }).forEach(r => { at[r.sk.id] = !r.asked ? '' : r.at < 0 ? t('not yet', '아직') : earGradeName(EAR_GRADES[r.at]); });")
a = "here ? <span style={{fontSize:13,fontWeight:900,color:'#c0431f'}}>{t('Next', '다음')}</span> : done ? <span style={{fontSize:13,fontWeight:800,color:'var(--muted)',whiteSpace:'nowrap'}}>{done === st.length ? '✓' : t(done + ' of ' + st.length, st.length + '개 중 ' + done)}</span> : null,"
sub(a, "here || at[x.id] ? <span data-ear-skill-at={at[x.id]} style={{display:'block',textAlign:'right',fontSize:13.5,fontWeight:800,lineHeight:1.3,whiteSpace:'nowrap'}}>{here && <span style={{display:'block',fontWeight:900,color:'#c0431f'}}>{t('Next', '다음')}</span>}{at[x.id] && <span style={{color:'var(--navy)'}}>{at[x.id]}</span>}</span> : null,")
sub("const st = earSteps(x), done = st.filter(q => earBest(q.d, q.n) >= 8).length, here = nx && nx.x.id === x.id,", "const here = nx && nx.x.id === x.id,")

# 4. done for today: what comes tomorrow
sub("tm = earPlan({ ...pickArgs(), now: Date.now() + EAR_DAY }).next[0],", "tm = earPlan({ ...pickArgs(), now: Date.now() + EAR_DAY }).next,")
sub("<EarTodayList plan={{ done: p.done, next: [] }}/></div>\n", "<EarTodayList plan={{ done: p.done, next: [] }}/></div>\n      {tm.length > 0 && <div data-today-tomorrow={tm.map(c => c.x.id).join()} style={{textAlign:'center',fontSize:16,fontWeight:600,color:'#4a4d86',lineHeight:1.5,margin:'0 0 16px',textWrap:'balance'}}>{t('Tomorrow: ', '내일: ')}<b style={{color:'var(--navy)',fontWeight:900}}>{tm.map(c => t(c.x.en, c.x.ko)).join(' · ')}</b></div>}\n")

# 5. Sing and see: a quiet microphone is heard, the page shows that it hears you, and says which microphone it is listening to
sub("if (Math.sqrt(e / b.length) < 0.006) return 0;", "if (Math.sqrt(e / b.length) < 0.0015) return 0;")
sub("const M = useRef({}), tm = useRef([]), tr = useRef(tune)", "const [dev, setDev] = useState({ name: '', list: [] });\n  const M = useRef({}), tm = useRef([]), tr = useRef(tune)")
sub("  const turnOn = async () => { setMic('wait');", "  const turnOn = async (id) => { if (M.current.stream) off(); setMic('wait'); setPhase('ready'); setRes(null);")
sub("getUserMedia({ audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false } });", "getUserMedia({ audio: { ...(typeof id === 'string' ? { deviceId: { exact: id } } : {}), echoCancellation: false, noiseSuppression: false, autoGainControl: true } });")
sub("buf: new Float32Array(2048) }; setMic('on');", "buf: new Float32Array(2048) }; setMic('on');\n"
    "      try { const tk = stream.getAudioTracks()[0], me = (tk.getSettings && tk.getSettings().deviceId) || '', l = (await navigator.mediaDevices.enumerateDevices()).filter(d => d.kind === 'audioinput' && d.label && d.deviceId !== 'default' && d.deviceId !== 'communications').map(d => ({ id: d.deviceId, name: d.label })), nm = (tk.label || '').replace(/^Default - /, ''); setDev({ name: nm, me: (l.find(d => d.id === me) || l.find(d => d.name === nm) || {}).id || '', list: l }); } catch (e) {}\n     ")
sub("c: null, hold: 0, T: 0, got: [] }), [res, setRes]", "c: null, hold: 0, T: 0, got: [], v: 0 }), [res, setRes]")
sub("let at = 0, on = 0, prev = performance.now(),", "let vol = 0, at = 0, on = 0, prev = performance.now(),")
sub("T: (now - t0) / 1000, got: got.slice() });", "T: (now - t0) / 1000, got: got.slice(), v: vol, heard });")
sub("m.an.getFloatTimeDomainData(m.buf);\n", "m.an.getFloatTimeDomainData(m.buf); { let e = 0; for (let i = 0; i < m.buf.length; i += 2) e += m.buf[i] * m.buf[i]; const db = 10 * Math.log10(e * 2 / m.buf.length + 1e-9), x = Math.max(0, Math.min(1, (db + 60) / 45)); vol = Math.max(x, vol * 0.86); }\n")
sub("!res.heard ? t('I could not hear you. A little louder', '소리가 안 들려요. 조금 더 크게')", "!res.heard ? t('I could not hear you', '소리가 안 들렸어요')")
sub("(view.c == null ? (n > 1 ?", "(view.c == null ? !view.heard && view.T > 3.5 ? t('I cannot hear you yet', '아직 소리가 안 들려요') : (n > 1 ?")
sub("        <div style={{visibility:phase === 'play' || (res && res.ok) ? 'hidden' : 'visible',marginTop:8}}>", "        <div data-sing-vol={live ? Math.round(view.v * 100) : ''} aria-hidden=\"true\" style={{width:'60%',maxWidth:240,height:8,borderRadius:4,background:'var(--navy-line)',overflow:'hidden',margin:'10px auto 0',visibility:live ? 'visible' : 'hidden'}}><div style={{height:'100%',borderRadius:4,background:N,width:Math.round((view.v || 0) * 100) + '%'}}/></div>\n"
    "        {((live && !view.heard && view.T > 3.5) || (res && !res.heard)) && dev.name && <div data-sing-dev={dev.name} style={{fontSize:15,fontWeight:600,color:'#4a4d86',lineHeight:1.45,margin:'10px auto 0',maxWidth:400,textWrap:'balance'}}>{t('Listening to: ', '듣고 있는 마이크: ')}{dev.list.length < 2 ? <b style={{color:N}}>{dev.name}</b> : <div style={{marginTop:6}}><select data-sing-pick=\"\" aria-label={t('Microphone', '마이크')} value={dev.me} onChange={(e) => { const v = e.target.value; if (v) turnOn(v); }} style={{font:'inherit',fontSize:16,fontWeight:700,color:N,maxWidth:'100%',minHeight:46,padding:'8px 12px',borderRadius:12,border:'1.5px solid ' + N,background:'#fff'}}>{!dev.me && <option value=\"\">{dev.name}</option>}{dev.list.map(d => <option key={d.id} value={d.id}>{d.name}</option>)}</select></div>}<div style={{marginTop:6}}>{dev.list.length > 1 ? t('No bar when you sing? Choose another one, or unplug what is in the headphone socket.', '불러도 막대가 안 움직이면 다른 마이크를 고르거나, 이어폰 구멍에 꽂힌 것을 빼 봐요.') : t('No bar when you sing? Unplug anything in the headphone socket, then try again.', '불러도 막대가 안 움직이면 이어폰 구멍에 꽂힌 것을 빼고 다시 해 봐요.')}</div></div>}\n"
    "        <div style={{visibility:phase === 'play' || (res && res.ok) ? 'hidden' : 'visible',marginTop:8}}>")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p87')
