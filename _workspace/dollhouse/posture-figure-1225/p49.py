#!/usr/bin/env python3
"""p49: the book's new person in the app (Library window 2's board request of 25 Dec 10:40; her 10:20
"1,2,3,4 추천대로"). The Handbook's posture and finger-number pictures were drawn again as line drawings of one
person (_workspace/level-books/pbfig.py). This puts the same person, built the same way, into drills.src.html:

  the engine (pbf*): bones as rounded shapes, joined, hollows rounded; the parts that never change shape are
  pbfig.py's own outlines, as numbers (PBF_B, PBF_HT in pf-baked.js, written by export.py)
  "Set up the stool": the side view (sitPose376, sitChecks376, penSitShapes) and the front view (penFrontShapes)
  the hand from the side: penHandSide, penHandChecks, HAND_POSES (the book's round, flat and caved hands)
  warm-ups 2 to 6: wuWings on the stool, wuGlideTop, and the three on the hand
  the baked pictures of the same things (the drill's questions, the two hands from above, the five checks):
  drawn by the same code when first asked for (PB_ART_LIVE); their old strings are taken out

Run from the repo root: python3 _workspace/dollhouse/posture-figure-1225/p49.py [path], then precompile.
Refuses a second run. The pieces it inserts lie beside it (pf-*.js)."""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(SRC, encoding='utf-8').read()
if 'function pbfChain(' in s: sys.exit('already applied')

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit('expected %d, found %d: %r' % (count, n, old[:90]))
    s = s.replace(old, new)

def piece(name):
    t = io.open(os.path.join(HERE, name), encoding='utf-8').read()
    return re.sub(r"\nif \(typeof module !== 'undefined' && module\.exports\)[^\n]*", '', t).rstrip('\n') + '\n'

def between(start, end):
    """Replace from the line that starts with `start` up to (not including) the line that starts with `end`."""
    a = s.find('\n' + start); b = s.find('\n' + end, a + 1)
    if a < 0 or b < 0 or s.count('\n' + start) != 1: sys.exit('anchor: %r / %r' % (start[:60], end[:60]))
    return a + 1, b + 1

# 1. the engine, inside the pen block (Read & listen's pen.js is cut from this block, so it comes along)
EXPORTS = "if (typeof module !== 'undefined' && module.exports) module.exports = { penPlace, penKid, penSvg,"
rep(EXPORTS, piece('pf-core.js') + piece('pf-baked.js') + piece('pf-sit.js') + piece('pf-hand.js') + piece('pf-more.js') + EXPORTS)

# 2. a drawing made by the engine can be placed smaller inside another (the warm-up cards do)
rep("    if (e.k === 'g') return { ...e, kids: penPlace(e.kids, k, src, dst) };\n",
    "    if (e.k === 'g') return { ...e, kids: penPlace(e.kids, k, src, dst) };\n"
    "    if (e.k === 'raw') return { ...e, svg: '<g transform=\"translate(' + pFix(dst[0] - src[0] * k) + ' ' + pFix(dst[1] - src[1] * k) + ') scale(' + (+k.toFixed(3)) + ')\">' + e.svg + '</g>' };\n")

# 3. its two hatchings, defined once in each drawing
rep("  const body = penBakeList(penHatch(shapes), hatch, opts.shift || [0, 0]);\n",
    "  const pbw = (l) => l.reduce((m, e) => Math.max(m, e.k === 'g' ? pbw(e.kids) : e.hw || 0), 0), hw = pbw(shapes);\n"
    "  const body = penBakeList(penHatch(shapes), hatch, opts.shift || [0, 0]).replace(/PBFH/g, hatch + 'p');\n")
rep("  const defs = '<defs>' + pat(hatch, 1) + ", "  const defs = '<defs>' + pat(hatch, 1) + (hw ? pbfHatchDefs(hatch + 'p', hw) : '') + ")

# 4. the hand from the side
a, b = between("// the hand from the side (handside.py): segment angles", "const penKeyLevel = ")
s = s[:a] + piece('pf-app-hand.js') + s[b:]

# 5. the stool, from the side
a, b = between("// seatY: the stool's top; x2: its front edge; up: a footstool under the feet", "// the front view: elbows a fist away from the body")
s = s[:a] + piece('pf-app-sit.js') + s[b:]
rep("{ id: 'low', get label() { return t('Stool too low', '의자가 너무 낮아요'); }, y: 124, x: 100 },", "{ id: 'low', get label() { return t('Stool too low', '의자가 너무 낮아요'); }, y: 127, x: 100 },")
rep("{ id: 'high', get label() { return t('Stool too high', '의자가 너무 높아요'); }, y: 106, x: 100 },", "{ id: 'high', get label() { return t('Stool too high', '의자가 너무 높아요'); }, y: 104, x: 100 },")
rep("  const [seatY, setSeatY] = useState(124);\n  const [x2, setX2] = useState(100);\n  const [up, setUp] = useState(false);\n  const [view, setView] = useState('side');",
    "  const [seatY, setSeatY] = useState(127);\n  const [x2, setX2] = useState(100);\n  const [up, setUp] = useState(false);\n  const [view, setView] = useState('side');")

# 6. the hand's shapes: the book's round, flat and caved hands (pbfig.py POSES), the others kept beside them
rep("  good:   { a: [80, 55, 24, -3, -2],  get title()", "  good:   { a: [82, 56, 20, -17, -2], get title()")
rep("  flat:   { a: [22, 16, 10, 4, 2],     get title()", "  flat:   { a: [9, 7, 5, 10, -5],     get title()")
rep("  bridge: { a: [62, 38, 8, 18, 3],     get title()", "  bridge: { a: [72, 55, -37, 15, -2],  get title()")
rep("  nail:   { a: [18, 78, 30, -8, 0],    get title()", "  nail:   { a: [20, 80, 22, -16, -2],  get title()")
rep("const RH_GOOD = [80, 55, 24, -3, -2];", "const RH_GOOD = [82, 56, 20, -17, -2];")
rep("setAng([80, 55, 24, -3 + 11 * w, -2 + 5 * w]);", "setAng([82, 56, 20, -17 + 11 * w, -2 + 5 * w]);")
rep("  const r = penHandSide([80, 55, 24, -3, -2], { labels: false, faults: false, press, tip: [222, 118 - lift + press] });", "  const r = penHandSide(RH_GOOD, { labels: false, faults: false, press, tip: [222, 118 - lift + press] });")
rep("  return penHandSide([80, 55, 24, -3, -2], { labels: false, faults: false, car, press: ph != null && ph > 0.3 && ph < 0.82 ? 2 : 0 }).shapes;", "  return penHandSide(RH_GOOD, { labels: false, faults: false, car, press: ph != null && ph > 0.3 && ph < 0.82 ? 2 : 0 }).shapes;")

# 7. the stool, from the front
a, b = between("// the front view: elbows a fist away from the body", "const penLimbPair = ")
s = s[:a] + piece('pf-app-front.js') + s[b:]

# 8. warm-ups 2 to 6. Number 1 (the rag doll) keeps its first drawing: her 25 Dec 16:36, no flopping forward; drawn when the book's page is final
a, b = between("// 2. elbow wings: the hands rest", "// 4. arm drop: the girl dives off the board")
s = s[:a] + piece('pf-app-warm.js') + s[b:]
rep("  const r = penHandSide(RH_GOOD, { labels: false, faults: false, press, tip: [222, 118 - lift + press] });", "  const r = penHandSide(RH_GOOD, { labels: false, faults: false, press, tip: [222, 118 - lift + press], w: 2.1, arrow: lift > 5 });")
rep("  return penHandSide(RH_GOOD, { labels: false, faults: false, car, press: ph != null && ph > 0.3 && ph < 0.82 ? 2 : 0 }).shapes;", "  return penHandSide(RH_GOOD, { labels: false, faults: false, car, press: ph != null && ph > 0.3 && ph < 0.82 ? 2 : 0, w: 1.6 }).shapes;")
a, b = between("function wuBalloon(ph, who) {", "// Phase 450 (her 2026-10-12 19:17, on the tipped-boat thumb")
s = s[:a] + """function wuBalloon(ph, who) {
  const e = ph == null ? 0 : pEase(ph), a = RH_GOOD.map((v, i) => v + (WU_BAL_UP[i] - v) * e);
  return penPlace(penHandSide(a, { labels: false, faults: false, balloon: true, w: 2.1 }).shapes, 0.82, [36, 20], [9, 30]);
}
""" + s[b:]

# 9. the baked pictures of the same things: drawn live now; their old strings go
LIVE = ['sit', 'q-sit-good', 'q-sit-low', 'q-sit-high', 'q-sit-close', 'q-sit-far', 'hand-good', 'hand-flat', 'hand-cave', 'hand-high', 'bridge', 'chk-hand',
        'q-hand-good', 'q-hand-flat', 'q-hand-bridge', 'q-hand-nail', 'q-hand-low', 'q-hand-high', 'chk-front', 'chk-feet', 'chk-tall', 'chk-forearm',
        'hand-L', 'hand-R', 'q-fingers-L', 'q-fingers-R', 'q-fingers-L-plain', 'q-fingers-R-plain', 'wings', 'glide', 'dive', 'balloon', 'not-sofa', 'not-close', 'not-swing']
a = s.index('\nconst PB_ART = {\n') + 1; b = s.index('\n};\nconst PB_KID = ', a)
lines = s[a:b].split('\n'); kept = []; gone = []
for ln in lines:
    m = re.match(r'"([^"]+)": "<svg', ln)
    if m and m.group(1) in LIVE: gone.append(m.group(1))
    else: kept.append(ln)
if sorted(gone) != sorted(LIVE): sys.exit('pictures: %r' % sorted(set(LIVE) ^ set(gone)))
s = s[:a] + '\n'.join(kept) + '\n};\n' + piece('pf-app-art.js') + s[b + 4:]

# 10. "Tap a finger" on a 320 px phone: the two rows of number buttons ran out of the card (older than this patch):
# the two hands share the width, and the buttons shrink with them
rep("          <div key={h} style={{display:'flex',flexDirection:'column',alignItems:'center',gap:2}}>\n            <div onClick={onHand(h)} role=\"group\"",
    "          <div key={h} style={{display:'flex',flexDirection:'column',alignItems:'center',gap:2,flex:'0 1 150px',minWidth:0}}>\n            <div onClick={onHand(h)} role=\"group\"")
rep("            <div style={{display:'flex',gap:3}}>{(h === 'L' ? [5, 4, 3, 2, 1] : [1, 2, 3, 4, 5]).map(f => { const on = lit.hand === h && lit.f === f && (!ask || res);",
    "            <div style={{display:'flex',gap:3,width:'100%',justifyContent:'center'}}>{(h === 'L' ? [5, 4, 3, 2, 1] : [1, 2, 3, 4, 5]).map(f => { const on = lit.hand === h && lit.f === f && (!ask || res);")
rep("                style={{width:24,height:24,borderRadius:12,border:'1.6px solid ' + (on ? BK.coral : BK.ink)", "                style={{flex:'0 1 24px',minWidth:0,aspectRatio:'1 / 1',borderRadius:12,border:'1.6px solid ' + (on ? BK.coral : BK.ink)")

io.open(SRC, 'w', encoding='utf-8', newline='').write(s)
print('p49 applied to', SRC, len(s))
