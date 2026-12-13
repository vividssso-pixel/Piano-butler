const { openPage, geom, pw } = require('./open.js');
const bpm = p => p.$eval('[data-testid=md-bpm]', e => +e.textContent);
async function dragTo(p, target, opts={}) { const d = await p.$('[data-testid=md-dial]'); const r = await d.boundingBox(); const x = r.x + r.width/2, y0 = r.y + r.height/2;
  const now = await bpm(p); const dy = (target - now) * 3; await p.mouse.move(x, y0); await p.mouse.down();
  const steps = 20; let mid = null; for (let i=1;i<=steps;i++){ await p.mouse.move(x, y0 - dy*i/steps); if(i===10) mid = await p.evaluate(()=>({b:+document.querySelector('[data-testid=md-bpm]').textContent, rot:document.querySelector('[data-testid=md-ticks]').getAttribute('transform')})); }
  const during = await p.evaluate(()=>document.querySelector('[data-testid=md-ticks]').getAttribute('transform'));
  await p.mouse.up(); await p.waitForTimeout(100); return { mid, during, after: await p.$eval('[data-testid=md-ticks]', e=>e.getAttribute('transform')), bpm: await bpm(p) }; }
(async () => { const dir = process.argv[2]; const b = await pw.chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); const out = {};
 for (const lang of ['en','ko']) for (const w of [412, 1280]) {
  const init = lang==='ko' ? "try{localStorage.setItem('pb_metro_lang_v1','ko')}catch(e){}" : undefined;
  const { ctx, p, errs } = await openPage(b, dir, w, 900, { init, dsf: 1 }); const r = {};
  r.hint0 = await p.$eval('[data-testid=md-hint]', e=>e.textContent).catch(()=>null);
  r.arrows = await p.$$eval('[data-testid=md-arrows] path', a=>a.length).catch(()=>0);
  r.cursor = await p.$eval('[data-testid=md-dial]', e=>getComputedStyle(e).cursor+'/'+getComputedStyle(e).touchAction);
  r.d60 = await dragTo(p, 60); r.hint1 = await p.$('[data-testid=md-hint]').then(x=>!!x);
  r.d200 = await dragTo(p, 200);
  await p.click('[data-testid=mt-minus]'); r.minus = await bpm(p); await p.click('[data-testid=mt-plus]'); await p.click('[data-testid=mt-plus]'); r.plus = await bpm(p);
  await p.click('[data-testid=mt-go]'); await p.waitForTimeout(600); r.playingDrag = await dragTo(p, 112); r.running = await p.$eval('[data-testid=mt-go]', e=>e.getAttribute('aria-pressed'));
  for (let i=0;i<4;i++){ await p.click('[data-testid=mt-tap]'); await p.waitForTimeout(500);} r.tap = await bpm(p);
  await p.click('[data-testid=mt-go]');
  await p.reload(); await p.waitForSelector('[data-testid=md-dial]'); r.hintAfterReload = await p.$('[data-testid=md-hint]').then(x=>!!x);
  r.geom = await geom(p); r.errs = errs; out[lang+w] = r; await ctx.close(); }
 // storage that throws: the hint shows, a drag still works, no errors
 { const { ctx, p, errs } = await openPage(b, dir, 390, 844, { init: "Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})" });
   const r = { hint0: !!(await p.$('[data-testid=md-hint]')) }; r.d = await dragTo(p, 150); r.hint1 = !!(await p.$('[data-testid=md-hint]')); r.errs = errs; out.blocked = r; await ctx.close(); }
 // touch: a vertical swipe on the dial (CDP touch) changes the tempo and the page does not scroll
 { const { ctx, p, errs } = await openPage(b, dir, 412, 700, { touch: true, mobile: true });
   const c = await ctx.newCDPSession(p); const r0 = await (await p.$('[data-testid=md-dial]')).boundingBox(); const x = r0.x + r0.width/2, y = r0.y + r0.height/2; const sy0 = await p.evaluate(()=>scrollY);
   await c.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x,y}]}); for(let i=1;i<=15;i++) await c.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x,y:y+i*8}]}); await c.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]}); await p.waitForTimeout(300);
   out.touch = { bpm: await bpm(p), scrolled: (await p.evaluate(()=>scrollY)) - sy0, errs }; await ctx.close(); }
 for (const k in out) console.log(k, JSON.stringify(out[k])); await b.close(); })();
