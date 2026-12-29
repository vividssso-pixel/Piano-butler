#!/usr/bin/env python3
"""p86 (29 Dec 2026, her 16:50): the pages around the questions, walked through as a newcomer. "I don't know" goes straight on; today's list says what each round is, with the
reason in a word; the level test has one name everywhere (Find my level, never "the ear check"); a step's grade is on its own line, no dot left hanging. Run after p85, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'earDunno' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:110]))
    s = s.replace(a, b)
# 1. "I don't know" is an answer: straight on (a double tap must not skip a question that nobody has seen)
sub("  const next = () => { stopClicks(); if (!nx) { const e = earCheckSum(ans); saveEarCheck(e); earRunSave(null); onDone(e); return; } const s = earSteps(nx.sk)[nx.j]; setCur(nx); setGiven(null); setQ(earFreshQ(s.conc, s.lv, null)); };",
    "  const shown = useRef(0); useEffect(() => { shown.current = Date.now(); }, [q]);\n"
    "  const go = (n, all) => { stopClicks(); if (!n) { const e = earCheckSum(all); saveEarCheck(e); earRunSave(null); onDone(e); return; } const s = earSteps(n.sk)[n.j]; setCur(n); setGiven(null); setQ(earFreshQ(s.conc, s.lv, null)); };\n"
    "  const next = () => go(nx, ans);\n"
    "  const earDunno = () => { if (given || Date.now() - shown.current < 500) return; const a = ans.concat([{ id: cur.sk.id, j: cur.j, g: earStageNo(step), ok: false, two: !!EAR_TWO[step.d + ':' + step.n] }]); setAns(a); earRunSave(a); go(earCheckNext(a), a); };")
sub("data-ear-check-dunno onClick={() => answer(null)}>", "data-ear-check-dunno onClick={earDunno}>")
# 2. today's list: what each round is; why, in a word, at the end of the row
i = s.index("const earWhy = (c) => c.why === 'fix'"); j = s.index("\n// the three rounds as a list", i)
s = s[:i] + "const earWhy = (c) => c.why === 'fix' || c.why === 'hard' ? t('not yet', '아직') : c.why === 'back' ? t('easier first', '쉬운 것부터') : c.why === 'due' ? t(c.days === 1 ? 'yesterday' : c.days + ' days ago', c.days + '일 전') : c.why === 'sure' ? t('to be sure', '확인') : c.why === 'old' ? t('once more', '한 번 더') : t('new', '새로워요');" + s[j:]
sub("lineHeight:1.35}}>{done ? (c.q.name.replace(/[?.]$/, '') === t(c.x.en, c.x.ko) ? '' : c.q.name) : earWhy(c)}</span></span>", "lineHeight:1.35}}>{c.q.name.replace(/[?.]$/, '') === t(c.x.en, c.x.ko) ? '' : c.q.name}</span></span>")
sub("{earOf5(c.score)}/5</span> : <span/>}</div>;", "{earOf5(c.score)}/5</span> : <span style={{fontSize:13,fontWeight:800,color:'var(--muted)',whiteSpace:'nowrap'}}>{earWhy(c)}</span>}</div>;")
sub("data-ear-check-see=\"\" style={{marginTop:10,minHeight:46,padding:'6px 18px'}}", "data-ear-check-see=\"\" style={{display:'block',margin:'10px auto 0',minHeight:46,padding:'6px 18px'}}")
sub("data-ear-check-start=\"\" style={{marginTop:10,minHeight:46,padding:'6px 18px'}}", "data-ear-check-start=\"\" style={{display:'block',margin:'10px auto 0',minHeight:46,padding:'6px 18px'}}")
# 3. one name
sub("t('Free now: the ear check, the first test of every grade,", "t('Free now: Find my level, the first test of every grade,")
# 4. the grade under the step's name; one line where one line does
sub("{s.tag ? <span data-step-tag style={{fontSize:12,fontWeight:700,color:'var(--muted)'}}> · {s.tag}</span> : null}", "{s.tag ? <span data-step-tag style={{display:'block',fontSize:12.5,fontWeight:700,color:'var(--muted)'}}>{s.tag}</span> : null}")
sub("Tap a test to practise it, one small step at a time.", "Tap a test to practise it, step by step.")
# 5. a small, short phone: what it was must stand above the foot
sub("  '@media (prefers-reduced-motion:reduce){[data-ep] *{animation:none!important}}'].join('');", "  '@media (max-width:350px){[data-ep] [data-ep-wrong]{font-size:14px!important}}@media (max-width:480px) and (max-height:620px){[data-ep] p[style*=\"font-size: 15px\"][style*=\"text-align: center\"],[data-ep] .try-box>div:first-child{font-size:20px!important;margin-bottom:8px!important}[data-ep] .choice-btn{min-height:52px}}',\n  '@media (prefers-reduced-motion:reduce){[data-ep] *{animation:none!important}}'].join('');")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p86')
