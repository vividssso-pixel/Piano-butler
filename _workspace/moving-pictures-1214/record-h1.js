// A short screen recording at 412 px: clip N played from the page; the video's offset to the audio's start is logged.
const { chromium } = require('playwright');
(async () => {
  const clip = +process.argv[3], out = process.argv[4];
  const br = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const ctx = await br.newContext({ viewport: { width: 412, height: 760 }, deviceScaleFactor: 1, recordVideo: { dir: out, size: { width: 412, height: 760 } } });
  const t0 = Date.now(); const pg = await ctx.newPage();
  await pg.goto(process.argv[2] + '/learn/h1-moving-preview.html'); await pg.waitForTimeout(400);
  await pg.evaluate(() => { const p = document.getElementById('pl'); scrollTo(0, p.getBoundingClientRect().top + scrollY - 8); });
  await pg.evaluate(() => { const a = document.getElementById('au'); a.addEventListener('playing', () => { window._pt = Date.now() }, { once: true }); });
  await pg.click(`#chips button:nth-child(${clip})`);
  const dur = await pg.evaluate(() => new Promise(r => { const a = document.getElementById('au'); const f = () => a.duration ? r(a.duration) : setTimeout(f, 50); f(); }));
  await pg.waitForTimeout(dur * 1000 + 600);
  const pt = await pg.evaluate(() => window._pt); const v = await pg.video().path();
  await ctx.close(); await br.close();
  console.log(JSON.stringify({ video: v, offset: (pt - t0) / 1000, dur }));
})();
