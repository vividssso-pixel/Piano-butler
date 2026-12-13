const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const out = process.argv[2] || '/home/claude/sp/shots';
  require('fs').mkdirSync(out, { recursive: true });
  for (const pg of ['c-major', 'd-minor']) for (const W of [390, 412, 1280]) {
    const ctx = await b.newContext({ viewport: { width: W, height: 900 }, deviceScaleFactor: W < 600 ? 2 : 1 });
    const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    const reqs = []; p.on('requestfinished', async r => { try { const s = (await r.sizes()).responseBodySize; reqs.push([r.url(), s]); } catch (e) {} });
    await p.route(/googletagmanager|fonts\.g/, r => r.abort());
    await p.route(/cdnjs.*react-dom/, r => r.fulfill({ path: '/home/claude/w/node_modules/react-dom/umd/react-dom.production.min.js', contentType: 'text/javascript' }));
    await p.route(/cdnjs.*\/react\/18/, r => r.fulfill({ path: '/home/claude/w/node_modules/react/umd/react.production.min.js', contentType: 'text/javascript' }));
    await p.goto(`http://localhost:8765/printables/scale-${pg}.html`, { waitUntil: 'load' });
    await p.waitForTimeout(800);
    const before = reqs.filter(r => !/drills/.test(r[0])).reduce((a, r) => a + r[1], 0), drillsBefore = reqs.some(r => /drills\.app/.test(r[0]));
    const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    await p.locator('iframe').scrollIntoViewIfNeeded(); await p.waitForTimeout(4000); await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(300);
    await p.screenshot({ path: `${out}/${pg}-${W}.png`, fullPage: true });
    const fr = p.frames().find(f => /drills/.test(f.url()));
    let ftxt = ''; if (fr) { try { ftxt = (await fr.evaluate(() => document.body.innerText)).slice(0, 200).replace(/\s+/g, ' '); } catch (e) { ftxt = 'ERR ' + e.message; } }
    await p.locator('iframe').screenshot({ path: `${out}/${pg}-${W}-embed.png` });
    console.log(pg, W, 'sideways', sw, 'errors', errs.length, errs.join('|'), 'page bytes before embed', before, 'drills loaded before scroll', drillsBefore, '| frame:', ftxt);
    await ctx.close(); }
  await b.close(); })();
