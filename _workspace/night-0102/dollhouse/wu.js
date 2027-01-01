// 1. rag doll: sitting tall on the stool, the arm swings forward and back from the shoulder (Handbook p. 19, her 25 Dec 16:36-16:37)
function wuRagdoll(ph, who) {
  const V = { s: 1.1, ox: 69, oy: 166, w: 1.6 }, a = ph == null ? -90 : -84 + 43 * Math.sin(2 * Math.PI * ph);
  return [{ k: 'raw', hw: V.w, svg: pbfArmSwing(V, a, { who }) }];
}
