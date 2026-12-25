// ─── the posture pages' pictures that the book's person now draws (her 25 Dec 2026 10:20) ───
// The stool, the hand from the side, the two hands from above and the five checks were baked pictures of the first
// drawing. They are drawn now by the same code as the moving ones (pbf*, penSitShapes, penHandSide), when first
// asked for; a picture with words in it is kept once for each language.
const pbArtSit = (y, x, o) => penSvg(penSitShapes(y, x, false, sitChecks376(sitPose376(y, x, false)), o));
const pbArtSide = (pose, o, vb) => penSvg(penHandSide(HAND_POSES[pose].a, o).shapes, { vb: vb || [34, 26, 258, 126] });
const pbArtHand = (right, o) => { const V = { s: 6.4, ox: right ? 85 : 65, oy: 147.7, w: 1.5 }; return penSvg([{ k: 'raw', hw: V.w, svg: pbfHandTop(V, right, [0, 0], o) }], { vb: [0, 0, 150, 176] }); };
function pbArtCheck(kind) {   // the player, with one red mark for the check it stands for
  const V = { s: 0.7, ox: 60, oy: 112, w: 1 }, p = pbfSitPose(54, 0, 0); let m = '';
  if (kind === 'front') m = pbfLine(V, [[p.bx - 19, 54.9], [p.bx - 1, 54.9]], { stroke: PEN_C, k: 3 });
  if (kind === 'feet') m = pbfLine(V, [[p.A2[0] - 4, -0.9], [p.A[0] + 15, -0.9]], { stroke: PEN_C, k: 3 }) + pbfArcArrow(V, p.H, 96, 100, 80, { k: 1.6, head: 7, one: true });
  if (kind === 'tall') m = pbfLine(V, [[p.S[0] + 3, 146], [p.S[0] + 3, 166]], { stroke: PEN_C, k: 1.7, cap: 'butt', dash: '2.4 2.4' });
  if (kind === 'forearm') m = pbfLine(V, [p.E, p.W], { stroke: PEN_C, k: 2 });
  return penSvg([{ k: 'raw', hw: V.w, svg: pbfSit(V, p, { who: penWho('girl'), line: kind === 'forearm', keyFrom: -40 }) + m }], { vb: [0, 0, 150, 120] });
}
function pbArtNot(kind) {   // "not like this": leaning back as on a sofa; so close the elbows squash in; so high the feet swing
  const V = PEN_SIT_V, p = kind === 'sofa' ? pbfSitPose(48, 5, 0, { lean: -15 }) : kind === 'close' ? pbfSitPose(54, 14.4, 0) : pbfSitPose(67, 0, 0, { hang: true });
  let m = '';
  if (kind === 'close') m = '<circle cx="' + pbfN(V.ox + p.E[0]) + '" cy="' + pbfN(V.oy - p.E[1]) + '" r="7.5" fill="none" stroke="' + PEN_C + '" stroke-width="1.7"/>';
  if (kind === 'swing') m = pbfShakeTicks(V, [p.A[0] + 4, p.A[1] - 4], { r0: 9, step: 4.6, n: 2, facing: -70, half: 30, k: 1.4 });
  if (kind === 'sofa') m = pbfLine(V, [pbfPol(p.H, 14, 90 + 15), pbfPol(p.H, 60, 90 + 15)].map(q => [q[0] - 15, q[1]]), { stroke: PEN_C, k: 1.5, cap: 'butt', dash: '3 2.4' });
  return penSvg([{ k: 'raw', hw: V.w, svg: pbfSit(V, p, { who: penWho('girl'), line: false }) + m }]);
}
const PB_ART_LIVE = {
  sit: () => pbArtSit(114, 100), 'not-sofa': () => pbArtNot('sofa'), 'not-close': () => pbArtNot('close'), 'not-swing': () => pbArtNot('swing'),
  'q-sit-good': () => pbArtSit(114, 100, { marks: false }), 'q-sit-low': () => pbArtSit(127, 100, { marks: false }), 'q-sit-high': () => pbArtSit(104, 100, { marks: false }),
  'q-sit-close': () => pbArtSit(114, 124, { marks: false }), 'q-sit-far': () => pbArtSit(114, 90, { marks: false }),
  'hand-good': () => pbArtSide('good', { ball: true, halo: true }), 'hand-flat': () => pbArtSide('flat', { labels: false }), 'hand-cave': () => pbArtSide('nail', { labels: false, nail: true }), 'hand-high': () => pbArtSide('high', { labels: false }),
  bridge: () => pbArtSide('good', { labels: false, faults: false, car: 0 }),
  'chk-hand': () => pbArtSide('good', { labels: false, faults: false, ball: true, w: 2 }, [132, 64, 130, 80]),
  'q-hand-good': () => pbArtSide('good', { labels: false, faults: false }), 'q-hand-flat': () => pbArtSide('flat', { labels: false, faults: false }), 'q-hand-bridge': () => pbArtSide('bridge', { labels: false, faults: false }),
  'q-hand-nail': () => pbArtSide('nail', { labels: false, faults: false }), 'q-hand-low': () => pbArtSide('low', { labels: false, faults: false }), 'q-hand-high': () => pbArtSide('high', { labels: false, faults: false }),
  // warm-ups 2 to 6 as they stand still (1, the rag doll, keeps its first drawing until its page is final; the moving ones are WARM_UPS' own functions)
  wings: () => penSvg(wuWings(null, penWho('girl')), { vb: [0, 0, 150, 172] }), glide: () => penSvg(wuGlide(null), { vb: [0, 0, 220, 160] }),
  dive: () => penSvg(wuDrop376(0.3), { vb: [0, 0, 220, 172] }), balloon: () => penSvg(wuBalloon(0.35), { vb: [0, 0, 220, 172] }),
  'chk-front': () => pbArtCheck('front'), 'chk-feet': () => pbArtCheck('feet'), 'chk-tall': () => pbArtCheck('tall'), 'chk-forearm': () => pbArtCheck('forearm'),
  'hand-L': () => pbArtHand(false, { nums: true, taps: false }), 'hand-R': () => pbArtHand(true, { nums: true, taps: false }),
  'q-fingers-L': () => pbArtHand(false, { word: t('Left', '왼손') }), 'q-fingers-R': () => pbArtHand(true, { word: t('Right', '오른손') }),
  'q-fingers-L-plain': () => pbArtHand(false), 'q-fingers-R-plain': () => pbArtHand(true),
};
Object.keys(PB_ART_LIVE).forEach(k => { const memo = {}; Object.defineProperty(PB_ART, k, { enumerable: true, configurable: true, get: () => memo[LANG] || (memo[LANG] = PB_ART_LIVE[k]()) }); });
