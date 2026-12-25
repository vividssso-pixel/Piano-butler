// 2. elbow wings, on the stool, from the front: the elbows float in, out like wings, and stop in the middle
function wuWings(ph, who) {
  let out = 1;   // 0 = by the body, 1 = wings out (the book's picture), 0.55 = the middle
  if (ph != null) out = ph < 0.25 ? 1 - pEase(ph / 0.25) : ph < 0.5 ? pEase((ph - 0.25) / 0.25) : ph < 0.65 ? 1 : ph < 0.85 ? 1 - 0.45 * pEase((ph - 0.65) / 0.2) : 0.55;
  const V = { s: 1.1, ox: 75, oy: 162, w: 1.6 };
  return [{ k: 'raw', hw: V.w, svg: pbfWings(V, out, { who, arrows: ph == null || out > 0.9, gap: ph != null && ph >= 0.85 }) }];
}
// 3. arm glide, from above: the whole arm skates along the keys and the elbow leads; the round hand rides on the arm
function wuGlideTop(ph, who) {
  const V = { s: 2.15, ox: 110, oy: 118, w: 1.6 }, r = pbfGlide(V, pEase(ph)), E = [V.ox + V.s * r.E[0], V.oy - V.s * r.E[1]];
  return [{ k: 'raw', hw: V.w, svg: r.svg },
    { ...penText(Math.min(E[0], 192), E[1] + 15, t('elbow leads', '팔꿈치가 먼저'), { size: 9, weight: 900, anchor: 'middle' }), halo: true },
    { ...penText(110, 153, t('sitting back: room for the arm to travel', '뒤로 앉아서, 팔이 움직일 공간을 만들어요'), { size: 8.5, fill: '#6d6f9c', anchor: 'middle' }), halo: true }];
}
function wuGlide(ph, who) { return wuGlideTop(ph == null ? 0.6 : ph, who); }
