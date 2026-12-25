#!/usr/bin/env python3
"""p56: the note-reading drills (whole-staff, staff, ledger-lines), from the feedback inbox of 25 Dec 2026. On top of p55.
  level 5   the landmark is on the page, pale, with its letter; the question is the dark note a step or a skip away
  keys      two octaves and Middle C marked, not three octaves with no mark (about 13 px a key on a 390 px phone; now 24)
  answers   no octave numbers (B2); a key is said from a C the child knows: "B below Middle C"
  level 1   the feedback names the clef only
  clefs     drawn as shapes (outlines of Noto Music, SIL OFL 1.1), not as a character of a font the device may lack
  words     a drill that is wrong says "Not right"; a drawing task says "on every line and space"
"""
import io, os, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
H = os.path.dirname(os.path.abspath(__file__))
s = io.open(F, encoding='utf-8', newline='').read()
if 'STAFF_NEAR' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
# ── clefs as shapes ──
i = s.index("function ClefGlyph({ clef, yOf, st, ink }) {"); j = s.index("function StaffView({ clef = 'grand'", i)
clefs = __import__('json').load(io.open(os.path.join(H, 'clefs.json'), encoding='utf-8'))
s = s[:i] + "// p56: the outlines of Noto Music's own clefs (SIL Open Font License 1.1), 1000 units an em, y down; box = [left, top, right, bottom].\n" \
  + "const CLEF_SHAPE = {\n" + ''.join("  %s: { box: [%s], d: '%s' },\n" % (k, ', '.join(map(str, v['box'])), v['d']) for k, v in clefs.items()) + "};\n" \
  + """function ClefGlyph({ clef, yOf, st, ink }) {
  const g = CLEF_GLYPH[clef], b = CLEF_SHAPE[clef];
  const yTop = yOf(g.top, st) - g.topPad, k = (yOf(g.bottom, st) + g.bottomPad - yTop) / (b.box[3] - b.box[1]);
  return <path data-clef={clef} transform={`translate(${8 - b.box[0] * k} ${yTop - b.box[1] * k}) scale(${k})`} d={b.d} fill={ink}/>;
}
""" + s[j:]
i = s.index("// Clef glyphs come from whatever music font the device has"); j = s.index("// Phase 447 (her 2026-10-12 18:15", i)
s = s[:i] + "// Each clef is fitted to a fixed box on the staff.\n" + s[j:]
# ── StaffView: a note may have its own place and a letter beside it ──
rep("        const x = noteX(i), st = staffOf(n), y = yOf(n.d, st);\n        const lw = ledgersFor(n.d, CLEFS[st].low, CLEFS[st].high);\n        return (\n          <g key={i}>\n            {lw.map(p => <line key={p} x1={x - 12}",
    "        const x = n.x || noteX(i), st = staffOf(n), y = yOf(n.d, st);\n        const lw = ledgersFor(n.d, CLEFS[st].low, CLEFS[st].high);\n        return (\n          <g key={i}>\n            {n.tag && <text data-note-tag=\"\" x={x - 16} y={y + 5} textAnchor=\"end\" fontSize=\"15\" fontWeight=\"900\" fill={ink} stroke={ink === '#f6f6fb' ? 'none' : '#fff'} strokeWidth=\"4\" paintOrder=\"stroke\">{n.tag}</text>}\n            {lw.map(p => <line key={p} x1={x - 12}")
# ── level 5: the landmark on the page ──
rep("    kind: 'name', pools: { treble: [29, 30,", "    kind: 'name', near: true, pools: { treble: [29, 30,") if "    kind: 'name', pools: { treble: [29, 30," in s else rep("kind: 'name', pools: { treble: [29, 30,", "kind: 'name', near: true, pools: { treble: [29, 30,")
rep("  if (lv.kind === 'crown') return {", "  const near = lv.near ? STAFF_NEAR[clef].reduce((a, b) => Math.abs(b - d) < Math.abs(a - d) ? b : a) : null;\n  if (lv.kind === 'crown') return {")
rep("  return { kind: lv.kind, key: clef + d, d, clef, staff, answer: lv.kind === 'key' ? dToKey(d) : dName(d), uid };\n}\nfunction StaffQuestion(",
    """  return { kind: lv.kind, key: clef + d, d, clef, staff, near, answer: lv.kind === 'key' ? dToKey(d) : dName(d), uid };
}
const STAFF_NEAR = { treble: [28, 32, 35], bass: [21, 24, 28] };   // p56: the five landmarks (LANDMARKS), by clef
// Where a key is, from the Cs the child knows: no octave numbers.
function dWhere(d) {
  const n = withSolfa(dName(d));
  return d === 28 ? t('Middle C', '가운데 도') : d === 35 ? t('Treble C', '높은음자리표 도') : d === 21 ? t('Bass C', '낮은음자리표 도')
    : d > 35 ? t(n + ' above Treble C', '높은음자리표 도 위의 ' + n) : d > 28 ? t(n + ' above Middle C', '가운데 도 위의 ' + n)
    : d > 21 ? t(n + ' below Middle C', '가운데 도 아래의 ' + n) : t(n + ' below Bass C', '낮은음자리표 도 아래의 ' + n);
}
// Two octaves and one more C, with Middle C marked on every one: C2-C4, C3-C5 or C4-C6, whichever holds the note
// (beyond those, Treble C or Bass C is the marked one).
function StaffKeys({ q, marks, onTap, labels, pixel }) {
  const k = dToKey(q.d), base = k < -12 ? -24 : k < 0 ? -12 : k > 36 ? 24 : k > 24 ? 12 : k < 12 ? 0 : (q.uid || 0) < 0.5 ? 0 : 12;
  const named = base === 24 ? 24 : base === -24 ? 0 : 12, nm = named === 24 ? t('Treble C', '높은음자리표 도') : named === 0 ? t('Bass C', '낮은음자리표 도') : t('Middle C', '가운데 도'), mc = (named - base) / 12 * 7 * 36 + 18;
  const m = {}; Object.entries(marks || {}).forEach(([i, v]) => { m[i - base] = v; });
  const ink = pixel ? '#f6f6fb' : '#26296b', end = mc < 60 ? 'start' : mc > 480 ? 'end' : 'middle';
  return <div data-staff-keys={base}><TapKeyboard octaves={2} extraC marks={m} pixel={pixel} top={34} onTap={onTap ? (i) => onTap(i + base) : null}
    overlay={<g aria-hidden="true"><text x={end === 'start' ? 0 : end === 'end' ? 540 : mc} y={-15} textAnchor={end} fontSize="18" fontWeight="800" fill={ink}>{nm}</text><path d={'M' + (mc - 6) + ' -9 h12 l-6 7 z'} fill={ink}/>{labels && Object.keys(m).map(i => { const d = keyToD(+i + 36); return d === null || i < 0 || i > 24 ? null : <text key={i} data-key-letter="" x={(d - 42) * 36 + 18} y={122} textAnchor="middle" fontSize="24" fontWeight="900" fill={m[i] === 'good' ? '#1f6b52' : '#a92c12'}>{dName(d)}</text>; })}</g>}/></div>;
}
function StaffQuestion(""")
rep("  const prompt = q.kind === 'key' ?", "  const prompt = q.near ? [t('Start at ' + dName(q.near) + '. Name the dark note.', dName(q.near) + '에서 시작해요. 진한 음의 이름은?'), t('START AT ' + dName(q.near) + '. NAME THE BRIGHT NOTE', dName(q.near) + '에서 시작. 밝은 음은?')] : q.kind === 'key' ?")
rep("notes={[{ d: q.d, staff: q.staff, color: done ? (given.ok ? '#2e8a6e' : '#c8361b') : ink }]}/>\n      </div>\n      {q.kind === 'name' ? (",
    "notes={(q.near ? [{ d: q.near, staff: q.staff, color: pixel ? '#8f91b3' : '#b4b6d3', x: 128, tag: dName(q.near) }] : []).concat([{ d: q.d, staff: q.staff, x: q.near ? 168 : undefined, color: done ? (given.ok ? '#2e8a6e' : '#c8361b') : ink }])}/>\n      </div>\n      {q.kind === 'name' ? (")
rep("        <TapKeyboard octaves={3} labels={done ? 'white' : null} marks={marks} pixel={pixel} onTap={locked ? null : (i) => onAnswer(i)}/>\n      )}\n      {done && q.kind === 'name'",
    "        <StaffKeys q={q} labels={done ? 'white' : null} marks={marks} pixel={pixel} onTap={locked ? null : (i) => onAnswer(i)}/>\n      )}\n      {done && q.kind === 'name'")
rep("<TapKeyboard octaves={3} labels=\"white\" pixel={pixel} marks={dToKey(q.d) >= 0 && dToKey(q.d) < 36 ? { [dToKey(q.d)]: 'good' } : {}}/>", "<StaffKeys q={q} labels=\"white\" pixel={pixel} marks={{ [dToKey(q.d)]: 'good' }}/>")
# ── answers in words ──
rep("    : withSolfa(dName(q.d)) + ' (' + dLabel(q.d) + (q.d === 28 ? t(', middle C', ', 가운데 도') : '') + ')',", "    : q.kind === 'key' || q.d === 28 ? dWhere(q.d) : withSolfa(dName(q.d)),")
rep("  answerLabel: (q) => withSolfa(dName(q.d)) + ' (' + dLabel(q.d) + ', ' + llPlace(", "  answerLabel: (q) => withSolfa(dName(q.d)) + ' (' + llPlace(")
rep("t('Treble clef', '높은음자리표') : t('Bass clef', '낮은음자리표')) + ': ' + withSolfa(dName(q.d)) : STAFF_DRILL", "t('the treble clef', '높은음자리표') : t('the bass clef', '낮은음자리표')) : STAFF_DRILL")
rep("t('The Queen\\'s curl: the treble clef. This note is ', '여왕의 소용돌이: 높은음자리표. 이 음은 ') : t('The King\\'s two dots: the bass clef. This note is ', '왕의 두 점: 낮은음자리표. 이 음은 ')}<b>{withSolfa(dName(q.d))}</b>.</div>}",
    "t('The Queen\\'s curl: the treble clef.', '여왕의 소용돌이: 높은음자리표.') : t('The King\\'s two dots: the bass clef.', '왕의 두 점: 낮은음자리표.')}</div>}")
rep("'MISS! ' : drill && /^(ear-prep|listen-)/.test(drill.id) ? t('Not right: ', '이번엔 아니에요. ') : t('Not quite: ', '아쉬워요. '))}", "'MISS! ' : t('Not right: ', '이번엔 아니에요. '))}")
rep("Draw one note on every rung, all the way to the top line", "Draw one note on every line and space, all the way to the top line")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p56 applied to', F)
