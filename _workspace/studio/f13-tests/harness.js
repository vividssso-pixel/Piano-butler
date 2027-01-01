// Open teacher-dashboard (a given build) with the fake database, a fixed clock and made-up students.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const NM = path.join(__dirname, 'node_modules');
async function open(b, file, { w = 1280, h = 900, now = '2027-03-01T09:00:00', db, studio, dsf = 1, init } = {}) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dsf, locale: 'en-AU', timezoneId: 'Australia/Sydney' });
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push('pageerror: ' + e.message)); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|404/.test(m.text())) errs.push('console: ' + m.text()); });
  p.on('dialog', d => { errs.push('dialog: ' + d.message()); d.accept(); });
  await p.clock.install({ time: new Date(now) });
  if (process.env.DRILLS_ON === '1') studio = { ...(studio || {}), drillsOn: true };   // Studio K2: older tests see the drills-linked parts
  await p.addInitScript(([db, studio]) => { window.__DB = db; window.__STUDIO = studio; }, [db, studio]);
  // Studio M12: every fake client answers rpc (the Director's pb_is_admin call on load); a test's own stub replaces this
  const defRpc = () => { let v; Object.defineProperty(window, 'supabase', { configurable: true, get: () => v, set: (x) => { const c0 = x.createClient;
    v = { ...x, createClient: (...a) => { const c = c0(...a); if (!c.rpc) c.rpc = () => Promise.resolve({ data: null, error: { message: 'not in the fake' } }); return c; } }; } }); };
  for (const f of [defRpc, ...(init || [])]) await p.addInitScript(f);   // Studio K3: a test's own stubs (e.g. rpc)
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
  if (process.env.F19_AUTOTAB) autoTab(p);   // Studio F19: older tests reach Fees & notices' parts through their buttons
  await p.goto('http://pb.test/teacher-dashboard.html');
  await p.waitForSelector('[data-testid=today-view], [data-testid=today-empty], .pb-tab', { timeout: 30000 });
  await p.waitForTimeout(500);
  return { ctx, p, errs };
}

// Studio F19: Fees & notices shows one part at a time. For the older tests (written when everything was on one page), the
// page's methods first press the part's button that holds what the selector asks for. Test-only; the page is unchanged.
function f19Part(sel) {
  if (typeof sel !== 'string') return null;
  if (/month-(row|all|bank|cash|unset|totals|notconf|confirmed|table|lessons|amount|off|items|gst)|fees-month\]/.test(sel)) return 'lessons';
  if (/studio-details|sd-|notice|closed-card|cr-|add-term|at-|term-remove/.test(sel)) return 'settings';
  if (/fees-total|fees-gst|fees-table|ft-|fee-|fees-csv|fam-|term-20/.test(sel)) return 'month';
  return null;
}
function autoTab(p) {
  const ensure = async (sel) => { const t = f19Part(sel); if (!t) return;
    const b = await p.$('[data-testid=fees-tab-' + t + ']'); if (!b) return;
    if ((await b.getAttribute('aria-selected')) !== 'true') { await b.click(); await p.waitForTimeout(250); } };
  for (const m of ['fill', 'click', 'textContent', '$$eval', '$eval', 'inputValue', '$', '$$', 'waitForSelector', 'selectOption', 'check', 'uncheck', 'isChecked', 'getAttribute', 'innerText', 'type', 'press']) {
    const f = p[m].bind(p); p[m] = async (sel, ...a) => { await ensure(sel); return f(sel, ...a); };
  }
  const SYNC = new Set(['first', 'last', 'nth', 'locator', 'filter', 'getByText', 'and', 'or', 'getByRole']);
  const wrap = (loc, sel) => new Proxy(loc, { get(o, k) { const v = o[k]; if (typeof v !== 'function') return v;
    if (SYNC.has(k)) return (...a) => wrap(v.apply(o, a), sel);
    return async (...a) => { await ensure(sel); return v.apply(o, a); }; } });
  const lf = p.locator.bind(p); p.locator = (sel, ...a) => wrap(lf(sel, ...a), sel);
}
module.exports = { open, chromium };
