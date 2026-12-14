// Held deck sample: every open card face shows its still; only cards at least half on screen show the moving picture;
// reduced motion: all stills. node check-deck.js <base url> <out dir>
const { chromium } = require('playwright');
(async () => { const br = await chromium.launch(); let bad = 0;
 for (const [w, rm] of [[412, false], [1280, false], [412, true]]) {
  const ctx = await br.newContext({ viewport: { width: w, height: 860 }, reducedMotion: rm ? 'reduce' : 'no-preference' }); const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(String(e)));
  await pg.goto(process.argv[2] + '/_workspace/moving-pictures-1214/deck-rule/index-sample.html'); await pg.waitForTimeout(800);
  for (const y of [0, 700, 1500]) {
   await pg.evaluate(y => scrollTo(0, y), y); await pg.waitForTimeout(500);
   const r = await pg.evaluate(() => [...document.querySelectorAll('.card.has-pic')].map(c => { const b = c.getBoundingClientRect(), vis = Math.max(0, Math.min(b.bottom, innerHeight) - Math.max(b.top, 0)) / b.height; const im = c.querySelector('img.pic'); return { k: c.dataset.k, vis, moving: im.getAttribute('src') === c.dataset.pic, loaded: im.complete && im.naturalWidth > 0 || vis < 0.01 }; }));
   const wrong = r.filter(x => rm ? x.moving : ((x.vis >= 0.55 && !x.moving) || (x.vis < 0.45 && x.moving)));
   const notLoaded = r.filter(x => x.vis > 0.5 && !x.loaded);
   console.log(w, rm ? 'reduced' : 'motion', 'scroll', y, 'cards', r.length, 'moving now', r.filter(x => x.moving).map(x => x.k).join(' '), 'wrong', wrong.length, 'not loaded', notLoaded.length);
   bad += wrong.length + notLoaded.length;
   if (y === 0) await pg.screenshot({ path: `${process.argv[3]}/deck-${w}${rm ? '-reduced' : ''}.png` });
  }
  const sw = await pg.evaluate(() => document.documentElement.scrollWidth - innerWidth); console.log('sideways', sw, 'errors', errs.length); bad += (sw > 0) + errs.length; await ctx.close(); }
 console.log(bad ? 'PROBLEMS ' + bad : 'ALL OK'); await br.close(); })();
