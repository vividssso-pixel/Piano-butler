// Reads every drill id and its levels from today's drills.html in Chromium: node make-drills-inventory.js (drills.html, drills.app.js, data_*.js beside it; NM=<node_modules with react, react-dom>)
const { chromium } = require('playwright'); const path = require('path'); const NM = process.env.NM || path.join(__dirname, 'node_modules');   // react and react-dom from npm (the CDN is not reached)
(async () => { const b = await chromium.launch(); const p = await b.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.route('**/*', r => { const u = r.request().url();
    if (u.includes('react-dom')) return r.fulfill({ path: NM + '/react-dom/umd/react-dom.production.min.js', contentType: 'text/javascript' });
    if (u.includes('/react/')) return r.fulfill({ path: NM + '/react/umd/react.production.min.js', contentType: 'text/javascript' });
    if (u.startsWith('http://pb.test/')) { const f = path.join(__dirname, u.replace('http://pb.test/', '').split('?')[0]); return require('fs').existsSync(f) ? r.fulfill({ path: f }) : r.fulfill({ status: 404, body: '' }); }
    return r.fulfill({ status: 204, body: '' }); });
  await p.goto('http://pb.test/drills.html'); await p.waitForTimeout(4000);
  const out = await p.evaluate(() => {
    const o = { drills: [] };
    DRILLS.forEach(d => { let lv = []; try { const c = chkConcept(d.id); lv = c ? c.levels.map(l => [l.n, (l.en || l.name || l.label || (l.title && (l.title.en || l.title)) || '') + '', !!l.noPrint]) : []; } catch (e) { lv = 'ERR ' + e.message; }
      o.drills.push({ id: d.id, label: d.label, track: d.track, skill: PLACE_SKILL(d.id), levels: lv }); });
    o.paper = PLACE_PAPER; o.floors = HB_GRADE_FLOORS.map(f => ({ en: f.en[0], ids: f.ids }));
    o.n = PLACE_N; o.pass = PLACE_PASS;
    return o; });
  require('fs').writeFileSync('drills-inventory.json', JSON.stringify(out, null, 1));
  console.log(out.drills.length, 'drills', errs.slice(0, 3)); console.log(out.drills.slice(0, 3).map(d => JSON.stringify(d).slice(0, 400)).join('\n'));
  await b.close(); })();
