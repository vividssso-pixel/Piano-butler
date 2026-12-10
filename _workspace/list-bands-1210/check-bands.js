const { chromium } = require('playwright');
const fs=require('fs'); const NM='/home/claude/npmv/node_modules/';
const map=[[/react-dom/, NM+'react-dom/umd/react-dom.production.min.js'],[/\/react[@/]/, NM+'react/umd/react.production.min.js'],[/babel/, NM+'@babel/standalone/babel.min.js'],[/tailwindcss/, NM+'@tailwindcss/browser/dist/index.global.js']];
const pages=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
for(const w of [390,1280]) for(const p of pages){
 const ctx=await b.newContext({viewport:{width:w,height:900}}); const pg=await ctx.newPage(); const errs=[];
 pg.on('pageerror',e=>errs.push(e.message)); pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|ERR_/.test(m.text()))errs.push(m.text())});
 await pg.route('**/*',r=>{const u=r.request().url(); if(u.startsWith('http://localhost'))return r.continue();
   for(const [re,f] of map) if(re.test(u)) return r.fulfill({body:fs.readFileSync(f),contentType:'application/javascript'});
   if(/googletagmanager/.test(u)) return r.fulfill({body:'',contentType:'application/javascript'}); return r.abort();});
 await pg.addInitScript(()=>{window.dataLayer=[];window.gtag=function(){window.dataLayer.push([...arguments])};});
 await pg.goto('http://localhost:8790/'+p,{waitUntil:'load'}); await pg.waitForTimeout(2500);
 const info=await pg.evaluate(()=>{const sh=document.querySelector('.pbm-sh'); const links=[...document.querySelectorAll('.pbm-sh a')].map(a=>a.getAttribute('href'));
   return {box:!!document.querySelector('[data-pbm]'), lead:sh&&sh.querySelector('.pbm-band b')?sh.querySelector('.pbm-band b').textContent:null, n:links.length, links, sideways:document.documentElement.scrollWidth>innerWidth}});
 let ok404=[]; for(const l of info.links){const r=await pg.request.get('http://localhost:8790'+l); if(r.status()!==200) ok404.push(l);}
 let evs=null; if(info.n){ await pg.evaluate(()=>{document.querySelectorAll('.pbm-sh a').forEach(a=>a.addEventListener('click',e=>e.preventDefault()))}); await pg.click('.pbm-sh a >> nth=0'); evs=await pg.evaluate(()=>dataLayer.filter(x=>x[0]==='event').map(x=>x[1]+':'+JSON.stringify(x[2])));}
 const name=p.split('/').pop().replace('.html','');
 await pg.screenshot({path:`/tmp/shot-${name}-${w}.png`, clip:{x:0,y:0,width:w,height:w<500?1100:800}});
 console.log(w,name,JSON.stringify({box:info.box,lead:info.lead,n:info.n,sideways:info.sideways,bad:ok404,errs,evs}));
 await ctx.close();}
await b.close();})();
