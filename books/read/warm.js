// Read & listen: the six warm-ups, moving while the Butler explains them (her 11 Nov 2026).
// 25 Dec 2026: the book's new person (number 1, the rag doll, still its first drawing: its page is being changed). These are the app's own six functions (cut from drills.src.html by
// _workspace/dollhouse/posture-figure-1225/make_read.py), drawn with pen.js's code when a frame is asked for; no
// frames are kept in this file. window.WARM[id] = { ms, f: [[t, svg], ...] }, as the reader expects.
(function () {
  function init() {
    const RH_GOOD = [82, 56, 20, -17, -2];
    const pLerp = (a, b, k) => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k];
    const penPoly = (pts, w, c = PEN_N) => ({ k: 'pl', p: pts, s: c, w });
    const penCurve = (seg, w, c, extra) => ({ k: 'pa', seg, f: 'none', s: c, w, ...extra });
    function pLerpJ(A, B, k) {
      return { hip: pLerp(A.hip, B.hip, k), neck: pLerp(A.neck, B.neck, k), head: pLerp(A.head, B.head, k),
        arms: A.arms.map((ch, i) => ch.map((q, n) => pLerp(q, B.arms[i][n] || q, k))), legs: A.legs.map((ch, i) => ch.map((q, n) => pLerp(q, B.legs[i][n] || q, k))) };
    }
    // 1. rag doll: flop and shake, rise, float the hands up, flop again (the girl)
    const WU_RAG = { hip: [70, 104], neck: [90, 72], head: [100, 63], arms: [[[89, 75], [90, 97], [89, 117], [89, 123]], [[85, 77], [84, 99], [83, 119]]], legs: [[[72, 104], [73, 131], [74, 157]], [[68, 104], [66, 131], [64, 157]]] };
    const WU_RAG_UP = { hip: [70, 104], neck: [73, 63], head: [75, 49], arms: [[[75, 66], [80, 86], [100, 88], [107, 92]], [[71, 66], [75, 87], [95, 89], [101, 93]]], legs: WU_RAG.legs };
    function wuRagdoll(ph, who) {
      let J = WU_RAG, marks = true;
      if (ph != null) {
        if (ph < 0.42) { const w = Math.sin(ph / 0.42 * Math.PI * 6) * 5;
          J = { ...WU_RAG, arms: WU_RAG.arms.map(ch => ch.map((q, n) => n === 0 ? q : [q[0] + w * (n / 3), q[1] - Math.abs(w) * 0.15 * n])) }; }
        else if (ph < 0.66) { J = pLerpJ(WU_RAG, WU_RAG_UP, pEase((ph - 0.42) / 0.24)); marks = false; }
        else if (ph < 0.84) { J = WU_RAG_UP; marks = false; }
        else { J = pLerpJ(WU_RAG_UP, WU_RAG, pEase((ph - 0.84) / 0.16)); marks = false; }
      }
      const s = [...penFloor(150), ...penKid(J, 1, who)];
      if (marks) s.push(penPoly([[80, 128], [76, 132], [80, 136], [76, 140]], 1.6, PEN_C), penPoly([[98, 128], [102, 132], [98, 136], [102, 140]], 1.6, PEN_C));
      if (ph != null && ph >= 0.6 && ph < 0.9) s.push(...penKeyrow(96, 95, 4, 9.5, 8).map(e => ({ ...e, op: 0.9 })));
      return s;
    }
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
    // 4. arm drop: the girl dives off the board along the dashed arc into the water -- splash (the arm drops into the key)
    function wuDivePose() {
      const dv = [0.62, 0.78], pp = [-dv[1], dv[0]], hip = [96, 60], nk = pAdd(hip, dv, 36), hd = pAdd(nk, dv, 13);
      const A = (b, k1, k2) => pAdd(pAdd(b, dv, k1), pp, k2);
      return { hip, neck: nk, head: hd,
        arms: [[pAdd(nk, pp, 3), A(nk, 20, 5), A(nk, 38, 4), A(nk, 44, 4)], [pAdd(nk, pp, -3), A(nk, 20, -2), A(nk, 38, -1), A(nk, 44, -1)]],
        legs: [[pAdd(hip, pp, 3), A(hip, -24, 4), A(hip, -46, 4)], [pAdd(hip, pp, -3), A(hip, -24, -3), A(hip, -46, -6)]] };
    }
    const WU_DIVE = wuDivePose();
    function wuDrop376(ph) {
      // Sohyun (2026-10-09): the old arm-drop animation is easier to understand. The same motion as the
      // pre-376 tool -- the whole hand lifts, keeping its shape, and drops into the key -- on the book's pen hand.
      const lift = ph < 0.5 ? Math.sin(Math.PI * ph) * 34 : ph < 0.62 ? 34 * (1 - (ph - 0.5) / 0.12) : 0;
      const press = ph >= 0.62 && ph < 0.85 ? 2 : 0;
      const r = penHandSide(RH_GOOD, { labels: false, faults: false, press, tip: [222, 118 - lift + press], w: 2.1, arrow: lift > 5 });
      return penPlace(r.shapes, 0.82, [36, 20], [9, 30]);
    }
    function wuDive(ph, who) { return wuDrop376(ph == null ? 0 : ph); }
    // 5. knuckle bridge: a little car drives over the knuckles; the bridge stays up (the hand from the side)
    function wuBridge(ph) {
      const car = ph == null ? 0 : -1 + 2 * pEase(Math.min(ph, 0.82) / 0.82);
      return penHandSide(RH_GOOD, { labels: false, faults: false, car, press: ph != null && ph > 0.3 && ph < 0.82 ? 2 : 0, w: 1.6 }).shapes;
    }
    // 6. wrist balloon: the old animation (Sohyun 2026-10-09) -- the hand from the side on the pen hand;
    // the balloon floats the wrist up while the fingertip stays on the key
    const WU_BAL_UP = [84, 62, 30, 28, 18];
    function wuBalloon(ph, who) {
      const e = ph == null ? 0 : pEase(ph), a = RH_GOOD.map((v, i) => v + (WU_BAL_UP[i] - v) * e);
      return penPlace(penHandSide(a, { labels: false, faults: false, balloon: true, w: 2.1 }).shapes, 0.82, [36, 20], [9, 30]);
    }
    const LIST = { ragdoll: [wuRagdoll, 'girl', [0, 0, 150, 172], 4200], wings: [wuWings, 'girl', [0, 0, 150, 172], 3600], glide: [wuGlide, 'girl', [0, 0, 220, 160], 4400],
      dive: [wuDive, 'girl', [0, 0, 220, 172], 2400], bridge: [wuBridge, '', [34, 26, 258, 126], 3000], balloon: [wuBalloon, 'girl', [0, 0, 220, 172], 3200] };
    const STEP = 70, W = {};
    Object.keys(LIST).forEach(id => { const [fn, who, vb, ms] = LIST[id], n = Math.ceil(ms / STEP), memo = [];
      W[id] = { ms, f: Array.from({ length: n }, (_, i) => ({ 0: i * STEP, get 1() { return memo[i] || (memo[i] = penSvg(fn(i * STEP / ms, who), { vb })); } })) }; });
    window.WARM = W;
  }
  // the drawing code lives in pen.js: use it if it is there, wait for it if it is on its way, fetch it if not
  const ready = () => typeof penSvg === 'function' && typeof pbfChain === 'function';
  let tries = 0; const wait = () => ready() ? init() : ++tries < 300 ? setTimeout(wait, 80) : null;   // an older pen.js still in the browser's cache has no such code: then no warm-up is drawn until the page is opened again
  if (ready()) init();
  else if (window.__penLoading) wait();
  else { window.__penLoading = 1; const sc = document.createElement('script'); sc.src = 'pen.js'; sc.onload = wait; document.head.appendChild(sc); }
})();
