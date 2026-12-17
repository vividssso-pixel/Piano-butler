const pw = require('playwright'); const { route } = require('./serve');
const dir = process.argv[2], tag = process.argv[3];
(async () => { const b = await pw.chromium.launch();
 for (const lang of (process.argv[5] || 'en,ko').split(',')) for (const w of (process.argv[4] || '320,360,390,412,768,1280').split(',').map(Number)) { const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 2 }); await route(ctx, dir); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
 await p.goto('http://pb.test/drills.html' + (lang === 'ko' ? '?lang=ko' : '')); await p.waitForTimeout(2500);
 await p.click('[data-map-library]').catch(e => console.log('noclick', lang)); await p.waitForTimeout(1200);
 const el = await p.$('[data-ref-shelf]'); if (!el) { console.log(tag, lang, w, 'NO SHELF'); await ctx.close(); continue; }
 const info = await p.evaluate(() => { const rows = [...document.querySelectorAll('[data-ref-oneshelf]')]; return { rows: rows.map(r => [...r.children].map(c => c.innerText.split('\n').pop() + ':' + c.querySelectorAll('[data-ref-spine]').length + ':' + Math.round(c.getBoundingClientRect().width)).join(' | ') + ' [w ' + Math.round(r.scrollWidth) + '/' + Math.round(r.clientWidth) + ']'), spineW: [...document.querySelectorAll('[data-ref-spine]')].slice(0,1).map(s => Math.round(s.getBoundingClientRect().width)), stacked: rows.length === 0, sw: document.documentElement.scrollWidth - innerWidth }; });
 console.log(tag, lang, w, JSON.stringify(info), errs.join('|'));
 const bb = await el.boundingBox(); await p.screenshot({ path: `${tag}-${lang}-${w}.png`, clip: { x: 0, y: bb.y - 10, width: w, height: Math.min(bb.height + 20, 1400) }, fullPage: true }); await ctx.close(); }
 await b.close(); })();
