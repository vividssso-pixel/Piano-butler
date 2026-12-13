// Open teacher-dashboard (a given build) with the fake database, a fixed clock and made-up students.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const NM = path.join(__dirname, 'node_modules');
async function open(b, file, { w = 1280, h = 900, now = '2027-03-01T09:00:00', db, studio, dsf = 1 } = {}) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dsf, locale: 'en-AU', timezoneId: 'Australia/Sydney' });
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push('pageerror: ' + e.message)); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|404/.test(m.text())) errs.push('console: ' + m.text()); });
  p.on('dialog', d => { errs.push('dialog: ' + d.message()); d.accept(); });
  await p.clock.install({ time: new Date(now) });
  await p.addInitScript(([db, studio]) => { window.__DB = db; window.__STUDIO = studio; }, [db, studio]);
  if (process.env.FEES_VIEW) await p.addInitScript(v => { try { localStorage.setItem('pb_fees_view_v1', v); } catch (e) {} }, process.env.FEES_VIEW);   // Studio F17: older tests read the cards
  await p.route('**/*', r => {
    const u = r.request().url();
    const js = f => r.fulfill({ path: f, contentType: 'text/javascript' });
    if (u.includes('react-dom')) return js(path.join(NM, 'react-dom/umd/react-dom.production.min.js'));
    if (u.includes('/react@') || u.includes('react.production')) return js(path.join(NM, 'react/umd/react.production.min.js'));
    if (u.includes('babel')) return js(path.join(NM, '@babel/standalone/babel.min.js'));
    if (u.includes('tailwindcss')) return js(path.join(NM, '@tailwindcss/browser/dist/index.global.js'));
    if (u.includes('supabase-js')) return js(path.join(__dirname, 'fakedb.js'));
    if (u.endsWith('/auth.js')) return js(path.join(__dirname, 'auth.js'));
    if (u.startsWith('http://pb.test/')) return r.fulfill({ path: path.join(__dirname, file), contentType: 'text/html' });
    return r.fulfill({ status: 204, body: '' });
  });
  await p.goto('http://pb.test/teacher-dashboard.html');
  await p.waitForSelector('[data-testid=today-view], [data-testid=today-empty], .pb-tab', { timeout: 30000 });
  await p.waitForTimeout(500);
  return { ctx, p, errs };
}
module.exports = { open, chromium };
