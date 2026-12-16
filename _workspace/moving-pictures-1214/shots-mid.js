// Pictures for her: real playback, the player at a chosen moment, at 412 and 1280.  node shots-mid.js <base> <page> <clip 1-based> <seconds> <out prefix>
const { chromium } = require('playwright');
(async () => { const [base, page, clip, sec, out] = process.argv.slice(2); const br = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
 for (const w of [412, 1280]) { const pg = await br.newPage({ viewport: { width: w, height: 1000 }, deviceScaleFactor: 2 }); await pg.route(/googletagmanager/, r => r.abort());
  await pg.goto(base + '/learn/' + page); await pg.waitForTimeout(500);
  await pg.click(`#chips button:nth-child(${clip})`); await pg.evaluate(s => { const a = document.getElementById('au'); a.currentTime = Math.max(0, +s - 1.2); }, sec);
  await pg.waitForFunction(s => document.getElementById('au').currentTime >= +s, sec, { timeout: 20000 }); await pg.evaluate(() => document.getElementById('au').pause());
  const el = await pg.$('.player'); await el.screenshot({ path: `${out}-${w}.png` }); await pg.close(); }
 await br.close(); })();
