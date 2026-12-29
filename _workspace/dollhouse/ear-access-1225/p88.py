#!/usr/bin/env python3
"""p88 (29 Dec 2026, her 18:50 "체크한거 디포트로 바꿀 수있는 옵션은?"): start over, at the foot of My level, asked once more before anything is cleared. A student's own link keeps the practice
(it is saved with the link): there only the level goes. Also: two devices keep the later level; figures in the serif titles stand as high as the letters. Run after p87, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'earStartOver' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:110]))
    s = s.replace(a, b)
sub("function EarCheckResult({ ear, onGrade, onSkill, onStart, onAgain }) {", """// p88: back to the first visit. all: the level, the exam grade and every ear round kept in this browser; a student's own link (all false): the level only, for the practice is saved with the link.
// The level is not just taken away: an empty one with its date stays, or another device would bring the old one back
function earStartOver(all) {
  try { sessionStorage.removeItem(EAR_RUN_KEY); } catch (e) {}
  try { const p = loadPlace() || {}, rest = Object.keys(p).some(k => k !== 'ear'); if (all && !rest) localStorage.removeItem(PLACE_KEY); else localStorage.setItem(PLACE_KEY, JSON.stringify({ ...p, ear: { cleared: 1, at: Date.now() } })); } catch (e) {}
  if (!all) return;
  try { const r = loadRecords(); Object.keys(r).forEach(k => { if (/^(listen-|ear-prep\\|)/.test(k)) delete r[k]; }); localStorage.setItem(REC_KEY, JSON.stringify(r)); } catch (e) {}
  [EXAM_KEY, AURAL_KEY, RR_KEY, EAR_SEEN_KEY, EAR_GUIDE_KEY, 'pb_sing_v1'].forEach(k => { try { localStorage.removeItem(k); } catch (e) {} });
}
function EarStartOver({ all, onDone }) {
  const [ask, setAsk] = useState(false);
  return <div data-ear-over={ask ? 'ask' : ''} style={{textAlign:'center',margin:'26px 0 0'}}>
    {!ask ? <button type="button" data-ear-over-ask="" onClick={() => setAsk(true)} style={{font:'inherit',fontSize:15,fontWeight:700,color:'#4a4d86',background:'none',border:'none',textDecoration:'underline',textUnderlineOffset:3,minHeight:44,padding:'8px 14px',cursor:'pointer'}}>{all ? t('Start over', '처음부터 다시') : t('Clear my level', '내 단계 지우기')}</button>
      : <div style={{border:'1.5px solid var(--navy-line)',borderRadius:16,background:'#fff',padding:'16px 18px'}}>
        <div style={{fontSize:16,fontWeight:700,color:'var(--navy)',lineHeight:1.45,margin:'0 0 12px',textWrap:'balance'}}>{all ? t('Clear your level, your exam grade and all your ear practice on this device? It cannot be brought back.', '이 기기의 단계, 시험 급수, 청음 연습 기록을 모두 지울까요? 되돌릴 수 없어요.') : t('Clear your level? Your practice stays.', '내 단계를 지울까요? 연습 기록은 남아요.')}</div>
        <div style={{display:'flex',gap:10,justifyContent:'center',flexWrap:'wrap'}}><button type="button" className="primary-btn" data-ear-over-no="" style={{width:'auto',minHeight:48,padding:'8px 26px',fontSize:16}} onClick={() => setAsk(false)}>{t('Keep it', '그대로 두기')}</button>
          <button type="button" className="ghost-btn" data-ear-over-yes="" style={{minHeight:48,padding:'8px 26px',fontSize:16,color:'#c0431f',borderColor:'#c0431f'}} onClick={() => { earStartOver(all); onDone(); }}>{t('Clear', '지우기')}</button></div></div>}</div>;
}
function EarCheckResult({ ear, onGrade, onSkill, onStart, onAgain, onOver }) {""")
sub("data-ear-again=\"\" onClick={onAgain}>Find my level again</button></div>\n", "data-ear-again=\"\" onClick={onAgain}>Find my level again</button></div>\n    {onOver && <EarStartOver all={!syOwner() && !studentLinkHere()} onDone={onOver}/>}\n")
sub("onAgain={() => setMode('check')}/>\n  </div>;", "onAgain={() => setMode('check')} onOver={() => { setEar(null); setSk(null); setMode('home'); top(); }}/>\n  </div>;")
sub("const earSend = (name, p) =>", "const studentLinkHere = () => { try { return !!(localStorage.getItem('pb_link_token_v1') || learnerWho()); } catch (e) { return false; } };\nconst earSend = (name, p) =>")
sub("  if (store === 'place') return syNum(L.at) >= syNum(R.at) ? L : R;   // the later placement", "  if (store === 'place') { const W = syNum(L.at) >= syNum(R.at) ? L : R, a = L.ear, b = R.ear, e = syIsObj(a) && syIsObj(b) ? (syNum(a.at) >= syNum(b.at) ? a : b) : syIsObj(a) ? a : b; return syIsObj(e) ? { ...W, ear: e } : W; }   // the later placement; the ear level has its own date (p88)")
sub("<div data-ear-only={g || 'hub'} data-ear-who={who}>", "<div data-ear-only={g || 'hub'} data-ear-who={who} style={{fontVariantNumeric:'lining-nums'}}>")
sub("<span style={{whiteSpace:'nowrap'}}>{L < 0 ? 'Everyone begins here.'", "<span>{L < 0 ? 'Everyone begins here.'")   # too long for one line at 320 px
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p88')
