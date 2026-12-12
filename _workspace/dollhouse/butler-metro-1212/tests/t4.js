// The app's own metronome (?tool=metronome, no site=1): the new build against a877574's, at 390 and 1280.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const NM = path.join(__dirname, 'node_modules');
(async () => { const b = await chromium.launch(); const shots = {};
  for (const dir of ['old', 'site']) for (const w of [390, 1280]) {
    const p = await (await b.newContext({ viewport: { width: w, height: 1100 } })).newPage();
    await p.route('**/*', r => { const u = r.request().url();
      if (u.includes('react-dom.production')) return r.fulfill({ path: path.join(NM, 'react-dom/umd/react-dom.production.min.js') });
      if (u.includes('react.production')) return r.fulfill({ path: path.join(NM, 'react/umd/react.production.min.js') });
      if (u.startsWith('http://pb.test/')) { const f = path.join(__dirname, dir, new URL(u).pathname); return fs.existsSync(f) ? r.fulfill({ path: f, contentType: f.endsWith('.js') ? 'text/javascript' : 'text/html' }) : r.fulfill({ status: 404, body: '' }); }
      return r.fulfill({ status: 204, body: '' }); });
    await p.goto('http://pb.test/drills.html?tool=metronome'); await p.waitForTimeout(2500);
    shots[dir + w] = await p.screenshot({ fullPage: true }); }
  const { PNG } = (() => { try { return require('pngjs'); } catch (e) { return {}; } })();
  for (const w of [390, 1280]) console.log(w, 'app metronome identical:', Buffer.compare(shots['old' + w], shots['site' + w]) === 0);
  fs.writeFileSync('app-metro-390.png', shots.site390); await b.close(); })();
