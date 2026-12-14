// Render the pages: A4 PDF, and the region boxes of every id'd block (fractions of the page) for the player's page marks. (From _workspace/piano-story-1214/render.js.)
const { chromium } = require('playwright');
(async () => {
  const [src, pdf, json] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + src); await p.waitForFunction(() => document.body.dataset.fit === '1', null, { timeout: 60000 });
  const info = await p.evaluate(() => [...document.querySelectorAll('section.pg')].map(sec => {
    const R = sec.getBoundingClientRect(); const fr = r => [(r.left - R.left) / R.width, (r.top - R.top) / R.height, r.width / R.width, r.height / R.height].map(v => +v.toFixed(4));
    const ids = {}; sec.querySelectorAll('[id]').forEach(e => { ids[e.id] = { b: fr(e.getBoundingClientRect()), lines: [...e.getClientRects()].map(fr) }; });
    // text line boxes per id (for word highlights): ranges over text nodes
    const lines = {}; sec.querySelectorAll('[id]').forEach(e => { const rg = document.createRange(); rg.selectNodeContents(e); const rs = [...rg.getClientRects()].filter(r => r.width > 2 && r.height > 6);
      const merged = []; rs.forEach(r => { const m = merged.find(q => Math.abs(q.top - r.top) < 4 && Math.abs(q.bottom - r.bottom) < 6); if (m) { m.left = Math.min(m.left, r.left); m.right = Math.max(m.right, r.right); } else merged.push({ left: r.left, right: r.right, top: r.top, bottom: r.bottom }); });
      lines[e.id] = merged.map(q => fr({ left: q.left, top: q.top, width: q.right - q.left, height: q.bottom - q.top })); });
    return { foot: sec.querySelector('.foot span').textContent, z: sec.dataset.z, over: sec.dataset.over, ids, lines, body: fr(sec.querySelector('.body').getBoundingClientRect()) }; }));
  await p.pdf({ path: pdf, preferCSSPageSize: true, printBackground: true });
  require('fs').writeFileSync(json, JSON.stringify(info, null, 1));
  console.log('pages', info.length, info.map(i => [i.foot, i.z, i.over]), 'errors', errs); await b.close();
})();
