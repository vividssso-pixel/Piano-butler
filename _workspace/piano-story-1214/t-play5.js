const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); const res = [];
  for (const [url, w] of [['index.html#F8', 1280], ['index-preview.html?embed=1#F8', 412]]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } }); const errs = [];
    p.on('pageerror', e => errs.push(String(e)));
    await p.goto('http://127.0.0.1:8899/books/read/' + url); await p.waitForTimeout(1200);
    for (const [clip, ts] of [['Episode 1: Pluck, push, strike', [8, 45, 60]], ['Good to know: Baroque touch', [12]], ['Composer: Mozart', [10]], ['Episode 3: The piano grows', [20, 50]], ['Composer: Chopin', [6]], ['Episode 5: Colours of sound', [25]], ['Composer: Debussy', [8]]]) {
      await p.getByText(clip, { exact: true }).last().click(); await p.waitForTimeout(800);
      for (const t of ts) {
        await p.evaluate(t => { const a = audio; if (a) { a.volume = 0; a.currentTime = t; if (a.paused) a.play(); } }, t); await p.waitForTimeout(900);
        const s = await p.evaluate(() => { const a = audio; const mk = [...document.querySelectorAll('mark')].map(m => m.textContent.slice(0, 50));
          const lit = [...document.querySelectorAll('*')].filter(e => /(^|\s)(on|hl|cur|lit|now)(\s|$)/.test(e.className) && e.children.length === 0 && e.textContent.trim().length > 3).map(e => e.textContent.trim().slice(0, 60)).slice(0, 3);
          const veil = document.getElementById('veil'); const marks = veil ? [...veil.children].filter(c => getComputedStyle(c).display !== 'none').length : -1;
          return { mk, t: a ? +a.currentTime.toFixed(1) : null, file: a ? a.src.split('/').pop() : null, pg: document.getElementById('pgno').textContent, lit, veilKids: marks }; });
        res.push({ w, clip, at: t, ...s });
        await p.screenshot({ path: `ps/shot-${w}-${clip.slice(0, 6).replace(/\W/g, '')}-${t}.png` });
      }
    }
    res.push({ w, errs, sideways: await p.evaluate(() => document.documentElement.scrollWidth - innerWidth) }); await p.close();
  }
  for (const r of res) console.log(JSON.stringify(r)); await b.close();
})();
