// The site's Ear training keeps site=1: on load, after a level pick, after a room (task) pick, after 한국어, after a reload; metronome unchanged; the app without site=1 unchanged.
const { openPage, chromium } = require('./open.js');
const site = p => p.evaluate(() => new URLSearchParams(location.search).get('site'));
const isSolo = p => p.evaluate(() => /Listen, then answer|들으/.test(document.body.innerText) && !/\bMap\b/.test([...document.querySelectorAll('nav,header')].map(e => e.innerText).join(' ')));
(async () => { const b = await chromium.launch(); const out = [];
  for (const dir of ['before', 'after']) for (const [w, h] of [[390, 844], [1280, 900]]) {
    const tag = `${dir} ${w}`; const { ctx, p, errs } = await openPage(b, dir, w, h, '?drill=listen-sing&site=1', 2);
    const r = { load: await site(p) };
    const text0 = await p.evaluate(() => document.body.innerText.length);
    await p.click('button:has-text("Grade 1")'); await p.waitForTimeout(1200); r.level = await site(p); r.levelAddr = await p.evaluate(() => location.search);
    await p.click('button:has-text("Same or different rhythm?")').catch(() => {}); await p.waitForTimeout(800); r.task = await site(p);
    await p.click('button:has-text("한국어")'); await p.waitForTimeout(1200); r.ko = await site(p); r.koAddr = await p.evaluate(() => location.search);
    await p.reload(); await p.waitForTimeout(3500); r.reloadAddr = await p.evaluate(() => location.search);
    r.reloadSoloView = await p.evaluate(() => { const t = document.body.innerText; return { pickLevel: /Pick your level|급수를|레벨/.test(t), buttons: [...document.querySelectorAll('button')].length, hasMetroOrMapTabs: /Practice\s*\n|Map\s*\n|Today\s*\n/.test(t) }; });
    r.sideways = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    if (dir === 'after') await p.screenshot({ path: `pics/ear-site-after-reload-${w}.png` });
    r.errs = errs; out.push([tag, r]); await ctx.close();
  }
  // regression: the metronome keeps site=1; the app without site=1 never gains it
  for (const dir of ['before', 'after']) {
    const m = await openPage(b, dir, 390, 844, '?tool=metronome&site=1'); const ms = await site(m.p); await m.ctx.close();
    const a = await openPage(b, dir, 390, 844, '?drill=listen-sing'); const as = await a.p.evaluate(() => location.search);
    const aView = await a.p.evaluate(() => document.body.innerText.slice(0, 120).replace(/\n/g, ' / ')); await a.ctx.close();
    out.push([dir + ' regression', { metronomeSite: ms, appAddr: as, appTop: aView, errs: [...m.errs, ...a.errs] }]);
  }
  for (const [t, r] of out) console.log(t, JSON.stringify(r)); await b.close(); })();
