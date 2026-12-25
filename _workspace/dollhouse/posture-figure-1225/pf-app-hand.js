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
