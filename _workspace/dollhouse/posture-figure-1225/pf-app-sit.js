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
