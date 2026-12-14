// Chromium check of learn/h1-moving-preview.html: frames at each key moment (pbShow), no sideways scroll, no page errors,
// and real playback: the scene on screen at sampled times equals the scene list's.  node check-h1-moving.js <base url> <out dir>
const { chromium } = require('playwright'); const fs = require('fs');
const base = process.argv[2], out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
const MOM = [[0,5.6],[0,9.2],[0,11.8],[0,18.8],[0,21.6],[0,26.2],[0,28.8],[0,30.4],[0,35.0],[0,38.0],[1,1.2],[1,3.5],[1,7.0],[1,10.3],[1,15.4],[1,24.0],[2,2.9],[2,8.0],[2,10.6],[2,13.0],[3,2.0],[3,4.8],[3,9.0],[3,12.9],[3,15.0],[3,17.0],[3,18.6],[4,2.0],[4,6.2],[4,7.4],[4,14.0],[4,18.7],[4,20.5],[4,39.5]];
(async () => {
  const br = await chromium.launch(); let bad = 0;
  for (const w of [412, 1280]) {
    const pg = await br.newPage({ viewport: { width: w, height: w < 600 ? 900 : 900 } }); const errs = [];
    pg.on('pageerror', e => errs.push(String(e)));
    await pg.goto(base + '/learn/h1-moving-preview.html'); await pg.waitForTimeout(600);
    const sw = await pg.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    const list = await pg.evaluate(() => window.PB_SCENES);
    await pg.screenshot({ path: `${out}/${w}-page-top.png`, fullPage: true });
    const st = await pg.$('.player');
    for (const [c, t] of MOM) {
      const id = await pg.evaluate(([c, t]) => window.pbShow(c, t), [c, t]);
      const want = (list.find(s => s.c === c && t >= s.a && t < s.b) || { id: 'idle' }).id;
      if (id !== want) { bad++; console.log('MISMATCH', c, t, id, want); }
      if (w === 412 || [0,1,2,3,4].includes(c)) await st.screenshot({ path: `${out}/${w}-c${c + 1}-${String(t).replace('.', '_')}-${id}.png` });
    }
    // every text inside the picture's box
    const outside = await pg.evaluate(() => { const r = []; for (const [c, t] of [[0,9.2],[0,30.4],[1,7.0],[1,24.0],[2,13.0],[3,17.0],[4,7.4],[4,20.5],[4,39.5]]) { window.pbShow(c, t);
      const sv = document.getElementById('sv'), b = sv.getBoundingClientRect(); sv.querySelectorAll('text,rect,circle,ellipse').forEach(e => { const q = e.getBoundingClientRect(); if (q.width && (q.left < b.left - 1 || q.right > b.right + 1 || q.top < b.top - 1 || q.bottom > b.bottom + 1)) r.push([c, t, e.tagName, e.textContent]); }); } return r; });
    console.log(w, 'sideways', sw, 'errors', errs.length, errs.slice(0, 3), 'outside', JSON.stringify(outside));
    if (sw > 0 || errs.length || outside.length) bad++;
    await pg.close();
  }
  console.log(bad ? 'PROBLEMS ' + bad : 'ALL OK'); await br.close();
})();
