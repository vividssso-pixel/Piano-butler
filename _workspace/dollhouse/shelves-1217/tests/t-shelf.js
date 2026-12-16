// Dollhouse 17 Dec: the Library's shelves balanced (her 16 Dec 15:09). Usage: node t-shelf.js <after dir>
const pw = require('playwright'); const { route } = require('./serve');
const dir = process.argv[2];
let bad = 0; const ok = (c, m) => { console.log((c ? 'OK  ' : 'BAD ') + m); if (!c) bad++; };
const ORDER = ['Before you play', 'Pitch', 'Rhythm', 'Bars and time', 'Expression', 'Scales and keys', 'Chords', 'Harmony in music', 'Shape and style', 'Going further', 'Reference'];
(async () => { const b = await pw.chromium.launch();
 for (const lang of ['en', 'ko']) for (const w of [320, 360, 390, 412, 768, 1024, 1280]) {
  const ctx = await b.newContext({ viewport: { width: w, height: 900 } }); await route(ctx, dir); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://pb.test/drills.html' + (lang === 'ko' ? '?lang=ko' : '')); await p.waitForTimeout(2500); await p.click('[data-map-library]'); await p.waitForTimeout(1000);
  const r = await p.evaluate(() => { const rows = [...document.querySelectorAll('[data-ref-oneshelf]')];
   const shelves = rows.map(r => [...r.querySelectorAll('[data-ref-shelfname]')].map(s => ({ n: s.dataset.refShelfname, b: s.querySelectorAll('[data-ref-spine]').length, l: s.getBoundingClientRect().left, r: s.getBoundingClientRect().right, lab: s.lastElementChild.getBoundingClientRect() })));
   const sp = [...document.querySelectorAll('[data-ref-spine]')].map(x => Math.round(x.getBoundingClientRect().width));
   const box = document.querySelector('[data-ref-shelf]').getBoundingClientRect();
   const cen = rows.map(r => { const k = [...r.children], a = k[0].getBoundingClientRect().left, z = k[k.length - 1].getBoundingClientRect().right; return Math.abs((a - box.left) - (box.right - z)); });
   return { shelves, sp, cen, sw: document.documentElement.scrollWidth - innerWidth, ids: [...document.querySelectorAll('[data-ref-spine]')].map(x => x.dataset.refSpine) }; });
  const flat = r.shelves.flat(), counts = r.shelves.map(g => g.reduce((a, s) => a + s.b, 0));
  ok(JSON.stringify(flat.map(s => s.n)) === JSON.stringify(ORDER), `${lang} ${w}: 11 shelves in the house's order, rows ${r.shelves.map(g => g.map(s => s.n + ' ' + s.b).join(' + ')).join(' / ')}`);
  ok(r.ids.length === 27 && new Set(r.ids).size === 27, `${lang} ${w}: 27 books, each once`);
  ok(Math.max(...counts) - Math.min(...counts) <= 2, `${lang} ${w}: books per row ${counts.join(', ')} (spread <= 2)`);
  ok(new Set(r.sp).size === 1 && r.sp[0] >= 36, `${lang} ${w}: every spine ${r.sp[0]} px`);
  ok(r.cen.every(c => c <= 2), `${lang} ${w}: rows centred (left/right margins differ by ${r.cen.join(', ')} px)`);
  let overlap = 0; r.shelves.forEach(g => g.forEach((s, i) => { if (i && g[i - 1].lab.right > s.lab.left + 0.5) overlap++; })); ok(!overlap, `${lang} ${w}: no shelf name runs into the next`);
  ok(!errs.length && r.sw <= 0, `${lang} ${w}: no page errors (${errs.join('|')}), no sideways scroll`);
  if (w === 390) { // open three books: Rhythm, Time signatures, Aural
   for (const [id, exp] of [['rhythm', lang === 'en' ? ['Pulse and tempo', 'Triplets', 'Rhythm: off the beat'] : null], ['time', lang === 'en' ? ['Bar lines', 'Time signatures', 'Compound time', 'Irregular time', 'Groups and beams', 'Upbeats (anacrusis)'] : null], ['notes', lang === 'en' ? ['Notes', 'Rests', 'Dotted notes', 'Ties'] : null], ['aural', null], ['nonchord', null], ['modes', null]]) {
    await p.click(`[data-ref-spine="${id}"]`); await p.waitForTimeout(700);
    const q = await p.evaluate((id) => { const pn = document.querySelector(`[data-ref-panel="${id}"]`); return pn ? { ch: [...pn.querySelectorAll('[data-topic-chapter]')].map(a => a.textContent.replace(' ♪', '')), h: pn.innerText.length } : null; }, id);
    ok(q && q.h > 100 && (!exp || JSON.stringify(q.ch) === JSON.stringify(exp)), `${lang} 390 open "${id}": panel ${q && q.h} chars; Handbook chips ${q && q.ch.join(', ')}`);
    if (id === 'time') await p.screenshot({ path: `open-time-${lang}-390.png`, fullPage: false });
    await p.click('[data-ref-close]'); await p.waitForTimeout(300); }
   ok(!errs.length, `${lang} 390 after opening books: no page errors`);
  }
  await ctx.close(); }
 // the Map's Topics view and the printed Reference do not use the shelves: still there
 { const ctx = await b.newContext({ viewport: { width: 390, height: 900 } }); await route(ctx, dir); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
   await p.goto('http://pb.test/drills.html?book=reference&lang=en'); await p.waitForTimeout(4000); const n = await p.evaluate(() => document.querySelectorAll('[data-ref-page]').length);
   ok(n === 29 && !errs.length, `printed Reference: ${n} pages, no page errors`); await ctx.close(); }
 console.log(bad ? bad + ' BAD' : 'ALL OK'); await b.close(); })();
