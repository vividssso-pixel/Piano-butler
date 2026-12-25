const pw = require('playwright'); const { mk } = require('../lad.js');
(async () => { const b = await pw.chromium.launch(); const { ctx, p } = await mk(b, 390); await p.goto('http://pb.test/drills.html'); await p.waitForTimeout(3500);
  const r = await p.evaluate(() => { const time = (f, n = 200) => { const t0 = performance.now(); let len = 0; for (let i = 0; i < n; i++) len = f(i).length; return ((performance.now() - t0) / n).toFixed(2) + ' ms, ' + len + ' chars'; };
    return { sit: time(i => { const y = 104 + (i % 24), x = 90 + (i % 40); return penSvg(penSitShapes(y, x, false, sitChecks376(sitPose376(y, x, false)))); }),
      hand: time(i => penSvg(penHandSide(RH_GOOD.map((v, k) => v + (HAND_POSES.flat.a[k] - v) * (i % 20) / 20), { ball: true, halo: true }).shapes, { vb: [34, 26, 258, 126] })),
      front: time(i => penSvg(penFrontShapes((i % 20) / 20, true), { vb: [0, 20, 150, 146] })), ragdoll: time(i => penSvg(wuRagdoll((i % 50) / 50, 'girl'), { vb: [0, 0, 150, 172] })),
      glide: time(i => penSvg(wuGlide((i % 50) / 50), { vb: [0, 0, 220, 160] })), hands: time(i => PB_ART_LIVE['q-fingers-L']()) }; });
  console.log(JSON.stringify(r, null, 1)); await ctx.close(); await b.close(); })();
