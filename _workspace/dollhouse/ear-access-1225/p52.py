#!/usr/bin/env python3
"""p52: the reward on a second step (her 25 Dec 2026 20:31 "응 좋은 생각이야"): Sing it back, step 1 (same or different tune).
The four notes just heard, a scale step higher, the four notes again, then home: E D C. Our own few bars; no other step gets one.
On top of p51."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'function EarRewardTune' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep("const EAR_REWARD = { 'ear-prep:2': EarRewardRhythm };\n", """// the same for a tune: [beat, length, step of the scale (1 = C), which of the four notes]. Each half bar takes the chord of its first note:
// C, E, G: C major; D, F: G7; A: F major.
const ERT_SEMI = [null, 0, 2, 4, 5, 7, 9], ERT_CH = { C: [-24, [-12, -8, -5]], G: [-17, [-13, -10, -7]], F: [-19, [-12, -7, -3]] };
const ertTune = (a) => [0, 1, 0].flatMap((up, b) => a.map((f, j) => [b * 4 + j, 1, f + up, j])).concat([[12, 1, 3, -1], [13, 1, 2, -1], [14, 2, 1, -1]]);
const ertChord = (f) => ERT_CH[f === 6 ? 'F' : f === 2 || f === 4 ? 'G' : 'C'];
const ertEvents = (a) => { const T = ertTune(a), ev = T.map(([at, len, f]) => ({ at, len, keys: [ERT_SEMI[f]], vol: 0.2 }));
  for (let at = 0; at < 12; at += 2) { const c = ertChord(T.find(x => x[0] === at)[2]); ev.push({ at, len: 1.8, keys: [c[0]], vol: 0.09 }, { at: at + 1, len: 0.8, keys: c[1], vol: 0.045 }); }
  return ev.concat([{ at: 12, len: 0.9, keys: [-24, -12, -8], vol: 0.06 }, { at: 13, len: 0.9, keys: [-17, -13, -7], vol: 0.06 }, { at: 14, len: 2, keys: [-24, -12, -8, -5], vol: 0.06 }]); };
function EarRewardTune({ qs }) {
  const T = useSpTimers(), [on, setOn] = useState(false), [lit, setLit] = useState(-1);
  const a = useMemo(() => { const n = (c) => c.reduce((x, f, j) => x + (j ? Math.abs(f - c[j - 1]) : 0), 0), ok = qs.filter(x => x.ok && x.q.a).map(x => x.q.a); return ok.sort((x, y) => n(y) - n(x))[0] || null; }, []);
  const play = () => { if (!a) return; T.clear(); const r = spPlay(ertEvents(a), ERW_BPM); if (!r) return; setOn(true); setLit(-1);
    ertTune(a).forEach(([at, , , k]) => T.at(r.ms(at), () => setLit(k))); T.at(r.end + 100, () => { setOn(false); setLit(-1); }); };
  useEffect(() => { const x = setTimeout(play, 1100); return () => clearTimeout(x); }, []);
  if (!a) return null;
  return <button type="button" data-ear-reward={on ? 'on' : 'off'} onClick={play} style={{display:'block',width:'100%',boxSizing:'border-box',font:'inherit',color:'var(--navy)',cursor:'pointer',border:'2px solid var(--navy-line)',borderRadius:18,background:'#fff',padding:'14px 16px 16px',margin:'0 0 18px',animation:'epUp 0.4s ease 0.6s both'}}>
    <span style={{display:'block',fontSize:16,fontWeight:900}}>{t('Your four notes, now a tune', '방금 들은 네 음이 곡이 됐어요')}</span>
    <span style={{position:'relative',display:'block',height:78,margin:'12px 0 12px'}}>{a.map((f, j) => <span key={j} style={{position:'absolute',left:'calc(' + j * 25 + '% + 2px)',width:'calc(25% - 4px)',bottom:(f - 1) * 12,height:26,borderRadius:10,background:lit === j ? 'var(--coral)' : '#e3e3ef',transform:lit === j ? 'translateY(-4px)' : 'none',transition:'transform 0.12s, background 0.12s'}}/>)}</span>
    <span style={{display:'block',fontSize:14,fontWeight:800,color:'var(--muted)'}}>{on ? '♪' : t('▶ Hear it again', '▶ 다시 듣기')}</span>
  </button>;
}
const EAR_REWARD = { 'ear-prep:2': EarRewardRhythm, 'ear-prep:3': EarRewardTune };
""")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p52 applied to', F)
