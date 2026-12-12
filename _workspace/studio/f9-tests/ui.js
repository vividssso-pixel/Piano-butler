const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const res = {};
  for (const v of ['orig', 'new']) for (const w of [390, 1280]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: w === 390 ? 2 : 1 });
    const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(String(e)));
    await pg.addInitScript(() => { window.__csv = null; const o = URL.createObjectURL; URL.createObjectURL = (bl) => { bl.text().then(t => window.__csv = t); return 'blob:x'; }; });
    await pg.goto('file://' + __dirname + '/' + v + '-test.html');
    await pg.evaluate(() => mount(STUDENTS)); await pg.waitForSelector('[data-testid=fee-row]');
    const r = { errs };
    r.rows = await pg.$$eval('[data-testid=fee-row]', els => els.map(e => ({ s: e.dataset.student, total: e.querySelector('[data-testid=fee-total]').textContent, l: [...e.querySelectorAll('[data-testid^=fee-lessons]')].map(i => i.value) })));
    r.sideways = await pg.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    const amy = pg.locator('[data-testid=fee-row][data-student=a]');
    await amy.scrollIntoViewIfNeeded(); await amy.screenshot({ path: `shots/${v}-${w}-amy-row.png` });
    await pg.locator('[data-testid=fee-row][data-student=b]').screenshot({ path: `shots/${v}-${w}-ben-row.png` });
    if (v === 'new') { const i2 = amy.locator('[data-testid=fee-lessons2]'); await i2.fill('10'); await i2.blur(); r.patch = await pg.evaluate(() => JSON.stringify(window.PATCH)); }
    await pg.click('[data-testid=fees-csv]'); await pg.waitForTimeout(300); r.csv = await pg.evaluate(() => window.__csv);
    if (w === 1280) { const [pop] = await Promise.all([pg.waitForEvent('popup'), amy.locator('[data-testid=fee-print]').click()]); await pop.waitForLoadState(); await pop.setViewportSize({ width: 800, height: 900 }); await pop.screenshot({ path: `shots/${v}-invoice-amy.png`, fullPage: true }); r.inv = await pop.evaluate(() => [...document.querySelectorAll('tbody tr')].map(tr => tr.innerText.replace(/\s+/g, ' '))); }
    res[v + w] = r; await ctx.close();
  }
  console.log(JSON.stringify(res, null, 1)); await b.close();
})();
