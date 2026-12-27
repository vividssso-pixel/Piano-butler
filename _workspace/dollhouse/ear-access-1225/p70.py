#!/usr/bin/env python3
"""p70 (her 27 Dec 2026 18:12): a tap on a rest is shown and counted; one count-in, not two; the ear home says what each part is for.
Run after p68, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'cueBars' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
# 1. rests: ✓ under a rest that was kept, ✗ under one that was tapped
sub("caught = useRef({}), fbT = useRef(null), want = useRef(null);\n", "caught = useRef({}), fbT = useRef(null), want = useRef(null), hitRest = useRef({});\n")
sub("const clear = () => { setNm({}); setFb(null); caught.current = {}; want.current = null; };\n  const arm = (T, r, ws, tol) => { clear(); want.current = { ws, tol };",
    "const clear = () => { setNm({}); setFb(null); caught.current = {}; hitRest.current = {}; want.current = null; };\n"
    "  // rests (p70): [from, to, its place]; a tap that catches no note and falls in a rest is that rest's ✗; a rest kept quiet gets ✓\n"
    "  const arm = (T, r, ws, tol, rests = []) => { clear(); want.current = { ws, tol, rests }; rests.forEach(([, b, j]) => T.at(r, b, () => { if (!hitRest.current[j]) setNm(m => ({ ...m, [j]: '✓' })); }));")
sub("flash('ok'); return best; } flash('no'); return null; };",
    "flash('ok'); return best; } const q = (W.rests || []).find(([a, b]) => tp >= a && tp < b); if (q) { hitRest.current[q[2]] = true; setNm(m => ({ ...m, [q[2]]: '✗' })); } flash('no'); return null; };")
sub("marks[j] = caught.current[j] ? '✓' : '✗'; }); return { hits, total: W.ws.length, extra: Math.max(0, nTaps - hits), marks }; };",
    "marks[j] = caught.current[j] ? '✓' : '✗'; }); const rs = W.rests || []; rs.forEach(([, , j]) => { marks[j] = hitRest.current[j] ? '✗' : '✓'; }); return { hits, total: W.ws.length, extra: Math.max(0, nTaps - hits), marks, rests: rs.length, onRest: rs.filter(([, , j]) => hitRest.current[j]).length }; };")
sub("r.want = ws.map(x => x[0]); r.tol = tol; live.arm(T, r, ws, tol);\n    T.at(r, g - 0.15, () => setPhase('play'));\n    T.at(r, g + srhBeats",
    "r.want = ws.map(x => x[0]); r.tol = tol;\n    const end = g + srhBeats(items) * r.spb; live.arm(T, r, ws, tol, snd.map((x, i) => [x, i]).filter(([x]) => x.rest).map(([x, i]) => { const b = g + (x.b + x.d) * r.spb; return [g + x.b * r.spb - tol, b > end - 0.01 ? b + 0.14 : b - tol, i]; }));\n"
    "    T.at(r, g - 0.15, () => setPhase('play'));\n    T.at(r, g + srhBeats")
sub("{ big: res.hits + ' / ' + res.total + (res.ok ? ' ✓' : ''), small: res.ok ? t('Every note, on time', '모든 음표를 제때 쳤어요') : res.extra ? t('Too many taps', '더 많이 쳤어요') : t('See the ✗', '✗를 봐요'), tone: res.ok ? 'ok' : 'no' }\n    : {};\n  const marks",
    "{ big: (res.hits + res.rests - res.onRest) + ' / ' + (res.total + res.rests) + (res.ok ? ' ✓' : ''), small: res.ok ? (res.rests ? t('Every note and every rest', '음표도 쉼표도 모두 맞았어요') : t('Every note, on time', '모든 음표를 제때 쳤어요')) : res.onRest ? t('Do not tap on a rest', '쉼표에서는 치지 않아요') : res.extra && res.hits === res.total ? t('One tap for each note', '음표마다 한 번만 쳐요') : t('See the ✗', '✗를 봐요'), tone: res.ok ? 'ok' : 'no' }\n    : {};\n  const marks")
sub("👏 My turn: two bars of count-in, clicks on every beat, each note lit as it comes, ✓ / ✗ under it at the tap; a tap on a rest\n// is an extra.",
    "👏 My turn: one count-in, clicks on every beat, each note lit as it comes, ✓ / ✗ under it at the tap; a rest gets ✓ when it is\n// kept quiet and ✗ when it is tapped (p70).")
# 2. one count-in: a bar; in two-time four beats, since two clicks are gone too soon
sub("const cueCount = (T, r, setLeft) =>", "const cueBars = (top) => (top <= 2 ? 2 : 1);   // her 27 Dec 18:12: once is enough; two-time counts four\nconst cueCount = (T, r, setLeft) =>")
sub("play1(2, () => { setHeard(", "play1(cueBars(srhTop(items)), () => { setHeard(")
sub("silent: true, leadBars: 2 }", "silent: true, leadBars: cueBars(srhTop(items)) }")
sub("bpm: L4_CLAP_BPM, accent: true, leadBars: 2 }", "bpm: L4_CLAP_BPM, accent: true, leadBars: cueBars(srhTop(items)) }")
sub("leadClicks: true, accent: true, leadBars: 2 }", "leadClicks: true, accent: true, leadBars: cueBars(srhTop(items)) }")
sub("bpm: RR_BPM, leadBars: 2,", "bpm: RR_BPM, leadBars: cueBars(L.top),", 2)
sub("n = EBK_PLAN.length * m, lead = 2 * m, nQuiet", "n = EBK_PLAN.length * m, lead = cueBars(m) * m, nQuiet")
sub("plRun(2 * top + n, { lead: 2 * top, top, bpm: TS_BPM", "plRun(cueBars(top) * top + n, { lead: cueBars(top) * top, top, bpm: TS_BPM")
# 3. the home: three parts, each with its name and one line on what it is for
sub("t('Listen, sing, choose: one small step at a time.', '듣고, 부르고, 골라요: 한 번에 작은 한 걸음.')", "t('A little every day, or get ready for an exam.', '매일 조금씩, 또는 시험 준비.')")
sub("function EarSkillsHome({ onGrade, onInner }) {",
    "function EarPart({ id, title, line, first }) { return <div data-ear-part={id} style={{margin:(first ? 0 : 34) + 'px 2px 11px'}}><h2 style={{fontFamily:\"'Playfair Display', Georgia, serif\",fontSize:25,fontWeight:900,color:'var(--navy)',lineHeight:1.15,margin:0}}>{title}</h2><div style={{fontSize:15.5,fontWeight:600,color:'#4a4d86',lineHeight:1.4,marginTop:4,textWrap:'pretty'}}>{line}</div></div>; }\nfunction EarSkillsHome({ onGrade, onInner }) {")
sub("return <div data-ear-home=\"5\">\n", "return <div data-ear-home=\"5\">\n    <EarPart id=\"day\" first title={t('Every day', '매일 연습')} line={t('No level to choose. We find it for you.', '단계를 고르지 않아요. 맞는 단계를 찾아 드려요.')}/>\n")
sub("t('Nine questions, about 3 minutes. After that, each day’s practice is chosen for you.', '아홉 문제, 3분쯤. 그다음부터는 매일 연습할 것을 골라 드려요.')",
    "t('Nine questions, about 3 minutes. Not an exam: it finds where you start.', '아홉 문제, 3분쯤. 시험이 아니에요. 어디서 시작할지 찾아 줘요.')")
sub("    <div data-ear-exam style={{margin:'14px 0 2px'}}>\n      <div style={{fontSize:12,fontWeight:900,letterSpacing:'0.1em',textTransform:'uppercase',color:'var(--coral)',margin:'0 2px 7px'}}>{t('Your exam grade', '내 시험 급수')}</div>\n",
    "    <EarPart id=\"exam\" title={t('For your exam', '시험 준비')} line={t('Choose your grade to practise its listening tests.', '급수를 고르면 그 급수의 청음 시험을 연습해요.')}/>\n    <div data-ear-exam>\n")
i = s.index("    {full && <button type=\"button\" data-ear-singone"); j = s.index("    <button type=\"button\" data-ear-read onClick"); k = s.index("    <button type=\"button\" data-ear-skills onClick")
sing, read, rest = s[i:j], s[j:k], s[k:]; e = rest.index("    </button>\n") + len("    </button>\n"); skl, rest = rest[:e], rest[e:]
def row(b, ot, on, name, line):
    a = b.index("      <span><span style={{display:'block',fontSize:12"); z = b.index("      <span style={{fontSize:22,fontWeight:900}}>›</span>")
    assert ot in b and on in b
    return b[:a] + "      <span><span style={{display:'block',fontSize:17,fontWeight:900}}>{t(" + name + ")}</span>\n        <span style={{display:'block',fontSize:14.5,fontWeight:600,color:'#4a4d86',lineHeight:1.4,marginTop:2}}>{t(" + line + ")}</span></span>\n" + b[z:]
read = row(read, 'Rhythm reading', '8 levels', "'Rhythm reading', '리듬 읽기'", "'See a rhythm, tap it. Easy to hard.', '리듬을 보고 쳐요. 쉬운 것부터.'").replace('marginTop:12', 'marginTop:0')
skl = row(skl, 'All skills', 'Choose your own step', "'All nine skills', '아홉 가지 기술'", "'Every exercise by skill, easy to hard.', '기술마다 모든 연습, 쉬운 것부터.'").replace('marginTop:12', 'marginTop:8')
sing = row(sing, 'Sing and see', 'a short tune', "'Sing and see (trial)', '부르고 보기 (시험판)'", "'Sing a note and see if you are on it.', '음을 부르고 맞는지 눈으로 봐요.'").replace('marginTop:12', 'marginTop:8')
s = s[:i] + "    <EarPart id=\"own\" title={t('Choose for yourself', '직접 고르기')} line={t('Extra practice, whenever you like.', '하고 싶을 때 더 연습해요.')}/>\n" + read + skl + sing + rest
sub("    {H1(t(num + ' ear tests', '청음 시험 ' + N + '가지'))}\n", "    {H1(t(num + ' listening tests', '청음 시험 ' + N + '가지'))}\n    <div style={{fontSize:15.5,fontWeight:600,color:'#4a4d86',lineHeight:1.4}}>{t('Tap a test to practise it, one small step at a time.', '시험을 누르면 작은 단계로 나눠 연습해요.')}</div>\n")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p70')
