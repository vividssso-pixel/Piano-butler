const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const NM = path.join(__dirname, 'node_modules');
async function openPage(b, dir, w, h, q, dsf) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dsf || 1, locale: 'en-AU' });
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push('pageerror: ' + e.message)); p.on('console', m => { if (m.type() === 'error' && !/404|Failed to load resource/.test(m.text())) errs.push('console: ' + m.text()); });
  await p.route('**/*', r => {
    const u = r.request().url();
    if (u.includes('react-dom.production.min.js')) return r.fulfill({ path: path.join(NM, 'react-dom/umd/react-dom.production.min.js'), contentType: 'text/javascript' });
    if (u.includes('react.production.min.js')) return r.fulfill({ path: path.join(NM, 'react/umd/react.production.min.js'), contentType: 'text/javascript' });
    if (u.startsWith('http://pb.test/')) { const f = path.join(__dirname, dir, new URL(u).pathname); if (fs.existsSync(f)) return r.fulfill({ path: f, contentType: f.endsWith('.js') ? 'text/javascript' : 'text/html' }); return r.fulfill({ status: 404, body: '' }); }
    if (/fonts\.(googleapis|gstatic)/.test(u)) return r.continue(); return r.fulfill({ status: 204, body: "" });
  });
  await p.goto('http://pb.test/drills.html' + q); await p.waitForTimeout(3500);
  return { ctx, p, errs };
}
module.exports = { openPage, chromium };
