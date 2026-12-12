const {chromium}=require('playwright');const L=require('./lib.js');
(async()=>{const b=await chromium.launch({args:['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream']});
for(const [w,lang] of [[390,'en'],[390,'ko'],[1280,'en'],[1280,'ko']]){const ctx=await b.newContext({viewport:{width:w,height:900},deviceScaleFactor:2});await L.route(ctx);
 await ctx.addInitScript(`localStorage.setItem('pb_sound_v1',JSON.stringify({piano:true,count:'voice',click:'wood',voice:'myvoice'}))`);
 const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('http://localhost:8765/drills.html?tool=metronome&site=1');await p.waitForTimeout(2500);
 if(lang==='ko'){await p.getByRole('button',{name:'한국어'}).click();await p.waitForTimeout(1500);}
 const sw=await p.evaluate(()=>document.documentElement.scrollWidth);const txt=await p.locator('[data-testid=metro-count]').innerText();
 console.log(w,lang,'scrollW',sw,'errors',errs.length,'|',txt.replace(/\s+/g,' ').slice(0,160));
 await p.screenshot({path:`metro-site-${w}-${lang}.png`,fullPage:true});await ctx.close();}
await b.close()})()
