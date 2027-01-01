// warm-up 1, on the stool (pbfig.py: armswing_seated; her 25 Dec 16:36 "허리랑 고개 숙이지 않고 ㅎㅎ 팔의 회전축만 느끼도록",
// 16:37: forward and back, not a full circle; 17:01: no shoulder pads, no hatching on the body): the player sits tall,
// back and head upright, the arm hangs straight and swings from the shoulder. The coral dot is the axis; the dashed
// arms are the two ends of the swing. a: the solid arm's direction (degrees; -90 = straight down, -41 forward, -127 back).
function pbfArmSwing(V, a = -90, o = {}) {
  const B = PBF_BODY, seat = 50, H = [0, seat + B.hipUp], up = 89, hw = V.w / V.s / 2, S = pbfPol(H, B.torso, up), Tl = B.torso;
  const A = [H[0] + 35, B.ankle], K = pbfTwoLink(H, A, B.thigh, B.shin, 1), A2 = [H[0] + 25.5, B.ankle], K2 = pbfTwoLink(H, A2, B.thigh, B.shin, 1);
  const leg = (K_, A_, pelvis) => { const ch = pbfChain([H, K_, A_], [7.9 - hw, 6 - hw, 3.9 - hw], 5); return pbfShape(V, pbfPut(PBF_B.shoeFlat, [A_[0], 0]), { fill: PBF_NAVY, k: 0.6 }) + pbfShape(V, pelvis ? [ch, pbfPut(PBF_B.pelvis, H)] : ch); };
  const Qs = (u, v) => pbfPol(pbfPol(H, u, up), v, up - 90);
  const shirt = pbfRound([Qs(1, -9.3), Qs(Tl - 9, -9), Qs(Tl + 2.4, -4.4), Qs(Tl + 2.4, 3.8), Qs(Tl - 9, 8.8), Qs(Tl * 0.56, 10.4), Qs(9, 9.3), Qs(1, 9.2)], 4.4);
  const N1 = pbfPol(S, 10.6, up), C = pbfPol(pbfPol(N1, 9.3, up), 1.5, up - 90), P = pbfPol(S, 2, -90);
  const arm = (d) => { const E = pbfPol(P, B.upper, d), W = pbfPol(E, B.fore, d + 3), D = pbfPol(W, 8, d + 3); return { E, W, D, g: pbfChain([P, E, W, D], [4.6, 4, 3, 2.5], [1.6, 1.6]) }; };
  const dash = pbfN(V.w * 2) + ' ' + pbfN(V.w * 1.6);
  let s = '';
  if (o.floor !== false) s += pbfLine(V, [[-40, -0.9], [60, -0.9]], { k: 1.25, op: 0.38 });
  s += leg(K2, A2, false) + pbfBench(V, -27, 13, seat);
  (o.ghosts || [-41, -127]).forEach(d => { const g = arm(d).g; s += pbfShape(V, g, { stroke: PBF_WHITE, k: 1.6 }) + pbfShape(V, g, { fill: null, dash, op: 0.7, k: 0.8 }); });
  s += pbfShape(V, pbfChain([pbfPol(S, 1, up), N1], [4.7, 4.2])) + pbfShape(V, shirt);
  s += pbfShape(V, pbfPut(PBF_B.head, C, 0)) + pbfShape(V, pbfPut(o.who === 'boy' ? PBF_B.short : PBF_B.bob, C, 0), { fill: PBF_NAVY, k: 0.6 });
  s += leg(K, A, true);
  // the arm grows out of the shirt: near the shoulder only the outline of the two together (no ball on the shoulder)
  const m = arm(a), id = 'pbfc' + (++PBF_UID);
  s += pbfShape(V, m.g) + '<clipPath id="' + id + '"><path d="' + pbfD(V, pbfDisc(S, 7)) + '"/></clipPath><g clip-path="url(#' + id + ')">' + pbfShape(V, [shirt, m.g]) + '</g>';
  { const n = a + 3, q = pbfPol(m.W, 8.5, n + 180), r = 3 + 1 * 8.5 / B.fore - hw * 0.2; s += pbfLine(V, [pbfPol(q, r, n + 90), pbfPol(q, r, n - 90)], { cap: 'butt' }); }   // the cuff: one line
  s += pbfShape(V, pbfDisc(P, 3.7), { fill: PBF_CORAL, stroke: PBF_WHITE, k: 1 });
  if (o.arrow !== false) { const pts = []; for (let d = -124; d <= -44; d += 3) pts.push(pbfPol(P, 75.5, d)); s += pbfLine(V, pts, { stroke: PBF_WHITE, k: 5, cap: 'butt' }) + pbfArcArrow(V, P, 75.5, -127, -41, { k: 1.35, head: 7 }); }
  return s;
}
