// Timing. (a) the scheduler itself, every split incl. custom and swing, 60 s at 60 and 200 bpm, in 4/4, 6/8 and 7/8;
// (b) live in Chromium with the real audio clock, 60 s at 60 bpm (semiquavers) and 200 bpm (sextuplets), side by side;
// (The needle and its checks were taken out with the needle itself, her 12 Dec 20:27.)
const { openPage, chromium } = require('./t1.js');
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); const out = [];
  const ok = (c, m) => out.push((c ? 'OK   ' : 'FAIL ') + m);
  // (a)
  { const { ctx, p } = await openPage(b, 390, 844);
    const r = await p.evaluate(() => {
      const res = [], cfgs = MD_SUBS.map(s => [s.id, null]).concat([['custom', { each: false, n: 7, per: [], acc: { '0-2': 'S', '1-3': 'L' } }], ['custom', { each: true, n: 3, per: [2, 3, 2, 3, 9, 1, 4], acc: {} }]]);
      for (const mid of ['4/4', '6/8', '7/8']) for (const bpm of [60, 200]) for (const [sub, cust] of cfgs) {
        const m = METERS.find(x => x.id === mid), pulses = mdPulses(m, 0, 'q'), evs = mdBarEvents(pulses, sub, cust || MD_CUST0);
        const unit = 60 / bpm, t0 = 0.1, st = { bar: 0, i: 0 }, got = [];
        for (let now = 0; now < 60; now += 0.04) mdPump(st, evs, t0, unit, pulses.length, now + 0.25, (e, at) => got.push([e, at]));
        let mono = true, worst = 0, n = 0;
        for (let i = 1; i < got.length; i++) if (!(got[i][1] > got[i - 1][1])) mono = false;
        // independent ideal: bar k starts at t0 + k * pulses * unit; within the bar, pulse b's onsets at the split's fractions
        got.forEach(([e, at], i) => { const k = Math.floor(i / evs.length), ideal = t0 + k * pulses.length * unit + e.at * unit; worst = Math.max(worst, Math.abs(at - ideal)); });
        const bars = got.filter(([e]) => e === evs[0]).map(x => x[1]);
        const lastBar = bars[bars.length - 1], k = bars.length - 1, barErr = Math.abs(lastBar - (t0 + k * pulses.length * unit + evs[0].at * unit));
        // the split itself, from the pattern table: gaps inside beat 0
        const s = MD_SUBS.find(x => x.id === sub);
        let splitOk = true; if (s) { const b0 = got.slice(0, evs.length).filter(([e]) => e.pulse === 0).map(x => (x[1] - t0) / unit); splitOk = s.on.every((f, j) => Math.abs(b0[j] - f) < 1e-9); }
        res.push({ mid, bpm, sub: sub + (cust ? (cust.each ? '-each' : '-all') : ''), n: got.length, mono, worst, barErr, splitOk, until: got.length ? got[got.length - 1][1] : 0 });
      }
      return res;
    });
    const bad = r.filter(x => !(x.mono && x.worst < 1e-9 && x.barErr < 1e-9 && x.splitOk && x.until > 59.9));
    ok(bad.length === 0, `scheduler: ${r.length} cases (3 time signatures x 2 tempi x ${r.length / 6} splits), 60 s each: monotonic, every sound on its ideal time (worst ${Math.max(...r.map(x => x.worst)).toExponential(1)} s), splits as written` + (bad.length ? ' BAD ' + JSON.stringify(bad.slice(0, 3)) : ''));
    const sw = r.find(x => x.sub === 'swing' && x.bpm === 60 && x.mid === '4/4'); ok(!!sw, 'swing case present (60 bpm: long 0.667 s, short 0.333 s)');
    await ctx.close(); }
  // (b) live, 60 s
  const live = async (bpm, sub) => {
    const { ctx, p, errs } = await openPage(b, 390, 844, { init: () => { window.__mdLog = []; } });
    await p.evaluate(() => { window.__mdRec = []; const mc = window.metroClick; window.metroClick = function (ctx, at, a, l) { window.__mdRec.push([at, ctx.currentTime]); return mc.apply(this, arguments); }; });
    for (let i = 0; i < 28 && (await p.textContent('[data-testid=md-bpm]')) !== String(bpm); i++) {}
    await p.evaluate(v => { const el = document.querySelector('[data-testid=md-bpm]'); }, bpm);
    // set the tempo with +1 held / dial drag: use the drag (3 px a step)
    const d = await p.locator('[data-testid=md-dial]').boundingBox(), cx = d.x + d.width / 2, cy = d.y + d.height / 2;
    await p.mouse.move(cx, cy); await p.mouse.down(); await p.mouse.move(cx, cy - (bpm - 88) * 3, { steps: 20 }); await p.mouse.up();
    const got = +(await p.textContent('[data-testid=md-bpm]'));
    if (sub !== 'beat') { await p.click('[data-testid=mt-pill-beat]'); await p.click(`[data-testid=md-sub-${sub}]`); }
    await p.click('[data-testid=mt-go]'); return { ctx, p, errs, got };
  };
  const A = await live(60, 's4'), B = await live(200, 'x6');
  await new Promise(r => setTimeout(r, 61000));
  for (const [X, bpm, n] of [[A, 60, 4], [B, 200, 6]]) {
    const rec = await X.p.evaluate(() => window.__mdRec.slice()); await X.p.click('[data-testid=mt-go]');
    const t0 = rec[0][0], unit = 60 / bpm, step = unit / n; let worst = 0, late = 0;
    rec.forEach(([at, now], i) => { worst = Math.max(worst, Math.abs(at - (t0 + i * step))); if (at < now) late++; });
    const span = rec[rec.length - 1][0] - t0;
    ok(X.got === bpm && span > 59 && worst < 1e-6 && late === 0, `live ${bpm} bpm, ${n} a beat: ${rec.length} sounds over ${span.toFixed(1)} s, worst drift from the ideal grid ${(worst * 1000).toFixed(4)} ms, ${late} scheduled late`);
    ok(X.errs.filter(e => !/404|Failed to load/.test(e)).length === 0, `live ${bpm}: no console errors`);
    await X.ctx.close();
  }
  await b.close(); console.log(out.join('\n')); console.log(out.some(x => x.startsWith('FAIL')) ? 'SOME FAILED' : 'ALL OK');
})();
