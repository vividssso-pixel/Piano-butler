const {chromium}=require('playwright');const L=require('./lib.js');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:900}});await L.route(ctx);
for(const u of ['drills.html?tool=scale-finder','drills.html?tool=metronome','drills.html?drill=listen-sing&site=1']){const p=await ctx.newPage();const e=[];p.on('pageerror',x=>e.push(x.message));await p.goto('http://localhost:8765/'+u);await p.waitForTimeout(2500);
console.log(u,await p.evaluate(()=>({back:!!document.querySelector('[data-testid=tool-back]'),metro:!!document.querySelector('[data-testid=metro-count]'),sound:document.body.innerText.includes('Sound:'),sw:document.documentElement.scrollWidth})),e)}await b.close()})()
