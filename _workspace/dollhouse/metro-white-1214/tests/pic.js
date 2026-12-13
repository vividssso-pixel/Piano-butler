const { openPage, pw } = require('./open.js');
(async () => { const b = await pw.chromium.launch(); const [dir, out, W] = [process.argv[2], process.argv[3], +(process.argv[4]||1280)];
 const { ctx, p, errs } = await openPage(b, dir, W, 1200, { dsf: 3, init: "try{localStorage.setItem('pb_metro_drag_hint_v1','1')}catch(e){}" });
 const r = await p.evaluate(() => { const c = document.querySelector('[data-testid=md-card]'); const outer = c.parentElement.closest('.card') || c.parentElement; 
   // hide the outer white card's border/shadow
   for (let e = c.parentElement; e && e !== document.body; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.borderTopWidth !== '0px') { e.style.border = '0'; e.style.boxShadow = 'none'; } }
   const ring = document.querySelector('[data-testid=md-ring]').getBoundingClientRect(); const cr = c.getBoundingClientRect();
   const pl = document.querySelector('.md .mt-pills').getBoundingClientRect(); return { pillsBottom: pl.bottom + scrollY, cx: ring.left + ring.width/2 + scrollX, cy: ring.top + ring.height/2 + scrollY, ringW: ring.width, card: [cr.left, cr.top + scrollY, cr.width, cr.height], hint: !!document.querySelector('[data-testid=md-hint]') }; });
 await p.screenshot({ path: out, fullPage: true }); console.log(JSON.stringify(r), errs); await ctx.close(); await b.close(); })();
