#!/usr/bin/env python3
# p45 (her 24 Dec 23:06 "고쳐줘 너 추천대로": the small open points of the reviewer; on top of 7bdd521):
#   1. One name a test in the ladder, the grade page, the mock exam and the box: "Hum the home note", "Sing five or six notes back",
#      "The lower part, with passing notes".
#   2. The three rhythms of a clap test are drawn at one scale, from one left edge (each was fitted to its own width);
#      on a phone (under 480 px) each is two lines of two bars, so the notes are about twice as big.
#   3. After a round: the way on ("Step 2 ›") is the big button and "Go again" the quiet one; under 4 of 5 the step says what opens the next one.
#   4. Rows that read the same say what is new (from the grade's own passages: dotted crotchets; dotted quavers and rests; triplets and semiquavers).
#   5. The tests part 2 did not change (intervals at Grade 6, positions, cadences): one heading and one result line in the ear pages, as the others.
# Usage: python3 p45.py drills.src.html      (then tools/precompile.js)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(P, encoding='utf-8').read()
n0 = len(s)
def rep(old, new, count=1):
    global s
    c = s.count(old)
    if c != count:
        raise SystemExit('p45: expected %d of %r, found %d' % (count, old[:90], c))
    s = s.replace(old, new)
def infn(start, old, new):
    """inside the function that begins with `start` (to its closing line): one `old` becomes `new`"""
    global s
    if s.count(start) != 1:
        raise SystemExit('p45: anchor %r found %d times' % (start[:60], s.count(start)))
    i = s.index(start); j = s.index('\n}\n', i); b = s[i:j]
    if b.count(old) != 1:
        raise SystemExit('p45: in %r, %r found %d times' % (start[:40], old[:50], b.count(old)))
    s = s[:i] + b.replace(old, new) + s[j:]

# 1. one name a test
rep("""{ id: 'home', en: 'Find the home note', ko: '집 음 찾기',""", """{ id: 'home', en: 'Hum the home note', ko: '집 음 흥얼거리기',""")
rep("""'listen-write:1': ['Which note is home?', '어느 음이 집일까요?'],""", """'listen-write:1': ['Hum the home note', '집 음 흥얼거리기'],""")
rep("""title={t('Hum the home note', '집 음을 흥얼거려요')} doIt=""", """title={t('Hum the home note', '집 음 흥얼거리기')} doIt=""")
rep("""{ id: 'psing', en: 'Sing the tune', ko: '가락 따라 부르기',""", """{ id: 'psing', en: 'Sing five or six notes back', ko: '다섯~여섯 음 따라 부르기',""")
rep("""return <EarHearPick title={t('Sing it back', '따라 부르기')} play={() => { const tu = hp.opts[hp.oi], ev = [];""", """return <EarHearPick title={ds.length <= 3 ? t('Sing three notes back', '세 음 따라 부르기') : t('Sing five or six notes back', '다섯~여섯 음 따라 부르기')} play={() => { const tu = hp.opts[hp.oi], ev = [];""")
rep("""title={t('The lower part, passing notes and all', '아랫성부, 경과음까지')}""", """title={t('The lower part, with passing notes', '경과음이 있는 아랫성부')}""", 2)

# 2. the three rhythms at one scale, from one left edge; on a phone each is two lines of two bars (four bars in 280 px were drawn at 0.4 to 0.55)
rep("""  const [pool] = useState(() => whichPool(n, it, i));
  return <EarWhichCore twice title={title}""", """  const [pool] = useState(() => whichPool(n, it, i));
  // p45: under 480 px a passage is two lines (bars 1-2 with the time signature, bars 3-4 with the final bar line); every line of the three at one scale
  const [rows] = useState(() => { const two = typeof window !== 'undefined' && window.innerWidth < 480;
    const cut = (items) => { const ts = items.find(x => x[0] === 'ts'), bars = clapBarsOf(items), k = Math.ceil(bars.length / 2); if (!two || bars.length < 3) return [items];
      const row = (bs, end, withTs) => (withTs && ts ? [ts] : []).concat(bs.flatMap((b, j) => b.concat([[j === bs.length - 1 ? end : '|']]))); return [row(bars.slice(0, k), '|', true), row(bars.slice(k), '||', false)]; };
    return pool.map(j => cut(it(j))); });
  const so = (x) => ({ D: rqD(x), counts: false, hearts: false }), sw = (x) => srhRaw((d) => dY(d), x, so(x)).last + 6, smx = Math.max(...rows.flat().map(sw));
  return <EarWhichCore twice title={title}""")
rep("""draw={(j) => rqStaffEl(it(j), { counts: false, hearts: false })} metre={metre ? it(i)[0][1] : null}""",
    """draw={(j) => <div data-wp-lines={rows[pool.indexOf(j)].length}>{rows[pool.indexOf(j)].map((x, k) => <div key={k} data-wp-staff="" style={{width:(100 * sw(x) / smx) + '%',maxWidth:Math.round(sw(x) * 1.3)}}><SrhStaff full items={x} o={so(x)}/></div>)}</div>} metre={metre ? it(i)[0][1] : null}""")

# 3. after a round: the way on is the big button
rep("""<button className="primary-btn" onClick={start}>{t('Go again', '다시 하기')}</button>""", """<button className={ear ? 'ghost-btn' : 'primary-btn'} onClick={start}>{t('Go again', '다시 하기')}</button>""")
rep("""{j < lastJ ? <button type="button" className="primary-btn" style={{width:'auto',padding:'7px 14px'}} onClick={() => setOpen(j + 1)}>{t('Step ' + (j + 2) + ' ›', (j + 2) + '단계 ›')}</button>
              : <button type="button" className="primary-btn" style={{width:'auto',padding:'7px 14px'}} onClick={onDone}>{doneLabel}</button>}</div>}""",
    """{j < lastJ ? <button type="button" className="primary-btn" data-step-on="" style={{width:'auto',minHeight:48,padding:'10px 24px',fontSize:16}} onClick={() => setOpen(j + 1)}>{t('Step ' + (j + 2) + ' ›', (j + 2) + '단계 ›')}</button>
              : <button type="button" className="primary-btn" data-step-on="" style={{width:'auto',minHeight:48,padding:'10px 24px',fontSize:16}} onClick={onDone}>{doneLabel}</button>}</div>}
          {b != null && b < 8 && <div data-step-notyet="" style={{fontSize:14,fontWeight:800,color:'var(--navy)',background:'#fff',border:'1.5px solid var(--navy-line)',borderRadius:12,padding:'8px 12px',margin:'0 0 8px'}}>{j < lastJ ? t(earOf5(b) + ' of 5 so far. 4 opens step ' + (j + 2) + '.', '지금까지 5개 중 ' + earOf5(b) + '개. 4개면 ' + (j + 2) + '단계가 열려요.') : t(earOf5(b) + ' of 5 so far. 4 makes this test ready.', '지금까지 5개 중 ' + earOf5(b) + '개. 4개면 이 시험은 준비된 거예요.')}</div>}""")

# 4. rows that read the same say what is new (read from each grade's own passages)
rep("""const earDoes = (q) =>""", """const EAR_STEP_NEW = { 'listen-23:2': ['dotted crotchets', '점4분음표'], 'listen-4:15': ['dotted quavers, rests', '점8분음표, 쉼표'], 'listen-5:4': ['triplets, semiquavers', '셋잇단음표, 16분음표'] };   // p45: what a grade's clap passages add
const earDoes = (q) =>""")
rep("""const steps = earSteps(skill).map(q => ({ ...q, tag: q.g ? t(earGradeName(q.g) + ' test', earGradeName(q.g) + ' 시험') : q.stage ? earGradeName(q.stage) : null }));""",
    """const steps = earSteps(skill).map(q => { const nw = EAR_STEP_NEW[q.d + ':' + q.n]; return { ...q, tag: (q.g ? t(earGradeName(q.g) + ' test', earGradeName(q.g) + ' 시험') : q.stage ? earGradeName(q.stage) : '') + (nw ? ' · ' + t(nw[0], nw[1]) : '') || null }; });""")

# 5. the tests not changed in part 2: one heading, one result line (ear pages)
for f in ['L6Question', 'L7Question', 'L8Question']:
    infn('function %s({ q, given, locked, onAnswer, pixel }) {' % f, '>{earQT(cx, q, title)}</p>', '>{cx ? null : title}</p>')
rep("""EAR_DRILL_IDS.includes(drill.id) && /^(home|find)$/.test(q.kind || '')) return null;""", """EAR_DRILL_IDS.includes(drill.id) && (/^(home|find)$/.test(q.kind || '') || (q.answer === 'ok' && /^(pos|cad|iv)$/.test(q.kind || '')))) return null;""")

open(P, 'w', encoding='utf-8').write(s)
print('p45 ok: %d -> %d chars' % (n0, len(s)))
