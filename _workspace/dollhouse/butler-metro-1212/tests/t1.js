// Load the site metronome (dial) at a width, with React from npm and the outside world stubbed. Shared by the tests.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const SITE = path.join(__dirname, 'site'), NM = path.join(__dirname, 'node_modules');
async function openPage(b, w, h, opts = {}) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: opts.dsf || 1, reducedMotion: opts.reduce ? 'reduce' : 'no-preference', locale: 'en-AU' });
  if (opts.init) await ctx.addInitScript(opts.init);
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push('pageerror: ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await p.route('**/*', r => {
    const u = r.request().url();
    if (u.includes('react-dom.production.min.js')) return r.fulfill({ path: path.join(NM, 'react-dom/umd/react-dom.production.min.js'), contentType: 'text/javascript' });
    if (u.includes('react.production.min.js')) return r.fulfill({ path: path.join(NM, 'react/umd/react.production.min.js'), contentType: 'text/javascript' });
    if (u.startsWith('http://pb.test/')) { const f = path.join(SITE, decodeURIComponent(new URL(u).pathname)); if (fs.existsSync(f)) return r.fulfill({ path: f, contentType: f.endsWith('.js') ? 'text/javascript' : f.endsWith('.html') ? 'text/html' : f.endsWith('.woff2') ? 'font/woff2' : undefined }); return r.fulfill({ status: 404, body: '' }); }
    // the real fonts (from @fontsource, copied to site/fonts) so the pictures show Playfair Display and Inter as on the site
    if (u.includes('fonts.googleapis')) { const ff = (fam, w, st, file) => `@font-face{font-family:'${fam}';font-style:${st};font-weight:${w};src:url(http://pb.test/fonts/${file}) format('woff2')}`;
      return r.fulfill({ status: 200, contentType: 'text/css', body: [400, 600, 700, 800].map(w => ff('Inter', w, 'normal', `inter-latin-${w}-normal.woff2`)).join('') + ff('Inter', 900, 'normal', 'inter-latin-800-normal.woff2')
        + ff('Playfair Display', 700, 'normal', 'playfair-display-latin-700-normal.woff2') + ff('Playfair Display', 800, 'normal', 'playfair-display-latin-900-normal.woff2') + ff('Playfair Display', 900, 'normal', 'playfair-display-latin-900-normal.woff2')
        + ff('Playfair Display', 700, 'italic', 'playfair-display-latin-700-italic.woff2') + ff('Playfair Display', 800, 'italic', 'playfair-display-latin-700-italic.woff2') }); }
    if (u.includes('fonts.gstatic')) return r.fulfill({ status: 204, body: '' });
    return r.fulfill({ status: 204, body: '' });
  });
  await p.goto('http://pb.test/drills.html?tool=metronome&site=1' + (opts.q || ''));
  await p.waitForSelector('[data-testid=md-dial]', { timeout: 30000 });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  return { ctx, p, errs };
}
module.exports = { openPage, chromium };
if (require.main === module) (async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  for (const [w, h] of [[390, 844], [1280, 900]]) {
    const { ctx, p, errs } = await openPage(b, w, h, { dsf: 1 });
    const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    await p.screenshot({ path: `shot-${w}.png`, fullPage: true });
    console.log(w, 'sideways', sx, 'errors', errs.filter(e => !/404|Failed to load resource/.test(e)));
    await ctx.close();
  }
  await b.close();
})();
