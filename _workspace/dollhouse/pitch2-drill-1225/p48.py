#!/usr/bin/env python3
"""p48 (Dollhouse, 25 Dec 2026): note-names level 6, "Middle C, the five Cs and the octave".

The Library's board request ("Learn Pitch 2 has no drill of its own"), her yes 24 Dec 23:57 ("1,2,3 추천대로") and
25 Dec 09:51 ("가줘"). Address: drills.html?drill=note-names&tab=drill&level=6

What the Handbook teaches on p. 24 (read on the page picture, books/read/pages/p024.webp): "The C nearest the middle is
Middle C. Either side are Bass C and Treble C; further out, Low C and High C." "From one C to the next is an octave."
"The five in the middle, Low C to High C, are the ones you will use most."

The level asks two things, ten questions a round (each of the five names once, and five of the eight octave moves):
  - "Tap Middle C" (Low C, Bass C, Middle C, Treble C, High C);
  - one C is red and named: "Tap the C one octave above (below) the red C".
The picture is the Handbook's own: all 88 keys with a dot on each of the eight Cs, so Middle C is where it is on a piano (the
fourth C) and Low C is the second, not the first. The five Cs "you will use most" have a round button each (48 px; 44 px on
a phone). On a phone a key is about 6 px wide, so the buttons fan out round Middle C, each joined to its own C by a line. A tapped C sounds; an octave
question is heard (the red C, then the C tapped). After the answer the five names stand under their Cs, the right one with a
tick, a wrong pick with a cross.
A fresh reviewer's points are in it (review-p48.md beside this file): the first build drew only five Cs.

Also, in the round code of every drill (lesson mode), found by that reviewer: after a right answer the next question comes by
itself in 2 s, and "Next →" stayed under it; pressing it then swapped the unanswered question, uncounted. Now it goes away.

Not changed: the room "Middle C and the octave" still lists level 3 as its drill (the Library's house.json and the level
books read the rooms' lists); the old first-steps drill does not take the new level.

    python3 p48.py [drills.src.html]
"""
import sys
PATH = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(PATH, encoding='utf-8').read(); n0 = len(s)
def rep(old, new, count=1):
    global s
    c = s.count(old)
    if c != count: raise SystemExit('p48: expected %d of %r, found %d' % (count, old[:80], c))
    s = s.replace(old, new)
if 'function FiveCsQuestion' in s: raise SystemExit('p48: already applied')

# 1. the level, after "Find the key" (its place in the lessons: the keyboard, then Middle C and the octave)
rep("  { n: 2, label: 'White keys · find the key', num: '2', short: ['Find the key', '건반 찾기'],    octaves: 1, black: false, dirs: ['name2key'], time: 8 },\n",
    "  { n: 2, label: 'White keys · find the key', num: '2', short: ['Find the key', '건반 찾기'],    octaves: 1, black: false, dirs: ['name2key'], time: 8 },\n"
    "  { n: 6, label: 'Middle C, the five Cs and the octave', num: '3', short: ['The five Cs', '다섯 개의 도'], octaves: 4, black: false, dirs: ['cfind', 'coct'], own: true, time: 9 },   // p48 (25 Dec): Handbook p. 24's own drill; n stays 6 (addresses and records go by n)\n")

# 2. its questions
rep("function genNoteQuestion(lv, prev) {\n",
    "function genNoteQuestion(lv, prev) {\n  if (lv.dirs[0] === 'cfind') return genFiveCs(lv, prev);\n")

# 3. the page
CODE = r'''// ─── note-names level 6 (p48, 25 Dec 2026): Middle C, the five Cs and the octave ───────────────
// The names are the Handbook's (p. 24): "The C nearest the middle is Middle C. Either side are Bass C and Treble C; further out,
// Low C and High C." k = semitones from Middle C (playKey).
const FIVE_CS = [
  { k: -24, en: 'Low C',    ko: '낮은 도',         den: 'the C two octaves below Middle C', dko: '가운데 도보다 두 옥타브 아래의 도' },
  { k: -12, en: 'Bass C',   ko: '낮은음자리표 도', den: 'the C one octave below Middle C',  dko: '가운데 도보다 한 옥타브 아래의 도' },
  { k: 0,   en: 'Middle C', ko: '가운데 도',       den: 'the C nearest the middle',         dko: '건반 한가운데에 가장 가까운 도' },
  { k: 12,  en: 'Treble C', ko: '높은음자리표 도', den: 'the C one octave above Middle C',  dko: '가운데 도보다 한 옥타브 위의 도' },
  { k: 24,  en: 'High C',   ko: '높은 도',         den: 'the C two octaves above Middle C', dko: '가운데 도보다 두 옥타브 위의 도' },
];
function fiveShuffle(a) { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); const x = a[i]; a[i] = a[j]; a[j] = x; } return a; }
// A deck is a round of ten: each of the five names once, and five of the eight octave moves. The rest of the deck travels with
// the question (q.rest), so a round keeps its own deck whoever else asks for a question meanwhile; when it runs out (the game
// goes on after ten) a new deck is made.
function genFiveCs(lv, prev) {
  const mine = (x) => !!x && (x.dir === 'cfind' || x.dir === 'coct');
  let rest = mine(prev) && Array.isArray(prev.rest) ? prev.rest.slice() : [];
  if (!rest.length) { const all = []; for (let i = 0; i < 5; i++) { if (i < 4) all.push([i, true]); if (i > 0) all.push([i, false]); }
    const oct = fiveShuffle(all).slice(0, 5).map(m => ({ dir: 'coct', from: m[0], up: m[1], want: m[0] + (m[1] ? 1 : -1) }));
    rest = fiveShuffle([0, 1, 2, 3, 4].map(i => ({ dir: 'cfind', want: i })).concat(oct)); }
  const same = (x, y) => mine(x) && mine(y) && x.dir === y.dir && x.want === y.want && x.from === y.from;
  let q = rest.pop();
  if (same(q, prev) && rest.length) { const r = rest.pop(); rest.push(q); q = r; }   // never the same question twice in a row
  return { ...q, rest, uid: Math.random() };
}
function fiveCsLabel(q) {   // read after "it was …" / "정답: …"
  const c = FIVE_CS[q.want], ko = LANG === 'ko';
  return q.dir === 'cfind' ? (ko ? c.dko : c.den) : (ko ? c.ko : c.en);
}
// The picture is the Handbook's own (p. 24): all 88 keys, a dot on each of the eight Cs. So Middle C is where it is on a piano
// (the fourth C, the one nearest the middle), and Low C is the second C, not the first. The five Cs "you will use most" have a
// round button each; on a narrow screen the buttons fan out under the keys (a key is about 6 px wide on a phone).
function FiveCsQuestion({ q, given, locked, onAnswer, pixel }) {
  const done = !!given, ko = LANG === 'ko', oct = q.dir === 'coct';
  const box = useRef(null), [W, setW] = useState(0);
  React.useLayoutEffect(() => { const el = box.current; if (!el) return undefined; const f = () => setW(el.clientWidth); f();
    if (typeof ResizeObserver !== 'undefined') { const ro = new ResizeObserver(f); ro.observe(el); return () => ro.disconnect(); }
    window.addEventListener('resize', f); return () => window.removeEventListener('resize', f); }, []);
  const nm = (i) => ko ? FIVE_CS[i].ko : FIVE_CS[i].en;
  const sound = (i, at) => { const go = () => playKey(FIVE_CS[i].k, 0.6); if (at) setTimeout(go, at); else go(); };
  const pick = (i) => {
    if (locked || (oct && i === q.from)) { sound(i); return; }   // after the answer, and on the red C, a tap only sounds
    if (oct) { sound(q.from); sound(i, 420); } else sound(i);      // an octave question is heard: the red C, then the C you tapped
    onAnswer(i);
  };
  const marks = {};
  if (oct) marks[q.from] = 'start';
  if (done) { marks[q.want] = 'good'; if (!given.ok && given.ans !== null && given.ans !== undefined && given.ans !== q.want) marks[given.ans] = 'bad'; }
  // sizes in px, from the width the picture has
  const w = W || 320, N = 52, kw = w / N, H = Math.round(Math.max(40, Math.min(92, kw * 7.6))), bw = kw * 0.6, bh = H * 0.62, LET = 'CDEFGAB';
  const cAll = (n) => (2 + 7 * n + 0.5) * kw;                 // the middle of C number n of the eight (white keys 2, 9 … 51)
  const cx = (i) => cAll(i + 1);                              // the five with names are the second to the sixth
  const sp = 7 * kw, fan = sp < 60;                           // under 60 px from C to C the buttons cannot stand under their own Cs: they fan out
  const R = fan ? 44 : 48, s = fan ? R + 4 : sp, GAP = fan ? 30 : 18;
  const x0 = fan ? Math.max(2 * s + R / 2 - 8, Math.min(w - 2 * s - R / 2 + 8, cx(2))) : cx(2);   // fanned: the row is centred on Middle C, and stays in the card
  const rx = (i) => fan ? x0 + (i - 2) * s : cx(i);          // the middle of button i
  const outer = !fan || (Math.abs(rx(0) - cx(0)) < Math.abs(rx(0) - cAll(0)) && Math.abs(rx(4) - cx(4)) < Math.abs(rx(4) - cAll(6)));   // a pale dot nearer to a button than the button's own C would mislead: then the outer three have no dot
  const zig = ko || pixel, stack = fan && !zig;   // names: Korean (낮은음자리표 도) and the game's wide letters are too long to stand side by side, so every second name is a line lower; English on a narrow screen in two lines (Middle / C)
  const fs = pixel ? 9 : ko ? (w >= 480 ? 14 : 12) : (w >= 480 ? 15 : 13), lh = Math.ceil(fs * 1.25), nameW = zig ? 2 * s - 8 : Math.min(s, 130), nameH = lh * 2 + 2;
  const FILL = { start: '#e4572e', good: '#dcefe7', bad: '#fbdcd2' }, LINE = { start: '#c0431f', good: '#2e8a6e', bad: '#c8361b' }, DOT = { start: '#fff', good: '#2e8a6e', bad: '#c8361b' };
  const whites = [], blacks = [];
  for (let j = 0; j < N; j++) { const l = LET[(j + 5) % 7], ci = j >= 9 && j <= 37 && (j - 9) % 7 === 0 ? (j - 9) / 7 : -1;
    whites.push({ j, ci });
    if ('CDFGA'.includes(l) && j < N - 1) blacks.push((j + 1) * kw - bw / 2); }
  const dotY = H - Math.max(7, kw * 0.9), dotR = Math.max(2.8, Math.min(4.6, kw * 0.26));
  const ask = pixel ? { fontSize: 11, lineHeight: 1.8, textAlign: 'center', margin: '0 0 12px', minHeight: 40 }
    : { fontSize: w < 300 ? 18 : 20, fontWeight: 700, lineHeight: 1.3, textAlign: 'center', margin: '0 0 14px', minHeight: 56, color: 'var(--text)', display: 'flex', alignItems: 'center', justifyContent: 'center', textWrap: 'balance' };
  const big = pixel ? { color: 'var(--brass)' } : { fontWeight: 900, fontSize: oct ? 'inherit' : w < 300 ? 24 : 28, whiteSpace: 'nowrap' };
  const nameOf = (name) => { const k = name.lastIndexOf(' '); return stack ? <><span style={{display:'block'}}>{name.slice(0, k)}</span><span style={{display:'block'}}>{name.slice(k + 1)}</span></> : <span style={{whiteSpace:'nowrap'}}>{name}</span>; };
  return (
    <div data-five-cs={q.dir} data-fc-want={q.want} data-fc-from={oct ? q.from : undefined}>
      <style>{'.fc-ring{padding:0;border-radius:999px;border:2px solid #26296b;background:#fff;color:#26296b;font-family:inherit;font-weight:900;font-size:17px;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center;touch-action:manipulation;transition:background .2s,border-color .2s,color .2s,transform .08s}'
        + '.fc-ring:active{transform:scale(.93)}.fc-ring[data-fc-state="start"]{background:#e4572e;border-color:#c0431f;color:#fff}.fc-ring[data-fc-state="good"]{background:#2e8a6e;border-color:#2e8a6e;color:#fff}.fc-ring[data-fc-state="bad"]{border-color:#c8361b;color:#c8361b;border-width:2.5px}'
        + '.fc-ring[data-fc-state=""]:hover{background:#ecedf5}.fc-ring:focus-visible{outline:3px solid #26296b;outline-offset:2px}'}</style>
      <p data-fc-ask style={ask}><span>{oct
        ? (ko ? <>빨간 도보다 <b style={big}>한 옥타브 {q.up ? '위' : '아래'}</b>의 도를 눌러요</> : <>Tap the C <b style={big}>one octave {q.up ? 'above' : 'below'}</b> the red C</>)
        : (ko ? <><b style={big}>{nm(q.want)}</b>를 눌러요</> : <>Tap <b style={big}>{nm(q.want)}</b></>)}</span></p>
      <div ref={box} style={{maxWidth:620,margin:'0 auto',position:'relative',height:H + GAP + R + 5 + nameH}}>
        <svg data-fc-keys width={w} height={H + GAP} viewBox={'0 0 ' + w + ' ' + (H + GAP)} role="img" aria-label={t('The piano keyboard: 88 keys, with a dot on each of the eight Cs', '피아노 건반: 건반 88개, 여덟 개의 도마다 점 하나')}
          style={{position:'absolute',left:0,top:0,display:'block',overflow:'visible',touchAction:'manipulation',userSelect:'none'}}>
          {whites.map(k => { const m = k.ci >= 0 ? marks[k.ci] : null; return <rect key={k.j} x={k.j * kw} y="0.5" width={kw} height={H - 1} rx="1.5" fill={m ? FILL[m] : '#fff'} stroke="#26296b" strokeWidth="0.8" style={{transition:'fill 0.25s'}}/>; })}
          {FIVE_CS.map((c, i) => marks[i] ? <rect key={'o' + i} x={cx(i) - kw / 2} y="0.5" width={kw} height={H - 1} rx="1.5" fill="none" stroke={LINE[marks[i]]} strokeWidth="1.8"/> : null)}
          {blacks.map((x, i) => <rect key={'b' + i} x={x} y="0.5" width={bw} height={bh} rx="1" fill="#26296b"/>)}
          {[0, 1, 2, 3, 4, 5, 6, 7].map(n => { const i = n - 1, named = i >= 0 && i <= 4, m = named ? marks[i] : null;
            return named || outer ? <circle key={'d' + n} data-fc-dot={n} cx={cAll(n)} cy={dotY} r={dotR} fill={m ? DOT[m] : '#26296b'} opacity={named ? 1 : 0.35} style={{transition:'fill 0.25s'}}/> : null; })}
          {FIVE_CS.map((c, i) => { const m = marks[i], col = m === 'good' ? '#2e8a6e' : m === 'start' ? '#e4572e' : m === 'bad' ? '#c8361b' : pixel ? '#f6f6fb' : '#26296b';   // from the C's dot down its key, then to its button
            return <g key={'l' + i} data-fc-line={i}>{!m && <line x1={cx(i)} y1={dotY} x2={cx(i)} y2={H} stroke="#26296b" strokeWidth="2"/>}<line x1={cx(i)} y1={H} x2={rx(i)} y2={H + GAP} stroke={col} strokeWidth="2" strokeLinecap="round"/></g>; })}
          {FIVE_CS.map((c, i) => <rect key={'z' + i} data-fc-key={i} x={cx(i) - 3 * kw} y="0" width={6 * kw} height={H} fill="#fff" fillOpacity="0" onClick={() => pick(i)} style={{cursor:'pointer'}}/>)}
        </svg>
        {FIVE_CS.map((c, i) => { const st = marks[i] || '', show = done || (oct && i === q.from);
          return <React.Fragment key={i}>
            <button type="button" className="fc-ring" data-fc={i} data-fc-state={st} onClick={() => pick(i)}
              aria-label={t('C number ' + (i + 1) + ' of the five, from the left', '다섯 개 가운데 왼쪽에서 ' + (i + 1) + '번째 도')}
              style={{position:'absolute',left:rx(i) - R / 2,top:H + GAP,width:R,height:R,minWidth:R,minHeight:R,fontSize:pixel ? 12 : st === 'good' || st === 'bad' ? 20 : 17}}>{st === 'good' ? '✓' : st === 'bad' ? '✕' : <NoteName n="C"/>}</button>
            <span data-fc-name={i} style={{position:'absolute',left:rx(i) - nameW / 2,top:H + GAP + R + 5 + (zig && i % 2 === 1 ? lh : 0),width:nameW,fontSize:fs,fontWeight:800,lineHeight:lh + 'px',textAlign:'center',
              color:pixel ? (st === 'good' ? '#8fd3b9' : '#f6f6fb') : st === 'good' ? '#2e8a6e' : '#26296b'}}>{show ? nameOf(nm(i)) : ''}</span>
          </React.Fragment>; })}
      </div>
    </div>
  );
}

'''
rep("// ─── Note Names: hands-on activities (Phase 104) ─", CODE + "// ─── Note Names: hands-on activities (Phase 104) ─")

# 4. the page is chosen by the question's kind
rep("  return props.q.dir === 'step' || props.q.dir === 'jump' || props.q.dir === 'skip' ? <LetterStepQuestion {...props}/> : <NoteNameQuestion {...props}/>;",
    "  if (props.q.dir === 'cfind' || props.q.dir === 'coct') return <FiveCsQuestion {...props}/>;   // p48\n"
    "  return props.q.dir === 'step' || props.q.dir === 'jump' || props.q.dir === 'skip' ? <LetterStepQuestion {...props}/> : <NoteNameQuestion {...props}/>;")

# 5. right or wrong, and the line after a wrong answer
rep("  check: (q, ans) => ans !== null && ans !== undefined && (q.answerLetter ? ans === q.answerLetter : q.dir === 'key2name' ? ans === q.pc : ans % 12 === q.pc),",
    "  check: (q, ans) => ans !== null && ans !== undefined && (q.dir === 'cfind' || q.dir === 'coct' ? ans === q.want : q.answerLetter ? ans === q.answerLetter : q.dir === 'key2name' ? ans === q.pc : ans % 12 === q.pc),")
rep("  answerLabel: (q) => q.answerLetter ? withSolfa(q.answerLetter) + ' (' + (LANG === 'ko'",
    "  answerLabel: (q) => q.dir === 'cfind' || q.dir === 'coct' ? fiveCsLabel(q) : q.answerLetter ? withSolfa(q.answerLetter) + ' (' + (LANG === 'ko'")

# 6. the level's Korean name
rep("  'Two octaves · both ways': '두 옥타브 · 양쪽 다',\n",
    "  'Two octaves · both ways': '두 옥타브 · 양쪽 다',\n  'Middle C, the five Cs and the octave': '가운데 도, 다섯 개의 도와 옥타브',\n")

# 7. the old first-steps drill keeps its levels as they are
rep("const FS_ALL_LEVELS = [...FS_LEVELS, ...NOTE_NAME_LEVELS.map(l => ({ ...l, n: l.n + FS_LEVELS.length, src: 'nn' }))];",
    "const FS_ALL_LEVELS = [...FS_LEVELS, ...NOTE_NAME_LEVELS.filter(l => !l.own).map(l => ({ ...l, n: l.n + FS_LEVELS.length, src: 'nn' }))];   // p48: level 6 is note-names' own")

# 8. the round code (every drill in lesson mode), found by the fresh reviewer: after a right answer the next question comes by itself
#    in 2 s, and "Next →" stayed under it; pressing it then swapped the unanswered question, uncounted
rep("    else if (ok) { later(() => advance(s), 2000); setPendingNext(s); }",
    "    else if (ok) { later(() => { setPendingNext(null); advance(s); }, 2000); setPendingNext(s); }")

# 9. the line after a wrong answer breaks into even lines
rep("    <div style={{color:isGame?'#f08c70':'var(--bad)',fontWeight:800,fontSize:isGame?9:15,lineHeight:1.6}}>",
    "    <div style={{color:isGame?'#f08c70':'var(--bad)',fontWeight:800,fontSize:isGame?9:15,lineHeight:1.6,textWrap:'balance'}}>")

open(PATH, 'w', encoding='utf-8').write(s)
print('p48 ok: %d -> %d chars' % (n0, len(s)))
