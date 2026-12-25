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
if (typeof module !== 'undefined' && module.exports) module.exports = { PBF_BODY, PBF_KEY, PBF_XK, pbfHandSide, pbfSitPose, pbfBench, pbfUpright, pbfSit };
