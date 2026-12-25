const t = (en) => en; const LANG = 'en';
const pEase = (k) => k < 0 ? 0 : k > 1 ? 1 : k * k * (3 - 2 * k);
const PEN_N = '#26296b', PEN_C = '#e4572e', PEN_P = '#ffffff', PEN_G = '#2e8a6e';
const PEN_FIELD = [[[0.155563, -0.117238, 4.873777, 0.322693], [-0.041694, 0.127865, 5.488698, 0.322693], [0.043848, -0.091346, 5.008135, 0.322693], [-0.055961, 0.161683, 1.7494, 0.322693], [-0.130771, 0.04701, 3.17017, 0.322693], [0.435705, -0.012322, 4.980442, 0.145212], [0.449899, -0.031258, 1.352824, 0.145212], [-0.265623, -0.226978, 0.276096, 0.145212], [-0.320598, -0.030079, 2.929259, 0.145212]], [[-0.164339, -0.173307, 3.230296, 0.322693], [0.00274, 0.175436, 0.074104, 0.322693], [-0.046147, -0.121047, 1.260449, 0.322693], [0.156213, 0.003666, 5.215344, 0.322693], [-0.013664, 0.123067, 5.53129, 0.322693], [0.244339, -0.349289, 4.019462, 0.145212], [0.400563, 0.259517, 3.400107, 0.145212], [0.294099, -0.307948, 2.269889, 0.145212], [0.415175, 0.162125, 2.435562, 0.145212]]];
function penField(x, y) {
  const f = (cc) => { let v = 0; for (let i = 0; i < cc.length; i++) { const c = cc[i]; v += c[3] * Math.sin(c[0] * x + c[1] * y + c[2]); } return v; };
  return [f(PEN_FIELD[0]), f(PEN_FIELD[1])];
}
const pAdd = (a, b, k = 1) => [a[0] + b[0] * k, a[1] + b[1] * k];
const pSub = (a, b) => [a[0] - b[0], a[1] - b[1]];
const pUnit = (v) => { const l = Math.hypot(v[0], v[1]) || 1; return [v[0] / l, v[1] / l]; };
const pFix = (v) => { const s = (Math.round(v * 10) / 10).toFixed(1); return s === '-0.0' ? '0' : s.endsWith('.0') ? s.slice(0, -2) : s; };

// ---- shapes: plain objects, drawn flat first (like the Python SVG before to_pen) ----
// pl: polyline {p, s, w}  ln: line {p:[a,b], s, w, dash}  el: ellipse {c, rx, ry, f, s, w, m}  pa: path {seg, f, s, w, m}
// hr: a hair-like path drawn rigid {d, f, s, w, m}  rc: rect {x, y, w, h, rx, f, s, sw}  tx: text  g: group {who, hide, kids}
const PEN_HAIR = {
  LONG_SIDE: 'M4.6,-8.6 C-2,-13 -11.6,-9 -11.2,1 C-11,8 -11.8,16 -12.6,23.4 C-9.8,25 -6.2,24.8 -3.6,23.4 C-4.6,15 -4.8,8 -3.8,2.2 C-3,-2.2 0,-5.4 5.8,-5.8 Z',
  LONG_FRONT: 'M-9.6,6 C-11.4,-9 -5,-12.8 0,-12.6 C5,-12.8 11.4,-9 9.6,6 L10.8,18.6 C8.8,20 6.4,19.6 5.4,18 L5.6,4 C5.4,-1 3.6,-4.6 0,-5.4 C-3.6,-4.6 -5.4,-1 -5.6,4 L-5.4,18 C-6.4,19.6 -8.8,20 -10.8,18.6 Z',
  BAND_SIDE: 'M1.9,-10.4 C-0.4,-7.8 -2.4,-4.2 -3.4,0.4 L-5.9,0 C-4.9,-5 -2.6,-8.8 -0.4,-11.6 Z',
  BAND_FRONT: 'M-9.3,-4.2 C-6,-10.6 6,-10.6 9.3,-4.2 L8,-2.2 C5,-7.8 -5,-7.8 -8,-2.2 Z',
  SHORT_SIDE: 'M6.4,-6.4 C3,-12.6 -9,-12 -9.6,-1.6 C-9.4,1.6 -8.6,3 -7.4,3.4 C-6.6,0 -5,-3.4 -1.6,-4.4 C1.6,-5.4 4.4,-5.2 6.4,-6.4 Z',
  SHORT_FRONT: 'M-8.6,-1 C-9.6,-9.6 -4.6,-12.6 0,-12.4 C4.6,-12.6 9.6,-9.6 8.6,-1 C7,-4.4 4,-5.6 0,-5.4 C-4,-5.6 -7,-4.4 -8.6,-1 Z',
};
const PEN_SW = 2.2;
// a limb: navy outline (w + 2*ow), then the fill inside (unless the fill is navy too)
function penLimb(chain, w, fill, out = PEN_N, ow = 2.2) {
  const a = [{ k: 'pl', p: chain, s: out, w: w + 2 * ow, ch: true }];
  if (fill !== out) a.push({ k: 'pl', p: chain, s: fill, w, ch: true });
  return a;
}
const penLine = (a, b, w = 3.2, c = PEN_N, dash) => ({ k: 'ln', p: [a, b], s: c, w, dash });
// head group matrix: translate(hc) rotate(ang) [scale(face, 1)]
function penHeadM(hc, u, face) {
  const ang = Math.atan2(u[1], u[0]) - Math.PI / 2, c = Math.cos(ang), s = Math.sin(ang), sx = face ? face : 1;
  return [c * sx, s * sx, -s, c, hc[0], hc[1]];
}
function penTorso(nk, hp) {
  const u = pUnit(pSub(hp, nk)), p = [-u[1], u[0]];
  const sh1 = pAdd(pAdd(nk, p, 10), u, 2), sh2 = pAdd(pAdd(nk, p, -10), u, 2);
  const h1 = pAdd(hp, p, 11.5), h2 = pAdd(hp, p, -11.5);
  const top = pAdd(nk, u, -2.5), c1 = pAdd(sh1, u, 18), c2 = pAdd(sh2, u, 18);
  return { seg: [['M', sh1], ['Q', c1, h1], ['L', h2], ['Q', c2, sh2], ['Q', top, sh1], ['Z']], h: [h1, h2] };
}
function penHull(points) {
  const key = (q) => q[0] + ',' + q[1];
  const seen = {}, ps = [];
  points.forEach(q => { const r = [Math.round(q[0] * 10) / 10, Math.round(q[1] * 10) / 10]; if (!seen[key(r)]) { seen[key(r)] = 1; ps.push(r); } });
  ps.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const lo = [], up = [];
  for (const q of ps) { while (lo.length >= 2 && cross(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
  for (let i = ps.length - 1; i >= 0; i--) { const q = ps[i]; while (up.length >= 2 && cross(up[up.length - 2], up[up.length - 1], q) <= 0) up.pop(); up.push(q); }
  return lo.slice(0, -1).concat(up.slice(0, -1));
}
const penShoe = (a, face) => ({ k: 'el', c: [a[0] + 4 * (face || 0), a[1] + 1], rx: face ? 6 : 4.4, ry: 3, f: PEN_N });
// the girl: long hair and a headband, a white blouse under an A-line pinafore, knee socks
function penGirl(j, face) {
  const u = pUnit(pSub(j.hip, j.neck)), legs = j.legs, arms = j.arms, out = [];
  const leg = (ch) => { const [hip, knee, ank] = ch; out.push(...penLimb(ch, 5, PEN_P), ...penLimb([pAdd(knee, pSub(ank, knee), 0.16), ank], 5.4, PEN_N), penShoe(ank, face)); };
  const arm = (ch) => { const [sh, el, wr] = ch; const hand = ch[3] || pAdd(wr, pUnit(pSub(wr, el)), 4); out.push(...penLimb([sh, el, wr], 5.2, PEN_P), ...penLimb([wr, hand], 3.6, PEN_P, PEN_N, 1.6)); };
  if (legs.length > 1) leg(legs[1]);
  if (arms.length > 1 && face !== 0) arm(arms[1]);
  leg(legs[0]);
  out.push({ k: 'pa', seg: penTorso(j.neck, j.hip).seg, f: PEN_P, s: PEN_N, w: PEN_SW });
  // the A-line pinafore: a hull from the shoulders to a short flared hem, with pale pleats
  const nk = j.neck, hp = j.hip, p = [-u[1], u[0]];
  const ps = [pAdd(pAdd(nk, p, 5.6), u, 3), pAdd(pAdd(nk, p, -5.6), u, 3), pAdd(pAdd(nk, p, 10.5), u, 17), pAdd(pAdd(nk, p, -10.5), u, 17), pAdd(hp, p, 12), pAdd(hp, p, -12)];
  const hems = [];
  legs.forEach(lg => { const t = pUnit(pSub(lg[1], lg[0])), n = [-t[1], t[0]], hm = pAdd(lg[0], pSub(lg[1], lg[0]), 0.46); ps.push(pAdd(hm, n, 9), pAdd(hm, n, -9)); hems.push([hm, t, n]); });
  const hull = penHull(ps);
  out.push({ k: 'pa', seg: hull.map((q, i) => [i ? 'L' : 'M', q]).concat([['Z']]), f: PEN_N, s: PEN_N, w: PEN_SW });
  const [hm, t, n] = hems[0];
  [-0.62, -0.2, 0.2, 0.62].forEach(k => { const a = pAdd(pAdd(hm, n, 9 * k), t, -1.6); out.push(penLine(a, pAdd(a, t, -8), 1.3, PEN_P)); });
  if (face === 0 && arms.length > 1) arm(arms[1]);
  arm(arms[0]);
  out.push(penLine(pAdd(j.head, u, 8), j.neck, 3.4, PEN_N));
  // the collar and its little ribbon
  [1, -1].forEach(sx => {
    const a = pAdd(nk, p, sx * 0.8), b = pAdd(pAdd(nk, p, sx * 8.4), u, 0.6), c = pAdd(pAdd(nk, p, sx * 6.6), u, 6.6), d0 = pAdd(pAdd(nk, p, sx * 1.4), u, 5.4);
    out.push({ k: 'pa', seg: [['M', a], ['Q', b, c], ['Q', d0, a], ['Z']], f: PEN_P, s: PEN_N, w: 1.1 });
  });
  const c0 = pAdd(nk, u, 4.6);
  [1, -1].forEach(sx => { const q1 = pAdd(c0, [p[0] * 3.4 * sx + u[0] * -1.8, p[1] * 3.4 * sx + u[1] * -1.8]); out.push({ k: 'pa', seg: [['M', c0], ['L', q1], ['L', pAdd(q1, u, 3.6)], ['Z']], f: PEN_P, s: PEN_N, w: 1 }); });
  const m = penHeadM(j.head, u, face);
  out.push({ k: 'el', c: [0, 0], rx: 8, ry: 9.6, f: PEN_P, s: PEN_N, w: PEN_SW, m });
  out.push({ k: 'hr', d: face === 0 ? PEN_HAIR.LONG_FRONT : PEN_HAIR.LONG_SIDE, f: PEN_N, m });
  out.push({ k: 'hr', d: face === 0 ? PEN_HAIR.BAND_FRONT : PEN_HAIR.BAND_SIDE, f: PEN_P, s: PEN_N, w: 1.1, m });
  return out;
}
// the boy: short hair, a jumper and trousers
function penBoy(j, face) {
  const u = pUnit(pSub(j.hip, j.neck)), legs = j.legs, arms = j.arms, out = [];
  const leg = (ch) => { out.push(...penLimb(ch, 5, PEN_N), penShoe(ch[ch.length - 1], face)); };
  const arm = (ch) => { const [sh, el, wr] = ch; const hand = ch[3] || pAdd(wr, pUnit(pSub(wr, el)), 4); out.push(...penLimb([sh, el, wr], 5.2, PEN_N), ...penLimb([wr, hand], 3.6, PEN_P, PEN_N, 1.6)); };
  if (legs.length > 1) leg(legs[1]);
  if (arms.length > 1 && face !== 0) arm(arms[1]);
  leg(legs[0]);
  out.push({ k: 'pa', seg: penTorso(j.neck, j.hip).seg, f: PEN_N, s: PEN_N, w: PEN_SW });   // the jumper
  if (face === 0 && arms.length > 1) arm(arms[1]);
  arm(arms[0]);
  out.push(penLine(pAdd(j.head, u, 8), j.neck, 3.4, PEN_N));
  const m = penHeadM(j.head, u, face);
  out.push({ k: 'el', c: [0, 0], rx: 8, ry: 9.6, f: PEN_P, s: PEN_N, w: PEN_SW, m });
  out.push({ k: 'hr', d: face === 0 ? PEN_HAIR.SHORT_FRONT : PEN_HAIR.SHORT_SIDE, f: PEN_N, m });
  return out;
}
// both children in one drawing; ?kid=girl|boy (PB_KID_CSS) shows one of them everywhere
function penKid(j, face = 1, who = 'girl') {
  return [{ k: 'g', ch: true, who: 'girl', hide: who !== 'girl', kids: penGirl(j, face) }, { k: 'g', ch: true, who: 'boy', hide: who !== 'boy', kids: penBoy(j, face) }];
}
// joint dots (white = fine, coral = this one is wrong or is the thing to look at)
function penJoints(j, coral = [], skip = [], good = []) {
  const pts = { shoulder: j.arms[0][0], elbow: j.arms[0][1], wrist: j.arms[0][2], hip: j.legs[0][0], knee: j.legs[0][1], ankle: j.legs[0][2] };
  return Object.keys(pts).filter(k => !skip.includes(k)).map(k => ({ k: 'el', c: pts[k], rx: 3.2, ry: 3.2, f: coral.includes(k) ? PEN_C : PEN_P, s: good.includes(k) ? PEN_G : PEN_N, w: good.includes(k) ? 2 : 1.3 }));
}
const penText = (x, y, text, o = {}) => ({ k: 'tx', x, y, text, size: o.size || 8.5, weight: o.weight || 800, fill: o.fill || PEN_C, anchor: o.anchor || 'start', serif: o.serif, italic: o.italic, halo: o.halo });
// shapes drawn smaller somewhere else: every point scaled by k about src and moved to dst, line widths scaled too
function penPlace(list, k, src, dst) {
  const P = (q) => [dst[0] + (q[0] - src[0]) * k, dst[1] + (q[1] - src[1]) * k];
  const M = (m) => m ? [m[0] * k, m[1] * k, m[2] * k, m[3] * k, dst[0] + (m[4] - src[0]) * k, dst[1] + (m[5] - src[1]) * k] : null;
  const sc = (v) => v === 'H' ? 'H@' + (+k.toFixed(2)) : v;
  return penHatch(list).map(e0 => {
    const e = { ...e0, s: sc(e0.s), f: sc(e0.f) };
    if (e.k === 'g') return { ...e, kids: penPlace(e.kids, k, src, dst) };
    if (e.k === 'raw') return { ...e, svg: '<g transform="translate(' + pFix(dst[0] - src[0] * k) + ' ' + pFix(dst[1] - src[1] * k) + ') scale(' + (+k.toFixed(3)) + ')">' + e.svg + '</g>' };
    if (e.k === 'pl' || e.k === 'ln') return { ...e, p: e.p.map(P), w: e.w * k };
    if (e.k === 'pa') return e.m ? { ...e, m: M(e.m), w: (e.w || 0) * k } : { ...e, seg: e.seg.map(sg => [sg[0], ...sg.slice(1).map(P)]), w: (e.w || 0) * k };
    if (e.k === 'el') return e.m ? { ...e, m: M(e.m), w: e.w != null ? e.w * k : e.w } : { ...e, c: P(e.c), rx: e.rx * k, ry: e.ry * k, w: e.w != null ? e.w * k : e.w };
    if (e.k === 'hr') return { ...e, m: M(e.m), w: e.w != null ? e.w * k : e.w };
    if (e.k === 'rc') return e.m ? { ...e, m: M(e.m), sw: (e.sw || 0) * k } : { ...e, x: P([e.x, e.y])[0], y: P([e.x, e.y])[1], w: e.w * k, h: e.h * k, rx: (e.rx || 0) * k, sw: (e.sw || 0) * k };
    if (e.k === 'tx') return { ...e, x: P([e.x, e.y])[0], y: P([e.x, e.y])[1], size: e.size * k };
    return e;
  });
}
// props, as in chars5.py
const penFloor = (W, y = 162) => [penLine([6, y], [W - 6, y], 1.6, 'rgba(38,41,107,0.4)')];
function penPiano(x = 150, y = 58, floorY = 162, keyY = 98) {
  const a = [{ k: 'rc', x, y, w: 56, h: floorY - y, rx: 2.5, f: PEN_P, s: PEN_N, sw: 2.4, nw: true }, { k: 'rc', x: x - 26, y: keyY, w: 30, h: 8.5, rx: 1.5, f: PEN_P, s: PEN_N, sw: 2.2, nw: true }];
  for (let i = 1; i < 4; i++) a.push({ ...penLine([x - 26 + i * 7.5, keyY], [x - 26 + i * 7.5, keyY + 8.5], 1.2), nw: true });
  return a;
}
function penStool(x1 = 46, x2 = 100, y = 114, floorY = 162) {
  return [{ k: 'rc', x: x1, y, w: x2 - x1, h: 7, rx: 2, f: PEN_P, s: PEN_N, sw: 2.4 }, penLine([x1 + 7, y + 7], [x1 + 7, floorY], 2.4), penLine([x2 - 7, y + 7], [x2 - 7, floorY], 2.4)];
}
function penKeyrow(x, y, n, w = 9.5, h = 10) {
  const a = [{ k: 'rc', x, y, w: n * w, h, rx: 1.5, f: PEN_P, s: PEN_N, sw: 2.2, nw: true }];
  for (let i = 1; i < n; i++) a.push({ ...penLine([x + i * w, y], [x + i * w, y + h], 1.2), nw: true });
  return a;
}
// the hand from the side: the book's hand (pbfHand above), in this drawing's own units: the fingertip stands at
// (222, 118), 5.2 units to the centimetre. a: the five directions, fingertip back to the elbow (HAND_POSES).
const PEN_HAND_LENS = [12, 15, 24, 46, 120];
function penHandChain(a, tip = [222, 118]) {
  const pts = [tip]; let x = tip[0], y = tip[1];
  a.forEach((ang, i) => { const r = ang * Math.PI / 180; x -= PEN_HAND_LENS[i] * Math.cos(r); y -= PEN_HAND_LENS[i] * Math.sin(r); pts.push([x, y]); });
  return pts;   // tip, nail joint, middle joint, knuckle, wrist, elbow side
}
// the wrist: level with the forearm, a little lower than the knuckles; the knuckles: the highest point; the tip: standing
function penHandChecks(a, pts) { const [tip, j1, j2, kn, wr] = pts; return { wrist: Math.abs(a[4]) < 8 && a[3] > -27 && a[3] <= -5, knuckle: kn[1] < wr[1] - 3, tip: a[0] > 55 && a[0] > a[1] - 5 }; }
function penHandSide(a, o = {}) {
  const labels = o.labels !== false, faults = o.faults !== false, tipAt = o.tip || [222, 118];
  const V = { s: 5.2, ox: 222, oy: 118, w: o.w || 1.3 }, X = (q) => [V.ox + V.s * q[0], V.oy - V.s * q[1]];
  const press = (o.press || 0) / V.s, lift = Math.max(0, (118 + (o.press || 0) - tipAt[1]) / V.s);
  // a soft ball under the palm (the book's picture), there only while the hand is the good shape
  const bk = o.ball ? Math.max(0, 1 - Math.max(...a.map((v, i) => Math.abs(v - HAND_POSES.good.a[i]))) / 10) : 0;
  const ball = bk > 0.02 ? () => '<circle cx="' + pbfN(X([-4.7, 0])[0]) + '" cy="' + pbfN(X([0, 2.95 - press])[1]) + '" r="' + pbfN(2.95 * V.s) + '" fill="#fbe3da" stroke="' + PEN_C + '" stroke-width="' + pbfN(V.w * 0.95) + '" stroke-dasharray="' + pbfN(V.w * 2.6) + ' ' + pbfN(V.w * 2.2) + '" opacity="' + bk.toFixed(2) + '"/>' : null;
  const r = pbfHand(V, a, { press, lift, ball: bk, behind: ball, levelFrom: (36 - V.ox) / V.s }), j = r.j;
  const pts = [j.T, j.DIP, j.PIP, j.MCP, j.W, j.EL].map(X), [tip, j1, j2, kn, wr] = pts;
  const ok = faults ? penHandChecks(a, pts) : { wrist: true, knuckle: true, tip: true };
  let svg = r.svg;
  if (o.car != null) {   // the little car; o.car: -1 back at the wrist, 0 on the knuckle bridge, 1 slid down the finger onto the key (Sohyun 2026-10-09)
    const Hn = PBF_HAND, P = [j.W, j.MCP, j.PIP, j.DIP, j.T, [j.T[0] + 3.2, j.T[1] - Hn.r[2] + 0.2]], R = [Hn.rw, Hn.rk, Hn.r[0], Hn.r[1], Hn.r[2], 0];
    const L = P.slice(1).map((q, i) => pbfDist(P[i], q)), total = L.slice(1).reduce((x, y) => x + y, 0);
    let i = 0, d = o.car <= 0 ? (1 + Math.max(-1, o.car)) * L[0] : L[0] + Math.min(1, o.car) * total;
    while (i < L.length - 1 && d > L[i]) { d -= L[i]; i++; }
    const k = d / L[i], dir = pbfAng(P[i], P[i + 1]), at = pbfPol(pbfMid(P[i], P[i + 1], k), R[i] + (R[i + 1] - R[i]) * k - 0.05, dir + 90);
    svg += pbfToyCar(V, at, dir, 0.92);
  }
  if (o.balloon) svg += pbfBalloon(V, [j.W[0] + 0.2, j.W[1] + PBF_HAND.rw - 0.1], [j.W[0] + 1, j.W[1] + 10.4], 2.9);   // tied to the wrist
  if (o.arrow) svg += pbfArrow(V, [j.MCP[0] - 2.5, j.MCP[1] + 9.5], [j.MCP[0] - 2.5, j.MCP[1] + 3.4], { k: 1.25, head: 2.6 });   // the arm drops
  const s = [{ k: 'raw', hw: V.w, svg }];
  const ring = (p) => ({ k: 'el', c: p, rx: 7, ry: 7, f: 'none', s: PEN_C, w: 1.7 });
  if (!ok.wrist) s.push(ring(wr)); if (!ok.knuckle) s.push(ring(kn)); if (!ok.tip) s.push(ring(tip));
  if (o.nail && faults) s.push(ring(j1));
  if (o.keylabel !== false && labels) s.push({ ...penText(171, 128.5, o.keyText || t('key level', '건반 높이'), { anchor: 'end' }), halo: true });
  if (labels) {
    const lab = (x, y, txt, good, anchor = 'middle') => ({ k: 'tx', x, y, text: txt, size: 9.5, weight: 900, fill: good ? PEN_N : PEN_C, anchor, halo: o.halo });
    s.push(lab(wr[0] - 4, wr[1] - 17, o.wristText || t('wrist', '손목'), ok.wrist), lab(kn[0] + 2, kn[1] - (o.car != null ? 30 : 15), o.knuckleText || t('knuckle', '마디'), ok.knuckle), lab(tip[0] + 18, tip[1] - 14, o.tipText || t('tip', '손끝'), ok.tip, 'start'));
  }
  return { shapes: s, ok, pts };
}
const penKeyLevel = (x2 = 122, label) => [penText(8, 91, label || t('key level', '건반 높이')), penLine([8, 96], [x2, 96], 1.3, PEN_C, '4 4')];

// ---- to_pen: big navy areas hatched, thick navy limbs get an outline and a hatched core ----
function penHatch(list) {
  const out = [];
  list.forEach(e => {
    if (e.k === 'g') { out.push({ ...e, kids: penHatch(e.kids) }); return; }
    if (e.hz) { out.push(e); return; }   // already done (penHatch may meet a shape twice)
    if (e.k === 'pl' && e.s === PEN_N && e.w >= 6) { out.push({ ...e, w: e.w + 0.4, hz: true }, { ...e, s: 'H', w: Math.max(2, e.w - 3.4), hz: true }); return; }
    if (e.k === 'pa' && e.f === PEN_N && !e.solid) {
      const xs = [], ys = []; e.seg.forEach(sg => sg.slice(1).forEach(q => { xs.push(q[0]); ys.push(q[1]); }));
      if ((Math.max(...xs) - Math.min(...xs)) * (Math.max(...ys) - Math.min(...ys)) >= 260) { out.push({ ...e, f: 'H', hz: true }); return; }
    }
    if (e.k === 'rc' && e.f === PEN_N && !e.solid && e.w * e.h >= 400) { out.push({ ...e, f: 'H', hz: true }); return; }
    if (e.k === 'pl' || e.k === 'pa' || e.k === 'rc') { out.push({ ...e, hz: true }); return; }
    out.push(e);
  });
  return out;
}

// ---- bake: resample every outline every 4.6 units and push each point along the noise field ----
const penMul = (m, q) => m ? [m[0] * q[0] + m[2] * q[1] + m[4], m[1] * q[0] + m[3] * q[1] + m[5]] : q;
function penSegPoint(start, sg, t) {
  const u = 1 - t;
  if (sg[0] === 'L') return [start[0] + (sg[1][0] - start[0]) * t, start[1] + (sg[1][1] - start[1]) * t];
  if (sg[0] === 'Q') { const [c, e] = [sg[1], sg[2]]; return [u * u * start[0] + 2 * u * t * c[0] + t * t * e[0], u * u * start[1] + 2 * u * t * c[1] + t * t * e[1]]; }
  if (sg[0] === 'C') { const [c1, c2, e] = [sg[1], sg[2], sg[3]]; return [u * u * u * start[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t * t * t * e[0], u * u * u * start[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t * t * t * e[1]]; }
  if (sg[0] === 'A') { const [c, rx, ry, a0, a1] = sg.slice(1); const a = a0 + (a1 - a0) * t; return [c[0] + rx * Math.cos(a), c[1] + ry * Math.sin(a)]; }
}
function penSegLen(start, sg) {
  if (sg[0] === 'L') return Math.hypot(sg[1][0] - start[0], sg[1][1] - start[1]);
  let l = 0, q = start; for (let i = 1; i <= 24; i++) { const r = penSegPoint(start, sg, i / 24); l += Math.hypot(r[0] - q[0], r[1] - q[1]); q = r; } return l;
}
// a shape as subpaths of segments (local coords), plus whether it is closed
function penGeom(e) {
  if (e.k === 'pl' || e.k === 'ln') return [{ start: e.p[0], seg: e.p.slice(1).map(q => ['L', q]), closed: false }];
  if (e.k === 'pa') {
    const subs = []; let cur = null;
    e.seg.forEach(sg => {
      if (sg[0] === 'M') { cur = { start: sg[1], seg: [], closed: false }; subs.push(cur); }
      else if (sg[0] === 'Z') { const last = cur.seg.length ? cur.seg[cur.seg.length - 1] : null; const end = last ? last[last.length - 1] : cur.start;
        if (Math.hypot(end[0] - cur.start[0], end[1] - cur.start[1]) > 1e-6) cur.seg.push(['L', cur.start]); cur.closed = true; }
      else cur.seg.push(sg);
    });
    return subs;
  }
  if (e.k === 'el') { const [cx, cy] = e.c; return [{ start: [cx - e.rx, cy], seg: [['A', [cx, cy], e.rx, e.ry, Math.PI, 0], ['A', [cx, cy], e.rx, e.ry, 0, -Math.PI]], closed: true }]; }
  if (e.k === 'rc') {
    const { x, y, w, h } = e, rx = Math.min(e.rx || 0, w / 2, h / 2);
    if (rx <= 0) return [{ start: [x, y], seg: [['L', [x + w, y]], ['L', [x + w, y + h]], ['L', [x, y + h]], ['L', [x, y]]], closed: true }];
    const P2 = Math.PI / 2;
    return [{ start: [x + rx, y], closed: true, seg: [['L', [x + w - rx, y]], ['A', [x + w - rx, y + rx], rx, rx, -P2, 0], ['L', [x + w, y + h - rx]], ['A', [x + w - rx, y + h - rx], rx, rx, 0, P2],
      ['L', [x + rx, y + h]], ['A', [x + rx, y + h - rx], rx, rx, P2, Math.PI], ['L', [x, y + rx]], ['A', [x + rx, y + rx], rx, rx, Math.PI, 3 * P2]] }];
  }
  return [];
}
const penSegEnd = (sg) => sg[0] === 'A' ? penSegPoint(null, sg, 1) : sg[sg.length - 1];
let PEN_SCALES = null;   // the hatch sizes one drawing needs (filled while it is baked)
function penPaint(v, hatch) {
  if (v === 'H') return 'url(#' + hatch + ')';
  if (typeof v === 'string' && v.indexOf('H@') === 0) { const k = v.slice(2); if (PEN_SCALES) PEN_SCALES.add(k); return 'url(#' + hatch + '_' + k.replace('.', '') + ')'; }
  return v;
}
function penAttrs(e, hatch) {
  const paint = (v) => penPaint(v, hatch);
  let a = '';
  if (e.k === 'pl' || e.k === 'ln') a += ' fill="none" stroke="' + paint(e.s) + '" stroke-width="' + pFix(e.w) + '" stroke-linecap="round"' + (e.k === 'pl' ? ' stroke-linejoin="round"' : '') + (e.dash ? ' stroke-dasharray="' + e.dash + '"' : '');
  else {
    a += ' fill="' + paint(e.f || 'none') + '"';
    if (e.s) a += ' stroke="' + paint(e.s) + '" stroke-width="' + pFix(e.k === 'rc' ? e.sw : e.w) + '"';
    if (e.k === 'pa' || (e.k === 'hr' && e.s)) a += ' stroke-linejoin="round"';
  }
  if (e.op != null) a += ' opacity="' + e.op + '"';
  return a;
}
// the shape as it is, unwobbled (for the small, rigid ones and the hair)
function penPlain(e, hatch) {
  const tf = e.m ? ' transform="matrix(' + e.m.map(v => +v.toFixed(4)).join(' ') + ')"' : '';
  if (e.k === 'hr') return '<path d="' + e.d + '"' + penAttrs(e, hatch) + tf + '/>';
  if (e.k === 'el') return '<ellipse cx="' + pFix(e.c[0]) + '" cy="' + pFix(e.c[1]) + '" rx="' + e.rx + '" ry="' + e.ry + '"' + penAttrs(e, hatch) + tf + '/>';
  if (e.k === 'ln') return '<line x1="' + pFix(e.p[0][0]) + '" y1="' + pFix(e.p[0][1]) + '" x2="' + pFix(e.p[1][0]) + '" y2="' + pFix(e.p[1][1]) + '"' + penAttrs(e, hatch) + '/>';
  if (e.k === 'pl') return '<polyline points="' + e.p.map(q => pFix(q[0]) + ',' + pFix(q[1])).join(' ') + '"' + penAttrs(e, hatch) + '/>';
  if (e.k === 'rc') return '<rect x="' + pFix(e.x) + '" y="' + pFix(e.y) + '" width="' + pFix(e.w) + '" height="' + pFix(e.h) + '" rx="' + (e.rx || 0) + '"' + penAttrs(e, hatch) + tf + '/>';
  if (e.k === 'pa') return '<path d="' + e.seg.map(sg => sg[0] + (sg[0] === 'Z' ? '' : sg.slice(1).map(q => pFix(q[0]) + ',' + pFix(q[1])).join(' '))).join(' ') + '"' + penAttrs(e, hatch) + tf + '/>';
  return '';
}
function penHrBox(e) {
  const n = (e.d.match(/-?\d*\.?\d+/g) || []).map(Number), q = [];
  for (let i = 0; i + 1 < n.length; i += 2) q.push(penMul(e.m, [n[i], n[i + 1]]));
  return q;
}
function penEsc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
// shift: where this group's noise is read from (so a figure that slides along keeps its own lines instead of boiling)
// Sohyun 2026-10-09 (Phase 393): only the characters look hand-drawn -- a shape wobbles only when it (or its group)
// carries ch: true (the siblings, their limbs and hands, the turtle, the bird); frames, houses, props, clouds and
// waves are drawn clean and straight, so a big frame never looks like a mistake.
function penBakeList(list, hatch, shift, step = 4.6, small = 17, chr = false) {
  let out = '';
  const fld = (x, y) => penField(x - shift[0], y - shift[1]);
  list.forEach(e => {
    if (e.k === 'g') { const sh = e.shift ? [shift[0] + e.shift[0], shift[1] + e.shift[1]] : shift;
      out += '<g' + (e.who ? ' data-who="' + e.who + '"' : '') + (e.hide ? ' display="none"' : '') + (e.testid ? ' data-testid="' + e.testid + '"' : '') + (e.floor != null ? ' data-map-stage="' + e.floor + '"' : '') + '>' + penBakeList(e.kids, hatch, sh, step, small, chr || !!e.ch) + '</g>'; return; }
    if (e.k === 'raw') { out += e.svg; return; }   // already drawn (a baked book picture, a small icon): passed through as it is
    if (e.nw) { out += penPlain(e, hatch); return; }   // keyboards: straight, no wobble (Sohyun 2026-10-09)
    if (e.k !== 'tx' && !(chr || e.ch)) { out += penPlain(e, hatch); return; }   // not a character: clean and straight
    if (e.k === 'tx') { out += '<text x="' + pFix(e.x) + '" y="' + pFix(e.y) + '" text-anchor="' + e.anchor + '" font-size="' + e.size + '" font-weight="' + e.weight + '" fill="' + e.fill + '" font-family="Inter,sans-serif"'
      + (e.serif || e.italic ? ' style="' + (e.serif ? "font-family:'Playfair Display',Georgia,serif;" : '') + (e.italic ? 'font-style:italic;' : '') + '"' : '')
      + (e.halo ? ' stroke="#ffffff" stroke-width="2.4" stroke-linejoin="round" paint-order="stroke"' : '') + '>' + penEsc(e.text) + '</text>'; return; }
    let box;
    const subs = e.k === 'hr' ? null : penGeom(e);
    const sc = e.m ? Math.sqrt(Math.abs(e.m[0] * e.m[3] - e.m[1] * e.m[2])) || 1 : 1;
    // sample every subpath (uniform in each segment's parameter, as svgpathtools does)
    const sampled = subs ? subs.map(sp => {
      const pts = [sp.start]; let st = sp.start;
      sp.seg.forEach(sg => { const n = Math.max(1, Math.ceil(penSegLen(st, sg) * sc / step)); for (let i = 1; i <= n; i++) pts.push(penSegPoint(st, sg, i / n)); st = penSegEnd(sg); });
      if (sp.closed && pts.length > 2) pts.pop();
      return { pts: pts.map(q => penMul(e.m, q)), closed: sp.closed };
    }) : null;
    box = e.k === 'hr' ? penHrBox(e) : [].concat(...sampled.map(s => s.pts));
    const xs = box.map(q => q[0]), ys = box.map(q => q[1]);
    const bw = Math.max(...xs) - Math.min(...xs), bh = Math.max(...ys) - Math.min(...ys);
    if (e.k === 'hr' || Math.max(bw, bh) < small) {
      const d = fld((Math.max(...xs) + Math.min(...xs)) / 2, (Math.max(...ys) + Math.min(...ys)) / 2);
      out += '<g transform="translate(' + pFix(d[0]) + ' ' + pFix(d[1]) + ')">' + penPlain(e, hatch) + '</g>'; return;
    }
    const d = sampled.map(s => { const q = s.pts.map(p => { const v = fld(p[0], p[1]); return [p[0] + v[0], p[1] + v[1]]; });
      return 'M' + q.map(p => pFix(p[0]) + ' ' + pFix(p[1])).join('L') + (s.closed ? 'Z' : ''); }).join('');
    out += '<path d="' + d + '"' + penAttrs(e, hatch) + '/>';
  });
  return out;
}
let PEN_UID = 0;
// opts: vb [x, y, w, h], shift [dx, dy] for the whole drawing, id (hatch pattern id; unique per drawing on a page)
function penSvg(shapes, opts = {}) {
  const vb = opts.vb || [0, 0, 220, 172], hatch = opts.id || ('penh' + (++PEN_UID));
  PEN_SCALES = new Set();
  const pbw = (l) => l.reduce((m, e) => Math.max(m, e.k === 'g' ? pbw(e.kids) : e.hw || 0), 0), hw = pbw(shapes);
  const body = penBakeList(penHatch(shapes), hatch, opts.shift || [0, 0]).replace(/PBFH/g, hatch + 'p');
  const pat = (id, k) => '<pattern id="' + id + '" width="' + 3.2 * k + '" height="' + 3.2 * k + '" patternUnits="userSpaceOnUse" patternTransform="rotate(40)"><rect width="' + 3.2 * k + '" height="' + 3.2 * k + '" fill="' + PEN_P + '"/><line x1="0" y1="0" x2="0" y2="' + 3.2 * k + '" stroke="' + PEN_N + '" stroke-width="' + 1.15 * k + '"/></pattern>';
  const defs = '<defs>' + pat(hatch, 1) + (hw ? pbfHatchDefs(hatch + 'p', hw) : '') + [...PEN_SCALES].map(k => pat(hatch + '_' + k.replace('.', ''), +k)).join('') + '</defs>';
  PEN_SCALES = null;
  return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="' + vb.join(' ') + '">' + defs + body + '</svg>';
}
// ─── The book's person, drawn live (her 25 Dec 2026 10:20 "1,2,3,4 추천대로"; the Library's board request) ───
// The Handbook's posture and finger-number pictures were drawn again as line drawings of one person
// (_workspace/level-books/pbfig.py: lengths in centimetres, a rounded shape round each bone, the shapes joined and
// their hollows rounded). This is the same recipe in JS, so that a picture that moves on screen is the book's
// picture: the same person, the same line, the same hatching. No wobble: these lines are drawn clean.
//   pbfChain(pts, radii, rho)   the outline of a row of bones (each a rounded, tapering shape), hollows rounded by rho
//   PF.sit / PF.hand / ...     whole drawings, returned as pen shapes ({ k: 'raw', svg }) for penSvg
// Units inside: centimetres, y up (as pbfig.py). A view { s, ox, oy } maps them to the drawing's own units.
const pbfPol = (p, len, deg) => { const a = deg * Math.PI / 180; return [p[0] + len * Math.cos(a), p[1] + len * Math.sin(a)]; };
const pbfAng = (p, q) => Math.atan2(q[1] - p[1], q[0] - p[0]) * 180 / Math.PI;
const pbfDist = (p, q) => Math.hypot(q[0] - p[0], q[1] - p[1]);
const pbfMid = (p, q, t = 0.5) => [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t];
// the joint between a bone of length l1 (from a) and one of length l2 (to b); side +1: left of the way from a to b
function pbfTwoLink(a, b, l1, l2, side = 1) {
  const d0 = pbfDist(a, b) || 1e-9, d = Math.max(Math.min(d0, l1 + l2 - 1e-6), Math.abs(l1 - l2) + 1e-6);
  const x = (l1 * l1 - l2 * l2 + d * d) / (2 * d), h = Math.sqrt(Math.max(l1 * l1 - x * x, 0));
  const ux = (b[0] - a[0]) / d0, uy = (b[1] - a[1]) / d0;
  return [a[0] + ux * x - uy * h * side, a[1] + uy * x + ux * h * side];
}
const pbfArcStep = (r, tol) => Math.min(0.42, 2 * Math.acos(Math.max(0, 1 - tol / Math.max(r, tol * 1.01))));
// points on a circle from angle a0, turning by `sweep` radians (+ = anticlockwise); the two ends are left out
function pbfArc(c, r, a0, sweep, tol) {
  const n = Math.max(1, Math.ceil(Math.abs(sweep) / pbfArcStep(r, tol))), out = [];
  for (let i = 1; i < n; i++) { const a = a0 + sweep * i / n; out.push([c[0] + r * Math.cos(a), c[1] + r * Math.sin(a)]); }
  return out;
}
function pbfDisc(c, r, tol = 0.03) { const out = pbfArc(c, r, 0, -2 * Math.PI, tol); out.unshift([c[0] + r, c[1]]); return out; }
function pbfEllipse(c, rx, ry, rot = 0, tol = 0.03) {
  const n = Math.max(16, Math.ceil(2 * Math.PI / pbfArcStep(Math.max(rx, ry), tol))), cs = Math.cos(rot * Math.PI / 180), sn = Math.sin(rot * Math.PI / 180), out = [];
  for (let i = 0; i < n; i++) { const a = -2 * Math.PI * i / n, x = rx * Math.cos(a), y = ry * Math.sin(a); out.push([c[0] + x * cs - y * sn, c[1] + x * sn + y * cs]); }
  return out;
}
const pbfLineX = (a, b, c, d) => {   // where the line a-b meets the line c-d: [point, how far along a-b, how far along c-d]
  const r = [b[0] - a[0], b[1] - a[1]], q = [d[0] - c[0], d[1] - c[1]], den = r[0] * q[1] - r[1] * q[0];
  if (Math.abs(den) < 1e-12) return null;
  const s = ((c[0] - a[0]) * q[1] - (c[1] - a[1]) * q[0]) / den, t = ((c[0] - a[0]) * r[1] - (c[1] - a[1]) * r[0]) / den;
  return [[a[0] + r[0] * s, a[1] + r[1] * s], s, t];
};
// The outline of a row of bones: round each bone (the hull of the two circles at its ends), join them, and round
// every hollow between two bones with a circle of radius rho (a number, or one for each joint). Walked there and
// back with the body on the right, so the outline comes out clockwise (y up).
function pbfChain(P, R, rho = 0, tol = 0.03) {
  const n = P.length - 1;
  if (n < 1) return pbfDisc(P[0], R[0], tol);
  const B = [], mk = (i, j) => {
    const A = P[i], Z = P[j], ra = R[i], rb = R[j], dx = Z[0] - A[0], dy = Z[1] - A[1], L = Math.hypot(dx, dy) || 1e-9, d = [dx / L, dy / L];
    const sn = Math.max(-0.999, Math.min(0.999, (ra - rb) / L)), cs = Math.sqrt(1 - sn * sn), u = [d[0] * sn - d[1] * cs, d[1] * sn + d[0] * cs];
    const a = [A[0] + ra * u[0], A[1] + ra * u[1]], b = [Z[0] + rb * u[0], Z[1] + rb * u[1]], l = pbfDist(a, b) || 1e-9;
    return { v: j, a, b, e: [(b[0] - a[0]) / l, (b[1] - a[1]) / l], l, ua: Math.atan2(u[1], u[0]) };
  };
  for (let i = 0; i < n; i++) B.push(mk(i, i + 1));
  for (let i = n; i > 0; i--) B.push(mk(i, i - 1));
  const m = B.length, wrap = (a) => { a = (a + Math.PI) % (2 * Math.PI); if (a < 0) a += 2 * Math.PI; return a - Math.PI; };
  const rhoAt = (v) => Array.isArray(rho) ? (rho[v] || 0) : rho;
  // each junction: a cap (the turn at either end), a bulge (the joint's own circle), or a hollow (the lines cross)
  const J = B.map((b0, k) => {
    const b1 = B[(k + 1) % m], cap = k === n - 1 || k === m - 1, d = wrap(b1.ua - b0.ua);
    if (cap) { let sw = b0.ua - b1.ua; while (sw <= 0) sw += 2 * Math.PI; return { t: 'arc', sweep: -sw }; }
    if (d < -1e-3) return { t: 'arc', sweep: d };
    if (d < 1e-3) return { t: 'flat' };
    const x = pbfLineX(b0.a, b0.b, b1.a, b1.b);
    if (!x || x[1] <= 0.02 || x[2] >= 0.98) return { t: 'flat' };   // a bone swallowed by its neighbour: join straight across
    return { t: 'in', X: x[0], g: Math.atan2(b0.e[0] * b1.e[1] - b0.e[1] * b1.e[0], b0.e[0] * b1.e[0] + b0.e[1] * b1.e[1]) };
  });
  // where each bone's side starts and ends (cut back to the crossing at a hollow)
  const S = B.map((b, k) => J[(k + m - 1) % m].t === 'in' ? J[(k + m - 1) % m].X : b.a), E = B.map((b, k) => J[k].t === 'in' ? J[k].X : b.b);
  const len = B.map((b, k) => (E[k][0] - S[k][0]) * b.e[0] + (E[k][1] - S[k][1]) * b.e[1]);
  J.forEach((j, k) => {
    if (j.t !== 'in') return;
    const k1 = (k + 1) % m, r0 = rhoAt(B[k].v), tn = Math.tan(j.g / 2);
    const room0 = Math.max(0, len[k]) * (J[(k + m - 1) % m].t === 'in' ? 0.5 : 0.96), room1 = Math.max(0, len[k1]) * (J[k1].t === 'in' ? 0.5 : 0.96);
    j.tf = Math.min(r0 * tn, room0, room1); j.r = tn > 1e-6 ? j.tf / tn : 0;
  });
  const out = [], push = (p) => { const q = out[out.length - 1]; if (!q || Math.abs(q[0] - p[0]) + Math.abs(q[1] - p[1]) > 1e-4) out.push(p); };
  B.forEach((b, k) => {
    const j0 = J[(k + m - 1) % m], j = J[k], tf0 = j0.t === 'in' ? j0.tf : 0, tf1 = j.t === 'in' ? j.tf : 0;
    if (len[k] - tf0 - tf1 > -1e-6) { push([S[k][0] + b.e[0] * tf0, S[k][1] + b.e[1] * tf0]); push([E[k][0] - b.e[0] * tf1, E[k][1] - b.e[1] * tf1]); }
    else push(pbfMid(S[k], E[k]));
    if (j.t === 'arc') pbfArc(P[b.v], R[b.v], b.ua, j.sweep, tol).forEach(push);
    else if (j.t === 'in' && j.r > 1e-3) {
      const p1 = [j.X[0] - b.e[0] * j.tf, j.X[1] - b.e[1] * j.tf], c = [p1[0] - b.e[1] * j.r, p1[1] + b.e[0] * j.r];
      pbfArc(c, j.r, Math.atan2(p1[1] - c[1], p1[0] - c[0]), j.g, tol).forEach(push);
    }
  });
  return out;
}
// where two outlines cross, the hollow between them is rounded with radius rho, as the book's closing of the two
// shapes together does. A and B are the true outlines (closed); hw is half the line's width. Returns, for each
// crossing, the white patch that covers the corner and the curve that is its new edge.
function pbfHollows(A, B, rho, hw, tol = 0.03) {
  const area = (P) => { let t = 0; for (let i = 0; i < P.length; i++) { const p = P[i], q = P[(i + 1) % P.length]; t += p[0] * q[1] - q[0] * p[1]; } return t; };
  const sA = area(A) > 0 ? 1 : -1, sB = area(B) > 0 ? 1 : -1, out = [];
  let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; B.forEach(p => { if (p[0] < x0) x0 = p[0]; if (p[0] > x1) x1 = p[0]; if (p[1] < y0) y0 = p[1]; if (p[1] > y1) y1 = p[1]; });
  // along outline P from X on its segment i, the way dir (1: on to the next point, -1: back): the points passed, each
  // with the way it was heading, up to length t; and how far the way runs before it has turned more than 50 degrees
  const walk = (P, i, X, dir, t) => { const n = P.length, path = []; let at = X, k = dir > 0 ? (i + 1) % n : i, left = t, run = 0, f0 = null, turned = false;
    for (let c = 0; c < n; c++) { const q = P[k], dx = q[0] - at[0], dy = q[1] - at[1], L = Math.hypot(dx, dy);
      if (L > 1e-9) { const f = [dx / L, dy / L]; if (!f0) f0 = f; if (!turned && f[0] * f0[0] + f[1] * f0[1] < 0.643) turned = true; if (!turned) run += L;
        if (L >= left) { path.push({ p: [at[0] + f[0] * left, at[1] + f[1] * left], f }); return { path, run: turned ? run : run + 9, end: true }; }
        path.push({ p: q, f }); left -= L; }
      at = q; k = (k + dir + n) % n; }
    return { path, run, end: false }; };
  const hi = hw * 2.4, inn = (pt, f, dir, sgn) => [pt[0] - f[1] * dir * sgn * hi, pt[1] + f[0] * dir * sgn * hi];   // the same point just inside the shape's own white (no seam on the line's inner edge)
  for (let i = 0; i < A.length; i++) { const a0 = A[i], a1 = A[(i + 1) % A.length];
    if (Math.max(a0[0], a1[0]) < x0 || Math.min(a0[0], a1[0]) > x1 || Math.max(a0[1], a1[1]) < y0 || Math.min(a0[1], a1[1]) > y1) continue;
    for (let k = 0; k < B.length; k++) { const b0 = B[k], b1 = B[(k + 1) % B.length], x = pbfLineX(a0, a1, b0, b1);
      if (!x || x[1] < 0 || x[1] >= 1 || x[2] < 0 || x[2] >= 1) continue;
      const X = x[0], la = Math.hypot(a1[0] - a0[0], a1[1] - a0[1]), lb = Math.hypot(b1[0] - b0[0], b1[1] - b0[1]); if (la < 1e-9 || lb < 1e-9) continue;
      const dA = [(a1[0] - a0[0]) / la, (a1[1] - a0[1]) / la], dB = [(b1[0] - b0[0]) / lb, (b1[1] - b0[1]) / lb], cr = dA[0] * dB[1] - dA[1] * dB[0];
      const da = -cr * sB > 0 ? -1 : 1, db = cr * sA > 0 ? -1 : 1, a = [dA[0] * da, dA[1] * da], b = [dB[0] * db, dB[1] * db];   // each outline's way out of the other shape
      const g = Math.acos(Math.max(-1, Math.min(1, a[0] * b[0] + a[1] * b[1]))); if (g < 0.1 || g > 2.75) continue;
      const tf = rho / Math.tan(g / 2), ra = walk(A, i, X, da, 1e9).run, rb = walk(B, k, X, db, 1e9).run, t = Math.min(tf, ra * 0.6, rb * 0.6); if (t < hw * 0.8) continue;
      const wa = walk(A, i, X, da, t), wb = walk(B, k, X, db, t); if (!wa.end || !wb.end) continue;
      const e1 = wa.path[wa.path.length - 1], e2 = wb.path[wb.path.length - 1];
      let Q = X; { const q = pbfLineX(e1.p, [e1.p[0] - e1.f[0], e1.p[1] - e1.f[1]], e2.p, [e2.p[0] - e2.f[0], e2.p[1] - e2.f[1]]); if (q && q[1] > 0 && q[2] > 0 && Math.hypot(q[0][0] - X[0], q[0][1] - X[1]) < t) Q = q[0]; }
      const u1 = [e1.p[0] - Q[0], e1.p[1] - Q[1]], u2 = [e2.p[0] - Q[0], e2.p[1] - Q[1]], l1 = Math.hypot(u1[0], u1[1]), l2 = Math.hypot(u2[0], u2[1]); if (l1 < 1e-6 || l2 < 1e-6) continue;
      const gq = Math.acos(Math.max(-1, Math.min(1, (u1[0] * u2[0] + u1[1] * u2[1]) / l1 / l2))), wq = Math.sin(gq / 2);
      const n = Math.max(4, Math.ceil((Math.PI - gq) * Math.min(l1, l2) * Math.tan(gq / 2) / Math.sqrt(8 * tol * Math.max(0.05, Math.min(l1, l2) * Math.tan(gq / 2))))), arc = [];
      for (let m = 0; m <= n; m++) { const v = m / n, c0 = (1 - v) * (1 - v), c1 = 2 * wq * v * (1 - v), c2 = v * v, d = c0 + c1 + c2; arc.push([(c0 * e1.p[0] + c1 * Q[0] + c2 * e2.p[0]) / d, (c0 * e1.p[1] + c1 * Q[1] + c2 * e2.p[1]) / d]); }
      const m = [a[0] + b[0], a[1] + b[1]], ml = Math.hypot(m[0], m[1]), bk = Math.min(hi / Math.sin(g / 2), 1.5) / ml, C = [X[0] - m[0] * bk, X[1] - m[1] * bk];
      const patch = [C].concat(wa.path.map(q => inn(q.p, q.f, da, sA)), arc, wb.path.slice().reverse().map(q => inn(q.p, q.f, db, sB)));
      out.push({ arc, patch, at: X, g });
    } }
  return out;
}
// a polygon with its points rounded (radius r); hollows stay sharp. pts in either direction.
function pbfRound(pts, r, tol = 0.03) {
  const n = pts.length; let area = 0;
  for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n]; area += a[0] * b[1] - b[0] * a[1]; }
  const cw = area < 0, out = [];
  for (let i = 0; i < n; i++) {
    const p0 = pts[(i + n - 1) % n], p = pts[i], p1 = pts[(i + 1) % n];
    const l0 = pbfDist(p0, p), l1 = pbfDist(p, p1), e0 = [(p[0] - p0[0]) / l0, (p[1] - p0[1]) / l0], e1 = [(p1[0] - p[0]) / l1, (p1[1] - p[1]) / l1];
    const cr = e0[0] * e1[1] - e0[1] * e1[0], g = Math.atan2(cr, e0[0] * e1[0] + e0[1] * e1[1]);
    if (r <= 0 || (cw ? g >= -1e-3 : g <= 1e-3)) { out.push(p); continue; }   // straight on, or a hollow
    const tn = Math.tan(Math.abs(g) / 2), tf = Math.min(r * tn, l0 * 0.5, l1 * 0.5), rr = tf / tn;
    const a = [p[0] - e0[0] * tf, p[1] - e0[1] * tf], sg = g > 0 ? 1 : -1, c = [a[0] - sg * e0[1] * rr, a[1] + sg * e0[0] * rr];
    out.push(a); pbfArc(c, rr, Math.atan2(a[1] - c[1], a[0] - c[0]), g, tol).forEach(q => out.push(q)); out.push([p[0] + e1[0] * tf, p[1] + e1[1] * tf]);
  }
  return out;
}
const pbfBox = (x0, y0, x1, y1) => [[x0, y0], [x0, y1], [x1, y1], [x1, y0]];
const pbfRRect = (x0, y0, x1, y1, r, tol) => pbfRound(pbfBox(x0, y0, x1, y1), Math.min(r, (x1 - x0) / 2, (y1 - y0) / 2), tol);
// a baked shape (pbfig's own outline, as numbers), scaled, turned by `deg` and moved to `at`; mirror: x flipped first
function pbfPut(flat, at = [0, 0], deg = 0, k = 1, mirror = false) {
  const cs = Math.cos(deg * Math.PI / 180) * k, sn = Math.sin(deg * Math.PI / 180) * k, out = [];
  for (let i = 0; i < flat.length; i += 2) { const x = mirror ? -flat[i] : flat[i], y = flat[i + 1]; out.push([at[0] + x * cs - y * sn, at[1] + x * sn + y * cs]); }
  return mirror ? out.reverse() : out;
}
// ---- drawing: a view { s, ox, oy, w } maps centimetres to the drawing's units; w is the line's width there ----
const pbfN = (v) => { const s = (Math.round(v * 10) / 10).toFixed(1); return s === '-0.0' ? '0' : s.endsWith('.0') ? s.slice(0, -2) : s; };
const pbfXY = (V, p) => pbfN(V.ox + V.s * p[0]) + ' ' + pbfN(V.oy - V.s * p[1]);
const pbfD = (V, poly, open) => 'M' + poly.map(p => pbfXY(V, p)).join('L') + (open ? '' : 'Z');
const PBF_NAVY = '#26296b', PBF_CORAL = '#e4572e', PBF_WHITE = '#ffffff';
// one outline or several joined into one (their inner lines hidden). o: fill, stroke (null for none), k (line width
// as a share of the view's), hatch ('a' = cloth and wood, 'b' = a sleeve, hatched the other way), dash, op, clip
function pbfShape(V, polys, o = {}) {
  if (!polys.length) return '';
  if (typeof polys[0][0] === 'number') polys = [polys];
  const fill = o.fill === undefined ? PBF_WHITE : o.fill, stroke = o.stroke === undefined ? PBF_NAVY : o.stroke, w = V.w * (o.k || 1);
  const d = polys.map(p => pbfD(V, p)).join(''), tail = (o.clip ? ' clip-path="url(#' + o.clip + ')"' : '') + (o.op != null ? ' opacity="' + o.op + '"' : '') + '/>';
  const line = stroke ? ' stroke="' + stroke + '" stroke-linejoin="round"' + (o.dash ? ' stroke-dasharray="' + o.dash + '"' : '') : '';
  let out = '';
  if (polys.length > 1 && stroke && fill) out += '<path d="' + d + '" fill="none"' + line + ' stroke-width="' + pbfN(w * 2) + '"' + tail + '<path d="' + d + '" fill="' + fill + '"' + tail;
  else out += '<path d="' + d + '" fill="' + (fill || 'none') + '"' + (stroke ? line + ' stroke-width="' + pbfN(w) + '"' : '') + tail;
  if (o.hatch) out += '<path d="' + d + '" fill="url(#PBFH' + o.hatch + ')"' + tail;
  if (o.hatch && polys.length === 1 && stroke) out += '<path d="' + d + '" fill="none"' + line + ' stroke-width="' + pbfN(w) + '"' + tail;
  return out;
}
const pbfLine = (V, pts, o = {}) => '<path d="' + pbfD(V, pts, true) + '" fill="none" stroke="' + (o.stroke || PBF_NAVY) + '" stroke-width="' + pbfN(V.w * (o.k || 1)) + '" stroke-linecap="' + (o.cap || 'round') + '" stroke-linejoin="round"'
  + (o.dash ? ' stroke-dasharray="' + o.dash + '"' : '') + (o.op != null ? ' opacity="' + o.op + '"' : '') + (o.clip ? ' clip-path="url(#' + o.clip + ')"' : '') + '/>';
let PBF_UID = 0;
// keep what lies on one side of a straight cut: a clip path for the half plane behind `at`, looking along `deg`
function pbfCut(V, at, deg) {
  const id = 'pbfc' + (++PBF_UID), a = pbfPol(at, 400, deg + 90), b = pbfPol(at, 400, deg - 90);
  return { id, def: '<clipPath id="' + id + '"><path d="' + pbfD(V, [a, b, pbfPol(b, 400, deg + 180), pbfPol(a, 400, deg + 180)]) + '"/></clipPath>' };
}
// the two hatchings of one drawing (ids PBFHa and PBFHb are renamed for each drawing by penSvg)
const pbfHatchDefs = (id, w) => ['a', 'b'].map(h => '<pattern id="' + id + h + '" width="' + pbfN(w * 2.1) + '" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(' + (h === 'a' ? 45 : -45) + ')"><line x1="' + pbfN(w * 1.05) + '" y1="-1" x2="' + pbfN(w * 1.05) + '" y2="9" stroke="' + PBF_NAVY + '" stroke-width="' + (w * 0.42).toFixed(2) + '" stroke-opacity="0.66"/></pattern>').join('');
const PBF_B = {
  head: [11.69,-2.81,10.72,-3.45,10.33,-3.89,9.3,-6.13,8.59,-7.3,8,-8.11,7.39,-8.82,6.44,-9.73,5.71,-10.31,4.93,-10.83,4.14,-11.28,2.97,-11.78,2.08,-12.05,0.86,-12.29,-0.05,-12.37,-1.28,-12.33,-2.18,-12.2,-3.38,-11.9,-4.23,-11.57,-5.34,-11,-6.11,-10.5,-7.12,-9.67,-8.02,-8.73,-8.6,-7.97,-9.31,-6.85,-9.76,-5.96,-10.27,-4.66,-10.63,-3.33,-10.8,-2.32,-10.92,-0.94,-10.92,0.09,-10.8,1.5,-10.62,2.5,-10.25,3.87,-9.91,4.82,-9.32,6.09,-8.82,6.95,-8.03,8.06,-7.39,8.82,-6.44,9.73,-5.68,10.33,-4.92,10.84,-3.8,11.44,-2.94,11.79,-1.73,12.14,-0.82,12.3,0.05,12.37,1.28,12.33,2.18,12.2,3.38,11.9,4.21,11.58,5.01,11.19,6.06,10.54,6.79,9.96,7.45,9.34,8.3,8.38,8.84,7.62,9.34,6.79,9.75,5.98,10.09,5.15,10.52,3.78,10.79,2.38,10.94,0.69,11.06,0.17,11.33,-0.37,11.94,-1.08,12.12,-1.51,12.13,-1.99,11.99,-2.43],
  bob: [-13.63,-0.3,-13.6,0.79,-13.48,1.87,-13.3,2.95,-13.04,4.01,-12.7,5.04,-12.3,6.04,-11.83,7.01,-11.3,7.94,-10.71,8.82,-10.05,9.64,-9.35,10.41,-8.6,11.11,-7.8,11.75,-6.96,12.32,-5.59,13.05,-4.67,13.42,-3.74,13.71,-2.78,13.91,-1.83,14.03,-0.87,14.07,0.09,14.02,1.04,13.88,1.97,13.66,2.89,13.36,3.77,12.97,4.62,12.51,5.44,11.97,6.21,11.36,6.94,10.68,7.9,9.59,8.14,9.18,8.25,8.7,8.21,7.12,8.09,6.67,7.84,6.27,7.47,5.98,2.42,3.04,2.14,2.79,1.91,2.43,-0.39,-5.47,-1.16,-12.52,-1.28,-12.84,-1.48,-13.12,-1.74,-13.36,-2.04,-13.52,-2.6,-13.64,-3.77,-13.49,-4.77,-13.26,-6.13,-12.77,-7.37,-12.14,-8.24,-11.57,-9.34,-10.67,-10.09,-9.92,-11,-8.78,-11.6,-7.87,-12.3,-6.54,-12.72,-5.52,-13.17,-4.05,-13.41,-2.94,-13.6,-1.39],
  short: [-9.64,-6.5,-9.94,-6.47,-10.22,-6.36,-10.47,-6.2,-10.68,-5.98,-11.11,-5.15,-11.63,-3.82,-12.01,-2.42,-12.2,-1.4,-12.32,0.07,-12.3,1.55,-12.19,2.6,-11.91,4.03,-11.63,5.02,-11.28,5.98,-10.67,7.28,-10.16,8.16,-9.33,9.33,-8.69,10.08,-7.99,10.78,-6.93,11.64,-6.14,12.18,-5.33,12.63,-4.47,13.02,-3.23,13.43,-2.32,13.63,-1.41,13.74,-0.13,13.76,0.78,13.68,1.68,13.51,2.9,13.13,3.75,12.77,4.57,12.33,5.64,11.6,6.36,10.99,7.02,10.33,7.57,9.68,7.73,9.42,7.83,9.13,7.86,8.83,7.82,7.2,7.7,6.79,7.47,6.45,7.23,6.24,6.95,6.11,1.21,4.14,0.81,3.93,0.53,3.65,-3.38,-1.48,-5.64,-5.8,-5.88,-6.12,-6.2,-6.36,-6.69,-6.5],
  shoeFlat: [-5.22,3.35,-4.83,4.41,-4.69,5.56,-4.49,6.17,-4.16,6.83,-3.58,7.55,-2.81,8.17,-1.94,8.58,-1.22,8.75,-0.25,8.78,0.71,8.59,7.57,6.29,8.22,5.93,9.05,5.19,9.48,5,9.85,4.94,13.77,4.79,14.5,4.62,15.14,4.24,15.63,3.67,15.93,2.98,15.99,2.57,15.99,2.19,15.93,1.82,15.8,1.44,15.56,1.02,15.31,0.72,14.99,0.45,14.65,0.24,14.3,0.11,13.83,0.01,-2.83,0.01,-3.45,0.14,-4.05,0.42,-4.54,0.82,-4.99,1.44,-5.22,2.05,-5.3,2.72],
  shirt: [-4.9,1,-5.93,1.12,-6.58,1.33,-7.49,1.84,-8.01,2.29,-8.65,3.1,-8.97,3.72,-9.18,4.37,-9.29,5.05,-9.3,40.89,-9.24,41.61,-9.06,42.31,-8.77,42.98,-6.45,47.29,-5.87,48.12,-5.11,48.79,-4.22,49.28,-3.58,49.48,-2.91,49.59,2.12,49.6,2.81,49.55,3.81,49.26,4.43,48.94,4.99,48.53,5.69,47.77,8.82,42.6,9.08,41.96,9.24,41.3,10.39,26.32,9.3,9.06,9.25,5.35,9.19,4.66,9.03,4,8.76,3.37,8.39,2.79,7.95,2.27,7.42,1.83,6.84,1.47,5.87,1.12,4.85,1],
  pelvis: [9.09,-1.15,8.98,-2.18,8.73,-3.19,8.35,-4.17,7.84,-5.1,7.21,-5.97,6.73,-6.52,5.92,-7.26,5.02,-7.92,4.37,-8.3,3.34,-8.79,2.63,-9.06,1.76,-9.3,-3.36,-9.3,-4.23,-9.06,-4.94,-8.79,-6.3,-8.12,-7.52,-7.26,-8.07,-6.77,-8.81,-5.97,-9.24,-5.4,-9.79,-4.48,-10.09,-3.85,-10.33,-3.19,-10.51,-2.52,-10.63,-1.83,-10.69,-1.15,-10.69,-0.45,-10.63,0.23,-10.43,1.25,-10.22,1.92,-9.79,2.88,-9.44,3.5,-8.81,4.37,-8.33,4.92,-7.52,5.66,-6.62,6.32,-5.97,6.7,-5.29,7.04,-4.23,7.46,-3.49,7.67,-2.35,7.89,-1.19,7.99,-0.41,7.99,0.75,7.89,1.51,7.76,2.63,7.46,3.34,7.19,4.37,6.7,5.02,6.32,5.63,5.89,6.47,5.17,7.21,4.37,7.64,3.8,8.02,3.2,8.49,2.25,8.73,1.59,8.98,0.58,9.09,-0.45],
  pelvisRound: [9.1,-0.8,9.03,-1.83,8.91,-2.52,8.73,-3.19,8.35,-4.17,7.84,-5.1,7.43,-5.69,6.97,-6.25,6.2,-7.02,5.63,-7.49,4.7,-8.12,3.69,-8.64,2.99,-8.93,1.89,-9.27,1.13,-9.43,0.36,-9.54,-0.8,-9.6,-1.96,-9.54,-2.73,-9.43,-3.86,-9.17,-4.59,-8.93,-5.64,-8.48,-6.3,-8.12,-7.23,-7.49,-7.8,-7.02,-8.33,-6.52,-9.03,-5.69,-9.62,-4.8,-9.95,-4.17,-10.33,-3.19,-10.51,-2.52,-10.63,-1.83,-10.7,-0.8,-10.63,0.23,-10.51,0.92,-10.33,1.59,-9.95,2.57,-9.62,3.2,-9.03,4.09,-8.57,4.65,-7.8,5.42,-7.23,5.89,-6.3,6.52,-5.29,7.04,-4.59,7.33,-3.49,7.67,-2.73,7.83,-1.96,7.94,-0.8,8,0.36,7.94,1.13,7.83,2.26,7.57,2.99,7.33,3.69,7.04,4.7,6.52,5.63,5.89,6.2,5.42,6.73,4.92,7.43,4.09,7.84,3.5,8.35,2.57,8.73,1.59,8.91,0.92,9.03,0.23],
  handTop: [-3.956,9.604,-5.425,16.722,-5.437,16.869,-5.415,17.044,-5.325,17.266,-5.195,17.431,-4.999,17.571,-4.763,17.648,-4.513,17.648,-4.284,17.575,-4.11,17.459,-3.955,17.275,-3.858,17.041,-2.472,11.595,-2.408,11.485,-2.291,11.406,-2.161,11.388,-2.028,11.433,-1.924,11.542,-1.887,11.694,-2.113,18.742,-2.075,18.941,-1.988,19.126,-1.835,19.305,-1.666,19.419,-1.487,19.485,-1.306,19.508,-1.114,19.488,-0.971,19.441,-0.812,19.351,-0.671,19.22,-0.565,19.061,-0.498,18.881,0.024,11.809,0.044,11.725,0.091,11.644,0.161,11.581,0.234,11.547,0.351,11.535,0.475,11.575,0.563,11.652,0.616,11.767,1.578,17.74,1.633,17.931,1.756,18.129,1.933,18.282,2.119,18.368,2.35,18.403,2.58,18.368,2.766,18.282,2.942,18.13,3.066,17.931,3.119,17.746,3.126,17.551,2.269,10.419,2.28,10.318,2.319,10.235,2.491,10.09,2.61,10.048,2.739,10.06,2.84,10.116,2.918,10.215,4.696,14.553,4.785,14.709,4.896,14.826,5.062,14.928,5.227,14.976,5.391,14.982,5.55,14.951,5.706,14.877,5.853,14.751,5.95,14.609,5.995,14.498,6.024,14.35,6.023,14.23,5.992,14.082,4.217,9.129,4.135,8.867,4.039,8.388,4.012,7.856,4.057,6.421,4.067,5.469,4.014,4.195,3.952,3.54,3.842,2.76,3.388,0.363,3.268,-0.504,3.166,-1.932,3.152,-3.8,-3.2,-3.8,-3.2,-1.674,-3.231,-1.052,-3.319,-0.458,-3.389,-0.144,-3.563,0.43,-3.679,0.731,-3.936,1.273,-4.096,1.556,-6.241,4.781,-7.862,7.368,-9.054,9.918,-9.111,10.125,-9.109,10.385,-9.053,10.584,-8.947,10.77,-8.77,10.947,-8.584,11.053,-8.385,11.109,-8.171,11.116,-7.971,11.074,-7.748,10.96,-7.627,10.857,-7.508,10.705,-6.138,8.506,-5.571,7.879,-5.389,7.765,-5.144,7.69,-4.869,7.689,-4.64,7.756,-4.409,7.904,-4.24,8.104,-4.167,8.25,-4.117,8.433,-3.964,9.407],
  handCuff: [3.187,-1.5,3.154,-2.386,3.152,-3.8,-3.2,-3.8,-3.204,-1.5],
  miniHand: [-2.07,0.78,-2.59,1.2,-2.75,1.24,-3.2,1.2,-3.58,1.26,-3.9,1.43,-4.17,1.69,-6.19,4.96,-6.25,5.21,-6.25,5.5,-6.18,5.75,-6.03,5.99,-5.85,6.16,-5.63,6.28,-5.41,6.34,-5.12,6.34,-4.89,6.27,-4.68,6.16,-4.32,5.77,-4.19,5.68,-3.96,5.63,-3.73,5.7,-3.57,5.83,-3.49,6.01,-3.44,7.25,-3.35,7.51,-3.21,7.72,-2.99,7.9,-2.73,8.01,-2.49,8.04,-2.11,7.99,-1.92,8.04,-1.78,8.13,-1.45,8.48,-1.26,8.59,-1.05,8.65,-0.82,8.66,-0.6,8.61,-0.4,8.52,-0.16,8.34,0.02,8.29,0.22,8.3,0.65,8.46,0.86,8.47,1.04,8.45,1.23,8.37,1.41,8.26,1.69,7.91,1.85,7.8,2.05,7.75,2.34,7.79,2.56,7.78,2.82,7.7,3.01,7.57,3.24,7.28,3.35,6.93,3.41,4.41,3.49,3.87,3.49,3.34,3.42,2.76,3.24,2.27,2.99,1.78,2.66,1.33,2.46,1.12,2.07,0.78,1.58,0.48,1.33,0.36,0.83,0.2,0.26,0.11,-0.01,0.1,-0.53,0.14,-1.1,0.28,-1.58,0.48,-1.82,0.61],
  shirtF: [-17.14,51.97,-17.14,52.63,-16.95,53.6,-16.7,54.21,-16.15,55.03,-15.68,55.49,-14.86,56.04,-13.93,56.38,-13.28,56.49,13.28,56.49,13.93,56.38,14.86,56.04,15.68,55.49,16.15,55.03,16.7,54.21,16.95,53.6,17.1,52.95,17.15,52.3,15.01,25.07,15.4,16.07,15.26,15.11,14.9,14.21,14.55,13.67,13.88,12.97,13.36,12.6,12.78,12.31,12.16,12.11,11.52,12.01,-11.2,12,-12.16,12.11,-13.07,12.44,-13.88,12.97,-14.55,13.67,-14.9,14.21,-15.16,14.8,-15.33,15.43,-15.4,16.07,-15.01,25.07],
  faceF: [10.4,0,10.33,-1.43,10.2,-2.38,9.89,-3.77,9.61,-4.67,9.07,-5.96,8.65,-6.78,8.17,-7.55,7.35,-8.63,6.44,-9.58,5.78,-10.14,5.08,-10.64,3.98,-11.27,2.82,-11.74,2.03,-11.97,0.82,-12.16,0,-12.2,-0.82,-12.16,-2.03,-11.97,-2.82,-11.74,-3.98,-11.27,-4.72,-10.87,-5.78,-10.14,-6.75,-9.28,-7.35,-8.63,-8.17,-7.55,-8.65,-6.78,-9.07,-5.96,-9.61,-4.67,-9.89,-3.77,-10.2,-2.38,-10.33,-1.43,-10.4,0,-10.33,1.43,-10.2,2.38,-9.89,3.77,-9.61,4.67,-9.07,5.96,-8.65,6.78,-7.91,7.92,-7.35,8.63,-6.44,9.58,-5.78,10.14,-4.72,10.87,-3.98,11.27,-3.21,11.6,-2.03,11.97,-1.22,12.12,0,12.2,1.22,12.12,2.03,11.97,3.21,11.6,3.98,11.27,5.08,10.64,5.78,10.14,6.44,9.58,7.35,8.63,8.17,7.55,8.65,6.78,9.27,5.54,9.61,4.67,9.89,3.77,10.2,2.38,10.33,1.43],
  hairF: [-12,1.18,-11.96,2.28,-11.77,3.84,-11.55,4.91,-11.09,6.39,-10.69,7.39,-9.99,8.74,-9.41,9.63,-8.5,10.8,-7.78,11.55,-6.68,12.5,-5.85,13.08,-4.61,13.76,-3.69,14.14,-2.36,14.53,-1.39,14.71,-0.02,14.8,0.96,14.76,2.32,14.54,3.28,14.28,4.57,13.77,5.46,13.31,6.65,12.52,7.44,11.87,8.47,10.83,9.13,10.02,9.97,8.77,10.48,7.83,11.08,6.42,11.42,5.39,11.77,3.87,11.92,2.78,12,1.22,11.92,-0.38,11.77,-1.47,11.42,-2.99,10.9,-4.48,10.22,-5.92,9.41,-7.23,8.89,-7.9,8.58,-8.06,8.3,-8.09,7.96,-8.01,7.72,-7.86,7.55,-7.64,7.43,-7.31,7.44,-7.03,7.68,-5.98,7.84,-4.8,7.89,-3.99,7.88,-2.81,7.8,-1.99,7.6,-0.84,7.3,0.29,7.04,1.04,6.73,1.74,6.21,2.71,5.79,3.34,5.14,4.14,4.63,4.66,3.87,5.29,3.3,5.67,2.72,5.98,1.56,6.4,0.6,6.57,-0.01,6.6,-0.63,6.57,-1.82,6.32,-2.75,5.96,-3.85,5.3,-4.66,4.64,-5.59,3.61,-6.21,2.7,-6.89,1.4,-7.3,0.31,-7.61,-0.84,-7.85,-2.41,-7.89,-3.99,-7.75,-5.58,-7.43,-7.24,-7.49,-7.51,-7.63,-7.75,-7.83,-7.94,-8.02,-8.04,-8.23,-8.09,-8.51,-8.07,-8.77,-7.97,-8.99,-7.8,-9.97,-6.37,-10.7,-4.96,-11.26,-3.49,-11.67,-1.96,-11.92,-0.38]
};
const PBF_HT = {tips:{2:[-4.637,16.858,103.0,0.8],3:[-1.295,18.688,93.0,0.82],4:[2.349,17.623,82.0,0.78],5:[5.336,14.295,69.0,0.69],1:[-8.25,10.25,118.39,0.87]},fingers:[[-2.815,8.965,-4.637,16.858,0.98,0.8],[-0.819,9.601,-1.295,18.688,1.0,0.82],[1.166,9.206,2.349,17.623,0.95,0.78],[2.935,8.04,5.336,14.295,0.84,0.69]],thumb:[[-2.7,2.9,1.9],[-5.15,5.45,1.28],[-6.98,7.9,1.03],[-8.25,10.25,0.87]]};
// ---- the person at the piano, from the side (pbfig.py: posture_scene, person_seated, person_upper, bench, upright) ----
const PBF_BODY = { torso: 47, upper: 31, fore: 25.5, thigh: 42, shin: 45.5, ankle: 8, hipUp: 9 }, PBF_KEY = 73.5, PBF_XK = 50, PBF_FEET_MAX = 65.5;
// the playing hand from the side, placed by its fingertip (which stands on the key)
function pbfHandSide(tip) { const DIP = pbfPol(tip, 2.4, 100), PIP = pbfPol(DIP, 3.2, 125), MCP = pbfPol(PIP, 4.6, 160), W = pbfPol(MCP, 8.8, 194); return { T: tip, DIP, PIP, MCP, W }; }
// seat: the stool's height; hx: where the hips are (0 = the book's place, + = nearer the piano); box: a footstool's height
function pbfSitPose(seat, hx = 0, box = 0, o = {}) {   // o.lean: the back's lean, fixed (a slouch leans back); o.hang: the feet swing clear of the floor
  const B = PBF_BODY, hd = pbfHandSide([PBF_XK + 5.6, PBF_KEY + 1.15]), H = [hx, seat + B.hipUp], reach = (B.upper + B.fore) * 0.992;
  // the hands stay on the keys: a player who sits too far (or too high) leans in until the arms reach
  let lean = o.lean != null ? o.lean : 6, S = pbfPol(H, B.torso, 90 - lean);
  if (o.lean == null && pbfDist(S, hd.W) > reach) { let lo = 6, hi = 60; for (let i = 0; i < 18; i++) { lean = (lo + hi) / 2; S = pbfPol(H, B.torso, 90 - lean); if (pbfDist(S, hd.W) > reach) lo = lean; else hi = lean; } }
  const E = pbfTwoLink(S, hd.W, B.upper, B.fore, -1);
  // the feet: flat, the right foot forward by the pedal; on a stool too high for these legs they leave the floor
  const up = Math.max(0, seat - box - PBF_FEET_MAX), Hl = [hx, H[1] - up], fy = box + B.ankle;
  const ax = Math.min(hx + 35, 41), A = [ax, fy], K = pbfTwoLink(Hl, A, B.thigh, B.shin, 1), A2 = [ax - 9.5, fy], K2 = pbfTwoLink(Hl, A2, B.thigh, B.shin, 1);
  const lift = (p) => [p[0], p[1] + up];
  if (o.hang) { const K_ = pbfPol(H, B.thigh, -8), A_ = pbfPol(K_, B.shin, -104), K2_ = pbfPol(H, B.thigh, -10), A2_ = pbfPol(K2_, B.shin, -116);
    return { H, S, E, W: hd.W, hd, lean, K: K_, A: A_, K2: K2_, A2: A2_, up: A_[1] - B.ankle, up2: A2_[1] - B.ankle, box: 0, seat, hx, bx: 13, feet: false, slope: pbfAng(E, hd.W), ahead: E[0] - S[0], extra: 0, hang: true }; }
  // the stool's front end: 13 cm before the hips, unless the thigh slopes down so far that it would pass through the
  // seat there: then the stool stands back until the thigh only rests on its front corner (as the book draws it)
  let bx = 13; if (K[1] < Hl[1] - 1 && K[0] > Hl[0] + 1) { const tt = (Hl[1] - K[1]) / (K[0] - Hl[0]); bx = Math.max(0, Math.min(13, (Hl[1] + up - 7.4 * Math.hypot(1, tt) - seat + 1.9) / tt)); }   // (worked out at every height, so the stool never jumps while the slider moves)
  return { H, S, E, W: hd.W, hd, lean, K: lift(K), A: lift(A), K2: lift(K2), A2: lift(A2), up, box, seat, hx, bx,
    feet: up < 0.05, slope: pbfAng(E, hd.W), ahead: E[0] - S[0], extra: lean - 6 };
}
function pbfBench(V, x0, x1, seat) {
  let s = '';
  [x0 + 4.5, x1 - 4.5].forEach(x => { s += pbfShape(V, [[x - 2, seat - 5.5], [x + 2, seat - 5.5], [x + 1.3, 0], [x - 1.3, 0]]); });
  return s + pbfShape(V, pbfRRect(x0, seat - 6, x1, seat, 2.2), { hatch: 'b' });
}
// an upright piano from the side; xk = the front edge of the keys
function pbfUpright(V, xk = PBF_XK, kt = PBF_KEY) {
  const xb = xk + 58;
  let s = pbfShape(V, pbfRound([[xk + 17, 10], [xk + 17, 64.5], [xk + 15.5, 64.5], [xk + 15.5, kt + 1.6], [xk + 17.5, kt + 13], [xk + 17.5, 123], [xb, 123], [xb, 0], [xk + 4, 0], [xk + 4, 10]], 1.2));
  s += pbfShape(V, pbfRRect(xk + 14.5, 123, xb + 1.8, 126.6, 1.4));
  s += pbfLine(V, [[xk + 17.5, 104], [xb, 104]], { k: 0.55, op: 0.55 }) + pbfLine(V, [[xk + 17, 12], [xb, 12]], { k: 0.55, op: 0.55 });
  s += pbfShape(V, [[xk + 17.5, kt + 14.5], [xk + 13.2, kt + 15.6], [xk + 13.2, kt + 17], [xk + 17.5, kt + 17]], { k: 0.9 });
  s += pbfShape(V, [pbfBox(xk + 1.6, 12.5, xk + 5.6, 62), pbfRRect(xk + 0.6, 61.5, xk + 6.6, 64.5, 0.6), pbfRRect(xk + 0.8, 10, xk + 6.4, 13, 0.6)]);
  s += pbfShape(V, pbfRRect(xk - 1.2, 64.5, xk + 17, kt - 2.5, 0.9), { hatch: 'a' });
  s += pbfShape(V, pbfBox(xk, kt - 2.5, xk + 15.5, kt));
  s += pbfShape(V, pbfRRect(xk + 5.2, kt, xk + 15.5, kt + 1.3, 0.3), { fill: PBF_NAVY, k: 0.5 });
  s += pbfShape(V, pbfRound([[xk + 17.5, 8.2], [xk + 9.5, 6.6], [xk + 8.6, 5.6], [xk + 9.6, 4.8], [xk + 17.5, 5.6]], 0.5), { k: 0.9 });
  return s;
}
function pbfShoe(V, A, up, box, hang) {   // flat on the floor (or the footstool); on a stool a little too high the heel lifts and the toes stay down
  let g = pbfPut(PBF_B.shoeFlat, [A[0], box]);
  if (hang) g = pbfPut(PBF_B.shoeFlat.map((v, i) => i % 2 ? v - PBF_BODY.ankle : v), A, hang);   // swinging clear of the floor
  else if (up > 0.05) { const a = -Math.asin(Math.min(0.9, up / 13.6)), cs = Math.cos(a), sn = Math.sin(a), px = A[0] + 13.6; g = g.map(q => [px + (q[0] - px) * cs - (q[1] - box) * sn, box + (q[0] - px) * sn + (q[1] - box) * cs]); }
  return pbfShape(V, g, { fill: PBF_NAVY, k: 0.6 });
}
// the whole picture. o: who ('boy' = short hair), keyFrom (where the key-level line starts), floor [x0, x1], line (false: no key-level line)
function pbfSit(V, p, o = {}) {
  const B = PBF_BODY, hw = V.w / V.s / 2, H = p.H, S = p.S, up = 90 - p.lean, xb = PBF_XK + 58;
  const leg = (K, A, pelvis) => {
    const ch = pbfChain([H, K, A], [7.9 - hw, 6 - hw, 3.9 - hw], 5);
    return pbfShoe(V, A, p.up, p.box, p.hang ? (pelvis ? -14 : -26) : 0) + pbfShape(V, pelvis ? [ch, pbfPut(PBF_B.pelvis, H)] : ch);
  };
  let s = '';
  if (o.floor !== false) { const fx = o.floor || [-34 + Math.min(0, p.hx), xb + 6]; s += pbfLine(V, [[fx[0], -0.9], [fx[1], -0.9]], { k: 1.25, op: 0.38 }); }
  s += pbfUpright(V);
  if (p.box) s += pbfShape(V, pbfRRect(p.A2[0] - 7, 0, Math.min(p.A[0] + 15.5, PBF_XK), p.box, 0.8), { hatch: 'a' });
  s += leg(p.K2, p.A2, false);
  s += pbfBench(V, p.hx + p.bx - 40, p.hx + p.bx, p.seat);
  const N1 = pbfPol(pbfPol(S, 10.6, up), 1, up - 90), C = pbfPol(pbfPol(N1, 9.3, up), 1.5, up - 90), shirt = pbfPut(PBF_B.shirt, H, -p.lean);
  s += pbfShape(V, pbfChain([pbfPol(S, 1, up), N1], [4.7, 4.2]));
  s += pbfShape(V, shirt, { hatch: 'a' });
  s += pbfShape(V, pbfPut(PBF_B.head, C, 6 - p.lean)) + pbfShape(V, pbfPut(o.who === 'boy' ? PBF_B.short : PBF_B.bob, C, 6 - p.lean), { fill: PBF_NAVY, k: 0.6 });
  s += leg(p.K, p.A, true);
  // the arm and the hand in one line; the thumb lies under the hand, its tip by the key
  const hd = p.hd, a0 = pbfAng(hd.W, hd.MCP), th0 = pbfPol(hd.W, 3, a0 - 40), th1 = pbfPol(th0, 5.2, a0 - 36), th2 = [th1[0] + 3.2, PBF_KEY + 1.1];
  const arm = pbfChain([S, p.E, hd.W, hd.MCP, hd.PIP, hd.DIP, hd.T], [5.6, 4.5, 2.95, 2.4, 1.75, 1.4, 1.15].map(r => r - hw), [0, 2.4, 1.2, 1.4, 1.4, 1.4]);
  s += pbfShape(V, [arm, pbfChain([th0, th1, th2], [2 - hw, 1.6 - hw, 1.15 - hw], 1.4)]);
  const n = pbfAng(p.E, hd.W), cut = pbfCut(V, pbfPol(hd.W, 3.2, n + 180), n), sl = pbfChain([S, p.E, hd.W], [6.3, 4.5, 2.95], 2.4);
  s += cut.def + pbfShape(V, sl, { hatch: 'b', clip: cut.id });
  { const c = pbfPol(hd.W, 3.2, n + 180), r = 2.95 + (4.5 - 2.95) * 3.2 / B.fore; s += pbfLine(V, [pbfPol(c, r, n + 90), pbfPol(c, r, n - 90)], { cap: 'butt' }); }
  if (o.line !== false) {
    const x0 = o.keyFrom != null ? o.keyFrom : -62 + Math.min(0, p.hx), id = 'pbfc' + (++PBF_UID);
    s += '<clipPath id="' + id + '"><path d="' + pbfD(V, shirt) + pbfD(V, sl) + '"/></clipPath>' + pbfLine(V, [[x0, PBF_KEY], [PBF_XK - 1.9, PBF_KEY]], { stroke: PBF_WHITE, k: 2.6, cap: 'butt', clip: id });
    s += pbfLine(V, [[x0, PBF_KEY], [PBF_XK - 1.6, PBF_KEY]], { stroke: PBF_CORAL, cap: 'butt', dash: pbfN(V.w * 2.9) + ' ' + pbfN(V.w * 2.3) });
  }
  return s;
}
// ---- the playing hand from the thumb side, close up (pbfig.py: hand_close) ----
// a: the directions of the five parts, fingertip back to the elbow, in degrees below level (the app's HAND_POSES):
// [last finger bone, middle bone, first bone, the hand (wrist to knuckle), the forearm]. Origin: where finger 2
// touches the key; the key's top is y = 0 (it sinks by o.press), o.lift raises the whole hand.
const PBF_HAND = { palm: 8.6, bones: [4.5, 3, 2.3], rw: 2.05, rk: 1.5, r: [1.12, 1, 0.92], fore: 26 };
function pbfHandJoints(a, o = {}) {
  const Hn = PBF_HAND, base = -(o.press || 0) + (o.lift || 0);
  const build = (dx, sc) => { const T = [dx, Hn.r[2] * sc + base], DIP = pbfPol(T, Hn.bones[2] * sc, 180 - a[0]), PIP = pbfPol(DIP, Hn.bones[1] * sc, 180 - a[1]), MCP = pbfPol(PIP, Hn.bones[0] * sc, 180 - a[2]); return { T, DIP, PIP, MCP }; };
  const j = build(0, 1); j.W = pbfPol(j.MCP, Hn.palm, 180 - a[3]); j.EL = pbfPol(j.W, Hn.fore, 180 - a[4]); j.build = build; j.base = base;
  // the thumb, from under the palm to the key: its last joint lies along the key on a round hand; on a flat hand it
  // lies forward beside the fingers; under a caved knuckle it is short
  const up = Math.max(0, Math.min(1, (j.MCP[1] - base - 3.2) / 2.8)), arch = Math.max(0, Math.min(1, (j.PIP[1] - j.MCP[1]) / 2));
  const ap = -a[3], t0 = pbfPol(pbfPol(j.W, 3 - 0.8 * (1 - up) * (1 - arch), ap), 1 - 0.3 * (1 - up), ap - 90);
  const lowX = arch * (j.MCP[0] - 1.4) + (1 - arch) * (j.T[0] - 5.6);
  const bk = o.ball || 0;   // a ball under the palm (0 to 1): the thumb reaches round it
  let tip = [up * (j.T[0] - 4.4 - 3.9 * bk) + (1 - up) * lowX, 0.86 + base];
  const d = pbfDist(t0, tip); if (d > 10.8) tip = pbfMid(t0, tip, 10.8 / d);
  const m = pbfMid(t0, tip, 0.5), t1 = [up * (tip[0] - 3.1 + 1.2 * bk) + (1 - up) * m[0], up * (tip[1] + 1.25 + 1.35 * bk) + (1 - up) * (m[1] + 0.15)];
  j.thumb = [t0, t1, tip]; j.flat = (1 - up) * (1 - arch);
  return j;
}
// o: key (false: no key), level (false: no dashed line), levelFrom, others (false: only finger 2), sleeve (false), cutAt
function pbfHand(V, a, o = {}) {
  const Hn = PBF_HAND, hw = V.w / V.s / 2, j = pbfHandJoints(a, o), kx = -6, kl = 17.5, ky = -(o.press || 0);
  let s = '';
  if (o.key !== false) {
    s += pbfShape(V, pbfRRect(kx - 3.2, -5, kx + kl + 1.6, -2.3, 0.3), { hatch: 'a' });
    s += pbfShape(V, pbfBox(kx, -2.3, kx + kl, ky));
    s += pbfShape(V, pbfRRect(kx + kl * 0.56, 0, kx + kl, 1.25, 0.25), { fill: PBF_NAVY, k: 0.5 });
  }
  if (o.level !== false) s += pbfLine(V, [[o.levelFrom != null ? o.levelFrom : -60, 0], [kx - 0.9, 0]], { stroke: PBF_CORAL, k: 0.95, cap: 'butt', dash: pbfN(V.w * 2.9) + ' ' + pbfN(V.w * 2.3) });
  if (o.others !== false) [[1.75, 1], [0.95, 1.04]].forEach(([dx, sc]) => { const q = j.build(dx, sc); s += pbfShape(V, pbfChain([q.MCP, q.PIP, q.DIP, q.T], [Hn.rk * 0.82, Hn.r[0], Hn.r[1], Hn.r[2]], 0.8)); });
  if (o.behind) s += o.behind(j);
  const far = pbfPol(j.EL, 30, 180 - a[4]), P = [far, j.EL, j.W, j.MCP, j.PIP, j.DIP, j.T], R = [3.9, 3.25, Hn.rw, Hn.rk, Hn.r[0], Hn.r[1], Hn.r[2]], rho = [0, 0, 3, 1.5, 1.5, 1.5];
  const body = pbfChain(P, R.map(r => r - hw), rho), th = pbfChain(j.thumb, [1.3 - hw, 1.02 - hw, 0.8 - hw], 0.9);
  s += pbfShape(V, [body, th]);
  // the hollows where the thumb's outline leaves the hand's are rounded, as the book's closing of the two together does
  pbfHollows(pbfChain(P, R, rho), pbfChain(j.thumb, [1.3, 1.02, 0.8], 0.9), 0.6, hw).forEach(h => { s += pbfShape(V, h.patch, { stroke: null }) + pbfLine(V, h.arc); });
  if (j.flat > 0.35) {   // a flat hand: the thumb lies along it, and one line shows its upper edge
    const id = 'pbfc' + (++PBF_UID), cut = pbfCut(V, [j.thumb[0][0] + 1.6, 0], 180);
    s += '<clipPath id="' + id + '"><path d="' + pbfD(V, pbfChain(P, R.map(r => r - 0.45), rho)) + '"/></clipPath>' + cut.def
      + '<g clip-path="url(#' + cut.id + ')">' + pbfLine(V, pbfChain(j.thumb, [1.3, 1.02, 0.8], 0.9).concat([pbfChain(j.thumb, [1.3, 1.02, 0.8], 0.9)[0]]), { k: 0.85, clip: id, op: Math.min(1, (j.flat - 0.35) / 0.3) }) + '</g>';
  }
  if (o.sleeve !== false) {
    const n = -a[4], c = pbfPol(j.W, 3.2, n + 180), cut = pbfCut(V, c, n), r = Hn.rw + (3.25 - Hn.rw) * 3.2 / Hn.fore;
    s += cut.def + pbfShape(V, pbfChain([far, j.EL, j.W], [3.9, 3.25, Hn.rw]), { hatch: 'b', clip: cut.id }) + pbfLine(V, [pbfPol(c, r, n + 90), pbfPol(c, r, n - 90)], { cap: 'butt' });
  }
  return { svg: s, j };
}
function pbfToyCar(V, p, a = 0, k = 1) {   // a little car; p = where its wheels stand, a = the slope there
  const Rr = (q) => pbfPol(pbfPol(p, q[0] * k, a), q[1] * k, a + 90);
  return pbfShape(V, pbfRound([[-2.5, 0.9], [2.5, 0.9], [2.5, 1.9], [1.1, 2], [0.6, 3], [-1.1, 3], [-1.5, 2], [-2.5, 1.9]].map(Rr), 0.3 * k), { fill: PBF_CORAL, stroke: PBF_CORAL, k: 0.5 })
    + [-1.45, 1.45].map(x => pbfShape(V, pbfDisc(Rr([x, 0.72]), 0.72 * k), { fill: PBF_NAVY, k: 0.4 })).join('');
}
function pbfBalloon(V, tie, top, r = 2.6) {   // a balloon tied at `tie` (on the wrist); its body is centred at `top`
  return pbfLine(V, [tie, [tie[0] + 0.5, (tie[1] + top[1]) / 2], [top[0], top[1] - r * 1.12]], { k: 0.75 })
    + pbfShape(V, pbfEllipse(top, r * 0.86, r * 1.05), { fill: PBF_CORAL, stroke: PBF_CORAL, k: 0.5 })
    + pbfShape(V, [[top[0], top[1] - r], [top[0] - 0.42, top[1] - r * 1.3], [top[0] + 0.42, top[1] - r * 1.3]], { fill: PBF_CORAL, stroke: PBF_CORAL, k: 0.4 });
}
// ---- small marks (pbfig.py: arrow, arc_arrow, shake_ticks, bird) ----
function pbfArrow(V, p0, p1, o = {}) {
  const a = pbfAng(p0, p1), head = o.head || 2.4, b = pbfPol(p1, head, a + 180), col = o.stroke || PBF_CORAL;
  return pbfLine(V, [p0, pbfPol(p1, head * 0.7, a + 180)], { stroke: col, k: o.k || 1 }) + pbfShape(V, [p1, pbfPol(b, head * 0.46, a + 90), pbfPol(b, head * 0.46, a - 90)], { fill: col, stroke: col, k: (o.k || 1) * 0.4 });
}
function pbfArcArrow(V, c, r, a0, a1, o = {}) {   // along a circle round c, from a0 to a1; a head at both ends (o.one: at a1 only)
  const n = Math.max(8, Math.round(Math.abs(a1 - a0) / 4)), pts = [], head = o.head || 3, col = PBF_CORAL;
  for (let i = 0; i <= n; i++) pts.push(pbfPol(c, r, a0 + (a1 - a0) * i / n));
  const tip = (p, q) => { const a = pbfAng(p, q), b = pbfPol(q, head, a + 180); return pbfShape(V, [pbfPol(q, head * 0.25, a), pbfPol(b, head * 0.5, a + 90), pbfPol(b, head * 0.5, a - 90)], { fill: col, stroke: col, k: (o.k || 1) * 0.4 }); };
  return pbfLine(V, pts, { stroke: col, k: o.k || 1 }) + tip(pts[n - 1], pts[n]) + (o.one ? '' : tip(pts[1], pts[0]));
}
function pbfShakeTicks(V, at, o = {}) {   // movement marks beside a hand: short arcs, one outside the other
  let s = '';
  for (let i = 0; i < (o.n || 2); i++) { const r = (o.r0 || 5) + i * (o.step || 4.2), pts = []; for (let a = -(o.half || 34); a <= (o.half || 34); a += 4) pts.push(pbfPol(at, r, (o.facing || 0) + a)); s += pbfLine(V, pts, { stroke: PBF_CORAL, k: o.k || 1.1 }); }
  return s;
}
function pbfBird(V, p, k = 1) {   // a far-off bird: two wings that meet in a dip
  return [-1, 1].map(sx => { const pts = []; for (let i = 0; i <= 10; i++) { const u = i / 10, v = 1 - u; pts.push([p[0] + sx * (2 * u * v * 2.6 + u * u * 6.2) * k, p[1] + (2 * u * v * 3.4 + u * u * 0.9) * k]); } return pbfLine(V, pts); }).join('');
}
// a sleeve: the arm's own outline (hatched) as far as the cuff, 3.2 cm before the wrist
function pbfSleeve(V, P, R, rho, hatch) {
  const n = P.length - 1, a = pbfAng(P[n - 1], P[n]), c = pbfPol(P[n], 3.2, a + 180), cut = pbfCut(V, c, a), L = pbfDist(P[n - 1], P[n]), r = R[n] + (R[n - 1] - R[n]) * Math.min(1, 3.2 / L);
  return cut.def + pbfShape(V, pbfChain(P, R, rho), { hatch, clip: cut.id }) + pbfLine(V, [pbfPol(c, r, a + 90), pbfPol(c, r, a - 90)], { cap: 'butt' });
}
// ---- the two hands from above (pbfig.py: hand_top, finger_numbers); built as the right hand, the left is its mirror ----
// at: where the wrist's middle is. o: lit (a finger number to light), nums (the numbers at the fingertips), numR,
// taps (false: no data-f on the fingers), word (a word on the palm)
function pbfHandTop(V, right, at, o = {}) {
  const M = (p) => [at[0] + (right ? p[0] : -p[0]), at[1] + p[1]], put = (flat) => pbfPut(flat, at, 0, 1, !right), T = PBF_HT, hw = V.w / V.s / 2;
  const outline = put(PBF_B.handTop), id = 'pbfc' + (++PBF_UID), fing = {};
  T.fingers.forEach((f, i) => { fing[i + 2] = pbfChain([M([f[0], f[1]]), M([f[2], f[3]])], [f[4] - hw, f[5] - hw]); });
  { const q = T.thumb, k = 0.55, a = [q[0][0] + (q[1][0] - q[0][0]) * k, q[0][1] + (q[1][1] - q[0][1]) * k, q[0][2] + (q[1][2] - q[0][2]) * k], th = [a].concat(q.slice(1)); fing[1] = pbfChain(th.map(p => M(p)), th.map(p => p[2] - hw)); }   // the thumb lights from where it leaves the palm
  const fat = (k) => k === 1 ? pbfChain(T.thumb.map(q => M(q)), T.thumb.map(q => q[2] + 1.1)) : pbfChain([M(T.fingers[k - 2].slice(0, 2)), M(T.fingers[k - 2].slice(2, 4))], [T.fingers[k - 2][4] + 1.1, T.fingers[k - 2][5] + 1.3]);
  let s = pbfShape(V, outline) + '<clipPath id="' + id + '"><path d="' + pbfD(V, outline) + '"/></clipPath>';
  [1, 2, 3, 4, 5].forEach(k => {
    const tag = o.taps === false ? '' : ' data-f="' + k + '"';
    if (o.taps !== false) s += '<path' + tag + ' d="' + pbfD(V, fat(k)) + '" fill="transparent"/>';
    s += '<path' + tag + ' d="' + pbfD(V, fing[k]) + '" fill="' + (o.lit === k ? PBF_CORAL : PBF_WHITE) + '" clip-path="url(#' + id + ')"/>';
  });
  [1, 2, 3, 4, 5].forEach(k => {   // the nails
    const t = T.tips[k], a = right ? t[2] : 180 - t[2], p = pbfPol(M(t), 0.62, a + 180), r = t[3] * 0.6;
    s += pbfShape(V, pbfChain([pbfPol(p, 0.38, a + 180), pbfPol(p, 0.34, a)], [r, r * 0.92]), { fill: null, k: 0.55, op: 0.55 });
  });
  s += pbfShape(V, put(PBF_B.handCuff), { hatch: right ? 'b' : 'a' }) + pbfShape(V, outline, { fill: null });
  if (o.word) { const c = M([0.2, 4.6]); s += '<text x="' + pbfN(V.ox + V.s * c[0]) + '" y="' + pbfN(V.oy - V.s * c[1]) + '" text-anchor="middle" font-size="' + pbfN(V.s * 1.75) + '" font-weight="800" fill="' + PBF_NAVY + '" font-family="Inter,sans-serif">' + o.word + '</text>'; }
  if (o.nums) [1, 2, 3, 4, 5].forEach(k => {
    const t = T.tips[k], a = right ? t[2] : 180 - t[2], nr = o.numR || 1.25, p = pbfPol(M(t), t[3] + nr + 0.55, a), x = V.ox + V.s * p[0], y = V.oy - V.s * p[1];
    s += '<circle cx="' + pbfN(x) + '" cy="' + pbfN(y) + '" r="' + pbfN(nr * V.s) + '" fill="' + PBF_CORAL + '"/><text x="' + pbfN(x) + '" y="' + pbfN(y + nr * V.s * 0.5) + '" text-anchor="middle" font-size="' + pbfN(nr * V.s * 1.42) + '" font-weight="900" fill="#ffffff" font-family="Inter,sans-serif">' + k + '</text>';
  });
  return s;
}
// ---- the player from the front (pbfig.py: wings_seated): the stool, the lap and knees, the shirt, the head ----
function pbfFrontBody(V, seat, o = {}) {
  const hk = o.head || 1, shY = seat + 54, C = [0, seat + 62 + 11.5 * hk], put = (flat, mirror) => pbfPut(flat, [0, seat], 0, 1, mirror), hw = V.w / V.s / 2;
  let s = '';
  if (o.stool !== false) {
    [-1, 1].forEach(sx => { const x = sx * 26.5; s += pbfShape(V, [[x - 2, seat - 5.5], [x + 2, seat - 5.5], [x + 1.3, 0], [x - 1.3, 0]]); });
    s += pbfShape(V, pbfRRect(-31, seat - 6, 31, seat, 2.2), { hatch: 'b' });
  }
  if (o.legs !== false) {
    [-1, 1].forEach(sx => { s += pbfShape(V, pbfEllipse([sx * 10.4, 3.3], 6.2, 3.3), { fill: PBF_NAVY, k: 0.6 }); });
    s += pbfShape(V, pbfRRect(-17, seat - 0.4, 17, seat + 15, 6.5));
  }
  s += pbfShape(V, pbfChain([[0, shY + 1], [0, shY + 9.5]], [4.6, 4.3])) + pbfShape(V, put(PBF_B.shirtF), { hatch: 'a' });
  if (o.legs !== false) [-1, 1].forEach(sx => { s += pbfShape(V, [pbfRRect(sx * 10.2 - 7.2 + hw, seat - 2.6 + hw, sx * 10.2 + 7.2 - hw, seat + 12.6 - hw, 6.4), pbfChain([[sx * 10.3, seat + 2], [sx * 10.4, 9]], [6.2 - hw, 4.1 - hw])]); });   // each knee, towards us, and its shin
  const cut = o.who === 'boy' ? pbfCut(V, [0, C[1] - 0.5 * hk], -90) : null;   // short hair: the same hair, ending above the ears
  s += pbfShape(V, pbfPut(PBF_B.faceF, C, 0, hk)) + (cut ? cut.def : '') + pbfShape(V, pbfPut(PBF_B.hairF, C, 0, hk), { fill: PBF_NAVY, k: 0.6, clip: cut ? cut.id : null });
  return s;
}
// an arm seen from the front: shoulder, elbow, wrist, and a plain hand; sx: +1 the arm on the right of the picture
function pbfFrontArm(V, sx, S, E, W, Hd) {
  return pbfShape(V, pbfChain([S, E, W, Hd], [5.2, 4.3, 3, 2.6], [0, 2.2, 1.4])) + pbfSleeve(V, [S, E, W], [5.9, 4.3, 3], 2, sx > 0 ? 'b' : 'a');
}
// warm-up 2: the elbows float out like wings (out: 0 by the body, 1 out), each hand resting on its knee
function pbfWings(V, out, o = {}) {
  const seat = 50, hk = o.head || 1.1, shY = seat + 54;
  let s = pbfLine(V, [[-50, -0.9], [50, -0.9]], { k: 1.25, op: 0.38 }) + pbfFrontBody(V, seat, { head: hk, who: o.who });
  [-1, 1].forEach(sx => {
    const S = [sx * 16.4, shY - 1.5], E = pbfPol(S, 27, -90 + sx * (5 + 29 * out)), W = [sx * 12.3, seat + 13.2], Hd = [sx * 10.9, seat + 5.6];
    s += pbfFrontArm(V, sx, S, E, W, Hd);
    if (o.arrows) { const a = pbfAng(S, E); s += pbfArcArrow(V, S, pbfDist(S, E) + 16, a - sx * 13, a + sx * 30, { k: 1.35, head: 7.5 }); }
    if (o.gap) s += pbfLine(V, [[sx * 15.6, E[1]], [E[0] - sx * 4.3, E[1]]], { stroke: PBF_CORAL, k: 1.2, cap: 'butt', dash: pbfN(V.w * 2.4) + ' ' + pbfN(V.w * 2) });
  });
  if (o.bird !== false) s += pbfBird(V, [54, seat + 62 + 11.5 * hk + 14 * hk - 13], 2.6);
  return s;
}
// the elbows, from the front, at the piano (the app's own view): gap 0 = by the body, 1 = far out; mark: the colour of the gap's line
function pbfFront(V, gap, o = {}) {
  const seat = 54, shY = seat + 54;
  let s = pbfLine(V, [[-50, -0.9], [50, -0.9]], { k: 1.25, op: 0.38 }) + pbfFrontBody(V, seat, { who: o.who });
  [-1, 1].forEach(sx => {
    const S = [sx * 16.4, shY - 1.5], dx = 1.2 + 20 * gap, E = [S[0] + sx * dx, S[1] - Math.sqrt(24 * 24 - dx * dx)], W = [sx * 12.5, PBF_KEY + 7], Hd = [sx * 11.3, PBF_KEY + 2.3];
    s += pbfFrontArm(V, sx, S, E, W, Hd);
    if (o.mark) s += pbfLine(V, [[sx * 15.6, E[1]], [E[0] - sx * 4.3, E[1]]], { stroke: o.mark, k: 1.3, cap: 'butt', dash: pbfN(V.w * 2.4) + ' ' + pbfN(V.w * 2) });
  });
  // the keys, nearest to us: their front edge, on the key bed
  const x0 = -47, n = 40, kw = 94 / n; s += pbfShape(V, pbfRRect(x0 - 2, PBF_KEY - 9, -x0 + 2, PBF_KEY - 2.5, 0.9), { hatch: 'a' }) + pbfShape(V, pbfBox(x0, PBF_KEY - 2.5, -x0, PBF_KEY));
  for (let i = 1; i < n; i++) s += pbfLine(V, [[x0 + i * kw, PBF_KEY - 2.5], [x0 + i * kw, PBF_KEY]], { k: 0.6, cap: 'butt' });
  return s;
}
// warm-up 1, on the stool: k 0 = flopped forward like a rag doll, 1 = sitting tall, the hands floated up onto the keys.
// o: swing (the hanging arms swing, degrees), ticks (the shake marks), keys (how strongly the keys show, 0 to 1)
function pbfRagdoll(V, k, o = {}) {
  const B = PBF_BODY, seat = 50, hk = o.head || 1.1, H = [0, seat + B.hipUp], mix = (a, b) => a + (b - a) * k, hw = V.w / V.s / 2;
  const A = [21, B.ankle], K = pbfTwoLink(H, A, B.thigh, B.shin, 1), A2 = [15, B.ankle], K2 = pbfTwoLink(H, A2, B.thigh, B.shin, 1);
  const sp = [68, 46, 22, 0].map(a => mix(a, 84)), T1 = pbfPol(H, 11.9, sp[0]), T2 = pbfPol(T1, 11.9, sp[1]), T3 = pbfPol(T2, 11.9, sp[2]), S = pbfPol(T3, 11.9, sp[3]);
  const N1 = pbfPol(S, mix(8, 10.65), mix(-20, 78.6)), C = pbfPol(N1, mix(11.6 * hk, 9.42 * hk), mix(-44, 74.9));
  // the arms: hanging heavy, or reaching the keys as the seated player's do
  const Wk = pbfHandSide([PBF_XK + 5.6, PBF_KEY + 1.15]).W, Su = pbfPol(H, B.torso, 84), Eu = pbfTwoLink(Su, Wk, B.upper, B.fore, -1), au = [pbfAng(Su, Eu), pbfAng(Eu, Wk)];
  const arm = (S_, a1, a2, far) => { const sw = (o.swing || 0) * (1 - k), ua = mix(a1, au[0] + (far ? 2 : 0)) + sw * 0.45, fa = mix(a2, au[1] + (far ? 3 : 0)) + sw, E = pbfPol(S_, B.upper, ua), W = pbfPol(E, B.fore, fa), Hd = pbfPol(W, mix(8, 12.5), fa + mix(0, 6));
    return { E, W, Hd, svg: pbfShape(V, pbfChain([S_, E, W, Hd], [5.4, 4.4, 3, 2.5], [0, 2.2, 1.4])) + pbfSleeve(V, [S_, E, W], [6, 4.4, 3], 2, 'b') }; };
  const leg = (K_, A_, pelvis) => { const ch = pbfChain([H, K_, A_], [8.2 - hw, 6 - hw, 4 - hw], 4); return pbfShape(V, pbfPut(PBF_B.shoeFlat, [A_[0], 0]), { fill: PBF_NAVY, k: 0.6 }) + pbfShape(V, pelvis ? [ch, pbfPut(PBF_B.pelvisRound, H)] : ch); };
  const S1 = [S[0] + 3.5 * (1 - k), S[1] - (1 - k)], S2 = [S1[0] + 1.5, S1[1] - 0.3], far = arm(S2, -72, -71, true), near = arm(S1, -84, -83, false);
  let s = '';
  if (o.floor !== false) s += pbfLine(V, [[-40, -0.9], [72, -0.9]], { k: 1.25, op: 0.38 });
  if (o.keys > 0.02) s += '<g opacity="' + Math.min(1, o.keys).toFixed(2) + '">' + pbfShape(V, pbfRRect(PBF_XK - 1.2, 64.5, PBF_XK + 17, PBF_KEY - 2.5, 0.9), { hatch: 'a' }) + pbfShape(V, pbfBox(PBF_XK, PBF_KEY - 2.5, PBF_XK + 15.5, PBF_KEY)) + pbfShape(V, pbfRRect(PBF_XK + 5.2, PBF_KEY, PBF_XK + 15.5, PBF_KEY + 1.3, 0.3), { fill: PBF_NAVY, k: 0.5 }) + '</g>';
  s += leg(K2, A2, false) + pbfBench(V, -33, 7, seat) + far.svg + leg(K, A, true);
  s += pbfShape(V, pbfChain([S, N1], [4.6, 4.2])) + pbfShape(V, pbfPut(PBF_B.head, C, mix(-97, 0), hk)) + pbfShape(V, pbfPut(o.who === 'boy' ? PBF_B.short : PBF_B.bob, C, mix(-97, 0), hk), { fill: PBF_NAVY, k: 0.6 });
  s += pbfShape(V, pbfChain([pbfPol(H, 4, sp[0]), T1, T2, T3, pbfPol(S, 1, sp[3] + 180)], [9.4, 10.2, 10.3, 9.8, 8.6], 6), { hatch: 'a' });
  s += near.svg;
  if (o.ticks) s += pbfShakeTicks(V, [far.Hd[0], far.Hd[1] + 1], { r0: 10, step: 5.2, n: 2, facing: 4, half: 30, k: 1.45 });
  return s;
}
// warm-up 3, from above: the whole arm skates along the keys and the elbow leads. e: how far the right hand has gone (0 to 1)
function pbfGlide(V, e, o = {}) {
  const kw = 2.9, n = 29, x0 = -n * kw / 2, ky = 36, wy = ky - 4.6, L1 = 20, L2 = 22, names = 'CDEFGAB';
  let s = pbfShape(V, pbfBox(x0, ky, x0 + n * kw, ky + 11.5));
  for (let i = 1; i < n; i++) s += pbfLine(V, [[x0 + i * kw, ky], [x0 + i * kw, ky + 11.5]], { k: 0.7, cap: 'butt' });
  for (let i = 0; i < n - 1; i++) if ('CDFGA'.includes(names[i % 7])) s += pbfShape(V, pbfRRect(x0 + (i + 1) * kw - kw * 0.29, ky + 11.5 * 0.4, x0 + (i + 1) * kw + kw * 0.29, ky + 11.5, 0.25), { fill: PBF_NAVY, k: 0.4 });
  s += pbfShape(V, pbfEllipse([0, 0], 17.5, 9), { hatch: 'a' });
  const dash = pbfN(V.w * 2) + ' ' + pbfN(V.w * 1.8);
  const arm = (S, W, side, ghost) => { const E = pbfTwoLink(S, W, L1, L2, side), P = [S, E, W], R = [4.8, 4.1, 2.9];
    return { E, svg: ghost ? pbfShape(V, pbfChain(P, R, 2), { fill: null, dash, op: 0.75 }) : pbfShape(V, pbfChain(P, R, 2)) + pbfSleeve(V, P, R, 2, 'b') }; };
  const hand = (W, left, ghost) => pbfShape(V, pbfPut(PBF_B.miniHand, W, 0, 1, left), ghost ? { fill: null, dash, op: 0.75 } : {});
  const SL = [-12.5, 0.5], WL = [-15, wy], SR = [12.5, 0.5], W0 = [10.5, wy], W1 = [31.5, wy], W = pbfMid(W0, W1, e);
  if (o.ghost !== false) s += arm(SR, W0, -1, true).svg + hand(W0, false, true);
  s += arm(SL, WL, 1).svg + hand(WL, true);
  const a = arm(SR, W, -1); s += a.svg + hand(W, false);
  s += pbfShape(V, pbfDisc([0, 1.6], 8.6), { fill: PBF_NAVY, k: 0.6 });
  s += pbfShape(V, pbfDisc(a.E, 2.5), { stroke: PBF_CORAL, k: 1.5 });
  const ya = ky + 11.5 + 5; s += pbfArrow(V, [W0[0], ya], [W1[0], ya], { k: 1.3, head: 4.2 });
  return { svg: s, E: a.E };
}
const penWho = (dflt) => (typeof PB_KID !== 'undefined' && PB_KID) || dflt;
function penReach(sh, tg, U, L) {
  const dx = tg[0] - sh[0], dy = tg[1] - sh[1], d = Math.hypot(dx, dy);
  if (d >= U + L - 0.3) return { el: [sh[0] + dx / d * U, sh[1] + dy / d * U], wr: [sh[0] + dx / d * (U + L), sh[1] + dy / d * (U + L)], straight: true };
  const a = (U * U - L * L + d * d) / (2 * d), h = Math.sqrt(Math.max(0, U * U - a * a)), mx = sh[0] + a * dx / d, my = sh[1] + a * dy / d;
  const e1 = [mx + h * dy / d, my - h * dx / d], e2 = [mx - h * dy / d, my + h * dx / d];
  return { el: e1[1] > e2[1] ? e1 : e2, wr: tg, straight: false };
}
// seatY, x2: the two sliders' own numbers, kept from the first drawing (the stool's top and its front edge then).
// Now: the seat is 54 cm high at 114 and a centimetre higher for each step up; the hips sit where the book puts
// them at 100, 0.6 cm nearer the piano for each step in and 1 cm further for each step out. up: a footstool.
function sitPose376(seatY, x2, up) {
  const seat = 54 + (114 - seatY), p = pbfSitPose(seat, x2 >= 100 ? (x2 - 100) * 0.6 : x2 - 100, up ? 12 : 0);
  return { ...p, down: -p.slope, straight: p.extra > 0.4, steep: seat >= 60 };
}
function sitChecks376(p) {
  const reach = p.steep ? t('The arm has to stretch down to the keys. Lower the stool.', '팔을 아래로 쭉 뻗어야 건반에 닿아요. 의자를 낮춰요.')
    : t('The arm has to stretch out to the keys. Slide the stool closer.', '팔을 앞으로 쭉 뻗어야 건반에 닿아요. 의자를 더 가까이 옮겨요.');
  const far = p.straight || p.ahead > 17;
  return [
    { id: 'feet', label: t('Feet flat on the floor', '발은 바닥에 평평하게'), ok: p.feet,
      fix: t('The feet can’t reach. Put a footstool or a sturdy box under them.', '발이 닿지 않아요. 발판이나 튼튼한 상자를 발밑에 놓아요.') },
    { id: 'level', label: t('Forearm level with the keys', '팔뚝이 건반과 수평'), ok: !p.straight && p.down > -9 && p.down < 9,
      fix: far ? reach : p.down <= -9 ? t('The elbows are below the keys, so the hands reach up. Raise the stool.', '팔꿈치가 건반보다 낮아서 손이 위로 뻗어요. 의자를 높여요.')
        : t('The elbows are too high, so the wrists drop to the keys. Lower the stool.', '팔꿈치가 너무 높아서 손목이 건반으로 떨어져요. 의자를 낮춰요.') },
    { id: 'ahead', label: t('Elbows just in front of you, away from your body', '팔꿈치는 몸 바로 앞에, 몸에서 떨어지게'), ok: !p.straight && p.ahead >= 3 && p.ahead <= 17,
      fix: far ? reach : p.ahead < 3 ? t('The elbows are squashed in against the body. Slide the stool back.', '팔꿈치가 몸에 눌려 있어요. 의자를 뒤로 빼요.')
        : t('The arms reach out ahead of the body. Slide the stool closer.', '팔이 몸 앞으로 멀리 뻗어 있어요. 의자를 더 가까이 옮겨요.') },
  ];
}
// the picture: the book's player at the upright piano (pbfSit above), one unit to the centimetre, the floor at y 162
const PEN_SIT_V = { s: 1, ox: 84, oy: 162, w: 1.05 };
function penSitShapes(seatY, x2, up, checks, o = {}) {
  const p = sitPose376(seatY, x2, up), bad = (id) => !checks.find(c => c.id === id).ok, V = PEN_SIT_V, X = (q) => [V.ox + V.s * q[0], V.oy - V.s * q[1]];
  const x0 = -62 + Math.min(0, p.hx);
  // nothing is written on the player; where a check is wrong it is shown in red: the forearm's own line when it is not
  // level, a ring round the elbow when the elbow is squashed in or reaches out
  let marks = '';
  if (o.marks !== false && bad('level')) marks += pbfLine(V, [p.E, p.W], { stroke: PEN_C, k: 1.5 });
  if (o.marks !== false && bad('ahead')) marks += '<circle cx="' + pbfN(X(p.E)[0]) + '" cy="' + pbfN(X(p.E)[1]) + '" r="7.5" fill="none" stroke="' + PEN_C + '" stroke-width="1.7"/>';
  const s = [{ k: 'raw', hw: V.w, svg: pbfSit(V, p, { who: penWho('girl'), keyFrom: x0 }) + marks }];
  if (o.labels !== false) s.push({ ...penText(X([x0, 0])[0], X([0, PBF_KEY])[1] - 3.5, t('key level', '건반 높이')), halo: true });
  return s;
}
// the front view: elbows a fist away from the body. The book's player seen from the front (pbfFront above), the
// keys nearest to us; the dashed line from the body to each elbow is green when the gap is right
function penFrontShapes(gap, ok) {
  const V = { s: 1, ox: 75, oy: 162, w: 1.05 };
  return [{ k: 'raw', hw: V.w, svg: pbfFront(V, gap, { who: penWho('girl'), mark: ok ? PEN_G : PEN_C }) }];
}
const penLimbPair = (ch) => [{ k: 'pl', p: ch, s: PEN_N, w: 6.8 }, { k: 'pl', p: ch, s: PEN_P, w: 3.6 }];
const HAND_POSES = {
  good:   { a: [82, 56, 20, -17, -2], get title() { return t('The good shape', '좋은 모양'); }, get see() { return t('Knuckles make a bridge (the highest point), fingers curve down, you play on the fingertip pad. The wrist sits a little above the keys, level with the forearm, nearly as high as the knuckles.', '마디가 다리를 만들고(가장 높은 곳), 손가락은 아래로 둥글게 굽어, 손끝의 살로 쳐요. 손목은 건반보다 조금 위, 아래팔과 수평, 마디와 거의 같은 높이예요.'); }, get fix() { return t('', ''); } },
  flat:   { a: [9, 7, 5, 10, -5],     get title() { return t('Flat fingers', '납작한 손가락'); }, get see() { return t('Fingers lie flat and the key is played with the soft middle of the finger.', '손가락이 납작하게 누워서 손가락 가운데의 말랑한 부분으로 건반을 쳐요.'); }, get fix() { return t('Hold a small ball (or a mandarin). Keep that round shape and put it on the keys.', '작은 공(또는 귤)을 쥐어 봐요. 그 둥근 모양 그대로 건반 위에 올려요.'); } },
  bridge: { a: [72, 55, -37, 15, -2],  get title() { return t('Knuckles collapsed', '마디가 무너졌어요'); }, get see() { return t('The bridge has fallen in: the knuckles are lower than the wrist.', '다리가 무너졌어요: 마디가 손목보다 낮아요.'); }, get fix() { return t('Knuckle bridge (warm-up 5): press one key slowly and hold for 3. The knuckles stay up like a bridge.', '마디 다리(워밍업 5): 건반 하나를 천천히 누르고 셋을 세는 동안, 마디는 다리처럼 위로 그대로.'); } },
  nail:   { a: [20, 80, 22, -16, -2],  get title() { return t('Tip joint caving in', '손끝 관절이 꺾여요'); }, get see() { return t('The last joint bends backwards when the finger plays.', '건반을 칠 때 마지막 관절이 뒤로 꺾여요.'); }, get fix() { return t('Notice the tip joint: play slowly on the tip, press the key down and hold, and feel it stay firm like a little pillar.', '손끝 관절을 살펴봐요: 손끝으로 천천히, 건반을 끝까지 누르고 기다리며, 작은 기둥처럼 단단한지 느껴 봐요.'); } },
  low:    { a: [80, 55, 22, -40, -18], get title() { return t('Wrist dropped', '손목이 처졌어요'); }, get see() { return t('The wrist sinks below the keys and the hand has to push up.', '손목이 건반 아래로 가라앉아서 손이 위로 밀어 올려야 해요.'); }, get fix() { return t('Wrist balloon (warm-up 6): after each key, the wrist comes straight back up to level.', '손목 풍선(워밍업 6): 건반을 칠 때마다 손목이 바로 같은 높이로 다시 올라와요.'); } },
  high:   { a: [82, 60, 36, 26, 14],   get title() { return t('Wrist too high', '손목이 너무 높아요'); }, get see() { return t('The wrist is hunched up and the fingers poke straight down.', '손목이 구부정하게 솟고 손가락이 꼿꼿이 아래로 찔러요.'); }, get fix() { return t('Let the wrist sink until it’s level with the forearm: a straight line from elbow to knuckle.', '손목이 아래팔과 수평이 될 때까지 내려요: 팔꿈치에서 마디까지 곧은 선.'); } },
};
// ---- Read & listen: the app's moving posture and hand drawings in the lens (her 12 Nov: "움직이는 것 다 끼워서") ----
// 25 Dec 2026: the drawings are the book's new person (the pbf* code above, cut from drills.src.html); the stool's
// low and high are the book's 41 and 64 cm, and the finger numbers show both hands, drawn here (no baked frames).
// Three widgets, each the app's own drawing: the stool (side view, height and distance), the elbows (front view)
// and the hand (side view, the good shape and five faults). The narration sets the pose; the reader can press or drag.
(function () {
  const SIT = { good: [114, 100], low: [127, 100], high: [104, 100], close: [114, 124], far: [114, 90] };
  const SITL = { good: 'Just right', low: 'Stool too low', high: 'Stool too high', close: 'Too close', far: 'Too far' };
  const HANDS = ['good', 'flat', 'bridge', 'nail', 'low', 'high'];
  const FRONT = { good: 0.45, tight: 0.05, wings: 0.95 };
  const GOOD = HAND_POSES.good.a.slice();
  const W = {};   // kind -> state
  const chip = (on, txt, data, bad) => `<button type="button" class="pch${on ? ' on' : ''}" data-v="${data}">${bad ? '<span class="px">✗</span> ' : on && !bad ? '✓ ' : ''}${txt}</button>`;
  function anim(st, to, draw, ms = 520) {
    cancelAnimationFrame(st.raf); const from = st.v.slice(), t0 = performance.now();
    const step = (now) => { const k = Math.min(1, (now - t0) / ms), e = pEase(k); st.v = from.map((x, i) => x + (to[i] - x) * e); draw(); if (k < 1) st.raf = requestAnimationFrame(step); };
    st.raf = requestAnimationFrame(step);
  }
  function cycle(st, list, go) { clearInterval(st.cyc); let i = 0; go(list[0]); st.cyc = setInterval(() => { if (!st.el.isConnected) return clearInterval(st.cyc); i = (i + 1) % list.length; go(list[i]); }, 1900); }
  // the stool, from the side
  function mountSit(el) {
    const st = W.sit = { el, v: SIT.low.slice(), id: 'low' };
    el.innerHTML = `<div class="pchips">${Object.keys(SIT).map(k => chip(false, SITL[k], k, k !== 'good')).join('')}</div><div class="pdraw"></div>
<div class="psl"><label>Height<input type="range" min="0" max="30" data-s="h"></label><label>Distance<input type="range" min="0" max="44" data-s="d"></label></div><div class="pck"></div>`;
    const draw = () => {
      const [y, x] = st.v, p = sitPose376(y, x, false), cks = sitChecks376(p);
      el.querySelector('.pdraw').innerHTML = penSvg(penSitShapes(y, x, false, cks));
      el.querySelector('.pck').innerHTML = cks.map(c => `<div class="${c.ok ? 'ok' : 'no'}"><b>${c.ok ? '✓' : '✗'}</b> ${c.label}${c.ok ? '' : '<span>: ' + c.fix + '</span>'}</div>`).join('');
      el.querySelector('[data-s=h]').value = 130 - y; el.querySelector('[data-s=d]').value = 132 - x;
      el.querySelectorAll('.pch').forEach(b => b.classList.toggle('on', b.dataset.v === st.id));
    };
    st.draw = draw;
    el.querySelectorAll('.pch').forEach(b => b.onclick = () => { clearInterval(st.cyc); st.id = b.dataset.v; anim(st, SIT[st.id], draw); });
    el.querySelectorAll('input').forEach(r => r.oninput = () => { clearInterval(st.cyc); cancelAnimationFrame(st.raf); st.id = '';
      st.v = [130 - +el.querySelector('[data-s=h]').value, 132 - +el.querySelector('[data-s=d]').value]; draw(); });
    draw();
  }
  // the elbows, from the front
  function mountFront(el) {
    const st = W.front = { el, v: [0.05], id: 'tight' };
    el.innerHTML = `<div class="pdraw pfront"></div><div class="psl"><label>Elbows<input type="range" min="0" max="100" data-s="g"></label></div><div class="pck"></div>`;
    const draw = () => { const g = st.v[0], ok = g >= 0.3 && g <= 0.65;
      el.querySelector('.pdraw').innerHTML = penSvg(penFrontShapes(g, ok), { vb: [0, 20, 150, 146] });
      el.querySelector('.pck').innerHTML = `<div class="${ok ? 'ok' : 'no'}"><b>${ok ? '✓' : '✗'}</b> ${g < 0.3 ? 'Elbows stuck to the body' : g > 0.65 ? 'Chicken wings: elbows too far out' : 'Elbows a fist away from the body'}</div>`;
      el.querySelector('[data-s=g]').value = Math.round(g * 100); };
    st.draw = draw;
    el.querySelector('input').oninput = (e) => { clearInterval(st.cyc); cancelAnimationFrame(st.raf); st.v = [+e.target.value / 100]; draw(); };
    draw();
  }
  // the hand, from the side
  function mountHand(el) {
    const st = W.hand = { el, v: GOOD.slice(), id: 'good' };
    el.innerHTML = `<div class="pchips">${HANDS.map(k => chip(false, k === 'good' ? 'The good shape' : HAND_POSES[k].title, k, k !== 'good')).join('')}</div><div class="pdraw"></div><div class="pck"></div>`;
    const draw = () => {
      const r = penHandSide(st.v, { ball: st.id === 'good', nail: st.id === 'nail', halo: true });
      el.querySelector('.pdraw').innerHTML = penSvg(r.shapes, { vb: [34, 26, 258, 126] });
      const P = st.id === 'good' ? null : HAND_POSES[st.id];
      el.querySelector('.pck').innerHTML = P ? `<div class="no"><b>✗</b> ${P.title}<span>: ${P.see}</span></div>` : `<div class="ok"><b>✓</b> The good shape<span>: knuckles up like a bridge, the wrist level, playing on the fingertip.</span></div>`;
      el.querySelectorAll('.pch').forEach(b => b.classList.toggle('on', b.dataset.v === st.id));
    };
    st.draw = draw;
    el.querySelectorAll('.pch').forEach(b => b.onclick = () => { clearInterval(st.cyc); st.id = b.dataset.v; anim(st, st.id === 'good' ? GOOD : HAND_POSES[st.id].a, draw); });
    draw();
  }
  // finger numbers: the book's two hands from above, each finger lighting with its number (thumbs first, together)
  const FSEQ = [['', 1, 'Thumbs are 1'], ['R', 2, 'Right hand, finger 2'], ['R', 3, 'Right hand, finger 3'], ['R', 4, 'Right hand, finger 4'], ['R', 5, 'Right hand, finger 5'],
    ['L', 2, 'Left hand, finger 2'], ['L', 3, 'Left hand, finger 3'], ['L', 4, 'Left hand, finger 4'], ['L', 5, 'Left hand, finger 5']];
  const fingSvg = (hand, f) => { const V = { s: 6.4, ox: 0, oy: 147.7, w: 1.5 };
    return penSvg([{ k: 'raw', hw: V.w, svg: pbfHandTop({ ...V, ox: 65 }, false, [0, 0], { nums: true, taps: false, lit: hand !== 'R' ? f : 0 }) + pbfHandTop({ ...V, ox: 235 }, true, [0, 0], { nums: true, taps: false, lit: hand !== 'L' ? f : 0 }) }], { vb: [0, 0, 300, 176] }); };
  function mountFing(el) {
    const st = W.fing = { el, i: 0 };
    el.innerHTML = `<div class="pchips">${[1, 2, 3, 4, 5].map(n => `<button type="button" class="pch" data-v="${n}">${n}</button>`).join('')}</div><div class="pdraw pfing" style="max-width:420px"></div><div class="pck"></div>`;
    const draw = () => { const [hand, f, lab] = FSEQ[st.i]; el.querySelector('.pdraw').innerHTML = fingSvg(hand, f);
      el.querySelector('.pck').innerHTML = `<div class="ok"><b>${f}</b> ${lab}</div>`;
      el.querySelectorAll('.pch').forEach(b => b.classList.toggle('on', +b.dataset.v === f)); };
    st.draw = draw;
    el.querySelectorAll('.pch').forEach(b => b.onclick = () => { clearInterval(st.cyc); const n = +b.dataset.v, right = !(st.i >= 1 && st.i <= 4 && FSEQ[st.i][1] === n); st.i = n === 1 ? 0 : (right ? n - 1 : n + 3); draw(); });
    draw();
  }
  const MOUNT = { sit: mountSit, front: mountFront, hand: mountHand, fing: mountFing };
  function go(kind, target) {
    const st = W[kind]; if (!st) return; clearInterval(st.cyc);
    if (kind === 'sit') {
      const one = (id) => { st.id = id; anim(st, SIT[id], st.draw); };
      if (target === 'cycle') cycle(st, ['low', 'good', 'high', 'good'], one); else if (SIT[target]) one(target);
    } else if (kind === 'hand') {
      const one = (id) => { st.id = id; anim(st, id === 'good' ? GOOD : HAND_POSES[id].a, st.draw); };
      if (target === 'cycle') cycle(st, ['good', 'flat', 'good', 'bridge', 'good', 'low'], one);
      else if (target === 'cycle-ex') cycle(st, ['flat', 'bridge', 'good'], one); else if (HANDS.includes(target)) one(target);
    } else if (kind === 'fing') {
      st.i = 0; st.draw(); st.cyc = setInterval(() => { if (!st.el.isConnected) return clearInterval(st.cyc); st.i = (st.i + 1) % FSEQ.length; st.draw(); }, 1100);
    } else if (kind === 'front') {
      const one = (id) => { st.id = id; anim(st, [FRONT[id]], st.draw); };
      if (target === 'cycle') cycle(st, ['tight', 'good', 'wings', 'good'], one); else if (FRONT[target] != null) one(target);
    }
  }
  window.PEN = { mount: (kind, el) => { Object.values(W).forEach(s => { clearInterval(s.cyc); cancelAnimationFrame(s.raf); }); MOUNT[kind](el); }, go };
})();
