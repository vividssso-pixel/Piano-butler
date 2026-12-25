// what must not change: other chapters' pen drawings give the same svg in the build before and in this one
// node pen/reg.js dump  (with DIR=...) writes pen/reg-<DIR>.json; then node pen/reg.js cmp L56 L57
const fs = require('fs');
if (process.argv[2] === 'cmp') { const a = JSON.parse(fs.readFileSync(`pen/reg-${process.argv[3]}.json`)), b = JSON.parse(fs.readFileSync(`pen/reg-${process.argv[4]}.json`)); let bad = 0;
  Object.keys(a).forEach(k => { const same = a[k] === b[k]; if (!same) { bad++; console.log('DIFFERS', k, String(a[k]).length, String(b[k]).length); } }); console.log(Object.keys(a).length, 'things compared;', bad ? bad + ' differ' : 'all the same'); process.exit(0); }
const pw = require('playwright'); const { mk } = require('../lad.js');
(async () => { const b = await pw.chromium.launch(); const { ctx, p, errs } = await mk(b, 1280); await p.goto('http://pb.test/drills.html'); await p.waitForTimeout(3500);
  const out = await p.evaluate(() => { const o = {}; const norm = (s) => s.replace(/penh\d+/g, 'penhN');
    const tryIt = (k, f) => { try { o[k] = norm(f()); } catch (e) { o[k] = 'ERR ' + e.message; } };
    tryIt('fsKid girl point', () => penSvg(fsKid('girl', 'point')));
    tryIt('fsKid boy stand', () => penSvg(fsKid('boy', 'stand', 0)));
    tryIt('plWalker', () => penSvg(plWalker('girl')));
    tryIt('nvbRunner', () => penSvg(nvbRunner('boy')));
    tryIt('thumb book', () => penSvg(thumbBook450(), { vb: [0, 0, 204, 152] }));
    tryIt('thumb tunnel', () => penSvg(wuThumbTunnel(0.3), { vb: [0, 0, 204, 152] }));
    tryIt('placed kid', () => penSvg(penPlace(fsKid('girl', 'stand'), 0.5, [75, 100], [40, 60])));
    ['puppet', 'hand-thumb', 'mirror', 'tune-stairs', 'tune-hop', 'keys-hand-L', 'keys-hand-R', 'rabbit', 'rabbit-head'].forEach(k => { o['art ' + k] = PB_ART[k]; });
    o['art names'] = Object.keys(PB_ART).sort().join(',');
    return o; });
  fs.writeFileSync(`pen/reg-${process.env.DIR}.json`, JSON.stringify(out)); console.log(process.env.DIR, Object.keys(out).length, 'dumped', errs.slice(0, 2).join('|')); await ctx.close(); await b.close(); })();
