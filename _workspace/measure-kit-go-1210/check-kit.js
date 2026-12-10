const { chromium } = require('playwright');const fs=require('fs');const NM='/home/claude/npmv/node_modules/';
const map=[[/react-dom/, NM+'react-dom/umd/react-dom.production.min.js'],[/\/react[@/.]/, NM+'react/umd/react.production.min.js'],[/react\.production/, NM+'react/umd/react.production.min.js'],[/babel/, NM+'@babel/standalone/babel.min.js'],[/tailwindcss/, NM+'@tailwindcss/browser/dist/index.global.js']];
const pages=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
for(const w of [390,1280]) for(const p of pages){
 const ctx=await b.newContext({viewport:{width:w,height:900}}); const pg=await ctx.newPage(); const errs=[];
 pg.on('pageerror',e=>errs.push(e.message)); pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|ERR_/.test(m.text()))errs.push(m.text())});
 await pg.route('**/*',r=>{const u=r.request().url(); if(u.startsWith('http://localhost'))return r.continue();
   for(const [re,f] of map) if(re.test(u)) return r.fulfill({body:fs.readFileSync(f),contentType:'application/javascript'}); return r.abort();});
 await pg.addInitScript(()=>{window.dataLayer=[];window.gtag=function(){window.dataLayer.push([...arguments])};});
 const url='http://localhost:8790/'+p; await pg.goto(url); await pg.waitForTimeout(2500);
 const name=p.split('/').pop().replace('.html','');
 const r=await pg.evaluate(()=>{const box=document.querySelector('[data-pbm]'); const rb=box&&box.getBoundingClientRect();
   const ad=document.getElementById('pb-ad-below-list'); const ra=ad&&ad.getBoundingClientRect();
   const ov=(a,c)=>a&&c&&!(a.bottom<=c.top||c.bottom<=a.top);
   const list=[...document.querySelectorAll('#root input, #root button')].find(e=>!e.closest('[data-pbm]')); const rl=list&&list.getBoundingClientRect();
   return {box:!!box, who:!!document.querySelector('.pbm-who'), sheets:document.querySelectorAll('.pbm-sh a').length, pdf:document.querySelectorAll('a[href$=".pdf"]').length,
     boxAboveList: rl? rb.bottom<=rl.top+1 : 'no-list', adOverlap:ov(rb,ra), ad:!!ad, sideways:document.documentElement.scrollWidth>innerWidth, title:document.title, desc:(document.querySelector('meta[name=description]')||{}).content}});
 if(w===390) await pg.screenshot({path:`/tmp/kit-${name}-390.png`});
 await pg.click('.pbm-who button >> nth=1');
 await pg.evaluate(()=>document.querySelectorAll('.pbm a').forEach(a=>a.addEventListener('click',e=>e.preventDefault())));
 await pg.click('a.pbm-band'); await pg.click('a.pbm-sf');
 const ev=await pg.evaluate(()=>dataLayer.filter(x=>x[0]==='event').map(x=>x[1]+JSON.stringify(x[2])));
 await pg.reload(); await pg.waitForTimeout(2000); const whoAgain=await pg.evaluate(()=>!!document.querySelector('.pbm-who'));
 console.log(w,name,JSON.stringify({...r,title:undefined,desc:undefined,errs,ev,whoAgain}));
 fs.appendFileSync('/tmp/titles.txt',name+'\t'+r.title+'\t'+r.desc+'\n');
 await ctx.close();}
await b.close();})();
