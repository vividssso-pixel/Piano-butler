#!/usr/bin/env python3
"""p76 (28 Dec 2026). Her 20:58: the rhythms to choose from are hidden until the child asks for them (nothing is shown in the exam, and reading them makes the
clapping easier than it will be). Her 21:00: every test says its kind, as the syllabus does (2026 Manual of Syllabuses, section 21; all 34 tests checked
against it: Grade 3 has four, Rhythm, Melody, Pitch, Pitch). The clap test's name follows the exam's order: clap, then say two or three.
Run after p75, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'EAR_KINDS' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
# 1. hidden until asked for
a = s.index("function EarWhichCore("); b = s.index("function EarWhichPad(", a); c = s[a:b]
def csub(x, y, n=1):
    global c
    if c.count(x) != n: sys.exit('STOP, nothing written (which): expected %d, found %d: %s' % (n, c.count(x), x[:90]))
    c = c.replace(x, y)
csub("// wait, listen (the rhythm is sounding), ask\n", "// wait, listen (the rhythm is sounding), ask\n  const [shown, setShown] = useState(false);   // p76: the rhythms stay hidden until asked for\n")
csub("showOpts = heard && (metre == null || m != null);", "said = heard && (metre == null || m != null), showOpts = said && shown;")
csub("{t('Two or three beats in a bar?', '한 마디에 두 박? 세 박?')}</div>", "{m == null && <>{t('Your turn: clap it.', '이제 쳐 봐요.')}<br/></>}{t('Two or three beats in a bar?', '한 마디에 두 박? 세 박?')}</div>")
csub("    {showOpts && <div>\n", """    {said && !shown && <div data-wp-hidden="" style={{textAlign:'center',margin:metre == null ? '14px 0 0' : '4px 0 0'}}>
      {metre == null && <div style={{fontSize:19,fontWeight:900,color:'var(--navy)',margin:'0 0 4px'}}>{t('Your turn: clap it.', '이제 쳐 봐요.')}</div>}
      <div style={{fontSize:14.5,fontWeight:600,color:'var(--muted)',margin:'0 0 14px'}}>{t('In the exam you see nothing.', '시험에서는 아무것도 안 보여요.')}</div>
      <button type="button" className="primary-btn" data-wp-show="" style={{width:'100%',maxWidth:320,minHeight:52,fontSize:17}} onClick={() => setShown(true)}>{t('Show the rhythms', '리듬 보기')}</button></div>}
    {showOpts && <div>
""")
csub("{t('Clap it back. Which rhythm was it?', '따라 쳐 봐요. 어떤 리듬이었나요?')}", "{t('Which rhythm did you clap?', '어떤 리듬을 쳤나요?')}")
s = s[:a] + c + s[b:]
# 2. the clap test's name, in the exam's order (the rooms' own data, which the books read, is not touched)
NEW = "'Clap it back, then two or three?', '따라 치고, 두 박? 세 박?'"
i = s.index("  'ear-prep:5': ['Which note was it?'"); j = s.index("\n", i); line = s[i:j]; n = line.count("'Two or three? Then clap it back', '두 박? 세 박? 그다음 따라 치기'")
if n < 1: sys.exit('STOP: step names')
s = s[:i] + line.replace("'Two or three? Then clap it back', '두 박? 세 박? 그다음 따라 치기'", NEW) + s[j:]
sub("const auralCfg = (r) => { const g = ROOM_GRADE[r.id]; if (AURAL_CFG[g]) return AURAL_CFG[g]; const tests = auralTestsOf(r);",
    "const auralCfg = (r) => { const g = ROOM_GRADE[r.id]; if (AURAL_CFG[g]) return AURAL_CFG[g]; const tests = auralTestsOf(r).map(x => (x.en === 'Two or three? Then clap it back' ? { ...x, en: 'Clap it back, then two or three?', ko: '따라 치고, 두 박? 세 박?' } : x));")
old = "t('Two or three? Then clap it back', '두 박? 세 박? 그다음 따라 치기')"
if s.count(old) < 1: sys.exit('STOP: pad titles')
s = s.replace(old, 't(' + NEW + ')')
# 3. the kinds
sub("const EAR_SHOW_NAMES = {", """// the syllabus's own kind of each test, in its order (2026 Manual of Syllabuses, section 21)
const EAR_KIND_KO = { Time: '박', Rhythm: '리듬', Melody: '선율', Pitch: '음높이', Harmony: '화성', Memory: '기억' };
const EAR_KINDS = { Prelim: ['Time', 'Rhythm', 'Pitch', 'Pitch'], 'Grade 1': ['Pitch', 'Rhythm', 'Pitch'], 'Grade 2': ['Rhythm', 'Pitch', 'Pitch'], 'Grade 3': ['Rhythm', 'Melody', 'Pitch', 'Pitch'], 'Grade 4': ['Rhythm', 'Pitch', 'Pitch', 'Pitch'],
  'Grade 5': ['Rhythm', 'Pitch', 'Pitch', 'Harmony'], 'Grade 6': ['Pitch', 'Harmony', 'Pitch', 'Harmony'], 'Grade 7': ['Pitch', 'Harmony', 'Memory', 'Pitch'], 'Grade 8': ['Harmony', 'Harmony', 'Memory', 'Pitch'] };
const earKind = (g, i) => { const k = (EAR_KINDS[g] || [])[i]; return k ? t(k, EAR_KIND_KO[k]) : ''; };
const EAR_SHOW_NAMES = {""")
sub("<span style={{minWidth:0}}><span style={{display:'block',fontSize:16,fontWeight:800,lineHeight:1.3}}>{t(T.x.en, T.x.ko)}</span>",
    "<span style={{minWidth:0}}><span data-ear-kind=\"\" style={{display:'block',fontSize:12,fontWeight:900,letterSpacing:'0.08em',textTransform:'uppercase',color:'#c0431f',lineHeight:1.3}}>{earKind(g, i)}</span><span style={{display:'block',fontSize:16,fontWeight:800,lineHeight:1.3}}>{t(T.x.en, T.x.ko)}</span>")
sub("{cap(gn + ' · ' + t('test ' + (open + 1) + ' of ' + N, N + '개 중 ' + (open + 1) + '번째'))}", "{cap(gn + ' · ' + t('test ' + (open + 1) + ' of ' + N, N + '개 중 ' + (open + 1) + '번째') + ' · ' + earKind(g, open))}")
sub("{t('Test ' + (k + 1) + ' of ' + N, N + '개 중 ' + (k + 1) + '번째 시험')}", "{t('Test ' + (k + 1) + ' of ' + N, N + '개 중 ' + (k + 1) + '번째 시험') + ' · ' + earKind(g, k)}")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p76')
