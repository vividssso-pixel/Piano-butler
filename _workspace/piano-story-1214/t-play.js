// Read & listen F8: open, play, sample the caption highlight and the page marks at a few moments (cloud Chromium).
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const out = [];
  for (const [url, w] of [['index.html#F8', 1280], ['index-preview.html?embed=1#F8', 390]]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } }); const errs = [];
    p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.goto('http://127.0.0.1:8899/books/read/' + url); await p.waitForTimeout(1500);
    const pg = await p.evaluate(() => (document.getElementById('pgno') || {}).textContent);
    const img = await p.evaluate(() => { const i = document.getElementById('img'); return i ? i.getAttribute('src') : null; });
    await p.screenshot({ path: `ps/shot-${w}-open.png` });
    await p.evaluate(() => { const a = document.querySelector('audio'); if (a) a.muted = true; });
    await p.click('#mplay').catch(e => errs.push('no #mplay ' + e));
    const samples = [];
    for (const t of [5, 18, 45, 59]) {
      await p.evaluate(t => { const a = document.querySelector('audio'); if (a) { a.muted = true; a.currentTime = t; } }, t); await p.waitForTimeout(700);
      samples.push(await p.evaluate(() => { const a = document.querySelector('audio'); const sub = document.getElementById('sub');
        const lit = sub ? [...sub.querySelectorAll('*')].filter(e => getComputedStyle(e).backgroundColor !== 'rgba(0, 0, 0, 0)' || e.className).map(e => e.className + ':' + e.textContent.slice(0, 30)).slice(0, 4) : null;
        return { t: a && +a.currentTime.toFixed(1), src: a && a.src.split('/').slice(-2).join('/'), paused: a && a.paused, sub: sub && sub.textContent.slice(0, 80), lit, marks: document.querySelectorAll('#veil .mk, .mkhi, [class*="mk"]').length, img: (document.getElementById('img') || {}).src }; }));
      await p.screenshot({ path: `ps/shot-${w}-t${t}.png` });
    }
    const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    out.push({ url, w, pg, img, samples, sideways: sw, errs }); await p.close();
  }
  console.log(JSON.stringify(out, null, 1)); await b.close();
})();
