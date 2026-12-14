const pw = require('playwright'); const path = require('path'); const fs = require('fs');
const NM = path.join(__dirname, 'node_modules');
const cases = [
 ['sheet-technical-work-grade-3', '', {from:'sheet', from_page:'sheet-technical-work-grade-3'}, {from:'direct'}],
 ['key-d-minor', '', {from:'key', from_page:'key-d-minor'}, {from:'direct'}],
 ['book', '', {from:'book'}, {from:'book'}],
 ['practise', '', {from:'practise'}, {from:'practise'}],
 ['scales-no3', '', {from:'direct'}, {from:'direct'}],
 [null, '', {from:'direct'}, {from:'direct'}],
 [null, 'http://pb.test/drills.html', {from:'app'}, {from:'app'}],
 ['sheet-', '', {from:'direct'}, {from:'direct'}],
 ['key-<x>', '', {from:'direct'}, {from:'direct'}],
];
(async () => { const b = await pw.chromium.launch(); let bad = 0;
 for (const [dir, col] of [['out0', 3], ['out', 2]]) for (const w of [390, 1280]) for (const c of cases) {
  const ctx = await b.newContext({ viewport: { width: w, height: 900 } });
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.route('**/*', r => { const u = r.request().url();
    if (u.includes('react-dom.production.min.js')) return r.fulfill({ path: path.join(NM, 'react-dom/umd/react-dom.production.min.js'), contentType: 'text/javascript' });
    if (u.includes('react.production.min.js')) return r.fulfill({ path: path.join(NM, 'react/umd/react.production.min.js'), contentType: 'text/javascript' });
    if (u.startsWith('http://pb.test/')) { const f = path.join(__dirname, dir, new URL(u).pathname); if (fs.existsSync(f) && fs.statSync(f).isFile()) return r.fulfill({ path: f, contentType: f.endsWith('.js') ? 'text/javascript' : 'text/html' }); return r.fulfill({ status: 404, body: '' }); }
    return r.fulfill({ status: 204, body: '' }); });
  const url = 'http://pb.test/drills.html?tool=scale-finder' + (c[0] ? '&from=' + encodeURIComponent(c[0]) : '');
  await p.goto(url, c[1] ? { referer: c[1] } : {});
  await p.waitForTimeout(4500);
  const ev = (await p.evaluate(() => (window.dataLayer||[]).map(a => [...a]))).filter(e => e[0] === 'event' && e[1] === 'scale_finder_open');
  const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  const got = ev.length === 1 ? ev[0][2] : ev; const exp = c[col];
  const ok = JSON.stringify(got) === JSON.stringify(exp) && !errs.length && sw <= 0;
  if (!ok) bad++;
  console.log(ok ? 'OK ' : 'BAD', dir, w, c[0], JSON.stringify(got), errs.join('|'), 'sideways', sw);
  if (c[0] === 'sheet-technical-work-grade-3') await p.screenshot({ path: `${dir}-${w}.png` });
  await ctx.close(); }
 console.log(bad ? bad + ' BAD' : 'ALL OK'); await b.close(); })();
