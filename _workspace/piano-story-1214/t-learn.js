const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const r = [];
  for (const w of [390, 1280]) { const p = await b.newPage({ viewport: { width: w, height: 900 } }); const errs = [];
    p.on('pageerror', e => errs.push(String(e)));
    await p.goto('http://127.0.0.1:8899/learn/f8-preview.html'); await p.waitForTimeout(2500);
    const fr = p.frames().find(f => f.url().includes('index-preview')); const pg = fr ? await fr.evaluate(() => document.getElementById('pgno').textContent) : null;
    r.push({ w, robots: await p.evaluate(() => document.querySelector('meta[name=robots]').content), title: await p.title(), iframePage: pg, sideways: await p.evaluate(() => document.documentElement.scrollWidth - innerWidth), errs });
    await p.screenshot({ path: `ps/learn-${w}.png`, fullPage: true }); await p.close(); }
  console.log(JSON.stringify(r, null, 1)); await b.close(); })();
