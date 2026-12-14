// F8 marks after the 15 Dec fix: real playback at 412 px. For every F8 mark: seek into it while playing and read the lit boxes
// (.mkhi / .mkblk on the page overlay): as many as the mark's rectangles, none overlapping; clip 2 played for 14 s without seeking.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); let bad = 0; const out = [];
  const p = await b.newPage({ viewport: { width: 412, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('http://127.0.0.1:8811/index-preview.html?embed=1#F8'); await p.waitForTimeout(1500);
  const f8 = await p.evaluate(() => CH.find(c => c.k === 'F8'));
  const lit = () => p.evaluate(() => { const els = [...document.querySelectorAll('.mkhi')]; const rs = els.map(e => e.getBoundingClientRect()).map(r => [r.left, r.top, r.right, r.bottom]);
    let ov = 0; for (let i = 0; i < rs.length; i++) for (let j = i + 1; j < rs.length; j++) { const w = Math.min(rs[i][2], rs[j][2]) - Math.max(rs[i][0], rs[j][0]), h = Math.min(rs[i][3], rs[j][3]) - Math.max(rs[i][1], rs[j][1]); if (w > 2 && h > 2) ov++; }
    return { n: els.length, ov, pg: document.getElementById('pgno').textContent, t: +audio.currentTime.toFixed(2), paused: audio.paused }; });
  for (let ci = 0; ci < f8.clips.length; ci++) {
    const c = f8.clips[ci];
    await p.getByText(c.t, { exact: true }).last().click(); await p.waitForTimeout(700);
    await p.evaluate(() => { audio.volume = 0; if (audio.paused) audio.play(); });
    let first = true;
    for (const l of c.l) for (const m of l.mk || []) {
      if (m.k !== 'hi') continue;
      const mid = m.t + Math.min(0.6, (m.e - m.t) / 2);
      await p.evaluate(t => { audio.currentTime = t; if (audio.paused) audio.play(); }, mid); await p.waitForTimeout(450);
      const s = await lit();
      // overlapping lines from the line before (0.4 s tail) may add boxes: count those of marks live at this time
      const live = c.l.flatMap(x => x.mk || []).filter(x => x.k === 'hi' && s.t >= x.t && s.t < x.e && x.p === m.p).reduce((a, x) => a + x.r.length, 0);
      const ok = s.ov === 0 && s.n >= m.r.length && s.n <= live && !s.paused && s.pg.includes(String(m.p));
      if (!ok) bad++;
      out.push(`${ok ? 'OK ' : 'BAD'} clip ${ci + 1} mark at ${m.t}: rects ${m.r.length}, lit ${s.n} (live ${live}), overlaps ${s.ov}, page "${s.pg}", t ${s.t}`);
      if (first) { await p.screenshot({ path: `clip${String(ci + 1).padStart(2, '0')}-${m.p}.png`, fullPage: false }); first = false; }
    }
  }
  // clip 2 played straight through for 14 s
  await p.getByText(f8.clips[1].t, { exact: true }).last().click(); await p.waitForTimeout(500);
  await p.evaluate(() => { audio.volume = 0; audio.currentTime = 0; if (audio.paused) audio.play(); });
  for (let k = 0; k < 28; k++) { await p.waitForTimeout(500); const s = await lit(); out.push(`play clip 2 t ${s.t}: lit ${s.n}, overlaps ${s.ov}`); if (s.ov) bad++; if (k === 8 || k === 18) await p.screenshot({ path: `play-clip2-${k}.png` }); }
  out.push('errors ' + JSON.stringify(errs) + ' sideways ' + await p.evaluate(() => document.documentElement.scrollWidth - innerWidth));
  console.log(out.join('\n')); console.log(bad ? bad + ' BAD' : 'ALL OK'); await b.close();
})();
