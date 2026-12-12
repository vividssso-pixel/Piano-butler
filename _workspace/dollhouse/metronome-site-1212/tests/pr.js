const {chromium}=require('playwright');const L=require('./lib.js');
(async()=>{const b=await chromium.launch();for(const w of [390,1280]){const ctx=await b.newContext({viewport:{width:w,height:900}});await L.route(ctx);const p=await ctx.newPage();const e=[];p.on('pageerror',x=>e.push(x));
await p.goto('http://localhost:8765/practise.html');await p.waitForTimeout(800);
const r=await p.evaluate(()=>({vis:[...document.querySelectorAll('.item')].filter(a=>a.offsetParent).map(a=>a.dataset.tool),sw:document.documentElement.scrollWidth}));
await p.evaluate(()=>document.querySelectorAll('[data-tool=metronome]').forEach(a=>a.hidden=false));await p.waitForTimeout(300);
const r2=await p.evaluate(()=>{const a=document.querySelector('[data-tool=metronome]');const i=a.querySelector('img');return {vis:!!a.offsetParent,img:i.complete&&i.naturalWidth,sw:document.documentElement.scrollWidth}});
await p.locator('[data-tool=metronome]').screenshot({path:'card-'+w+'.png'});console.log(w,JSON.stringify(r),'unhidden',JSON.stringify(r2),e.length);await ctx.close()}await b.close()})()
