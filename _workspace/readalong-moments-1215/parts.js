// Read along (Director's note 15 Dec 10:47): the parts of each picture, measured from the rendered page, so a phrase can light
// the one part it names (the harpsichord, not the whole picture). Every drawn element of the picture's SVG (outside <defs>)
// goes to the part its own box centre falls in; elements spanning most of the picture (a frame bar) belong to no part.
// A part's box is the union of its elements' boxes, grown by its stroke and arrowheads (PAD viewBox units), so it covers
// everything drawn (strings included). Fractions of the page, as Read & listen's marks.
//   node parts.js <page.html> <out.json>      (the parts of every picture are listed in SPEC below)
const { chromium } = require('playwright');
const SPEC = {   // picture id: how its parts are split (viewBox units) and their names
  picture: { by: 'x', cuts: [220, 440], names: ['harpsichord', 'clavichord', 'piano'] },
  pedals: { by: 'x', cuts: [205, 395], names: ['left', 'middle', 'right'] },
  keys: { by: 'y', cuts: [44, 86, 128, 170], names: ['k61', 'k68', 'k73', 'k88', 'scale'] },
  table: { by: 'x', cuts: [235, 470], names: ['trill', 'mordent', 'turn'] },
};
(async () => {
  const [src, out] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  await p.goto('file://' + require('path').resolve(src)); await p.waitForFunction(() => document.body.dataset.fit === '1', null, { timeout: 60000 });
  const info = await p.evaluate((SPEC) => [...document.querySelectorAll('section.pg')].map(sec => {
    const R = sec.getBoundingClientRect(); const fr = r => [(r.left - R.left) / R.width, (r.top - R.top) / R.height, r.width / R.width, r.height / R.height].map(v => +v.toFixed(4));
    const parts = {};
    for (const id in SPEC) {
      const host = sec.querySelector('#' + id); if (!host) continue; const svg = host.querySelector('svg'); if (!svg) continue;
      const vb = svg.viewBox.baseVal, sr = svg.getBoundingClientRect(), k = sr.width / vb.width, S = SPEC[id], PAD = 7 * k;
      const acc = S.names.map(() => null), all = { l: 1e9, t: 1e9, r: -1e9, b: -1e9 };
      svg.querySelectorAll('rect,line,path,polygon,circle,ellipse,text').forEach(el => {
        if (el.closest('defs')) return; const bb = el.getBBox(); if (bb.width > vb.width * .6) { const r = el.getBoundingClientRect(); all.l = Math.min(all.l, r.left); all.t = Math.min(all.t, r.top); all.r = Math.max(all.r, r.right); all.b = Math.max(all.b, r.bottom); return; }
        const c = S.by === 'x' ? bb.x + bb.width / 2 : bb.y + bb.height / 2; let i = S.cuts.findIndex(v => c < v); if (i < 0) i = S.cuts.length;
        const r = el.getBoundingClientRect(); const a = acc[i] || (acc[i] = { l: 1e9, t: 1e9, r: -1e9, b: -1e9 });
        a.l = Math.min(a.l, r.left); a.t = Math.min(a.t, r.top); a.r = Math.max(a.r, r.right); a.b = Math.max(a.b, r.bottom);
        all.l = Math.min(all.l, r.left); all.t = Math.min(all.t, r.top); all.r = Math.max(all.r, r.right); all.b = Math.max(all.b, r.bottom); });
      const box = a => fr({ left: a.l - PAD, top: a.t - PAD, width: a.r - a.l + 2 * PAD, height: a.b - a.t + 2 * PAD });
      parts[id] = { whole: box(all) }; S.names.forEach((n, i) => { if (acc[i]) parts[id][n] = box(acc[i]); });
    }
    return { foot: sec.querySelector('.foot span').textContent, parts }; }), SPEC);
  require('fs').writeFileSync(out, JSON.stringify(info, null, 1)); console.log(JSON.stringify(info)); await b.close();
})();
