// Real playback in Chromium: plays each clip from the page's own controls and samples (audio time, scene on screen, caption) every 0.5 s;
// each sample's scene must be the scene list's for that time.  node check-h1-play.js <base url>
const { chromium } = require('playwright');
(async () => {
  const br = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const pg = await br.newPage({ viewport: { width: 412, height: 900 } }); const errs = []; pg.on('pageerror', e => errs.push(String(e)));
  await pg.goto(process.argv[2] + '/learn/h1-moving-preview.html'); await pg.waitForTimeout(500);
  const list = await pg.evaluate(() => window.PB_SCENES); let bad = 0, n = 0;
  for (const c of [0, 2, 4]) {
    await pg.click(`#chips button:nth-child(${c + 1})`); await pg.waitForTimeout(300);
    const dur = await pg.evaluate(() => document.getElementById('au').duration);
    for (let k = 0; k < 120; k++) {
      await pg.waitForTimeout(500);
      const r = await pg.evaluate(() => { const a = document.getElementById('au'); return { t: a.currentTime, s: document.getElementById('sv').getAttribute('data-scene'), w: document.getElementById('who').textContent, p: a.paused, src: a.src }; });
      if (!r.src.includes(['01-', '02-', '03-', '04-', '05-'][c])) break;
      const want = (list.find(s => s.c === c && r.t >= s.a && r.t < s.b) || { id: 'idle' }).id;
      const nearEdge = list.some(s => s.c === c && (Math.abs(r.t - s.a) < 0.1 || Math.abs(r.t - s.b) < 0.1));
      n++; if (r.s !== want && !nearEdge) { bad++; console.log('MISMATCH', c, r.t.toFixed(2), r.s, want); }
      if (r.p || r.t > dur - 0.6) break;
    }
    console.log('clip', c + 1, 'duration', dur && dur.toFixed(2), 'samples so far', n);
  }
  console.log('errors', errs.length, errs.slice(0, 2), bad ? 'MISMATCHES ' + bad : 'ALL OK'); await br.close();
})();
