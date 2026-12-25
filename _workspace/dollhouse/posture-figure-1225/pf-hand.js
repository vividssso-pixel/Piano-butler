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
if (typeof module !== 'undefined' && module.exports) module.exports = { PBF_HAND, pbfHandJoints, pbfHand, pbfToyCar, pbfBalloon };
