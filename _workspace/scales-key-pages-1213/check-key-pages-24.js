// Check of the 24 key pages (13 Dec night): 320 / 412 / 1280 sideways scroll, page errors, notes on one line, keyboards inside the screen;
// minor tabs (Harmonic first, click, arrow keys, #hash on load, print shows all, no script = all three stacked, scale_tab events);
// Up and down lights the right-hand keys in order. Needs a static server on :8824 at the repo root.
// node check-key-pages-24.js c-major d-minor ...
const { chromium } = require('playwright');
const slugs=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const out={};
await Promise.all(slugs.map(async s=>{const r=out[s]={};
 for(const w of [320,412,1280]){const p=await b.newPage({viewport:{width:w,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.route(/googletagmanager|fonts\.g/,x=>x.abort());await p.goto(`http://localhost:8824/printables/scale-${s}.html`);
  const m=await p.evaluate(()=>{const rows=[...document.querySelectorAll('.row')].map(r=>{const ns=[...r.querySelectorAll('.n')];return new Set(ns.map(n=>Math.round(n.getBoundingClientRect().top))).size;});
   const vis=[...document.querySelectorAll('.form')].filter(f=>f.offsetParent!==null).map(f=>f.dataset.form);
   const tabs=[...document.querySelectorAll('[role=tab]')].map(t=>t.textContent+(t.getAttribute('aria-selected')==='true'?'*':''));
   const outside=[...document.querySelectorAll('svg.kb text,svg.kb circle')].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+.5||r.left<-.5}).length;
   return {sx:document.documentElement.scrollWidth-innerWidth,h:document.documentElement.scrollHeight,rows,vis,tabs,outside};});
  r[w]={...m,errs:errs.length};
  if(w===412&&s.endsWith('minor')){
   await p.click('[role=tab]:has-text("Natural")');r.afterClick=await p.evaluate(()=>[location.hash,[...document.querySelectorAll('.form')].filter(f=>f.offsetParent).map(f=>f.dataset.form).join()]);
   await p.keyboard.press('ArrowRight');r.afterArrow=await p.evaluate(()=>[location.hash,document.activeElement.textContent,[...document.querySelectorAll('.form')].filter(f=>f.offsetParent).map(f=>f.dataset.form).join()]);
   await p.goto(`http://localhost:8824/printables/scale-${s}.html#melodic`);r.hashLoad=await p.evaluate(()=>[...document.querySelectorAll('.form')].filter(f=>f.offsetParent).map(f=>f.dataset.form).join());
   await p.emulateMedia({media:'print'});r.print=await p.evaluate(()=>[...document.querySelectorAll('.form')].filter(f=>f.offsetParent).length);await p.emulateMedia({media:'screen'});
   r.evs=await p.evaluate(()=>dataLayer.filter(x=>x[0]==='event').map(x=>x[1]+':'+x[2].form).join());
  }
  if(w===412){ // play visible Up and down, record lit order on RH
   const f=await p.evaluate(()=>{const f=[...document.querySelectorAll('.form')].find(f=>f.offsetParent);return {form:f.dataset.form,base:+f.querySelector('.rh .kb').dataset.base,seq:f.dataset.up.split(',').map(Number).concat(f.dataset.down.split(',').map(Number).slice(1))};});
   await p.evaluate(()=>{window.__lit=[];const f=[...document.querySelectorAll('.form')].find(f=>f.offsetParent);new MutationObserver(ms=>ms.forEach(m=>{if(m.target.classList.contains('lit')&&m.target.closest('.rh'))window.__lit.push(+m.target.dataset.a)})).observe(f.querySelector('.rh .kb'),{subtree:true,attributes:true,attributeFilter:['class']});});
   await p.locator('.form:visible .play[data-what=up]').click();await p.waitForTimeout(8600);
   const lit=await p.evaluate(()=>window.__lit);const exp=f.seq.map(x=>f.base+x);
   r.play=JSON.stringify(lit)===JSON.stringify(exp)?'OK '+f.form:'BAD '+JSON.stringify([lit,exp]);
   r.label=await p.locator('.form:visible .play[data-what=up]').textContent();
  }
  await p.close();}
 const c=await b.newContext({javaScriptEnabled:false,viewport:{width:412,height:900}});const q=await c.newPage();await q.goto(`http://localhost:8824/printables/scale-${s}.html`);
 r.nojs=await q.evaluate(()=>[document.querySelectorAll('.form').length,[...document.querySelectorAll('.form')].filter(f=>f.offsetParent).length,[...document.querySelectorAll('.ph')].filter(h=>h.offsetParent).length]);await c.close();
}));
for(const s of slugs){const r=out[s];const bad=[320,412,1280].flatMap(w=>{const x=r[w];const e=[];if(x.sx)e.push(w+' sx'+x.sx);if(x.errs)e.push(w+' errs');if(x.rows.some(n=>n!==1))e.push(w+' rows'+x.rows);if(x.outside)e.push(w+' outside'+x.outside);return e;});
 console.log(s.padEnd(20),'h412',r[412].h,'vis',r[412].vis.join(),'tabs',r[412].tabs.join(' '),r.play,r.label,'nojs',r.nojs.join('/'),r.afterClick?('click '+r.afterClick.join(' ')+' | arrow '+r.afterArrow.join(' ')+' | #mel '+r.hashLoad+' | print '+r.print+' | evs '+r.evs):'', bad.length?'PROBLEMS '+bad.join(';'):'ok');}
await b.close();})();
