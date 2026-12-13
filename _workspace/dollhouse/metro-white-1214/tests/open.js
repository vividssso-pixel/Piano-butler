const pw = require('playwright'); const fs = require('fs'); const path = require('path');
const NM = path.join(__dirname, 'node_modules'), FONTS = path.join(__dirname, 'site/fonts');
async function openPage(b, dir, w, h, opts = {}) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: opts.dsf || 1, locale: 'en-AU', hasTouch: !!opts.touch, isMobile: !!opts.mobile });
  if (opts.init) await ctx.addInitScript(opts.init);
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push('pageerror: ' + e.message)); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errs.push('console: ' + m.text()); });
  await p.route('**/*', r => {
    const u = r.request().url();
    if (u.includes('react-dom.production.min.js')) return r.fulfill({ path: path.join(NM, 'react-dom/umd/react-dom.production.min.js'), contentType: 'text/javascript' });
    if (u.includes('react.production.min.js')) return r.fulfill({ path: path.join(NM, 'react/umd/react.production.min.js'), contentType: 'text/javascript' });
    if (u.startsWith('http://pb.test/fonts/')) return r.fulfill({ path: path.join(FONTS, path.basename(new URL(u).pathname)), contentType: 'font/woff2' });
    if (u.startsWith('http://pb.test/')) { const f = path.join(dir, decodeURIComponent(new URL(u).pathname)); if (fs.existsSync(f) && fs.statSync(f).isFile()) return r.fulfill({ path: f, contentType: f.endsWith('.js') ? 'text/javascript' : f.endsWith('.jpg') ? 'image/jpeg' : f.endsWith('.png') ? 'image/png' : f.endsWith('.css') ? 'text/css' : 'text/html' }); return r.fulfill({ status: 404, body: '' }); }
    if (u.includes('fonts.googleapis')) { const ff = (fam, w, st, file) => `@font-face{font-family:'${fam}';font-style:${st};font-weight:${w};src:url(http://pb.test/fonts/${file}) format('woff2')}`;
      return r.fulfill({ status: 200, contentType: 'text/css', body: [400, 600, 700, 800].map(w => ff('Inter', w, 'normal', `inter-latin-${w}-normal.woff2`)).join('') + ff('Inter', 900, 'normal', 'inter-latin-800-normal.woff2')
        + ff('Playfair Display', 700, 'normal', 'playfair-display-latin-700-normal.woff2') + ff('Playfair Display', 800, 'normal', 'playfair-display-latin-900-normal.woff2') + ff('Playfair Display', 900, 'normal', 'playfair-display-latin-900-normal.woff2')
        + ff('Playfair Display', 700, 'italic', 'playfair-display-latin-700-italic.woff2') }); }
    return r.fulfill({ status: 204, body: '' });
  });
  await p.goto('http://pb.test/' + (opts.url || 'drills.html?tool=metronome&site=1'));
  if (opts.wait !== false) await p.waitForSelector(opts.sel || '[data-testid=md-dial]', { timeout: 60000 });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  return { ctx, p, errs };
}
module.exports = { openPage, pw };
