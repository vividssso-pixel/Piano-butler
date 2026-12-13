// Check of the 28 key pages (14 Dec; one keyboard per form, RH fingers above, LH below; four enharmonic twins).
// 320 / 360 / 412 / 1280: sideways scroll, page errors, notes on one line, keyboard inside the screen, no two finger numbers in a row
// touching (boxes, with the thumb rings), the digits' size on screen; minor tabs (as before); ▶ Up and down lights the keys in order
// and emphasises the right hand's number; ▶ Hands together emphasises both rows; no-script; the twin line.
// Needs a static server on :8824 at the repo root.  node check-key-pages-28.js c-major d-minor ...
const { chromium } = require('playwright');
const slugs=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const out={};
const W=[320,360,412,1280];
await Promise.all(slugs.map(async s=>{const r=out[s]={};
 for(const w of W){const p=await b.newPage({viewport:{width:w,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.route(/googletagmanager|fonts\.g/,x=>x.abort());await p.goto(`http://localhost:8824/printables/scale-${s}.html`);
  const m=await p.evaluate(()=>{const rows=[...document.querySelectorAll('.row')].map(r=>{const ns=[...r.querySelectorAll('.n')];return new Set(ns.map(n=>Math.round(n.getBoundingClientRect().top))).size;});
   const vis=[...document.querySelectorAll('.form')].filter(f=>f.offsetParent!==null).map(f=>f.dataset.form);
   const tabs=[...document.querySelectorAll('[role=tab]')].map(t=>t.textContent+(t.getAttribute('aria-selected')==='true'?'*':''));
   const outside=[...document.querySelectorAll('svg.kb text,svg.kb circle')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>innerWidth+.5||r.left<-.5)}).length;
   let touch=0,minGap=1e9,digitH=0,nKb=0;
   [...document.querySelectorAll('.form')].filter(f=>f.offsetParent).forEach(f=>{const kb=f.querySelector('.kb');nKb+=kb?1:0;
    ['r','l'].forEach(h=>{const bx=[...kb.querySelectorAll('g.fn[data-h="'+h+'"]')].map(g=>g.getBoundingClientRect()).sort((a,b)=>a.left-b.left);
     bx.forEach((a,i)=>{digitH=Math.max(digitH,0);if(i){const g=a.left-bx[i-1].right;minGap=Math.min(minGap,g);if(g<0.5)touch++;}});});
    const t=kb.querySelector('g.fn text');digitH=t.getBoundingClientRect().height;});
   const both=document.querySelectorAll('table.both').length,twin=(document.querySelector('.twin')||{}).textContent||'';
   return {sx:document.documentElement.scrollWidth-innerWidth,h:document.documentElement.scrollHeight,rows,vis,tabs,outside,touch,minGap:Math.round(minGap*10)/10,digitH:Math.round(digitH*10)/10,nKb,both,twin};});
  r[w]={...m,errs:errs.length};
  if(w===412&&s.endsWith('minor')){
   await p.click('[role=tab]:has-text("Natural")');r.afterClick=await p.evaluate(()=>[location.hash,[...document.querySelectorAll('.form')].filter(f=>f.offsetParent).map(f=>f.dataset.form).join()]);
   await p.keyboard.press('ArrowRight');r.afterArrow=await p.evaluate(()=>[location.hash,document.activeElement.textContent,[...document.querySelectorAll('.form')].filter(f=>f.offsetParent).map(f=>f.dataset.form).join()]);
   await p.goto(`http://localhost:8824/printables/scale-${s}.html#melodic`);r.hashLoad=await p.evaluate(()=>[...document.querySelectorAll('.form')].filter(f=>f.offsetParent).map(f=>f.dataset.form).join());
   await p.emulateMedia({media:'print'});r.print=await p.evaluate(()=>[...document.querySelectorAll('.form')].filter(f=>f.offsetParent).length);await p.emulateMedia({media:'screen'});
  }
  if(w===412){
   const f=await p.evaluate(()=>{const f=[...document.querySelectorAll('.form')].find(f=>f.offsetParent);return {form:f.dataset.form,base:+f.querySelector('.kb').dataset.base,seq:f.dataset.up.split(',').map(Number).concat(f.dataset.down.split(',').map(Number).slice(1))};});
   await p.evaluate(()=>{window.__lit=[];window.__on=[];const f=[...document.querySelectorAll('.form')].find(f=>f.offsetParent);new MutationObserver(ms=>ms.forEach(m=>{const t=m.target;if(t.classList.contains('lit'))window.__lit.push(+t.dataset.a);if(t.classList.contains('on'))window.__on.push(t.dataset.h+t.dataset.a)})).observe(f.querySelector('.kb'),{subtree:true,attributes:true,attributeFilter:['class']});});
   await p.locator('.form:visible .play[data-what=up]').click();await p.waitForTimeout(8600);
   const lit=await p.evaluate(()=>window.__lit),on=await p.evaluate(()=>window.__on);const exp=f.seq.map(x=>f.base+x);
   const onExp=exp.filter(a=>true);
   r.play=(JSON.stringify(lit)===JSON.stringify(exp)?'OK':'BAD '+JSON.stringify([lit,exp]))+' '+f.form+' on:'+on.filter(x=>x[0]==='r').length+'r/'+on.filter(x=>x[0]==='l').length+'l of '+exp.length;
   await p.evaluate(()=>{window.__on=[];});
   await p.locator('.form:visible .play[data-what=both]').click();await p.waitForTimeout(2200);
   const on2=await p.evaluate(()=>window.__on);r.both='on:'+on2.filter(x=>x[0]==='r').length+'r/'+on2.filter(x=>x[0]==='l').length+'l';
   await p.locator('.form:visible .play.on').click();r.stopClean=await p.evaluate(()=>document.querySelectorAll('.kb .lit,.kb .on').length);
  }
  await p.close();}
 const c=await b.newContext({javaScriptEnabled:false,viewport:{width:412,height:900}});const q=await c.newPage();await q.goto(`http://localhost:8824/printables/scale-${s}.html`);
 r.nojs=await q.evaluate(()=>[document.querySelectorAll('.form').length,[...document.querySelectorAll('.form')].filter(f=>f.offsetParent).length]);await c.close();
}));
for(const s of slugs){const r=out[s];const bad=W.flatMap(w=>{const x=r[w];const e=[];if(x.sx)e.push(w+' sx'+x.sx);if(x.errs)e.push(w+' errs');if(x.rows.some(n=>n!==1))e.push(w+' rows'+x.rows);if(x.outside)e.push(w+' outside'+x.outside);if(x.touch)e.push(w+' touch'+x.touch);if(x.both)e.push(w+' table');return e;});
 console.log(s.padEnd(18),'h412',r[412].h,'gap320',r[320].minGap,'digit320',r[320].digitH,'digit412',r[412].digitH,'tabs',r[412].tabs.join(' '),r.play,'both',r.both,'stop',r.stopClean,'nojs',r.nojs.join('/'),r[412].twin?'twin:'+r[412].twin.slice(0,22):'',r.afterClick?('click '+r.afterClick.join(' ')+' | arrow '+r.afterArrow.join(' ')+' | #mel '+r.hashLoad+' | print '+r.print):'', bad.length?'PROBLEMS '+bad.join(';'):'ok');}
await b.close();})();
