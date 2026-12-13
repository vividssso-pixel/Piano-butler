const { openPage, chromium } = require('./open.js');
(async()=>{const b=await chromium.launch(); const {ctx,p,errs}=await openPage(b,'after',320,800,'?tool=metronome&site=1');
 const bpm=()=>p.evaluate(()=>(document.querySelector('[data-testid=md-dial]').getAttribute('aria-label')||'').split(' ')[0]);
 const a=await bpm(); await p.click('[data-testid=mt-plus]'); await p.waitForTimeout(300); const c=await bpm(); await p.click('[data-testid=mt-minus]'); await p.waitForTimeout(300); const d=await bpm();
 await p.click('[data-testid=mt-tap]'); await p.waitForTimeout(200);
 console.log(a,c,d,errs); await b.close();})();
