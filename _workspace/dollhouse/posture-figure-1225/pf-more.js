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
if (typeof module !== 'undefined' && module.exports) module.exports = { pbfArrow, pbfArcArrow, pbfShakeTicks, pbfBird, pbfSleeve, pbfHandTop, pbfFrontBody, pbfFrontArm, pbfWings, pbfFront, pbfRagdoll, pbfGlide };
