const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const res = {};
  for (const slug of ['c-major', 'd-minor']) {
    for (const w of [320, 360, 390, 412, 1280]) {
      const p = await b.newPage({ viewport: { width: w, height: 800 } });
      const errs = []; p.on('pageerror', e => errs.push(e.message));
      const reqs = []; p.on('request', r => { if (r.url().includes('audio/piano')) reqs.push(r.url().split('/').pop()); });
      await p.route(/googletagmanager|fonts\.g/, r => r.abort());
      await p.goto(`http://localhost:8765/printables/scale-${slug}.html`);
      const m = await p.evaluate(() => {
        const rows = [...document.querySelectorAll('.row')].map(r => { const ns = [...r.querySelectorAll('.n')]; const tops = new Set(ns.map(n => Math.round(n.getBoundingClientRect().top)));
          const marks = [...r.querySelectorAll('.st')].map(s => s.getBoundingClientRect()); let overlap = 0; for (let i = 1; i < marks.length; i++) if (marks[i].left < marks[i - 1].right - 0.5) overlap++;
          const rr = r.getBoundingClientRect(); const out = marks.filter(m => m.right > window.innerWidth || m.left < 0).length;
          return { lines: tops.size, overlap, out, text: ns.map(n => n.firstChild.textContent).join(' ') }; });
        const downs = [...document.querySelectorAll('.down')].map(d => ({ fits: d.scrollWidth <= d.clientWidth + 1 && d.getBoundingClientRect().right <= innerWidth, h: Math.round(d.getBoundingClientRect().height) }));
        return { sx: document.documentElement.scrollWidth - innerWidth, rows, downs, iframes: document.querySelectorAll('iframe').length, figs: [...document.querySelectorAll('figcaption')].map(f => f.textContent).slice(0, 2), print: document.querySelector('#h-print').parentElement.querySelector('.small').textContent };
      });
      let play = null;
      if (w === 412 || w === 1280) {
        const btn = p.locator('.play').first();
        await btn.click(); await p.waitForTimeout(400);
        const label = await btn.textContent();
        const seen = [];
        for (let i = 0; i < 18; i++) { seen.push(await p.evaluate(() => [...document.querySelectorAll('.kb rect.lit')].map(r => r.closest('figure').className + ':' + r.getAttribute('data-a')).join('|'))); await p.waitForTimeout(500); }
        const after = await btn.textContent();
        // hands together then Stop midway
        const b2 = p.locator('.play[data-what=both]').last(); await b2.click(); await p.waitForTimeout(1500);
        const litBoth = await p.evaluate(() => document.querySelectorAll('.kb rect.lit').length);
        await b2.click(); await p.waitForTimeout(300);
        const litStop = await p.evaluate(() => document.querySelectorAll('.kb rect.lit').length);
        play = { label, after, seen: [...new Set(seen.filter(Boolean))], litBoth, litStop, stopLabel: await b2.textContent(), reqs: [...new Set(reqs)] };
      }
      res[slug + '@' + w] = { ...m, errs, reqsBeforeClick: play ? undefined : reqs.length, play };
      await p.close();
    }
  }
  console.log(JSON.stringify(res, null, 1));
  await b.close();
})();
