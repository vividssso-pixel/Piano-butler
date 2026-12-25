// Read & listen's lens with the new pen.js and warm.js, in the real reader page. DIR=L57 W=390 node pen/rl.js
const pw = require('playwright'); const { mk } = require('../lad.js'); const W = +(process.env.W || 390);
(async () => { const b = await pw.chromium.launch(); let bad = 0; const note = (ok, m) => { if (!ok) { bad++; console.log('FAIL', m); } };
  const { ctx, p, errs } = await mk(b, W); await p.goto('http://pb.test/books/read/index.html'); await p.waitForTimeout(3000);
  const has = await p.evaluate(() => ({ drawPen: typeof drawPen, drawWarm: typeof drawWarm, lens: typeof lensEl }));
  console.log(JSON.stringify(has));
  const shot = async (name) => { const el = await p.$('.lens') || await p.$('#lens'); if (el) await el.screenshot({ path: `pen/rl-${name}-${W}.png` }); else { await p.screenshot({ path: `pen/rl-${name}-${W}.png` }); } };
  const pen = async (spec, wait = 900) => { for (let i = 0; i < 40; i++) { await p.evaluate((s) => drawPen(s), spec); if (await p.evaluate(() => !!window.PEN && !!document.querySelector('.penw svg'))) break; await p.waitForTimeout(100); } await p.waitForTimeout(wait); };
  for (const spec of ['sit:good', 'sit:low', 'sit:cycle', 'front:good', 'front:tight', 'hand:good', 'hand:low', 'hand:flat', 'hand:cycle-ex', 'fing:cycle']) {
    await pen(spec, spec.includes('cycle') ? 2300 : 900);
    const info = await p.evaluate(() => ({ svg: !!document.querySelector('.penw svg'), pat: document.querySelectorAll('.penw svg pattern').length, w: Math.round(document.querySelector('.penw svg').getBoundingClientRect().width), ck: [...document.querySelectorAll('.penw .pck > div')].map(x => x.className + ':' + x.textContent.slice(0, 34)).join(' | '), on: [...document.querySelectorAll('.penw .pch.on')].map(x => x.textContent.trim()).join(','), side: document.documentElement.scrollWidth - innerWidth }));
    console.log(spec.padEnd(14), JSON.stringify(info)); note(info.svg && info.pat >= 2, spec + ' drawing'); note(info.side <= 0, spec + ' sideways');
    await shot(spec.replace(':', '-')); }
  // press a chip and drag a slider in the stool widget
  await pen('sit:good'); await p.click('.penw .pch[data-v="far"]'); await p.waitForTimeout(800);
  const far = await p.evaluate(() => [...document.querySelectorAll('.penw .pck > div')].map(x => x.className).join(',')); console.log('far chip →', far); note(far === 'ok,no,no', 'far checks');
  // the six warm-ups (warm.js alone must fetch pen.js if it is not there: tested in a fresh page below)
  for (const id of ['ragdoll', 'wings', 'glide', 'dive', 'bridge', 'balloon']) {
    for (let i = 0; i < 40; i++) { await p.evaluate((k) => drawWarm(k), id); if (await p.evaluate(() => !!window.WARM && !!document.querySelector('.wv svg'))) break; await p.waitForTimeout(100); }
    const seen = new Set(); for (let i = 0; i < 14; i++) { await p.evaluate((k) => drawWarm(k), id); seen.add(await p.evaluate(() => document.querySelector('.wv') ? document.querySelector('.wv').innerHTML.length : 0)); await p.waitForTimeout(150); }
    const info = await p.evaluate((k) => ({ n: window.WARM[k].f.length, ms: window.WARM[k].ms, w: Math.round(document.querySelector('.wv svg').getBoundingClientRect().width), h: Math.round(document.querySelector('.wv svg').getBoundingClientRect().height) }), id);
    console.log(('warm-' + id).padEnd(14), JSON.stringify(info), 'different frames seen:', seen.size); note(seen.size >= 4, id + ' moves'); await shot('warm-' + id); }
  note(errs.length === 0, 'errors: ' + errs.slice(0, 3).join(' | ')); await ctx.close();
  // a fresh page where a warm-up comes first: warm.js fetches pen.js by itself, and the stool still mounts after it
  { const o = await mk(b, W); await o.p.goto('http://pb.test/books/read/index.html'); await o.p.waitForTimeout(2500);
    for (let i = 0; i < 50; i++) { await o.p.evaluate(() => drawWarm('wings')); if (await o.p.evaluate(() => !!document.querySelector('.wv svg'))) break; await o.p.waitForTimeout(100); }
    const ok1 = await o.p.evaluate(() => !!document.querySelector('.wv svg'));
    for (let i = 0; i < 50; i++) { await o.p.evaluate(() => drawPen('hand:good')); if (await o.p.evaluate(() => !!document.querySelector('.penw svg'))) break; await o.p.waitForTimeout(100); }
    const ok2 = await o.p.evaluate(() => !!document.querySelector('.penw svg')); const scripts = await o.p.evaluate(() => [...document.scripts].map(s => s.src.split('/').pop()).filter(x => /pen|warm/.test(x)).join(','));
    console.log('warm first:', ok1, 'then pen:', ok2, 'scripts:', scripts, o.errs.slice(0, 2).join(' | ')); note(ok1 && ok2 && o.errs.length === 0, 'warm-first page'); note(scripts.split(',').filter(x => x.startsWith('pen')).length === 1, 'pen.js loaded once'); await o.ctx.close(); }
  await b.close(); console.log(bad ? 'FAILED ' + bad : 'ALL OK'); })();
